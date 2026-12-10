"""Apply Day 1 release annotations to the approved reference deck.

Usage: python finalize_release.py DAY1_FOLDER OUTPUT_PPTX
"""
import json
from pathlib import Path
import re
import sys

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE
from pptx.util import Inches

from refine_reference import caption


def rectangle(slide, x, y, width, height):
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, *map(Inches, (x, y, width, height)))
    shape.fill.solid()
    shape.fill.fore_color.rgb = RGBColor.from_string("F5F0E6")
    shape.line.color.rgb = RGBColor.from_string("B77950")
    return shape


def note(slide, content):
    slide.notes_slide.notes_text_frame.add_paragraph().text = content


def annotate(deck, prompt):
    slides = deck.slides
    caption(slides[23], 'Demo inputs: fictional reviewer; choose Approve, then run again and choose Reject. Example comment: “Replenishment rejected pending budget review.”',
            7.15, 6.25, 5.3, .48, 11)

    slide = slides[26]
    for shape in list(slide.shapes)[20:]:
        shape._element.getparent().remove(shape._element)
    for shape in list(slide.shapes)[7:20]:
        shape.top -= Inches(.45)
    rectangle(slide, .79, 5.41, 11.77, 1.32)
    caption(slide, "Exact n8n prompt prefix · the workflow appends its calculated inventory JSON after “Source:”",
            .94, 5.49, 11.45, .22, 12, "854C2C")
    caption(slide, prompt, .94, 5.75, 11.45, .91, 12)
    note(slide, "The exact prompt and instructions to obtain its synthetic JSON are in documentation/LIVE_DEMO_PROMPTS.md.")

    caption(slides[28], "Capacity per van: 15 crates.", 8.2, 6.40, 4.2, .28, 13)
    caption(slides[32], "Test fixture: 40 normal + 10 injected anomalies.", 8.66, 6.12, 3.56, .29, 10, "F5F0E6")
    architecture_label = slides[36].shapes[31].text_frame.paragraphs[0].runs[0]
    architecture_label.text = "Protected feed tested. Live n8n consumption pending."
    caption(slides[45], 'Try typing “Why are Industrial Safety Gloves flagged?”', .82, 6.12, 7.55, .35, 15)

    slide = slides[37]
    for shape in list(slide.shapes)[7:]:
        shape._element.getparent().remove(shape._element)
    entities = [
        ("products", "PK  sku", 0.83, 4.1),
        ("demand", "PK  sku + day\nFK  sku", 3.42, 3.03),
        ("proposals", "PK  id\nFK  sku", 3.42, 5.14),
        ("audit", "PK  id\nFK  proposal_id", 5.99, 5.14),
    ]
    for title, fields, x, y in entities:
        rectangle(slide, x, y, 1.83, 1.03)
        caption(slide, title, x+.12, y+.09, 1.58, .28, 15, "854C2C")
        caption(slide, fields, x+.12, y+.43, 1.58, .58, 12)
    for x1, y1, x2, y2, lx, ly in [
        (2.66, 4.56, 3.42, 3.72, 2.65, 3.91),
        (2.66, 4.66, 3.42, 5.48, 2.66, 5.12),
        (5.25, 5.65, 5.99, 5.65, 5.27, 5.37),
    ]:
        line = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, *map(Inches, (x1,y1,x2,y2)))
        line.line.color.rgb = RGBColor.from_string("854C2C")
        caption(slide, "1 to 0…*", lx, ly, .78, .22, 10, "854C2C")
    caption(slide, "Implemented SQLite relationships · PK identifies a row. FK links to its parent.",
            .84, 6.33, 7.1, .41, 12)
    caption(slide, "How the website uses these records", 8.22, 3.02, 4.26, .39, 17, "854C2C")
    caption(slide, "GET /forecast/{sku}\nReads dated demand observations to forecast demand for the selected product.",
            8.22, 3.65, 4.23, .96, 15)
    caption(slide, "PATCH /inventory/{sku}\nChecks the stock revision and marks affected pending proposals stale. The audit records preserve the proposal history.",
            8.22, 4.91, 4.23, 1.45, 15)
    note(slide, "This entity-relationship diagram covers the stock and replenishment workflow. Each child references one parent. A parent can have zero or more children. Source: application/backend/db.py.")
    note(slides[0], "Play the external cinematic introduction separately if available. Expected local file: presentation/videos/SupplyChain_IQ_Cinematic_Introduction.mp4. The slide is complete without the clip.")


def main():
    day, output = map(Path, sys.argv[1:])
    workflow = json.loads((day / "demos/n8n/inventory-replenishment.workflow.json").read_text(encoding="utf-8-sig"))
    prompt, = [match[1] for node in workflow["nodes"]
               if (match := re.search(r"prompt: '([^']+)' \+", node["parameters"].get("jsonBody", "")))]
    deck = Presentation(day / "presentation/output/Day_01_SupplyChain_IQ.pptx")
    annotate(deck, prompt.rstrip())
    deck.save(output)


if __name__ == "__main__":
    main()
