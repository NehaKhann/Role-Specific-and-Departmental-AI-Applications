"""Generate the editable Day 03 deck. Evidence is captured before this build."""
from pathlib import Path
from io import BytesIO
from refine import update, E, M, GIFS
from standalone import rewrite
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
            box(slide,1.03,y+.13,3.11,.75,label,17,ink,bold=True)
            box(slide,4.24,y+.12,8.12,.79,detail,16,"D9D5C9" if dark else MUTED)
        else:
            cols=2 if kind=="four" else len(items)
            width=11.82/cols
            x=.82+i%cols*width;y=3.02+(i//cols)*1.61
            rule(slide,x,y,x+width-.26,y,LIME if dark else COPPER)
            box(slide,x,y+.16,width-.30,.68,label,25,ink,"Georgia")
            box(slide,x,y+.81,width-.33,.78 if kind=="four" else 1.42,detail,16,"D9D5C9" if dark else MUTED)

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
    box(slide,3.83,3.52,.73,.26,"Web request",10,BRONZE,bold=True)
    box(slide,8.21,3.52,.81,.26,"Same PC",10,BRONZE,bold=True)
    box(slide,6.62,4.60,2.30,.34,"Reads data and learned weights",12,MUTED)

def placeholder(slide,data):
    rectangle(slide,.82,3.05,11.7,3.21,PAPER)
    rule(slide,1.03,3.39,12.24,3.39,COPPER)
    box(slide,1.09,3.57,11,.56,"Evidence pending",29,BRONZE,"Georgia")
    box(slide,1.09,4.36,11,.67,data,19,MUTED)
    box(slide,1.09,5.47,11,.25,"OWNER EXPLORATION / BATCH 02",11,BRONZE,bold=True,spacing=.8)

def score_examples(slide,sentiment=False):
    cases=[E["sentiment"][i] for i in (0,1,3)] if sentiment else E["lead"]
    for i,case in enumerate(cases):
        y=2.95+i*1.05
        output=case["output"]
        score=output["probability"]
        label=output["label"] if sentiment else ("High","Medium","Low")[i]
        if sentiment:
            desc=case["input"]["feedback"]
        else:
            v=case["input"]
            desc=f"Engagement {v['engagement']} / visits {v['visits']} / fit {v['fit']} / idle {v['days_idle']} days"
        rule(slide,.82,y,12.50,y,LINE)
        box(slide,.85,y+.15,2.25,.45,label,20,DARK,"Georgia")
        box(slide,3.03,y+.09,7.6,.40,desc,15,MUTED)
        rectangle(slide,3.03,y+.58,7.2,.09,LINE)
        rectangle(slide,3.03,y+.58,max(.025,7.2*score),.09,COPPER if i==2 else GREEN)
        box(slide,10.65,y+.18,1.8,.48,f"{score:.1%}",26,BRONZE,"Georgia",align=PP_ALIGN.RIGHT)
    label="The review band flags uncertainty in a two-class model. Read the comment before assigning a label." if sentiment else "Use the score to guide qualification. It does not establish a buyer's intent."
    box(slide,.88,6.30,11.55,.26,label,13,MUTED)

def confusion(slide):
    matrix=M["lead"]["matrix"]
    box(slide,.87,3.04,6.0,.38,"Confusion matrix",23,DARK,"Georgia")
    box(slide,3.03,3.62,4.55,.25,"PREDICTED: NO                     PREDICTED: YES",11,BRONZE,bold=True)
    for row,label in enumerate(("Actual no","Actual yes")):
        y=4.03+row*.75
        box(slide,.87,y,2.0,.56,label,18,DARK,bold=True)
        for col,value in enumerate(matrix[row]):
            x=3.04+col*2.14
            rectangle(slide,x,y,1.86,.57,PAPER)
            box(slide,x+.16,y,1.54,.57,str(value),25,BRONZE,"Georgia")
    for i,(name,explanation) in enumerate((
        ("Precision 0.810","Of predicted conversions, 51 of 63 actually converted."),
        ("Recall 0.810","Of actual conversions, the model found 51 of 63."),
        ("F1 0.810 / ROC-AUC 0.874","F1 combines precision and recall. The area under the receiver operating characteristic curve measures how well the model ranks conversions."))):
        y=3.11+i*1.02
        box(slide,7.83,y,4.66,.29,name,16,DARK,bold=True)
        box(slide,7.83,y+.35,4.58,.65,explanation,13,MUTED)
    box(slide,.88,6.12,11,.31,"12 false positives and 12 false negatives. The evaluation used synthetic labels.",14,MUTED)

def erd(slide):
    rows=(
      ("Account","account_id",None,[("Lead","lead_id","account_id"),("Opportunity","opportunity_id","account_id"),("Ticket","ticket_id","account_id"),("Feedback","feedback_id","account_id")]),
      ("Campaign","campaign_id",None,[("Campaign Event","event_id","campaign_id")]),
      ("Policy Article","policy_id",None,[("Retrieval Trace","trace_id","policy_id")]),
    )
    for i,(parent,pk,_,children) in enumerate(rows):
        y=2.96+1.06*i
        rectangle(slide,.84,y,2.42,.78,PAPER)
        box(slide,1.0,y+.08,2.2,.28,parent,19,DARK,"Georgia")
        box(slide,1.0,y+.44,2.15,.21,"PK "+pk,11,MUTED)
        rule(slide,3.26,y+.39,4.23,y+.39,BRONZE)
        box(slide,3.28,y+.09,.9,.25,"1 to 0..*",11,BRONZE,bold=True)
        if len(children)>1:
            rule(slide,4.10,y-.075,11.50,y-.075,BRONZE)
            rule(slide,4.10,y+.39,4.10,y-.075,BRONZE)
            for j in range(len(children)):
                center=5.26+2.07*j
                rule(slide,center,y-.075,center,y+.01,BRONZE)
        for j,(title,key,fk) in enumerate(children):
            x=4.26+2.07*j
            rectangle(slide,x,y,1.99,.78,PAPER)
            box(slide,x+.08,y+.07,1.85,.26,title,14,DARK,"Georgia")
            box(slide,x+.08,y+.38,1.85,.35,"PK "+key+"\nFK "+fk,9.5,MUTED)
    box(slide,.85,6.18,11.63,.48,"A primary key (PK) identifies a record. A foreign key (FK) links it to a parent. Each parent can have zero or more children.",13,MUTED)

def capture(slide,index,module):
    key,title,problem,solution,interface,example,status=module
    rectangle(slide,.81,2.95,6.27,3.65,PAPER)
    if index==1:
        rectangle(slide,7.24,2.91,5.37,3.72,PAPER)
    pic=ROOT/"assets/images"/f"{index:02}-{key}.png"
    with Image.open(pic) as im:
        focus=im.crop((round(im.width*.172),0,im.width,im.height))
        stream=BytesIO();focus.save(stream,format="PNG");stream.seek(0)
        ratio=focus.width/focus.height
        h=min(3.27,5.98/ratio)
        w=h*ratio
        slide.shapes.add_picture(stream,Inches(.94+(6.0-w)/2), Inches(3.08),Inches(w), Inches(h))
    box(slide,.98,6.42,5.95,.14,"ACTUAL WEBSITE CAPTURE / FICTIONAL BUSINESS DATA",8,BRONZE,bold=True)
    for y,label,body,height in (
        (2.97,"What the module does",solution,.53),
        (3.80,"How to use the screen",interface,.65),
        (4.72,"Example and decision",example,.77),
        (5.86,"Implementation status",status,.50),
    ):
        rule(slide,7.37,y,12.47,y,COPPER)
        box(slide,7.38,y+.07,5.06,.21,label,13,BRONZE,bold=True)
        box(slide,7.38,y+.30,5.06,height,body,12.5,DARK)

def main():
    modules=[line.split("|") for line in (SLIDES.parent/"modules.txt").read_text(encoding="ascii").splitlines() if line]
    slides=[line.split("|",3) for line in SLIDES.read_text(encoding="ascii").splitlines() if line and not line.startswith("#")]
    slides.extend((title,problem,"capture",key) for key,title,problem,*_ in modules)
    slides.append(("Customer360 AI supports four decisions","Use the evidence and keep accountability with the responsible commercial team.","four",
       "Lead scoring=Inspect synthetic conversion drivers.~Content=Review editable locally generated copy.~Sentiment=Read the source comment and decide what needs attention.~Support=Verify the cited policy and escalate exceptions."))
    assert len(slides)==50 and len(modules)==15
    update(slides)
    rewrite(slides)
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
        elif kind=="leadcases":
            score_examples(slide);note=str(E["lead"])
        elif kind=="sentcases":
            score_examples(slide,True);note=str([E["sentiment"][i] for i in (0,1,3)])
        elif kind=="matrix":
            confusion(slide);note=data+" "+str(M["lead"])
        elif kind=="erd":
            erd(slide);note=data
        elif kind=="placeholder":
            placeholder(slide,data);note="This space is reserved for the owner's commercial tool experiment. No tool findings are reported."
        else:
            panels(slide,data,kind,dark);note="\n".join(x.replace("="," - ",1) for x in data.split("~"))
        if n==112:
            box(slide,.85,6.27,6.6,.25,"Source: UCI Sentiment Labelled Sentences",12,BRONZE)
            slide.shapes[-1].text_frame.paragraphs[0].runs[0].hyperlink.address="https://archive.ics.uci.edu/dataset/331/sentiment+labelled+sentences"
        if n==116:
            note += "\nSuggested editorial revisions: "+str(E["editorial_example"])
        if n in GIFS:
            picture(slide,ROOT/"assets/gifs"/(GIFS[n]+".gif"),8.86,6.08,3.58,.68)
        if n in (101,107,121,127,134,135,150):
            fade(slide)
        rule(slide,.76,6.84,12.58,6.84,"515753" if dark else LINE)
        label=("SALES, MARKETING & SERVICE" if n==101 else "CUSTOMER360 AI")+" / INDUSTRIAL INTELLIGENCE"
        box(slide,.76,6.99,7.2,.24,label,10,accent,bold=True,spacing=.8)
        box(slide,11.53,6.99,1.05,.24,f"{n:03} / 250",10,ink,bold=True,align=PP_ALIGN.RIGHT)
        if n in (112,114):
            note += "\nSource: UCI Sentiment Labelled Sentences, https://archive.ics.uci.edu/dataset/331/sentiment+labelled+sentences."
        if n in (115,116):
            note += "\nComplete original prompts and outputs are in data/batch02_evidence.json. Editorial examples are suggestions for human review."
        slide.notes_slide.notes_text_frame.text=sub+"\n"+note
        notes.append(f"## {n} {title}\n\n{sub}\n\n{note}\n")
        manifest.append(f"| {n} | {title} | {kind} |")
    deck.save(OUTPUT)
    p=OUTPUT.parent.parent
    (p/"SPEAKER_NOTES.md").write_text("# Day 03 speaker notes\n\n"+"\n".join(notes),encoding="utf8")
    (p/"SLIDE_MANIFEST.md").write_text("# Day 03 slide manifest\n\n| Slide | Topic | Exhibit |\n|---|---|---|\n"+"\n".join(manifest)+"\n",encoding="utf8")
    guide=["# Prototype module guide","","| Module | Business problem | Proposed solution | Interface | Worked example and decision | Implementation details | Status |",
           "|---|---|---|---|---|---|---|"]
    for key,*row in modules:
        guide.append("| "+" | ".join(row+["Working local AI" if key in WORKING else "Interactive prototype"])+" |")
    (ROOT/"documentation/MODULES.md").write_text("\n".join(guide)+"\n",encoding="utf8")

if __name__=="__main__":
    main()
