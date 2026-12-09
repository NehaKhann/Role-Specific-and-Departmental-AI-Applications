"""Run real HTTP integration checks against a fresh synthetic database."""
from contextlib import contextmanager
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import time
from urllib.error import HTTPError
from urllib.request import Request, urlopen


ROOT = Path(__file__).resolve().parents[1]
PORT = 8114
BASE = f"http://127.0.0.1:{PORT}/api"


def request(path, method="GET", data=None, expected=200):
    headers = {}
    if isinstance(data, Path):
        boundary = "FinGuardExampleBoundary"
        headers["Content-Type"] = "multipart/form-data; boundary=" + boundary
        body = (f'--{boundary}\r\nContent-Disposition: form-data; name="file"; filename="{data.name}"\r\n'
                'Content-Type: application/octet-stream\r\n\r\n').encode() + data.read_bytes() + f"\r\n--{boundary}--\r\n".encode()
    elif data is not None:
        headers["Content-Type"] = "application/json"
        body = json.dumps(data).encode()
    else:
        body = None
    try:
        response = urlopen(Request(BASE+path, data=body, headers=headers, method=method),timeout=100)
    except HTTPError as e:
        response = e
    with response:
        value=json.load(response)
        assert response.code==expected,(path,response.code,value)
        return value


@contextmanager
def server(path):
    with subprocess.Popen([sys.executable,"-m","uvicorn","app:app","--host","127.0.0.1","--port",str(PORT),"--log-level","error"],
                          cwd=ROOT,env={**os.environ,"FG_DATABASE":str(path)}) as proc:
        try:
            for _ in range(75):
                try:
                    request("/health")
                    break
                except OSError:
                    if proc.poll() is not None:
                        raise RuntimeError("Test server stopped.")
                    time.sleep(.25)
            else:
                raise RuntimeError("Test server did not start.")
            yield
        finally:
            proc.terminate()
            proc.wait(timeout=15)


def upload(kind, name, expected=201):
    return request("/upload/"+kind,"POST",ROOT/"samples"/name,expected)


def decision(path,action,actor="Reviewer Lim",expected=200):
    return request(path,"POST",dict(actor=actor,action=action,reason="Verified synthetic evidence"),expected)


def scenario():
    baseline=request("/records")
    budget={b["department"]:b for b in baseline["budgets"]}["Operations"]
    request("/budgets","PUT",dict(period="2026-12",department="Operations",amount=budget["actual"]+1000,threshold=0))
    inv=upload("invoice","meridian-invoice.pdf")
    iid=inv["id"]
    record=next(x for x in request("/records")["invoices"] if x["id"]==iid)
    assert record["total"]==118800 and record["checks"]["po"] and record["checks"]["arithmetic"]
    request(f"/invoices/{iid}","PUT",{**record,"currency":"MYR"})
    assert decision(f"/invoices/{iid}/decision","Approve")["status"]=="Approved"
    decision(f"/invoices/{iid}/decision","Approve",expected=409)
    duplicate=upload("invoice","invalid-invoice.pdf")["id"]
    current=request("/records")
    assert next(x for x in current["invoices"] if x["id"]==duplicate)["checks"]["duplicate"]
    decision(f"/invoices/{duplicate}/decision","Approve",expected=422)
    decision(f"/invoices/{duplicate}/decision","Reject")
    high=upload("invoice","selat-high-value.pdf")["id"]
    assert decision(f"/invoices/{high}/decision","Approve")["status"]=="Second review"
    decision(f"/invoices/{high}/decision","Approve",expected=409)
    decision(f"/invoices/{high}/decision","Approve","Controller Ahmad")
    exp=request("/expenses","POST",dict(description="Synthetic intercity trip",department="Finance",category="Travel",
                                        total=13000,period="2026-12"))["id"]
    decision(f"/expenses/{exp}/decision","Approve",expected=422)
    doc=upload("expense","supplier-agreement.pdf")["document_id"]
    request(f"/expenses/{exp}","PUT",dict(description="Synthetic intercity trip",department="Finance",category="Travel",
                                       total=13000,period="2026-12",document_id=doc))
    decision(f"/expenses/{exp}/decision","Approve")
    contract=upload("contract","supplier-agreement.pdf")["id"]
    finding=next(x for x in request("/records")["findings"] if x["rule"]=="Unlimited liability")
    assert "unlimited liability" in finding["passage"]
    decision(f"/findings/{finding['id']}/decision","Escalated")
    current=request("/records")
    exception=next(x for x in current["exceptions"] if x["policy"]=="P07")
    decision(f"/exceptions/{exception['id']}/review","Investigating")
    decision(f"/exceptions/{exception['id']}/review","Resolved")
    updated={b["department"]:b for b in request("/records")["budgets"]}["Operations"]
    assert updated["actual"]-budget["actual"]==118800
    assert {"P02","P03","P05","P06","P07"}<={x["policy"] for x in current["exceptions"]}
    forecast=request("/forecast?horizon=4")
    assert forecast["holdout"]==6 and len(forecast["operating"])==4
    anomaly=request("/anomalies")
    assert anomaly["train"]==90 and len(anomaly["records"])==36
    decision(f"/anomalies/{anomaly['records'][-1]['id']}/review","Resolved")
    unknown=request("/assistant","POST",{"question":"What is the mass of Neptune?"})
    assert unknown["engine"]=="Insufficient records"
    try:
        scan=upload("invoice","meridian-scan.png")
        ocr={"status":"passed","document":scan}
    except AssertionError as error:
        _, status, message=error.args[0]
        assert status==422 and "OCR is unavailable" in message["detail"]
        ocr={"status":"blocked","detail":message["detail"]}
    live={
       "contract":request(f"/contracts/{contract}/analysis","POST",{}),
       "assistant":request("/assistant","POST",{"question":"What does policy P01 say about invoice approval?"}),
       "category":request("/expenses/categorise","POST",{"question":"Taxi ride to another office for staff meeting"}),
    }
    return {"invoice_id":iid,"contract_id":contract,"budget_spend_delta_cents":updated["actual"]-budget["actual"],
            "exceptions":current["exceptions"],"forecast":forecast,"anomalies":anomaly,"ocr":ocr,"live":live}


def main():
    global BASE
    if "--demo" in sys.argv:
        BASE="http://127.0.0.1:8104/api"
        scenario()
        return
    with tempfile.TemporaryDirectory() as folder:
        path=Path(folder)/"integration.sqlite3"
        with server(path):
            evidence=scenario()
        with server(path):
            records=request("/records")
            assert any(x["id"]==evidence["invoice_id"] and x["status"]=="Approved" for x in records["invoices"])
            assert any(x["policy"]=="P07" and x["status"]=="Resolved" for x in records["exceptions"])
            assert any(x["action"]=="Extraction corrected" for x in records["audit"])
    evidence["persistence"]="Invoice status, compliance resolution and extraction audit survived service restart."
    output=ROOT/"documentation"/"TEST_EVIDENCE.json"
    output.parent.mkdir(exist_ok=True)
    output.write_text(json.dumps(evidence,indent=2),encoding="utf-8")
    print("HTTP integration and restart checks passed. OCR and live model status:",evidence["ocr"]["status"],
          {k:v["engine"] for k,v in evidence["live"].items()})


if __name__=="__main__":
    main()
