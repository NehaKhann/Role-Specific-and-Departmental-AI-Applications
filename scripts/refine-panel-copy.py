"""Update visible panel copy while leaving all evidence and media package entries intact.

Usage: python refine-panel-copy.py ORIGINAL.pptx panel-copy.txt REVISED.pptx
Requires lxml. Run after the regular deck generator.
"""
import re
import sys
from pathlib import Path
from zipfile import ZipFile

from lxml import etree

NS = {
    "p": "http://schemas.openxmlformats.org/presentationml/2006/main",
    "a": "http://schemas.openxmlformats.org/drawingml/2006/main",
}

REPLACEMENTS = {
    1: {
        "Forecast demand": "Estimate how many units customers will need",
        "Plan feasible routes": "Plan deliveries within vehicle and shift limits",
        "Replenish inventory": "Review stock and decide how much to order",
        "Inspect equipment": "Investigate unusual readings before downtime",
    },
    13: {
        "Build lagged features": "Use earlier demand as inputs",
        "Train before cutoff": "Train on earlier dates",
        "Score later actuals": "Check against later demand",
    },
    15: {
        "When triggered, max(0, target stock − on-hand stock)":
            "When triggered, max(0, target stock − inventory position)",
    },
    16: {"Monitor on-time rate and p90 duration": "Check on-time picks and 90th percentile duration"},
    19: {"Fit on earlier observations": "Learn patterns from earlier sensor readings"},
    22: {
        "ceil(daily demand × lead time + safety stock)": "Round up daily demand × lead time + safety stock",
        "ceil(daily demand × (lead time + review period) + safety stock)":
            "Round up daily demand × (lead time + review period) + safety stock",
    },
    27: {
        "Ollama returns JSON": "Ollama returns structured text",
        "Check counts, quantities and urgent SKUs": "Check counts, quantities and urgent items",
    },
    37: {
        "UI + same-origin proxy": "Website relays requests",
        "REST, validation and review": "Request handling and validation",
        "Fixtures, decisions and audit": "Demo data and audit trail",
    },
    78: {"Document NLP": "Document text extraction"},
    97: {
        "Document NLP": "Résumé text extraction",
        "Local embeddings returned per-skill cosine similarity.":
            "Local embeddings measured similarity for each job skill.",
    },
}


def update_slide(data, number, copy):
    slide = etree.fromstring(data)
    guide_found = False
    folio_found = False
    for shape in slide.xpath("./p:cSld/p:spTree/p:sp", namespaces=NS):
        runs = shape.xpath("./p:txBody/a:p/a:r/a:t", namespaces=NS)
        if len(runs) != 1:
            continue
        run = runs[0]
        original = run.text or ""
        if re.fullmatch(r"\d{2,3} / (50|250)", original):
            run.text = f"{number:03} / 250"
            folio_found = True
        if original in REPLACEMENTS.get(number, {}):
            run.text = REPLACEMENTS[number][original]
        origin = shape.find("p:spPr/a:xfrm/a:off", NS)
        if origin is None:
            continue
        top = int(origin.get("y")) / 914400
        expected = {1: 3.67, 50: 3.57}.get(number, 2.09)
        if abs(top - expected) >= 0.018:
            continue
        if guide_found:
            raise ValueError(f"Multiple copy boxes on slide {number}")
        run.text = copy
        properties = run.getparent().find("a:rPr", NS)
        if properties is None:
            properties = etree.Element(f"{{{NS['a']}}}rPr")
            run.addprevious(properties)
        properties.set("sz", "1300" if number == 1 else "1550")
        shape.find("p:txBody/a:bodyPr", NS).set("wrap", "square")
        guide_found = True
    if not (guide_found and folio_found):
        raise ValueError(f"Missing copy box or slide number on {number}")
    return etree.tostring(slide, encoding="UTF-8", xml_declaration=True, standalone=True)


def main():
    source, text_file, target = map(Path, sys.argv[1:])
    lines = text_file.read_text(encoding="utf-8").splitlines()
    copy = {int(line[:3]): line[4:] for line in lines}
    start = min(copy)
    if start not in (1, 51) or list(copy) != list(range(start, start + 50)):
        raise ValueError("Expected 50 entries in consecutive programme order")
    with ZipFile(source) as original, ZipFile(target, "w") as revised:
        for entry in original.infolist():
            data = original.read(entry)
            match = re.fullmatch(r"ppt/slides/slide(\d+)\.xml", entry.filename)
            if match:
                number = int(match[1]) + start - 1
                data = update_slide(data, number, copy[number])
            revised.writestr(entry, data)


if __name__ == "__main__":
    main()
