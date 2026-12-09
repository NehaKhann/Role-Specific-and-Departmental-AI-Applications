from pathlib import Path
from posixpath import join,normpath
from xml.etree import ElementTree as ET
from zipfile import ZipFile
from PIL import Image,ImageDraw
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader

P=Path(__file__).resolve().parents[1]
STEM=P/"output/Day_03_Customer360_AI"
NS={"a":"http://schemas.openxmlformats.org/drawingml/2006/main","p":"http://schemas.openxmlformats.org/presentationml/2006/main"}
VIDEOS={1:"opening",34:"product"}

def verify():
    with ZipFile(STEM.with_suffix(".pptx")) as z:
        assert z.testzip() is None
        assert sum(x.startswith("ppt/slides/slide") and x.endswith(".xml") for x in z.namelist())==50
        assert sum(x.startswith("ppt/notesSlides/notesSlide") and x.endswith(".xml") for x in z.namelist())==50
        assert ET.fromstring(z.read("ppt/presProps.xml")).find("p:showPr",NS).get("showMediaCtrls")=="1"
        assert sum(x.endswith(".mp4") for x in z.namelist())==2
        assert sum(x.endswith(".gif") for x in z.namelist())==6
        for index in range(1,51):
            slide=ET.fromstring(z.read(f"ppt/slides/slide{index}.xml"))
            words=[x.text for x in slide.findall(".//a:t",NS)]
            assert f"{index+100:03} / 250" in words
            if 21<=index<=26:
                assert "Evidence pending" not in words
                assert slide.findall(".//p:pic",NS)
                assert "INDEPENDENT COMMERCIAL TOOL EXPERIMENTS" in " ".join(words)
            if index in VIDEOS:
                rels=ET.fromstring(z.read(f"ppt/slides/_rels/slide{index}.xml.rels"))
                paths={normpath(join("ppt/slides",r.get("Target"))) for r in rels if r.get("Target","").endswith(".mp4")}
                assert len(paths)==1
                assert z.read(paths.pop())==(P.parent/"assets/videos"/(VIDEOS[index]+".mp4")).read_bytes()
                media=slide.find(".//p:video/p:cMediaNode",NS)
                assert media is not None and int(media.get("vol"))>0
                assert media.find("p:cTn/p:stCondLst/p:cond",NS).get("delay")=="0"

def export():
    verify()
    pdf=canvas.Canvas(str(STEM.with_suffix(".pdf")),pagesize=(960,540))
    sheet=Image.new("RGB",(1600,1920),"#303638")
    draw=ImageDraw.Draw(sheet)
    for n in range(1,51):
        frame=Image.open(P/f"previews/slide-{n}.png").convert("RGB")
        if n in VIDEOS:
            poster=Image.open(P.parent/"assets/videos"/(VIDEOS[n]+".png")).convert("RGB")
            frame.paste(poster.resize((round(frame.width*7/(40/3)),round(frame.height*3.94/7.5)),Image.Resampling.LANCZOS),
                        (round(frame.width*3.17/(40/3)),round(frame.height*2.72/7.5)))
        pdf.drawImage(ImageReader(frame),0,0,width=960,height=540)
        pdf.showPage()
        frame.thumbnail((304,171))
        x,y=((n-1)%5)*320+8,((n-1)//5)*192+3
        sheet.paste(frame,(x,y));draw.text((x,y+173),str(n+100),fill="white")
    pdf.save()
    sheet.save(P/"output/CONTACT_SHEET.jpg",quality=90)
    print("50 slides and notes, 6 hands-on evidence slides, 2 embedded offline films, 50 PDF pages")

if __name__=="__main__":
    export()
