"""Build a widescreen PDF handout from the 50 rendered slide PNGs."""

from pathlib import Path

from reportlab.pdfgen.canvas import Canvas


def main():
    presentation = Path(__file__).resolve().parents[1]
    page_size = (960, 540)
    output = presentation / "output" / "Day_01_SupplyChain_IQ.pdf"
    preview_paths = [
        presentation / "previews" / f"slide-{number}.png"
        for number in range(1, 51)
    ]
    for preview in preview_paths:
        if not preview.is_file():
            raise FileNotFoundError(preview)

    handout = Canvas(str(output), pagesize=page_size, pageCompression=1)
    handout.setTitle("Supply Chain, Warehouse & Logistics — Applying AI to Transform Operations")
    handout.setAuthor("SupplyChain IQ")
    for preview in preview_paths:
        handout.drawImage(str(preview), 0, 0, *page_size)
        handout.showPage()
    handout.save()


if __name__ == "__main__":
    main()
