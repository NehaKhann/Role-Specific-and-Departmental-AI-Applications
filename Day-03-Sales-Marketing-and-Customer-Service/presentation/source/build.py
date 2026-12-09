"""Generate the editable Day 03 deck. Evidence is captured before this build."""
from pathlib import Path
from PIL import Image
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.xmlchemy import OxmlElement
from pptx.opc.constants import RELATIONSHIP_TYPE as RT
from lxml import etree
from pptx.util import Inches, Pt
ROOT=Path(__file__).resolve().parents[2]
SLIDES=ROOT/"presentation/source/slides.txt"
OUTPUT=ROOT/"presentation/output/Day_03_Customer360_AI.pptx"
DARK="191D20"; IVORY="F5F0E6"; COPPER="B77950"; LIME="C3DD78"; PAPER="FFFCF5"; LINE="D9D0C1"
SLATE="303638"; BRONZE="854C2C"; MUTED="5A584E"; GREEN="617B2C"

def colour(hex_value): return RGBColor.from_string(hex_value)

def box(slide,x,y,w,h,value,size=18,ink=DARK,font="Arial",bold=False,align=PP_ALIGN.LEFT,spacing=0):
    text=slide.shapes.add_textbox(Inches(x),Inches(y),Inches(w),Inches(h)).text_frame
    text.clear(); text.word_wrap=True
    text.margin_left=text.margin_right=text.margin_top=text.margin_bottom=0
    text.vertical_anchor=MSO_ANCHOR.MIDDLE
    p=text.paragraphs[0]; p.text=value; p.alignment=align
    p.font.name=font; p.font.size=Pt(size); p.font.bold=bold; p.font.color.rgb=colour(ink)
    if spacing:
        p.font._element.set("spc", str(round(spacing * 100)))

def rectangle(slide,x,y,w,h,fill):
    shape=slide.shapes.add_shape(MSO_SHAPE.RECTANGLE,Inches(x),Inches(y),Inches(w),Inches(h))
    shape.fill.solid(); shape.fill.fore_color.rgb=colour(fill); shape.line.fill.background()

def picture(slide,file,x,y,w,h):
    with Image.open(file) as im: iw,ih=im.size
    width=min(w,h*iw/ih); height=width*ih/iw
    return slide.shapes.add_picture(str(file),Inches(x+(w-width)/2),Inches(y+(h-height)/2),Inches(width),Inches(height))

def rule(slide,x1,y1,x2,y2,ink=LINE):
    connector=slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT,Inches(x1),Inches(y1),Inches(x2),Inches(y2))
    connector.line.color.rgb=colour(ink)
    connector.line.width=Pt(1)

def movie(slide,name,silent=False):
    path=ROOT/"assets/videos"/(name+".mp4")
    poster=path.with_suffix(".png")
    if not path.is_file() or not poster.is_file():
        box(slide,1,3.2,10,1.01,"Multimedia unavailable in this build.",23,DARK)
        return
    x,y,w,h=(8.24,5.13,3.85,1.55) if silent else (3.17,2.72,7.0,3.94)
    slide.shapes.add_movie(str(path), Inches(x), Inches(y), Inches(w), Inches(h),
                            poster_frame_image=str(poster), mime_type="video/mp4")
    for cond in slide._element.xpath(".//p:video/p:cMediaNode/p:cTn/p:stCondLst/p:cond"):
        cond.set("delay","0")
    for media in slide._element.xpath(".//p:video/p:cMediaNode"):
        media.set("vol","0" if silent else "72000")
        if silent:
            media.find("{http://schemas.openxmlformats.org/presentationml/2006/main}cTn").set("repeatCount","indefinite")

def fade(slide):
    transition=OxmlElement("p:transition")
    transition.set("spd","med")
    transition.set("advClick","1")
    transition.append(OxmlElement("p:fade"))
    slide._element.insert_element_before(transition,"p:timing","p:extLst")


WORKING={"scoring","studio","sentiment","chatbot"}

def panels(slide,data,kind,dark):
    items=[item.split("=",1) for item in data.split("~")]
    ink=IVORY if dark else DARK
    accent=LIME if dark else BRONZE
    for i,(label,detail) in enumerate(items):
        if kind=="rows":
            y=2.93+i*1.04
            rule(slide,.82,y,12.5,y,"515753" if dark else LINE)
            rectangle(slide,.82,y+.20,.048,.56,accent)
            box(slide,1.03,y+.13,3.11,.75,label,18,ink,bold=True)
            box(slide,4.24,y+.12,8.12,.79,detail,17,"D9D5C9" if dark else MUTED)
        else:
            cols=2 if kind=="four" else len(items)
            width=11.82/cols
            x=.82+i%cols*width;y=3.02+(i//cols)*1.61
            rule(slide,x,y,x+width-.26,y,LIME if dark else COPPER)
            box(slide,x,y+.16,width-.30,.68,label,25,ink,"Georgia")
            box(slide,x,y+.85,width-.33,.72 if kind=="four" else 1.42,detail,17,"D9D5C9" if dark else MUTED)

def architecture(slide):
    entities=(
      (.84,3.35,2.98,"Browser","Forms, charts and searchable tables"),
      (4.62,3.35,3.57,"FastAPI","Validates requests and renders results"),
      (9.05,3.35,3.47,"Local Ollama","Qwen drafts and all-minilm embeddings"),
      (4.62,5.14,3.57,"Local files","Fictional records, policies and model weights"),
    )
    rule(slide,3.82,3.89,4.62,3.89,BRONZE)
    rule(slide,8.19,3.89,9.05,3.89,BRONZE)
    rule(slide,6.4,4.42,6.4,5.14,BRONZE)
    for x,y,w,title,detail in entities:
        rectangle(slide,x,y,w,1.07,PAPER)
        rectangle(slide,x,y,.045,1.07,COPPER)
        box(slide,x+.18,y+.10,w-.33,.42,title,26,DARK,"Georgia")
        box(slide,x+.18,y+.56,w-.32,.40,detail,14,MUTED)
    box(slide,3.83,3.52,.73,.26,"HTTP",10,BRONZE,bold=True)
    box(slide,8.21,3.52,.81,.26,"Loopback",10,BRONZE,bold=True)
    box(slide,6.62,4.60,2.30,.34,"Reads fixtures and weights",12,MUTED)

def placeholder(slide,data):
    rectangle(slide,.82,3.05,11.7,3.21,PAPER)
    rule(slide,1.03,3.39,12.24,3.39,COPPER)
    box(slide,1.09,3.57,11,.56,"Evidence pending",29,BRONZE,"Georgia")
    box(slide,1.09,4.36,11,.67,data,19,MUTED)
    box(slide,1.09,5.47,11,.25,"OWNER EXPLORATION / BATCH 02",11,BRONZE,bold=True,spacing=.8)

def capture(slide,index,module):
    key,title,problem,solution,interface,method,value=module
    rectangle(slide,.82,2.92,11.68,3.72,PAPER)
    picture(slide,ROOT/"assets/images"/f"{index:02}-{key}.png",.95,3.01,7.63,3.45)
    rule(slide,8.65,3.30,12.24,3.30,COPPER)
    box(slide,8.65,3.46,3.59,.5,"Working AI" if key in WORKING else "Interactive prototype",22,BRONZE,"Georgia")
    box(slide,8.65,4.06,3.59,.66,interface,16,DARK)
    box(slide,8.65,4.88,3.59,.55,method,14,MUTED)
    box(slide,8.65,5.58,3.59,.69,value,15,MUTED)
    box(slide,.99,6.48,7.26,.14,"ACTUAL LOCAL BROWSER CAPTURE / SYNTHETIC RECORDS",8,BRONZE,bold=True)

def main():
    modules=[line.split("|") for line in (SLIDES.parent/"modules.txt").read_text(encoding="ascii").splitlines() if line]
    slides=[line.split("|",3) for line in SLIDES.read_text(encoding="ascii").splitlines() if line and not line.startswith("#")]
    slides.extend((title,problem,"capture",key) for key,title,problem,*_ in modules)
    slides.append(("Customer360 AI supports four decisions","Use the evidence and keep accountability with the responsible commercial team.","four",
       "Lead scoring=Inspect synthetic conversion drivers.~Content=Review editable locally generated copy.~Sentiment=Read the source comment and decide what needs attention.~Support=Verify the cited policy and escalate exceptions."))
    assert len(slides)==50 and len(modules)==15
    deck=Presentation();deck.slide_width=12192000;deck.slide_height=6858000
    props=deck.part.part_related_by(RT.PRES_PROPS)
    root=etree.fromstring(props.blob)
    show=etree.Element("{http://schemas.openxmlformats.org/presentationml/2006/main}showPr")
    show.set("showMediaCtrls","1");root.insert(0,show)
    props._blob=etree.tostring(root,encoding="UTF-8",xml_declaration=True)
    notes=[];manifest=[]
    for n,(title,sub,kind,data) in enumerate(slides,101):
        slide=deck.slides.add_slide(deck.slide_layouts[6])
        part,section=(1,"BUSINESS AND OPERATIONAL THEORY") if n<=106 else (2,"AI CONCEPTS AND APPLICATIONS") if n<=120 else (3,"COMMERCIAL TOOLS / RESERVED") if n<=126 else (4,"SOFTWARE PLANNING AND ARCHITECTURE") if n<=134 else (5,"CUSTOM SOFTWARE PROTOTYPES") if n<=149 else (6,"BUSINESS VALUE AND CONCLUSION")
        dark=n in (101,107,121,127,134,135,150)
        ink=IVORY if dark else DARK;accent=LIME if dark else BRONZE
        slide.background.fill.solid();slide.background.fill.fore_color.rgb=colour(DARK if dark else IVORY)
        rectangle(slide,.76,.43,.26,.052,accent)
        box(slide,1.16,.29,11.12,.35,f"DAY 03 / {part:02} / {section}",11,accent,bold=True,spacing=1.5)
        box(slide,.76,.76,11.79,1.23,title,31 if len(title)>52 else 39,ink,"Georgia")
        box(slide,.79,2.09,11.79,.62,sub,19,"D9D5C9" if dark else MUTED)
        if kind=="video":
            movie(slide,data)
            note="Embedded original film. Business scenes are illustrative. The product film uses actual interactive browser capture."
        elif kind=="capture":
            module=modules[n-135]
            capture(slide,n-134,module)
            note=" ".join(module[3:])+" "+("Working local AI." if data in WORKING else "Interactive prototype with synthetic records.")
        elif kind=="architecture":
            architecture(slide);note=data
        elif kind=="placeholder":
            placeholder(slide,data);note="Evidence and access findings will be supplied by the owner in Batch 02."
        else:
            panels(slide,data,kind,dark);note="\n".join(x.replace("="," - ",1) for x in data.split("~"))
        if n in (101,107,121,127,134,135,150):
            fade(slide)
        rule(slide,.76,6.84,12.58,6.84,"515753" if dark else LINE)
        label=("SALES, MARKETING & SERVICE" if n==101 else "CUSTOMER360 AI")+" / INDUSTRIAL INTELLIGENCE"
        box(slide,.76,6.99,7.2,.24,label,10,accent,bold=True,spacing=.8)
        box(slide,11.53,6.99,1.05,.24,f"{n:03} / 250",10,ink,bold=True,align=PP_ALIGN.RIGHT)
        slide.notes_slide.notes_text_frame.text=sub+"\n"+note
        notes.append(f"## {n} {title}\n\n{sub}\n\n{note}\n")
        manifest.append(f"| {n} | {title} | {kind} |")
    deck.save(OUTPUT)
    p=OUTPUT.parent.parent
    (p/"SPEAKER_NOTES.md").write_text("# Day 03 speaker notes\n\n"+"\n".join(notes),encoding="utf8")
    (p/"SLIDE_MANIFEST.md").write_text("# Day 03 slide manifest\n\n| Slide | Topic | Exhibit |\n|---|---|---|\n"+"\n".join(manifest)+"\n",encoding="utf8")
    guide=["# Prototype module guide","","| Module | Business problem | Proposed solution | Interface | Technology | Expected value | Status |",
           "|---|---|---|---|---|---|---|"]
    for key,*row in modules:
        guide.append("| "+" | ".join(row+["Working local AI" if key in WORKING else "Interactive prototype"])+" |")
    (ROOT/"documentation/MODULES.md").write_text("\n".join(guide)+"\n",encoding="utf8")

if __name__=="__main__":
    main()
