"""Local-only extraction, evidence selection, forecasting and anomaly evaluation."""
import io
import json
import re
import tempfile
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.error import URLError
from decimal import Decimal

import numpy as np
from pypdf import PdfReader
from sklearn.ensemble import IsolationForest

from ocr import extract
from store import rows

MONEY = r"(\d[\d,]*\.\d{2})"
CLAUSES = {
    "Unlimited liability": ("High", r"unlimited liability|liability is unlimited", "Ask counsel to negotiate a defined cap."),
    "Automatic renewal": ("Medium", r"automatical\w* renew|automatic renewal", "Record the notice deadline and review renewal terms."),
    "Unilateral termination": ("High", r"terminate at any time|sole discretion.{0,35}terminat", "Check notice, cure period and mutual rights."),
    "Unclear payment": ("High", r"fees.{0,25}(agreed later|to be determined)|payment terms to be agreed", "Request a payment schedule and agreed fees."),
    "Confidentiality": ("Medium", r"confidential", "Check scope, exceptions, and survival."),
    "Indemnification": ("High", r"indemnif", "Check scope and interaction with the liability cap."),
}


def read_document(data, name):
    if not data or len(data) > 8_000_000:
        raise ValueError("Upload must contain between 1 byte and 8 MB.")
    suffix = Path(name).suffix.lower()
    if suffix == ".pdf" and data.startswith(b"%PDF-"):
        reader = PdfReader(io.BytesIO(data))
        if len(reader.pages) > 25 or reader.is_encrypted:
            raise ValueError("Use an unencrypted PDF with up to 25 pages.")
        body = "\n".join(page.extract_text() or "" for page in reader.pages).strip()
        if not body:
            raise ValueError("Image-only PDFs must be uploaded as individual PNG or JPEG images for Windows OCR.")
        return body[:50_000], "Digital PDF text", "application/pdf"
    if suffix == ".txt":
        return data.decode("utf-8-sig")[:50_000], "UTF-8 text", "text/plain"
    if ((suffix == ".png" and data.startswith(b"\x89PNG\r\n\x1a\n")) or
            (suffix in {".jpg", ".jpeg"} and data.startswith(b"\xff\xd8\xff"))):
        with tempfile.TemporaryDirectory(prefix="finguard-ocr-") as folder:
            image = Path(folder) / ("scan" + suffix)
            image.write_bytes(data)
            try:
                result = extract(image).strip()
            except (ImportError,OSError) as error:
                raise ValueError("Native Windows OCR is unavailable or blocked by Application Control. Use a digital PDF or configure an approved OCR runtime.") from error
        if not result:
            raise ValueError("Windows OCR could not read this image. Check the English OCR capability or upload a clearer scan.")
        return result[:50_000], "Windows OCR", "image/png" if suffix == ".png" else "image/jpeg"
    raise ValueError("Use a supported PDF, PNG, JPEG or UTF-8 text file with a matching file signature.")


def field(body, pattern):
    match = re.search(pattern, body, re.I | re.M)
    return match[1].strip() if match else ""


def money(text):
    return int(Decimal(text.replace(",", "")) * 100) if text else 0


def invoice_fields(body):
    return dict(
        number=field(body,r"^Invoice\s*(?:No\.?|Number)?\s*[:#]?\s*([A-Z0-9-]+)"),
        supplier=field(body,r"^Supplier\s*:?\s*(S\d+)"),
        po=field(body,r"^(?:Purchase Order|PO)\s*:?\s*(PO[\w-]+)"),
        issued=field(body,r"^Invoice Date\s*:?\s*(\d{4}-\d{2}-\d{2})"),
        due=field(body,r"^Due Date\s*:?\s*(\d{4}-\d{2}-\d{2})"),
        currency=field(body,r"^Currency\s*:?\s*(\w{3})").upper(),
        lines=[{"description":m[0].strip(),"amount":money(m[1])} for m in
               re.findall(r"^Item\s*:?\s*([^\n|]+?)\s*(?:\|\s*)?"+MONEY+r"\s*$",body,re.I|re.M)],
        subtotal=money(field(body,r"^Subtotal\s*:?\s*"+MONEY)),
        tax=money(field(body,r"^Tax\s*:?\s*"+MONEY)),
        total=money(field(body,r"^Total\s*:?\s*"+MONEY)))


def contract_fields(body):
    clauses = [line.strip() for line in body.splitlines() if line.strip()][:60]
    findings = []
    for name, (severity, pattern, action) in CLAUSES.items():
        quote = next((line for line in clauses if re.search(pattern,line,re.I)), "")
        if quote or name in ("Confidentiality","Indemnification"):
            findings.append(dict(rule=name if quote else f"Missing {name.lower()}",severity=severity,
                                 passage=quote,action=action))
    return dict(title=clauses[0][:130] if clauses else "Contract", parties=field(body,r"^Parties:\s*(.+)$"),
                expires=field(body,r"^Expiry:\s*(\d{4}-\d{2}-\d{2})"),clauses=clauses,findings=findings)


def ollama(prompt, maximum=240):
    data = json.dumps({"model":"qwen2.5:3b","stream":False,"prompt":prompt,
                       "options":{"temperature":0,"num_predict":maximum}}).encode()
    request = Request("http://127.0.0.1:11434/api/generate", data=data,
                      headers={"Content-Type":"application/json"})
    try:
        with urlopen(request, timeout=75) as response:
            return json.load(response)["response"].strip()
    except (URLError, TimeoutError, ValueError, KeyError):
        return ""


def forecast(db,horizon=4,department=""):
    data = rows(db,"SELECT period, SUM(CASE WHEN kind='Revenue' THEN amount ELSE 0 END) revenue,"
                "SUM(CASE WHEN kind='Expense' THEN amount ELSE 0 END) expenses FROM ledger "
                "WHERE period <= '2026-12' AND (?='' OR department=?) GROUP BY period ORDER BY period",
                (department,department))
    result = {}
    for key in ("revenue","expenses"):
        series = np.array([r[key]/100 for r in data])
        x = np.arange(len(series))
        forecasts = []
        for end in range(len(series)-6,len(series)):
            slope, intercept = np.polyfit(x[:end],series[:end],1)
            forecasts.append((float(series[end]),float(series[end-1]),float(slope*end+intercept)))
        error = np.array(forecasts)[:,1:] - np.array(forecasts)[:,:1]
        slope, intercept = np.polyfit(x,series,1)
        future = [round(float(slope*t+intercept),2) for t in range(len(x),len(x)+horizon)]
        result[key] = dict(future=future, baseline_mae=float(abs(error[:,0]).mean()),
                           model_mae=float(abs(error[:,1]).mean()),
                           baseline_rmse=float(np.sqrt((error[:,0]**2).mean())),
                           model_rmse=float(np.sqrt((error[:,1]**2).mean())), backtest=forecasts)
    return dict(history=data,series=result,operating=[round(a-b,2) for a,b in zip(result["revenue"]["future"],
                result["expenses"]["future"])], holdout=6)


def anomalies(db):
    train = rows(db,"SELECT * FROM transactions WHERE split='Train' ORDER BY id")
    test = rows(db,"SELECT * FROM transactions WHERE split='Evaluation' ORDER BY id")
    def features(records):
        return [[np.log1p(x["amount"]), x["frequency"], abs(x["hour"]-13), x["repeated"]] for x in records]
    model = IsolationForest(n_estimators=100, contamination=.04,random_state=404).fit(features(train))
    for record, score in zip(test,-model.decision_function(features(test))):
        record.update(score=round(float(score),5),flag=int(score > 0))
    tp = sum(r["flag"] and r["label"] for r in test)
    fp = sum(r["flag"] and not r["label"] for r in test)
    fn = sum(not r["flag"] and r["label"] for r in test)
    return dict(records=test,train=len(train),tp=tp,fp=fp,fn=fn,tn=len(test)-tp-fp-fn,
                precision=tp/(tp+fp) if tp+fp else 0, recall=tp/(tp+fn) if tp+fn else 0)
