"""Editable Day 4 commercial-tool exhibits, applied to slides 168–171."""
from io import BytesIO
import json
from pathlib import Path
import sys

from PIL import Image
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.util import Inches, Pt

TRAIL = "https://trail.nanonets.com/"
GO = "https://go.law/review/"
ANALYSIS = ("Completed the two-way invoice-to-PO comparison. The PO reference and all seven line items are present, "
            "but the invoice exceeds the PO by $2,040: $840 from 1,000 extra carton units and $1,200 from the higher "
            "case-label unit price. Payment is recommended to be held for review pending approval or correction of these exceptions.")


def ink(slide, accent=False):
    dark = any(s.has_text_frame and s.text == "168 / 250" for s in slide.shapes)
    return ("C3DD78" if accent else "F5F0E6") if dark else ("854C2C" if accent else "191D20")


def text(slide, value, x,y,w,h,size=14,accent=False,bold=False,link=None):
    box=slide.shapes.add_textbox(*map(Inches,(x,y,w,h)))
    tf=box.text_frame
    tf.word_wrap=True
    tf.margin_left=tf.margin_right=tf.margin_top=tf.margin_bottom=0
    for i,line in enumerate(value.split("\n")):
        p=tf.add_paragraph() if i else tf.paragraphs[0]
        r=p.add_run()
        r.text=line
        r.font.name="Arial"
        r.font.size=Pt(size)
        r.font.bold=bold
        r.font.color.rgb=RGBColor.from_string(ink(slide,accent))
        if link:
            r.font.underline=True
    if link:
        box.click_action.hyperlink.address=link


def rule(slide,x,y,w,colour):
    s=slide.shapes.add_shape(MSO_SHAPE.RECTANGLE,*map(Inches,(x,y,w,.025)))
    s.fill.solid()
    s.fill.fore_color.rgb=RGBColor.from_string(colour)
    s.line.fill.background()


def image(slide,path,x,y,w,h,crop=None):
    with Image.open(path) as source:
        pic=source.crop(crop) if crop else source
        scale=min(w/pic.width,h/pic.height)
        width,height=pic.width*scale,pic.height*scale
        mem=BytesIO()
        pic.save(mem,format="PNG")
    mem.seek(0)
    slide.shapes.add_picture(mem,Inches(x+(w-width)/2),Inches(y),Inches(width),Inches(height))


def setup(deck,n,title,subtitle,ref,notes):
    slide=deck.slides[n-151]
    for shape in list(slide.shapes):
        if Inches(2.65) <= shape.top < Inches(6.8) or (shape.top >= Inches(6.9) and Inches(8) <= shape.left < Inches(11)):
            shape._element.getparent().remove(shape._element)
    for index,value in [(2,title),(3,subtitle)]:
        run=slide.shapes[index].text_frame.paragraphs[0].runs[0]
        run.text=value
        run.font.size=Pt(33 if index==2 else 15)
    text(slide,"Official tool reference",8.05,6.99,3,.24,9,True,link=ref)
    slide.notes_slide.notes_text_frame.text=notes+"\n\nOfficial tool reference: "+ref
    return slide


def apply(deck,folder):
    n=folder/"01-nanonets-trail"
    g=folder/"02-go-review"
    turns=json.loads((g/"go-review-conversation.json").read_text(encoding="utf8"))["turns"]
    s=setup(deck,168,"Nanonets Trail | Invoice-to-PO matching",
        "Manual comparison can miss changed quantities or prices. Trail extracts document fields and compares a supplier’s invoice with the buyer’s original order.",TRAIL,
        "Companies in the sample: Cortland Beverage Group Inc. and Vantage Label & Print LLC. Opened the Invoice to Purchase Order Match example, processed CBG-PO-20449 and VLP-88214, downloaded the structured CSV and reviewed the comparison. The genuine comparison shows all seven items matched financially at USD 32,160. The initial output marked the invoice PO number absent, while the original invoice says Your PO number CBG-PO-20449. Finance should manually verify document references before approving. A PO sets the agreed items, quantities and prices; the invoice requests payment. In two-way matching these documents are compared before authorised approval. No payment was made. Evidence: original-po-capture.png, extraction-capture.png, initial-comparison-capture.png and sample-invoice-01.pdf.")
    text(s,"Buyer issues PO → Supplier fulfils order → Supplier invoices → AI extracts → AI compares → Finance reviews → Approval",.83,2.73,11.65,.34,13,True,True)
    rule(s,.83,3.1,11.65,"C3DD78")
    for x,label,name in [(.84,"Original purchase order","original-po-capture"),(4.8,"Structured line items → CSV","extraction-capture"),(8.75,"Initial comparison · PO flag","initial-comparison-capture")]:
        text(s,label,x,3.23,3.7,.26,12,True,True)
        image(s,n/(name+".png"),x,3.56,3.64,1.71)
    text(s,"Cortland Beverage Group Inc. → Vantage Label & Print LLC\nCBG-PO-20449 and VLP-88214 · 7/7 financial matches · USD 32,160 each · USD 0 difference",.84,5.36,11.6,.61,14,bold=True)
    text(s,"PO requests goods at agreed terms. An invoice requests payment. Line total = quantity × unit price; subtotal = sum of lines; final total includes applicable taxes and charges.",.84,6.03,11.6,.43,12)
    text(s,"Manual check: the invoice contains CBG-PO-20449. Trail’s initial missing-reference flag was wrong.",.84,6.52,11.6,.25,12,True,True)

    s=setup(deck,169,"Nanonets Trail | Detecting overcharges",
        "The purchase order stayed fixed. A fictional invoice changed one quantity and one unit price. Trail flagged both changes; five other lines matched.",TRAIL,
        "The recorded second-test analysis supplied with the experiment was: “"+ANALYSIS+
        "” The comparison screenshot independently supports the two financial discrepancies and the hold recommendation. "
        "The modified invoice and the recorded analysis show the PO reference. No full second comparison export was available. Five of seven lines matched according to the experiment record. "
        "The increased carton quantity was 1,000 at USD 0.84. The unchanged case-label quantity was 240, with price USD 5 higher per roll. The hypothetical hold was not executed. Evidence: test-invoice-discrepancy.pdf and discrepancy-capture.png.")
    text(s,"USD 32,160  +  USD 840  +  USD 1,200  =  USD 34,200",.86,2.78,11.58,.5,25,True,True)
    text(s,"Original PO             Extra cartons             Higher roll price             Modified subtotal and total",.88,3.27,11.52,.3,12)
    rule(s,.83,3.6,11.65,"B77950")
    text(s,"Carton · 12 pack, litho laminated",.84,3.78,5.65,.32,15,True,True)
    text(s,"12,000 → 13,000 at $0.84 each\nLine $10,080 → $10,920 · +$840",.84,4.14,5.7,.64,15)
    text(s,"Case label · thermal transfer, 4 × 6 in",.84,4.93,5.62,.3,15,True,True)
    text(s,"240 rolls at $18.50 → $23.50 each\nLine $4,440 → $5,640 · +$1,200",.84,5.27,5.7,.62,15)
    image(s,n/"discrepancy-capture.png",6.48,3.75,5.9,.57,(6,0,829,64))
    image(s,n/"discrepancy-capture.png",6.48,4.38,5.9,1.76,(20,319,826,586))
    text(s,"Trail: “Payment is recommended to be held for review pending approval or correction of these exceptions.” Finance would verify and authorise release. No hold was executed and no savings were measured.",.84,6.27,11.62,.49,12,True)

    s=setup(deck,170,"GO Review | Contract risk assessment",
        "Procurement and legal teams need to identify terms that can increase costs or weaken remedies. The experiment replaced LegalOn after business-email registration was blocked.",GO,
        "Workflow: upload the fictional supplier agreement; inspect the suggested type; correct Payment Plan Agreement to Manufacturing Supply Agreement; review findings; ask the assistant from the buyer perspective; refer proposed wording to legal counsel. The captured severity summary explicitly says neutral, so the 11 findings are not attributed to a buyer-specific rerun. Five intended risks were identified: unilateral price increase clause 2, daily penalty clause 3, unilateral termination clause 5, unlimited buyer liability clause 6 and confidentiality in the separate missing-provisions section as reported in the experiment brief. Additional checks concerned goods defects, inspection, intellectual property, delivery, warranties, dispute resolution and regulatory obligations. Missing-provisions capture was not supplied. Five of five in one fictional agreement is not a legal-accuracy measure. Evidence: classification-capture.png, risk-summary-capture.png and Sample_Supplier_Agreement.pdf.")
    text(s,"Upload → Confirm agreement type → Review clauses → Ask from buyer perspective → Qualified legal review",.84,2.7,11.6,.35,13,True,True)
    image(s,g/"classification-capture.png",.84,3.15,5.48,1.42)
    image(s,g/"risk-summary-capture.png",6.55,3.15,5.82,1.42,(0,0,712,224))
    text(s,"Corrected: payment plan → manufacturing supply",.84,4.65,5.56,.29,12,True,True)
    text(s,"High overall · 11 clause findings · neutral capture",6.55,4.65,5.75,.29,12,True,True)
    for x,label,count,c in [(6.55,"Critical · priority",7,"9C342E"),(8.51,"Moderate · review",3,"B77950"),(10.47,"Minor · lower priority",1,"6B7365")]:
        rule(s,x,5.1,count*.24,c)
        text(s,f"{count} {label}",x,5.21,1.92,.39,11,bold=True)
    text(s,"Four planted clause risks: price rises (2), daily penalty (3), termination (5) and uncapped buyer liability (6).",.84,5.08,5.53,.78,13)
    text(s,"All five planted risks surfaced in the recorded exercise, with missing confidentiality reported separately. One fictional contract does not establish general legal accuracy.",.84,6.11,11.57,.58,13,True)

    s=setup(deck,171,"GO Review | Negotiation assistance",
        turns[0]["content"],GO,
        "Exact prompt:\n"+turns[0]["content"]+"\n\nComplete generated response:\n"+turns[1]["content"]+
        "\n\nIllustration only: MYR 10,000 × 5% = MYR 500 per day; 10 days = MYR 5,000 without compounding. A full month at 1% equals MYR 100, subject to applicable law. The assistant did not propose a standalone confidentiality clause. No contract was signed, legal review purchased or enforceability established. Evidence: go-review-conversation.json.")
    for x,w,label in [(.84,2.02,"TERM"),(2.95,3.71,"ORIGINAL EXPOSURE"),(6.76,5.65,"PROPOSED CHANGE / RESPONSE EXCERPTS")]:
        text(s,label,x,2.75,w,.3,12,True,True)
    rows=[
        ("2 · Pricing","Unannounced rises, even on accepted orders.","“at least 30 days’ prior written notice” and protect accepted orders."),
        ("3 · Late payment","5% penalty every day.","“the lesser of 1% per month or the maximum rate permitted by applicable law”"),
        ("5 · Termination","Supplier can end immediately; buyer cannot exit early.","Mutual exit, 30 days to remedy a breach and 60 days’ notice for convenience."),
        ("6 · Indemnity","Buyer bears claims even for supplier negligence.","Each party covers claims arising from its own negligence, misconduct or breach."),
        ("6 · Liability","Unlimited buyer exposure; supplier capped at MYR 100.","Cap each party at payments over the preceding 12 months, with exceptions."),
    ]
    for i,row in enumerate(rows):
        y=3.09+i*.55
        rule(s,.84,y-.04,11.55,"C9B9A7")
        for value,x,w in zip(row,(.84,2.95,6.76),(2.02,3.71,5.65)):
            text(s,value,x,y,w,.49,12,bold=x==.84)
    text(s,"Illustration: MYR 10,000 × 5% = MYR 500/day; ten days = MYR 5,000 simple. At 1%: MYR 100/full month, subject to law.",.84,5.92,11.56,.4,13,True,True)
    text(s,"Indemnity covers specified claims; a liability cap limits exposure; termination ends the agreement. Confidentiality protects sensitive information and received no standalone draft. Qualified legal review is required. No contract was signed.",.84,6.38,11.58,.43,11)


if __name__=="__main__":
    source,folder,target=map(Path,sys.argv[1:])
    deck=Presentation(source)
    apply(deck,folder)
    deck.save(target)
