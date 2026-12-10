"""Generate the editable Day 4 references from screenshots and saved test evidence."""
from io import BytesIO
import json
from pathlib import Path
import sqlite3
import sys

from PIL import Image
from pptx import Presentation
from pptx.chart.data import CategoryChartData
from pptx.dml.color import RGBColor
from pptx.enum.chart import XL_CHART_TYPE, XL_LEGEND_POSITION
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches, Pt

BASE = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(BASE))
from store import SCHEMA

OUT = BASE/"presentation/output"
E = json.loads((BASE/"documentation/TEST_EVIDENCE.json").read_text(encoding="utf-8"))
SCREEN = BASE/"documentation/screenshots"
REFS = {
    159:("Microsoft Windows OCR","https://learn.microsoft.com/en-us/uwp/api/windows.media.ocr.ocrengine"),
    161:("Ollama API","https://docs.ollama.com/api/introduction"),
    168:("Nanonets documentation","https://docs.nanonets.com/docs/nanonets-overview"),
    170:("GO Review documentation","https://go.law/review/"),
    172:("Prophet documentation","https://meta.github.io/prophet/docs/quick_start.html"),
    174:("PyOD documentation","https://pyod.readthedocs.io/en/latest/"),
    176:("Dify documentation","https://docs.dify.ai/en/home"),
    182:("FastAPI documentation","https://fastapi.tiangolo.com/"),
    194:("Isolation Forest implementation","https://scikit-learn.org/stable/modules/generated/sklearn.ensemble.IsolationForest.html"),
}
THEME = {"dark":"191D20","paper":"F5F0E6","copper":"854C2C","lime":"C3DD78","line":"C9B9A7","charcoal":"303638"}
MODULES = ["overview","invoices","approval","expenses","contracts","risks","forecast","budgets","compliance","anomalies","audit","assistant"]
FLOW = {
    152:["Business and technology","External experiments","System and workflow","Verification and conclusion"],
    153:["Supplier submits a document","Finance validates and posts","Legal checks obligations","Compliance closes exceptions"],
    155:["Read invoice manually","Enter into spreadsheet","Request approval by email","Reconcile later"],
    156:["Extract fields","Explain a passage","Forecast the month","Flag risk and route to a person"],
    157:["Earlier signal","Inspect supporting evidence","Human approves or escalates","Record the decision"],
    158:["OCR and form parsing","Rule-based clause checks","Language model generation","Forecast and anomaly modelling"],
    159:["Digital PDF → pypdf text","Image → Windows OCR","Identify number, date and totals","Reviewer checks the original"],
    160:["Extract contract text","Index source passages","Find phrases and missing terms","Reviewer interprets the clause"],
    162:["Select topic and record IDs","Build local prompt from sources","Qwen generates a draft","Validate cited source IDs"],
    163:["Earlier months train the trend","Next month tests both methods","Average the six errors","Refit for future months"],
    164:["Train on ordinary records","Score unseen transactions","Compare with injected labels","Triage alerts with human review"],
    165:["Upload and extract","Validate fields and purchase order","Record the human decision","Post once and recalculate"],
    166:["Upload agreement","Extract clauses and flag risks","Review evidence","Escalate into compliance"],
    167:["Set fictional policy","Evaluate against stored facts","Assign severity and status","Investigate and resolve"],
    178:["Finance posting","Contract evidence","Planning models","Internal control review"],
    179:["Validate financial input","Persist documents and approvals","Make AI sources visible","Run on loopback"],
    180:["Finance: overview, invoices, approvals, expenses","Legal: contract reader and risk register","Planning: forecast and budgets","Controls: compliance, anomalies, audit and assistant"],
    181:["Browser terminal on port 3104","FastAPI service on port 8104","SQLite shared local records","Ollama on port 11434"],
    182:["POST multipart document","PUT corrected invoice fields","POST approval decision","GET updated reporting records"],
    184:["Document and ledger inputs","Extractors and deterministic controls","Local model and statistical services","Human review and audit"],
    197:["Upload FG-2401 and match PO4401","Review and approve once","Operations spend rises by MYR 1,188.00","Escalate the contract finding and resolve"],
    199:["Verify approved OCR runtime","Add stronger identity and permissions","Evaluate on authorised real cases","Replace pending experiment frames"],
    200:["Process invoices","Review contracts","Forecast finances","Monitor compliance"],
}
EXTRA = {
    154:("DECISION EXAMPLE","A bill that matches a supplier name can still reuse a previous invoice number. Check both the order and the invoice history before posting."),
    161:("OBSERVED CONTRACT INPUT","The renewal clause requires 60 days’ notice. Ollama cited passage 6. A reviewer should also check other termination provisions."),
    168:("TEST DESIGN","Upload one digital invoice and one scan. Compare supplier, reference and totals with a human-labelled answer sheet."),
    170:("TEST DESIGN","Use the same supplier agreement, compare its renewal and liability passages against a fictional playbook, and note missing findings."),
    172:("TEST DESIGN","Every forecast must use earlier months only. Compare average misses in Malaysian ringgit (MYR) before choosing a method."),
    174:("TEST DESIGN","Train on one dataset, then measure detection on unseen records. Define the labelled anomaly pattern before running the detector."),
    176:("TEST DESIGN","Give the workflow a policy-supported question and a question outside the register. Record what the workflow does with each."),
    185:("READ THE REPORT","Revenue and expenses come from posted ledger entries for the reporting month. The queue includes reviews across all records."),
    186:("VERIFY THE TOTAL","The two lines are MYR 800.00 and MYR 300.00. Add MYR 88.00 tax to the MYR 1,100.00 subtotal."),
    187:("APPROVAL BOUNDARY","The MYR 8,500.00 example required a distinct second reviewer under the MYR 5,000.00 synthetic threshold."),
    188:("HUMAN CORRECTION","Ollama suggested Travel for a fictional taxi ride. Check and change the category before saving."),
    189:("SOURCE TO CHECK","The agreement says it renews annually unless notice is given 60 days before expiry. The analysis is advisory."),
    190:("REVIEW DECISION","Escalating the unlimited-liability rule creates a P07 exception. A reviewer can investigate and record resolution."),
    191:("READ THE ERRORS","Revenue mean absolute error fell from MYR 4,892.38 to MYR 3,182.14 on the six test months."),
    192:("TRACE THE DELTA","Approval raised Operations actual spend by MYR 1,188.00. The remaining budget decreased by the same amount."),
    193:("INVESTIGATION EXAMPLE","P03 flags a missing expense attachment. P05 flags expiry within the configured days. Investigators record reasons."),
    194:("HOLDOUT OUTCOME",f"{E['anomalies']['tp']} injected cases detected, {E['anomalies']['fp']} false alerts and {E['anomalies']['fn']} missed. These numbers describe this synthetic split only."),
    195:("FOLLOW A RECORD","Filter by Invoice or a reviewer name. The approval, review reason and affected record can be traced."),
    196:("READ THE RECORDS","A policy-specific question retrieves the matching enabled policy. An unrelated question produced an abstention in the browser."),
}


def rgb(value):
    return RGBColor.from_string(value)


def box(slide, text, x, y, w, h, size, ink, bold=False, font="Arial", link=None):
    sp=slide.shapes.add_textbox(*map(Inches,(x,y,w,h)))
    frame=sp.text_frame
    frame.word_wrap=True
    frame.margin_left=frame.margin_top=frame.margin_right=frame.margin_bottom=0
    for i, line in enumerate(text.split("\n")):
        p=frame.add_paragraph() if i else frame.paragraphs[0]
        r=p.add_run()
        r.text=line
        r.font.name=font
        r.font.size=Pt(size)
        r.font.bold=bold
        r.font.color.rgb=rgb(ink)
        if link:
            r.font.underline=True
    if link:
        sp.click_action.hyperlink.address=link
    return sp


def rectangle(slide,x,y,w,h,color):
    sp=slide.shapes.add_shape(MSO_SHAPE.RECTANGLE,*map(Inches,(x,y,w,h)))
    sp.fill.solid()
    sp.fill.fore_color.rgb=rgb(color)
    sp.line.fill.background()
    return sp


def sections(n):
    return next(section for end,section in [(157,"01 / BUSINESS AND OPERATIONAL THEORY"),(167,"02 / AI CONCEPTS AND APPLICATIONS"),
                (177,"03 / INDEPENDENT TOOL EXPERIMENTS"),(184,"04 / SOFTWARE PLANNING AND ARCHITECTURE"),
                (196,"05 / MY CUSTOM SOFTWARE DEVELOPMENT"),(200,"06 / BUSINESS VALUE AND CONCLUSION")] if n<=end)


def exhibit_flow(slide,items,detail,accent,ink):
    for i,item in enumerate(items):
        x=.83+i*2.98
        rectangle(slide,x,3.55,2.68,.035,accent)
        box(slide,str(i+1).zfill(2),x,3.69,.7,.28,12,accent,True)
        box(slide,item,x,4.04,2.58,1.25,17,ink,True)
    box(slide,detail,.83,5.47,11.67,.8,17,ink)


def capture(slide,path):
    with Image.open(path) as im:
        top = 210 if path.stem in {"invoices","approval","contracts","risks"} else 0
        im=im.crop((0,top,im.width,min(im.height,top+735)))
        buf=BytesIO()
        im.save(buf,format="PNG")
    buf.seek(0)
    slide.shapes.add_picture(buf,Inches(.79),Inches(2.78),width=Inches(7.08))


def financial_chart(slide):
    history=E["forecast"]["history"][-12:]
    data=CategoryChartData()
    data.categories=[x["period"][5:] for x in history]
    for name in ("revenue","expenses"):
        data.add_series(name.title(), [round(x[name]/100000,1) for x in history])
    chart=slide.shapes.add_chart(XL_CHART_TYPE.LINE_MARKERS, Inches(.82), Inches(2.85),
                                 Inches(7.85), Inches(3.64),data).chart
    chart.has_legend=True
    chart.legend.position=XL_LEGEND_POSITION.BOTTOM
    chart.legend.font.size=Pt(12)
    for series,color in zip(chart.series,("854C2C","168A78")):
        series.format.line.color.rgb=rgb(color)
    chart.category_axis.tick_labels.font.size=Pt(11)
    chart.value_axis.tick_labels.font.size=Pt(11)


def erd(slide,accent,ink):
    with sqlite3.connect(":memory:") as db:
        db.executescript(SCHEMA)
        related=[]
        for table in ("invoices","expenses","contracts","findings","exceptions","orders"):
            for row in db.execute(f"PRAGMA foreign_key_list({table})"):
                related.append((table,row[3],row[2],row[4]))
    box(slide,"CHILD TABLE   /   FOREIGN KEY",.85,2.97,5.55,.32,13,accent,True)
    box(slide,"PARENT TABLE   /   PRIMARY KEY",7.05,2.97,5.3,.32,13,accent,True)
    for i,(child,key,parent,pk) in enumerate(related):
        y=3.42+i*.47
        box(slide,f"{child}.{key}",.85,y,5,.35,18,ink,True)
        box(slide,"N : 1  →",5.64,y,1.3,.35,17,accent,True)
        box(slide,f"{parent}.{pk}",7.05,y,5,.35,18,ink)
    box(slide,"Independent tables: ledger, budgets, transactions and audit. Ledger postings are unique per source and record.",.85,6.41,11.55,.37,12,accent,True)


def score_notes():
    rev=E["forecast"]["series"]["revenue"]
    exp=E["forecast"]["series"]["expenses"]
    a=E["anomalies"]
    return (f"Revenue MAE MYR {rev['baseline_mae']:,.2f} baseline vs {rev['model_mae']:,.2f} trend. "
            f"Expense MAE MYR {exp['baseline_mae']:,.2f} vs {exp['model_mae']:,.2f}. "
            f"Isolation Forest: {a['tp']} true positives, {a['fp']} false positives, {a['fn']} false negatives, {a['tn']} true negatives.")


def main():
    deck=Presentation()
    deck.slide_width=Inches(40/3)
    deck.slide_height=Inches(7.5)
    notes=[]
    for entry in (BASE/"presentation/slides.txt").read_text(encoding="utf-8").splitlines():
        number,title,subtitle,detail=entry.split("|",3)
        n=int(number)
        slide=deck.slides.add_slide(deck.slide_layouts[6])
        dark=n in (151,158,168,178,185,200)
        ink,accent=("F5F0E6","C3DD78") if dark else ("191D20","854C2C")
        slide.background.fill.solid()
        slide.background.fill.fore_color.rgb=rgb(THEME["dark" if dark else "paper"])
        rectangle(slide,.76,.43,.26,.045,accent)
        box(slide,"DAY 04 / "+sections(n),1.15,.29,11,.3,11,accent,True)
        box(slide,title,.76,.79,11.8,1.17,31 if len(title)>45 else 39,ink,font="Georgia")
        box(slide,subtitle,.8,2.07,11.68,.63,16,ink)
        rectangle(slide,.76,6.84,11.8,.012,"515753" if dark else THEME["line"])
        box(slide,"FINGUARD AI / INDUSTRIAL INTELLIGENCE",.76,6.99,7.2,.24,10,accent,True)
        folio=box(slide,f"{n:03} / 250",11.52,6.99,1.05,.24,10,ink,True)
        folio.text_frame.paragraphs[0].alignment=PP_ALIGN.RIGHT
        if n in REFS:
            label,url=REFS[n]
            box(slide,label,8.1,6.99,3.1,.24,9,accent,link=url)
            detail += "\nOfficial reference: "+url
        if n in range(185,197):
            screenshot = "invoice-extraction" if n == 186 else MODULES[n-185]
            capture(slide,SCREEN/(screenshot+".png"))
            heading,context=EXTRA[n]
            rectangle(slide,8.12,2.95,4.33,.028,accent)
            box(slide,heading,8.12,3.13,4.25,.31,13,accent,True)
            box(slide,context,8.12,3.59,4.25,1.38,16,ink,True)
            box(slide,detail.split("\nOfficial reference: ")[0],8.12,5.12,4.25,1.44,15,ink)
            box(slide,"ACTUAL BROWSER CAPTURE / FICTIONAL DATA",.82,6.49,7.1,.24,10,accent,True)
        elif n==151:
            box(slide,"Role-Specific & Departmental AI Applications",.83,3.2,11.55,.75,27,accent,font="Georgia")
            box(slide,"Day 4 · Finance, Legal & Compliance",.83,4.14,10.75,.63,24,ink,True)
            box(slide,detail,.83,5.13,9.5,.93,18,ink)
        elif n==183:
            erd(slide,accent,ink)
        elif n==198:
            financial_chart(slide)
            box(slide,"POSTED MONTHLY RESULTS · MYR THOUSANDS",.83,2.74,7.7,.3,11,accent,True)
            box(slide,"VERIFIED MODEL COMPARISONS",8.9,2.95,3.58,.32,12,accent,True)
            box(slide,score_notes(),8.9,3.39,3.6,2.04,15,ink)
            box(slide,"The browser visited 12 modules at desktop and 390 px. These metrics use fictional data.",8.9,5.57,3.6,.98,14,ink)
        elif n in FLOW:
            exhibit_flow(slide,FLOW[n],detail.split("\nOfficial reference: ")[0],accent,ink)
        elif n in EXTRA:
            label,example=EXTRA[n]
            box(slide,label,.84,3.36,11.65,.33,14,accent,True)
            box(slide,example,.84,3.91,11.45,1.04,24,ink,font="Georgia")
            box(slide,detail.split("\nOfficial reference: ")[0],.84,5.34,11.47,.81,16,ink)
        else:
            rectangle(slide,.84,3.3,11.45,.03,accent)
            box(slide,"EVIDENCE TO ADD IN BATCH 2",.84,3.58,11.45,.39,15,accent,True)
            box(slide,detail,.84,4.18,10.62,1.5,23,ink,font="Georgia")
            box(slide,"Planned standalone experiment · results unavailable",.84,6.06,11.5,.25,12,accent)
        slide.notes_slide.notes_text_frame.text=subtitle+"\n\n"+detail+(
            "\n\n"+score_notes() if n in (163,164,191,194,198) else "")
        notes.append(f"## {n} {title}\n\n{slide.notes_slide.notes_text_frame.text}\n")
    assert len(deck.slides)==50
    OUT.mkdir(parents=True,exist_ok=True)
    from commercial_tools import apply as add_commercial_evidence
    add_commercial_evidence(deck, BASE/"documentation/commercial-ai-tools")
    from prophet_slides import apply as add_prophet_evidence
    add_prophet_evidence(deck, BASE/"documentation/commercial-ai-tools/03-prophet",
                         BASE/"notebooks/FinGuard_AI_Financial_Forecasting.ipynb")
    from final_evidence import apply as add_final_evidence
    add_final_evidence(deck, BASE/"documentation/commercial-ai-tools",
                       "Final batch retest: 3 unit tests and HTTP integration passed, including a restart and single posting. Chromium checked all 12 workspaces at desktop and 390 px. Local Ollama provided the contract and policy responses and expense categorisation. Windows OCR remained blocked.")
    for folio in (*range(168,178), 181, 184, 198, 199):
        slide=deck.slides[folio-151]
        notes[folio-151]=f"## {folio} {slide.shapes[2].text}\n\n{slide.notes_slide.notes_text_frame.text}\n"
    deck.save(OUT/"Day_04_FinGuard_AI.pptx")
    (BASE/"presentation/SPEAKER_NOTES.md").write_text("# Day 04 speaker notes\n\n"+"\n".join(notes),encoding="utf-8")


if __name__=="__main__":
    main()
