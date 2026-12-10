"""Update the existing Day 5 deck while retaining the business section and master.

Usage: python finalize_phase2.py DAY5_STAGE CANONICAL_DAY5_FOLDER
"""
from io import BytesIO
from pathlib import Path
import sys

from PIL import Image
from pptx import Presentation
from pptx.util import Inches

from generate_phase1 import COPPER, GRAPHITE, IVORY, LIME, rule, textbox

RECAP = {
    "D1": ("Day-01-*", "presentation/evidence/dashboard.png"),
    "D2": ("Day-02-*", "assets/images/01-dashboard.png"),
    "D3": ("Day-03-*", "assets/images/01-dashboard.png"),
    "D4": ("Day-04-*", "documentation/screenshots/overview.png"),
}
CROPS = {
    "command-centre": (0, 0, 1440, 800),
    "readiness": (145, 0, 930, 330),
    "integration-evidence": (145, 0, 990, 428),
    "live-case": (140, 0, 1250, 555),
    "approval-audit": (145, 445, 1280, 992),
}
KEEP_TARGET = {221, 222, 223, 227, 228, 230, 231, 232, 233, 234, 235, 249}


def image(slide, file, crop=None):
    with Image.open(file) as source:
        data = source.crop(crop) if crop else source.copy()
        factor = min(8.55 / data.width, 4.58 / data.height)
        width, height = data.width * factor, data.height * factor
        stream = BytesIO()
        data.save(stream, format="PNG")
        stream.seek(0)
    slide.shapes.add_picture(stream, Inches(4.01+(8.55-width)/2), Inches(1.96+(4.58-height)/2),
                             width=Inches(width), height=Inches(height))


def compare(slide):
    entries = [
        ("Traditional monolith", "One deployment", "Tightly coupled UI, rules and integrations."),
        ("Modular monolith", "One deployment · selected", "Routes, case service, domain, adapters and database separated in code."),
        ("Microservices", "Separate deployments", "Independent releases with remote calls, service identity and more operations."),
    ]
    for i, (name, subtitle, body) in enumerate(entries):
        x = .84 + 3.9*i
        rule(slide, x, 3.26, 3.47, .035, COPPER)
        textbox(slide, name, x, 3.52, 3.48, .85, 24, GRAPHITE, "Georgia")
        textbox(slide, subtitle, x, 4.31, 3.48, .55, 15, COPPER, bold=True)
        textbox(slide, body, x, 4.91, 3.48, 1.3, 19, GRAPHITE)


def main():
    stage, day = map(Path, sys.argv[1:])
    deck = Presentation(day / "presentation/output/Day_05_Enterprise360_AI.pptx")
    notes = ["# Day 5 Phase 2 speaker notes", ""]
    rows = {int(row.split("|")[0]): row.split("|")[1:] for row in
            Path(__file__).with_name("final-slides.txt").read_text(encoding="utf-8").splitlines()}
    for n, slide in enumerate(deck.slides, 201):
        if n in rows:
            title, lead, explanation, *asset = rows[n]
            old_diagram = next((shape for shape in slide.shapes if shape.shape_type == 13), None)
            for shape in list(slide.shapes)[5:]:
                if n in KEEP_TARGET and shape == old_diagram:
                    continue
                shape._element.getparent().remove(shape._element)
            if n in range(238, 248):
                slide.shapes[1].text_frame.paragraphs[0].runs[0].text = "DAY 05 / IMPLEMENTATION AND VERIFIED EVIDENCE"
            if n == 250:
                textbox(slide,title,.77,1.15,11.8,2.04,51,IVORY,"Georgia")
                textbox(slide,lead,.82,3.28,11.6,.86,23,LIME)
                textbox(slide,explanation,.82,4.62,10.8,1.55,23,IVORY)
            else:
                textbox(slide,title,.76,.85,11.82,1.02,35,GRAPHITE,"Georgia")
                if asset and asset[0] == "COMPARE":
                    textbox(slide,lead,.82,1.85,11.5,.60,18,GRAPHITE)
                    textbox(slide,explanation,.82,2.46,11.5,.69,17,COPPER)
                    compare(slide)
                elif asset or n in KEEP_TARGET:
                    textbox(slide,lead,.80,2.03,3.05,2.0,17,GRAPHITE)
                    rule(slide,.80,4.12,2.57,.02,COPPER)
                    textbox(slide,explanation,.80,4.38,3.05,2.26,15,COPPER)
                    if asset:
                        label = asset[0]
                        if label in RECAP:
                            folder, relative = RECAP[label]
                            image(slide, next(day.parent.glob(folder)) / relative)
                        else:
                            image(slide,stage/"evidence"/f"browser-{label}.png",CROPS[label])
                else:
                    textbox(slide,lead,.82,2.0,11.1,1.64,26,GRAPHITE,"Georgia")
                    rule(slide,.83,4.02,11.2,.018,COPPER)
                    textbox(slide,explanation,.84,4.37,11.12,1.82,22,GRAPHITE)
            slide.notes_slide.notes_text_frame.text = f"{lead}\n\n{explanation}"
            if n in KEEP_TARGET:
                slide.notes_slide.notes_text_frame.add_paragraph().text = (
                    "The supplied design view remains a reference. The editable text describes verified behavior."
                )
        else:
            title = next(shape.text for shape in list(slide.shapes)[5:] if shape.has_text_frame and shape.text)
        notes.extend([f"## {n} · {title}", "", slide.notes_slide.notes_text_frame.text, ""])
    output=stage/"presentation/output"
    output.mkdir(parents=True,exist_ok=True)
    deck.save(output/"Day_05_Enterprise360_AI.pptx")
    (stage/"documentation/SPEAKER_NOTES.md").write_text("\n".join(notes).rstrip()+"\n",encoding="utf-8")


if __name__ == "__main__":
    main()
