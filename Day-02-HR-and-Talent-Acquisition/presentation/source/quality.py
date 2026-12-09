from pathlib import Path
from io import BytesIO
from zipfile import ZipFile
from xml.etree import ElementTree as ET
from PIL import Image, ImageDraw
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader

P = Path(__file__).resolve().parents[1]
STEM = P / "output/Day_02_TalentMatch_AI"
NS = {"a": "http://schemas.openxmlformats.org/drawingml/2006/main",
      "p": "http://schemas.openxmlformats.org/presentationml/2006/main"}

def verify():
    with ZipFile(STEM.with_suffix(".pptx")) as deck:
        dimensions = ET.fromstring(deck.read("ppt/presentation.xml")).find("p:sldSz", NS)
        assert (dimensions.get("cx"), dimensions.get("cy")) == ("12192000", "6858000")
        for folder, prefix in (("slides", "slide"), ("notesSlides", "notesSlide")):
            assert sum(f.startswith(f"ppt/{folder}/{prefix}") and f.endswith(".xml") for f in deck.namelist()) == 50
        for i in range(1, 51):
            slide = ET.fromstring(deck.read(f"ppt/slides/slide{i}.xml"))
            assert f"{i+50:03} / 250" in [node.text for node in slide.findall(".//a:t", NS)]
            if i + 50 in (51, 58, 71, 80, 81, 96, 100):
                assert slide.find("p:transition/p:fade", NS) is not None
            if i in (1, 30):
                assert slide.find(".//p:video/p:cMediaNode", NS).get("vol") == "72000"
                assert slide.find(".//p:video/p:cMediaNode/p:cTn/p:stCondLst/p:cond", NS).get("delay") == "0"
                assert b".mp4" in deck.read(f"ppt/slides/_rels/slide{i}.xml.rels")
        ambient=ET.fromstring(deck.read("ppt/slides/slide7.xml"))
        assert ambient.find(".//p:video/p:cMediaNode",NS).get("vol")=="0"
        assert ambient.find(".//p:video/p:cMediaNode/p:cTn",NS).get("repeatCount")=="indefinite"
        assert sum(f.endswith(".mp4") for f in deck.namelist()) == 3
        assert sum(f.endswith(".gif") for f in deck.namelist()) == 9

def export():
    verify()
    pdf = canvas.Canvas(str(STEM.with_suffix(".pdf")), pagesize=(960, 540))
    contact = Image.new("RGB", (1600, 1920), "#303638")
    draw = ImageDraw.Draw(contact)
    for i in range(1, 51):
        frame = Image.open(P / f"previews/slide-{i}.png").convert("RGB")
        if i in (1, 7, 30):
            name = {1:"opening",7:"ambient",30:"product"}[i]
            poster = Image.open(P.parent / f"assets/videos/{name}.png").convert("RGB")
            in_x,in_y,in_w,in_h=(8.24,5.13,3.85,1.55) if i==7 else (3.17,2.72,7,3.94)
            x,y=round(frame.width*in_x/13.333333),round(frame.height*in_y/7.5)
            size=round(frame.width*in_w/13.333333),round(frame.height*in_h/7.5)
            frame.paste(poster.resize(size, Image.Resampling.LANCZOS), (x, y))
        pdf.drawImage(ImageReader(frame), 0, 0, width=960, height=540)
        pdf.showPage()
        frame.thumbnail((304, 171), Image.Resampling.LANCZOS)
        x, y = ((i-1) % 5)*320+8, ((i-1)//5)*192+3
        contact.paste(frame, (x,y))
        draw.text((x,y+173), str(i+50).zfill(3), fill="white")
    pdf.save()
    contact.save(P / "output/CONTACT_SHEET.jpg", quality=90)
    print("50 slides, 50 notes, 3 embedded videos, 9 GIFs, 50 static PDF pages")

if __name__ == "__main__":
    export()
