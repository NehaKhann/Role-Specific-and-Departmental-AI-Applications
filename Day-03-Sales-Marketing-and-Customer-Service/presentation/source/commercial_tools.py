"""Apply the commercial evidence section to the existing Day 3 deck.

Usage: python commercial_tools.py input.pptx evidence_directory output.pptx
Requires python-pptx and Pillow.
"""
from io import BytesIO
from pathlib import Path
import sys

from PIL import Image
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR
from pptx.util import Inches, Pt


source, evidence, target = map(Path, sys.argv[1:])
deck = Presentation(source)
readme = (evidence / "README.md").read_text(encoding="utf-8-sig")
hub_prompt, apollo_prompt = [line.removeprefix("Prompt: ") for line in readme.splitlines()
                             if line.startswith("Prompt: ")]
refs = {
    "Apollo": "https://knowledge.apollo.io/hc/en-us/articles/30893173191309-Configure-the-AI-Context-Center-to-Optimize-Apollo-AI",
    "HubSpot": "https://www.hubspot.com/products/marketing/ai-email-writer",
    "Tidio": "https://help.tidio.com/articles/lyro-data-sources/",
}


def color(code):
    return RGBColor.from_string(code)


def write(shape, value):
    runs = shape.text_frame.paragraphs[0].runs
    runs[0].text = value
    for run in runs[1:]:
        run.text = ""


def text(slide, value, x, y, w, h, size=15, *, bold=False, ink=None, link=None):
    shape = slide.shapes.add_textbox(*map(Inches, (x, y, w, h)))
    frame = shape.text_frame
    frame.word_wrap = True
    frame.margin_left = frame.margin_right = frame.margin_top = frame.margin_bottom = 0
    frame.vertical_anchor = MSO_ANCHOR.TOP
    for i, line in enumerate(value.split("\n")):
        paragraph = frame.add_paragraph() if i else frame.paragraphs[0]
        run = paragraph.add_run()
        run.text = line
        run.font.name = "Arial"
        run.font.size = Pt(size)
        run.font.bold = bold
        run.font.color.rgb = color(ink or ("F5F0E6" if slide.slide_id == deck.slides[20].slide_id else "191D20"))
        if link:
            run.font.underline = True
    if link:
        shape.click_action.hyperlink.address = link
    return shape


def slide_for(number, title, subtitle, vendor, notes):
    slide = deck.slides[number - 101]
    shapes = list(slide.shapes)
    write(shapes[1], "DAY 03 / 03 / INDEPENDENT COMMERCIAL TOOL EXPERIMENTS")
    write(shapes[2], title)
    write(shapes[3], subtitle)
    for shape in shapes[4:9]:
        element = shape._element
        element.getparent().remove(element)
    notes_frame = slide.notes_slide.notes_text_frame
    notes_frame.text = notes + "\n\nOfficial reference: " + refs[vendor]
    text(slide, f"{vendor} official guide", 8.6, 6.98, 2.6, .22, 9,
         ink="C3DD78" if number == 121 else "854C2C", link=refs[vendor])
    return slide


def picture(slide, filename, crop, x, y, w, h):
    with Image.open(evidence / f"{filename}.png") as source_image:
        img = source_image.crop(crop)
        scale = min(w / img.width, h / img.height)
        capture = BytesIO()
        img.save(capture, format="PNG")
    capture.seek(0)
    iw, ih = img.width * scale, img.height * scale
    shape = slide.shapes.add_picture(capture, Inches(x+(w-iw)/2), Inches(y), Inches(iw), Inches(ih))
    shape.name = filename + " · cropped evidence"


def block(slide, title, body, x, y, w, h, size=15):
    text(slide, title, x, y, w, .28, 12, bold=True,
         ink="C3DD78" if slide.slide_id == deck.slides[20].slide_id else "854C2C")
    text(slide, body, x, y+.32, w, h-.32, size,
         ink="F5F0E6" if slide.slide_id == deck.slides[20].slide_id else "191D20")


def flow(slide, labels, x, y, width, dark=False):
    step = width / len(labels)
    ink = "C3DD78" if dark else "854C2C"
    for i, label in enumerate(labels):
        left = x + i * step
        bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(left), Inches(y), Inches(step-.2), Inches(.03))
        bar.fill.solid()
        bar.fill.fore_color.rgb = color(ink)
        bar.line.fill.background()
        text(slide, label + (" →" if i < len(labels)-1 else ""), left, y+.1, step-.16, .58, 13, bold=True, ink=ink)


s = slide_for(121, "Apollo AI | Intelligent Sales Prospecting",
    "Sales teams can spend hours identifying suitable buyers. Apollo was selected to turn a written market brief into criteria for searching its existing contact database.", "Apollo",
    "This was a standalone Apollo workspace experiment. The exact submitted prompt was:\n" + apollo_prompt +
    "\nThe Context Center screenshot shows Apollo built a company profile from the written description because the prototype had no site. An ideal customer profile sets criteria for which companies and roles to look for. The user reviewed the generated profile before searching.")
picture(s, "Apollo_01_context_profile", (19,22,410,478), 7.05,2.82,5.36,3.93)
block(s,"FICTIONAL PRODUCT BRIEF","Customer360 AI is a customer relationship management (CRM) prototype with no public site. It combines lead scoring, marketing drafting, sentiment analysis and customer support.",.8,2.9,6.15,1.38)
block(s,"WHO THE SEARCH TARGETED","Malaysian retail, e-commerce and technology companies with 20–250 employees. Target roles were founders, sales managers and marketing directors.",.8,4.32,6.12,1.3)
flow(s,["Enter written product brief","Review ideal customer profile","Search Apollo contacts"],.8,5.85,6.05,True)

s = slide_for(122,"Apollo AI | Verified Prospecting Results",
    "Apollo reported 656 potential contacts and confirmed that 25 were saved to Malaysia SMB Buyers — Customer360 AI.", "Apollo",
    "The save confirmation and selected company and role rows are separate captures from the Apollo workspace. The pool size is Apollo's reported match count. The example roles are candidate prospects, not verified buyers. A sales team could review fit and permissions before adding approved records to a CRM and evaluating a separate predictive scoring model. No outreach, CRM import, export, full-list validation or predictive model training or evaluation took place. Credit claims are omitted.")
picture(s,"Apollo_02_saved_list_confirmation",(9,109,395,312),.8,3.12,4.09,2.48)
picture(s,"Apollo_03_roles_companies",(0,0,401,315),5.03,3.12,3.48,2.72)
text(s,"Apollo save confirmation",.8,2.84,4.1,.23,12,bold=True,ink="854C2C")
text(s,"Examples of titles and companies",5.03,2.84,3.5,.23,12,bold=True,ink="854C2C")
block(s,"FROM DISCOVERY TO QUALIFICATION","Review fit before any CRM import. A separate lead scoring model could then estimate conversion from data. Apollo was used here for prospect discovery.",8.76,2.84,3.73,2.19)
block(s,"TEST BOUNDARY","No outreach, CRM import, predictive scoring or independent validation of all contacts.",8.76,5.15,3.73,1.35)

s = slide_for(123,"HubSpot Breeze | Marketing Content Generation",
    "Drafting a campaign by hand takes time. Breeze was selected to test how a marketing brief becomes an editable subject line and email within HubSpot.", "HubSpot",
    "The exact prompt is visible on the slide. Breeze generated the product introduction and a request for a demonstration. The human reviewed product claims, placed the result manually in a marketing email template, checked the subject and added branding. No campaign was sent or measured.")
block(s,"EXACT PROMPT SUBMITTED",hub_prompt,.81,2.93,7.01,2.86,15)
flow(s,["Supply the brief","Generate subject and email","Review copy and place in template"],.81,5.83,7.04)
picture(s,"HubSpot_01_generated_email",(6,4,367,424),8.33,2.85,4.12,3.67)
text(s,"Breeze draft excerpt",8.34,6.55,4.1,.24,11,bold=True,ink="854C2C")

s = slide_for(124,"HubSpot Breeze | Marketing Email Preview",
    "The branded preview shows how the draft would appear in HubSpot’s email template. The subject, feature list and requested next action are visible.", "HubSpot",
    "The human copied the reviewed text into the template, adjusted formatting, checked the subject and inserted the Customer360 AI logo. The preview shows the subject and four capabilities, plus the call to action to request a demonstration. The masked field is intentionally preserved. This was a preview only. There was no email send and no verification of the link or measurement of campaign outcomes.")
picture(s,"HubSpot_02_final_preview",(27,181,847,833),.79,2.82,7.22,3.92)
block(s,"SUBJECT AND BRANDING","“Meet Customer360 AI: Smarter CRM for Your Growing Business.” The reviewer added the logo and formatted the four-feature list.",8.19,2.91,4.33,1.45)
block(s,"CALL TO ACTION","“Request a product demonstration” gives the reader a clear next step. Link functionality was not verified.",8.19,4.46,4.33,1.25)
block(s,"DRAFT PREVIEW ONLY","No email was sent. No campaign performance was measured.",8.19,5.83,4.33,.92)

s = slide_for(125,"Tidio Lyro | Knowledge-Based Customer Support",
    "Support teams repeatedly answer the same product questions. Lyro was selected to test whether manually supplied answers could support useful responses.", "Tidio",
    "The before-configuration result is a user-recorded text observation: Lyro could not answer the Customer360 AI question. Five frequently asked questions were added manually. The screenshot displays five enabled manual items and a sixth unrelated portfolio website source. The workflow diagram is conceptual and describes using supplied information as context, without claims about Lyro's model internals. No underlying model was retrained and source isolation was not verified.")
s.shapes[2].text_frame.paragraphs[0].runs[0].font.size = Pt(37)
picture(s,"Tidio_01_five_FAQs",(260,248,805,704),7.06,2.96,5.5,3.65)
block(s,"BEFORE ADDING PRODUCT KNOWLEDGE","The recorded test says Lyro could not answer a Customer360 AI question. That initial result was documented in text.",.81,2.95,6.05,1.2)
block(s,"FIVE FREQUENTLY ASKED QUESTIONS","Product features, target audience, pricing, demonstrations and customer support. An unrelated portfolio website source was also enabled.",.81,4.24,6.05,1.18)
flow(s,["Ask a question","Find relevant supplied facts","Answer or flag missing knowledge"],.81,5.7,6.04)
text(s,"Conceptual flow · uses supplied knowledge without retraining",.81,6.51,6.2,.22,10,ink="854C2C")

s = slide_for(126,"Tidio Lyro | Verified Chatbot Testing",
    "Three post-configuration checks passed: product knowledge, subscription pricing and an unsupported integration question.", "Tidio",
    "The product capture shows three entries and the heading of the fourth, with its description clipped in the original. The chatbot's wording about neutral feedback is not a technical description of the prototype's binary sentiment classifier and uncertainty band. The paraphrased pricing question produced the expected unannounced pricing and prototype status. The SAP and Salesforce response explicitly acknowledged missing information. The interface showed Talk to a person and the operator-only Create answer suggestion. Human transfer and live website deployment were not tested. These three checks are not an accuracy benchmark.")
for x, label, body, f, crop in [
    (.81,"PRODUCT KNOWLEDGE","Named lead scoring, marketing drafting, sentiment analysis and customer support.", "Tidio_02_product_answer",(85,192,372,540)),
    (4.8,"PRICING ACCURACY","Said pricing was unannounced and the prototype was not commercially available.", "Tidio_03_pricing_answer",(113,208,450,511)),
    (8.81,"UNKNOWN INTEGRATION","Could not verify SAP or Salesforce integration. Showed “Talk to a person” and suggested adding an answer.", "Tidio_04_unknown_answer",(67,172,406,487)),
]:
    block(s,label,body,x,2.84,3.65,1.14,13)
    picture(s,f,crop,x,4.04,3.65,2.4)
text(s,"Three case checks only. Human transfer and live website deployment were not tested.",.81,6.6,11.73,.22,11,bold=True,ink="854C2C")

assert len(deck.slides) == 50
deck.save(target)
