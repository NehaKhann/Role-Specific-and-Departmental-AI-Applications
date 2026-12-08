"""Build a contact sheet from the 50 canonical slide previews."""
from pathlib import Path

from PIL import Image


def main():
    previews = Path(__file__).resolve().parents[1] / "previews"
    sheet = Image.new("RGB", (1920, 2160), "#191d20")
    for index in range(50):
        with Image.open(previews / f"slide-{index + 1}.png") as slide:
            thumb = slide.convert("RGB").resize((376, 212), Image.Resampling.LANCZOS)
        sheet.paste(thumb, (index % 5 * 384, index // 5 * 216))
    sheet.save(previews / "contact-sheet.png")


if __name__ == "__main__":
    main()
