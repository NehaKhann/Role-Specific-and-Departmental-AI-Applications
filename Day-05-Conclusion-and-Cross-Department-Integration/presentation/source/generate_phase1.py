"""Build the Day 5 Phase 1 deck from the portfolio master and supplied designs.

Run: python generate_phase1.py DAY_05_DIRECTORY DAY_01_PPTX
"""
from pathlib import Path
import sys

from PIL import Image
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.util import Inches, Pt

IVORY = "F5F0E6"
GRAPHITE = "191D20"
COPPER = "854C2C"
LIME = "C3DD78"
PACKS = {"B": "Enterprise360_Business_Vision", "T": "Enterprise360_Technical_Architecture"}


def textbox(slide, text, x, y, width, height, size, color, font="Arial", bold=False):
    box = slide.shapes.add_textbox(*map(Inches, (x, y, width, height)))
    frame = box.text_frame
    frame.word_wrap = True
    frame.margin_left = frame.margin_right = frame.margin_top = frame.margin_bottom = 0
    paragraph = frame.paragraphs[0]
    run = paragraph.add_run()
    run.text = text
    run.font.name, run.font.size, run.font.bold = font, Pt(size), bold
    run.font.color.rgb = RGBColor.from_string(color)
    return run


def rule(slide, x, y, width, height, color):
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, *map(Inches, (x, y, width, height)))
    shape.fill.solid()
    shape.fill.fore_color.rgb = RGBColor.from_string(color)
    shape.line.fill.background()


def picture(slide, path):
    with Image.open(path) as im:
        width, height = im.size
    factor = min(8.45 / width, 4.73 / height)
    width, height = width * factor, height * factor
    slide.shapes.add_picture(str(path), Inches(4.06 + (8.45-width)/2), Inches(1.91 + (4.73-height)/2),
                             Inches(width), Inches(height))


def main():
    root, master = map(Path, sys.argv[1:])
    source = Path(__file__).with_name("slides.txt")
    deck = Presentation(master)
    for slide_id in list(deck.slides._sldIdLst):
        deck.part.drop_rel(slide_id.rId)
        deck.slides._sldIdLst.remove(slide_id)
    mapping = ["# Diagram-to-slide mapping", "", "Slide graphics reuse the supplied images. SVG sources and detailed notation remain in the packages. All views are Phase 1 designs.", "", "| Slide | Supplied diagram |", "| --- | --- |"]
    notes = ["# Day 5 Phase 1 speaker notes", ""]
    for line in source.read_text(encoding="utf-8").splitlines():
        number, title, lead, interpretation, *diagram = line.split("|")
        number = int(number)
        section = ("DEPARTMENTAL RECAP" if number < 207 else
                   "BUSINESS VISION" if number < 218 else
                   "SOLUTION ARCHITECTURE" if number < 238 else
                   "PLANNED IMPLEMENTATION" if number < 248 else "VALUE AND ROADMAP")
        divider = number in (201, 207, 218, 250)
        accent, foreground, background = (LIME, IVORY, GRAPHITE) if divider else (COPPER, GRAPHITE, IVORY)
        slide = deck.slides.add_slide(deck.slide_layouts[0])
        slide.background.fill.solid()
        slide.background.fill.fore_color.rgb = RGBColor.from_string(background)
        rule(slide, .76, .43, .26, .05, accent)
        textbox(slide, "DAY 05 / " + section, 1.16, .33, 11, .26, 11, accent, bold=True)
        rule(slide, .76, 6.84, 11.82, .012, accent)
        textbox(slide, "ENTERPRISE360 AI / INDUSTRIAL INTELLIGENCE", .76, 7.01, 8, .24, 10, accent, bold=True)
        textbox(slide, f"{number} / 250", 11.62, 7.01, .96, .24, 10, foreground, bold=True)
        if divider:
            rule(slide, .80, 4.42, 2.20, .03, accent)
            textbox(slide, title, .77, 1.15, 11.8, 2.04, 51, foreground, "Georgia")
            textbox(slide, lead, .82, 3.28, 11.6, .86, 24, accent)
            textbox(slide, interpretation, .82, 4.77, 10.8, 1.48, 22, foreground)
        else:
            textbox(slide, title, .76, .85, 11.82, 1.02, 35, foreground, "Georgia")
            if diagram:
                textbox(slide, lead, .79, 2.10, 3.08, 1.90, 17, foreground)
                rule(slide, .79, 4.18, 2.55, .018, accent)
                textbox(slide, interpretation, .79, 4.42, 3.08, 2.19, 15, accent)
                folder, stem = diagram[0].split("/")
                relative = Path(PACKS[folder]) / (stem + ".png")
                picture(slide, root / relative)
                mapping.append(f"| {number} | [{stem}](../{relative.with_suffix('.svg').as_posix()}) |")
            else:
                textbox(slide, lead, .82, 2.00, 11.1, 1.62, 28, foreground, "Georgia")
                rule(slide, .83, 4.05, 11.2, .018, accent)
                textbox(slide, interpretation, .84, 4.39, 11.12, 1.61, 23, foreground)
        commentary = f"{lead}\n\n{interpretation}"
        if diagram:
            commentary += f"\n\nDesign source: {relative.as_posix()}. The figure is a proposed view. The slide caption defines its intended use."
        slide.notes_slide.notes_text_frame.text = commentary
        notes.extend([f"## {number} · {title}", "", commentary, ""])
    assert len(deck.slides) == 50
    output = root / "presentation/output"
    output.mkdir(parents=True, exist_ok=True)
    deck.save(output / "Day_05_Enterprise360_AI.pptx")
    docs = root / "documentation"
    docs.mkdir(exist_ok=True)
    (docs / "DIAGRAM_MAPPING.md").write_text("\n".join(mapping) + "\n", encoding="utf-8")
    (docs / "SPEAKER_NOTES.md").write_text("\n".join(notes), encoding="utf-8")


if __name__ == "__main__":
    main()
