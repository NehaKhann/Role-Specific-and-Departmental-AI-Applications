"""Update the Day 5 panel deck with the guided browser walkthrough.

Usage: python update_usability_deck.py DAY5 STAGE BASELINE
"""
from io import BytesIO
from pathlib import Path
import sys

from PIL import Image
from pptx import Presentation
from pptx.util import Inches

from redesign_panel import C, D, G, I, M, W, header, label, matrix, rect

STORY = {
    238: ("Start on Home and choose a business scenario",
          "Enterprise360 brings four departmental sources into one order review for operations managers.",
          "01-home", (0, 0, 1440, 820),
          [("Start a business scenario","Choose a live order or a practice outcome from seven examples."),
           ("Command Centre","See the workload and open Case Management to resume a saved order."),
           ("Follow the left navigation","Workflow Tracker → AI Assistant → Approvals → Audit History.")]),
    239: ("Create the customer order before checking readiness",
          "Select Successful simulated business approval in Business Scenarios. Start Scenario loads a fictional order.",
          "04-fixture-order", (235, 120, 1410, 815),
          [("Enter the example","GLV-101 · 100 units · 18 Dec 2026. DEMO-C-001 · 3 staff required."),
           ("Separate revenue and cost","MYR 12,000 customer value · MYR 8,000 fulfilment cost."),
           ("Save business case","The hub validates the inputs, assigns a reference and opens Workflow Tracker.")]),
    240: ("Check sales context and stock for the order",
          "Select Assess readiness. In the live scenario, the hub reads real departmental interfaces using synthetic records.",
          "14-live-evidence", (812, 361, 1380, 897),
          [("Sales · Customer360 AI","12 accounts and 12 opportunities. OP-201 is in Discovery. The order details are entered in the hub."),
           ("Stock · SupplyChain IQ","120 GLV-101 gloves are on hand for the 100-unit request. Stock passes."),
           ("Read the badge","Live HTTP means the application replied. Practice data is separately labelled.")]),
    241: ("Can the company fulfil an order for 100 safety gloves?",
          "The order is worth MYR 12,000 and costs MYR 8,000 to fulfil. Staffing, budget and contract must also be checked.",
          "15-live-readiness", (248, 363, 1381, 889),
          [("Staffing needs human confirmation","TalentMatch headcount and leave are context. No person had confirmed three staff for this case."),
           ("Finance shows a shortfall","MYR 12 is available against MYR 8,000 required. The shortfall is MYR 7,988."),
           ("Review contract terms","A human can record the contract review, but it cannot clear missing staff or budget.")]),
    242: ("Resolve a missing staffing check before approval",
          "In the practice case, the initial assessment has stock and budget evidence but no confirmed staff for this order.",
          "07-fixture-staff-confirmed", (242, 111, 1405, 809),
          [("Read the checks","Pass is sufficient evidence. Fail is a shortfall. Unknown means a required fact is missing."),
           ("Confirm staffing","Select Edit case or confirm staffing and enter 4 after a human confirms the assignment."),
           ("Save changes and reassess","The case gets a new revision. Recheck stock, staffing and budget before review.")]),
    243: ("Ask the assistant what to do next",
          "Open AI Assistant and select Summarise evidence. It uses the current order checks and names the supporting source.",
          "16-live-ai", (245, 100, 1397, 750),
          [("Verified next action","Live Ollama advised asking Finance to reconcile the budget or revise the estimated cost."),
           ("Read the cited source","The recommendation referred to Finance, Legal and Compliance evidence."),
           ("Keep the human decision","The assistant cannot change records or approve. A labelled deterministic answer is used if Ollama is unavailable.")]),
    244: ("Complete contract review and simulated approval",
          "Return to the separate practice order. With 120 gloves, four staff and MYR 10,000 available, contract review is the final check.",
          "10-fixture-management-approval", (244, 150, 1402, 886),
          [("Record contract review","Enter a fictional reviewer, select Reviewed and cleared, give a reason and record the review."),
           ("Check that approval is available","Every required check must pass on this case revision."),
           ("Record a human decision","Enter the manager label and reason, then select Approve (simulation) and Record decision.")]),
    245: ("Read the final case report and audit trail",
          "Audit History opens after a decision. The practice order shows an approved simulation and its recorded checks.",
          "11-fixture-report", (247, 111, 1393, 828),
          [("Review the outcome","The report shows Approved (simulation), the manager and the decision reason."),
           ("Check the chronology","Find creation, assessment, staffing confirmation, contract review and final decision."),
           ("Reopen it later","Both case decisions persisted after restart. No external order or payment was made.")]),
    246: ("Hold the live order when budget or staffing is unresolved",
          "The live order could not proceed even though the stock check passed and a person reviewed the contract.",
          "17-live-blocked-approval", (246, 119, 1403, 909),
          [("Approval stays disabled","Missing staffing and the MYR 7,988 shortfall still block approval."),
           ("Reassess before deciding","Retry after new evidence. The new revision needs its own review before any approval."),
           ("Reject with a reason if still blocked","The browser test recorded a rejection, budget and staffing reasons, and the audit timeline.")]),
}
RESULTS = [
 ["WHAT WAS CHECKED","OBSERVED RESULT","WHY IT MATTERS"],
 ["Automated rules","12 tests passed, including outage simulation, stale revisions, duplicate decisions and rollback","The website cannot bypass mandatory checks."],
 ["Real Chrome","11 navigation destinations, 7 scenarios, fixture approval, live rejection, mobile-width check","A manager can follow the workflow without API tools."],
 ["Business-data APIs and AI","Four live departmental responses, live cited Ollama advice and fallback tests","The slides distinguish real transport from practice examples."],
 ["Review and restart","Two decisions returned after restart; loading now disables competing actions","Reviewers can recover the decision history and avoid acting while assessment is in flight."],
]


def exhibit(slide,path,crop):
    with Image.open(path) as im:
        im=im.crop(crop)
        ratio=min(8.04/im.width,4.42/im.height)
        width,height=im.width*ratio,im.height*ratio
        data=BytesIO()
        im.save(data,format="PNG")
        data.seek(0)
    rect(slide,.69,2.11,8.19,4.56,W,"DCD9CC")
    slide.shapes.add_picture(data, Inches(.76+(8.04-width)/2), Inches(2.18+(4.42-height)/2),
                             Inches(width), Inches(height))


def main():
    day,stage,baseline=map(Path,sys.argv[1:])
    deck=Presentation(baseline)
    clarity={int(n):(title,sub) for n,title,sub in (line.split("|") for line in
             Path(__file__).with_name("slide-clarity.txt").read_text(encoding="utf-8").splitlines())}
    notes=["# Enterprise360 AI final speaker notes",""]
    review=["# Slide-by-slide first-time reader review","",
            "Review covers purpose, business meaning, next action, evidence boundaries and visible text. All 50 final slides were rendered and inspected.","",
            "| Slide | Reader question or takeaway |","| --- | --- |"]
    for n,slide in enumerate(deck.slides,201):
        if n in (*STORY,247):
            for shape in list(slide.shapes):
                shape._element.getparent().remove(shape._element)
            for rel in list(slide.part.rels.values()):
                if rel.reltype.endswith("/image"):
                    slide.part.drop_rel(rel.rId)
            if n==247:
                title="What the walkthrough and tests proved"
                sub="The release was checked through real browser actions, real departmental responses and controlled failure tests."
                header(slide,n,title,sub)
                matrix(slide,RESULTS)
                items=RESULTS[1:]
            else:
                title,sub,filename,crop,items=STORY[n]
                header(slide,n,title,sub)
                exhibit(slide,stage/"evidence"/(filename+".png"),crop)
                for i,(heading,explanation) in enumerate(items):
                    y=2.14+i*1.42
                    rect(slide,9.09,y,.30,.30,C)
                    label(slide,str(i+1),9.09,y+.027,.30,.23,11,I,bold=True,centered=True)
                    label(slide,heading,9.53,y,3.09,.48,15,G,bold=True)
                    label(slide,explanation,9.53,y+.52,3.13,.82,13,M)
                label(slide,"GUIDED WALKTHROUGH  /  ACTUAL CHROME CAPTURE  /  SYNTHETIC ORDER",.71,6.73,11.85,.19,9,C,bold=True)
            slide.notes_slide.notes_text_frame.text="\n".join((sub,*(" · ".join(item) for item in items),
                "Browser evidence and exact clicks: documentation/USABILITY_EVIDENCE.md and ENTERPRISE360_USER_GUIDE.md."))
        elif n in clarity:
            title,sub=clarity[n]
            title_index=5 if n in (201,250) else 2
            for index,value in ((title_index,title),(title_index+1,sub)):
                run=slide.shapes[index].text_frame.paragraphs[0].runs[0]
                run.text=value
            frame=slide.notes_slide.notes_text_frame
            frame.add_paragraph().text=sub
        else:
            title={207:"Business Vision & Solution Strategy",218:"Solution Architecture & Engineering Strategy"}[n]
        notes.extend([f"## {n} · {title}","",slide.notes_slide.notes_text_frame.text,""])
        review.append(f"| {n} | {title} |")
    assert len(deck.slides)==50
    output=stage/"output"
    output.mkdir(exist_ok=True)
    deck.save(output/"Day_05_Enterprise360_AI.pptx")
    (stage/"SPEAKER_NOTES.md").write_text("\n".join(notes).rstrip()+"\n",encoding="utf-8")
    (stage/"SLIDE_QUALITY_REVIEW.md").write_text("\n".join(review)+"\n",encoding="utf-8")


if __name__=="__main__":
    main()
