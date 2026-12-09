"""Generate the editable Day 02 deck. Evidence is captured before this build."""
from pathlib import Path
from PIL import Image
from pptx import Presentation
from pptx.chart.data import CategoryChartData
from pptx.dml.color import RGBColor
from pptx.enum.chart import XL_CHART_TYPE
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.xmlchemy import OxmlElement
from pptx.util import Inches, Pt
from exhibits import MODULE_GROUPS, PIPELINES, PAGES, ROLES, schema_rows, write_schema

ROOT=Path(__file__).resolve().parents[2]
SLIDES=ROOT/"presentation/source/slides.txt"
OUTPUT=ROOT/"presentation/output/Day_02_TalentMatch_AI.pptx"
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

def flow(slide, steps, dark=False):
    accent=LIME if dark else BRONZE
    ink=IVORY if dark else DARK
    width=11.7/len(steps)
    for n, step in enumerate(steps):
        x=.83+n*width
        rectangle(slide,x,3.08,width-.26,.04,LIME if dark else COPPER)
        box(slide,x,3.26,width-.28,.34,f"{n+1:02}",14,accent,bold=True)
        box(slide,x,3.83,width-.28,1.25,step,20,ink,bold=True)
        if n<len(steps)-1: box(slide,x+width-.28,4.06,.3,.35,"→",12,accent)

def architecture(slide):
    for x,y,w,label,description in (
        (.8,4.0,3.13,"Browser","Jinja pages and forms"),
        (4.56,4.0,3.5,"FastAPI","Session, role and workflow checks"),
        (9.15,3.13,3.36,"SQLite","HR records, states and audit"),
        (9.15,5.03,3.36,"Local Ollama","Embeddings and editable drafts"),
    ):
        rectangle(slide,x,y,w,1.06,PAPER)
        rectangle(slide,x,y,.046,1.06,COPPER)
        box(slide,x+.19,y+.11,w-.34,.42,label,26,DARK,"Georgia")
        box(slide,x+.19,y+.59,w-.34,.34,description,15,MUTED)
    rule(slide,3.93,4.53,4.56,4.53,BRONZE)
    rule(slide,8.06,4.53,8.6,4.53,BRONZE)
    rule(slide,8.6,3.66,8.6,5.56,BRONZE)
    rule(slide,8.6,3.66,9.15,3.66,BRONZE)
    rule(slide,8.6,5.56,9.15,5.56,BRONZE)

def module_map(slide):
    for i,(name,keys) in enumerate(MODULE_GROUPS):
        x=.8+i*4.03
        rule(slide,x,3.04,x+3.68,3.04,COPPER)
        box(slide,x,3.17,3.68,.4,name,24,DARK,"Georgia")
        for j,key in enumerate(keys):
            box(slide,x+0.04,3.80+j*.39,3.62,.34,PAGES[key][0],15,MUTED)
            rule(slide,x,4.17+j*.39,x+3.68,4.17+j*.39)

def permissions(slide):
    roles=list(ROLES)
    box(slide,.8,2.91,11.6,.25,"Filled marks indicate module access. Server checks also apply to actions.",13,MUTED)
    for group,keys in enumerate([list(PAGES)[:8],list(PAGES)[8:]]):
        x=.80+group*6.04
        for j,short in enumerate(("Admin","Rec.","Mgr.","Emp.","Appl.")):
            box(slide,x+2.99+j*.54,3.28,.5,.24,short,9,BRONZE,bold=True,align=PP_ALIGN.CENTER)
        for i,key in enumerate(keys):
            y=3.64+i*.31
            rule(slide,x,y+.29,x+5.66,y+.29)
            box(slide,x,y,2.95,.28,PAGES[key][0],11,DARK)
            for j,role in enumerate(roles):
                if ROLES[role] is None or key in ROLES[role]:
                    rectangle(slide,x+3.17+j*.54,y+.085,.12,.12,GREEN)
    box(slide,.8,6.24,11.7,.35,"Recruiters review applications. Managers or administrators approve offers. Applicants see their own submissions.",13,MUTED)

def erd(slide):
    records=schema_rows()
    groups=(
        ("plans","jobs","candidates","employees","tasks"),
        ("users","interviews","offers","leave_requests","notifications"),
        ("sessions","audit","performance","learning"),
    )
    left, stride, width = .80, 2.41, 2.25
    for column in range(4):
        x=left+column*stride
        rule(slide,x+width,3.60,x+stride,3.60,BRONZE)
    for r,group in enumerate(groups):
        for c,table in enumerate(group):
            x,y=left+c*stride,3.00+r*1.15
            keys,links=records[table]
            rectangle(slide,x,y,width,1.05,PAPER)
            rectangle(slide,x,y,width,.035,COPPER)
            box(slide,x+.09,y+.10,width-.16,.30,table,15,DARK,bold=True)
            box(slide,x+.09,y+.44,width-.16,.16,"PK "+keys[0],10,MUTED)
            for line,(key,parent,parents,children) in enumerate(links):
                label=f"{key} > {parent} [{parents}:{children}]"
                box(slide,x+.09,y+.64+line*.18,width-.16,.17,label,8.5,BRONZE)
    box(slide,.80,6.51,11.7,.22,"Child foreign key > parent [parents per child : children per parent]. Lines trace the main stored recruitment links.",11,MUTED)

def pipelines(slide):
    for i,(name,detail) in enumerate(PIPELINES):
        y=2.97+i*.575
        rule(slide,.8,y+.54,12.45,y+.54)
        box(slide,.8,y,3.5,.48,name,19,DARK,"Georgia")
        box(slide,4.38,y,7.99,.48,detail.replace(" > ","  /  "),15,MUTED)

def service_layers(slide):
    for i,(name,detail) in enumerate((
        ("Frontend","Jinja HTML views, form tokens and editable drafts"),
        ("Web interface","GET and POST /, sign-in and sign-out, health and API documentation"),
        ("Backend","FastAPI checks session, role, fields and allowed transitions"),
        ("Persistence","SQLite validates keys and commits state changes with the audit event")
    )):
        y=3.00+i*.83
        rectangle(slide,.81,y,11.69,.69,PAPER)
        box(slide,1.04,y,2.46,.69,name,21,DARK,"Georgia")
        box(slide,3.65,y,8.55,.69,detail,16,MUTED)

def comparison(slide, items):
    for i,item in enumerate(items):
        x=.84+i*6
        rectangle(slide,x,3.05,5.59,2.8,PAPER)
        rectangle(slide,x,3.05,5.59,.045,COPPER)
        label,_,body=item.partition(":")
        box(slide,x+.2,3.35,5.16,.65,label,29,"854C2C","Georgia")
        box(slide,x+.2,4.24,5.16,1.35,body.strip(),19)

def chart(slide, data):
    # Source values captured from the verified app. Store full precision and format on display.
    import json
    values=json.loads((ROOT/"assets/charts/workforce.json").read_text(encoding="utf-8"))
    series=CategoryChartData()
    series.categories=[str(row[0]) for row in values["periods"]]
    for i,label in enumerate(("Actual staffing","Last-observation baseline","Linear trend"),1):
        series.add_series(label,[row[i] for row in values["periods"]])
    diagram=slide.shapes.add_chart(XL_CHART_TYPE.LINE_MARKERS, Inches(.9), Inches(3.0), Inches(7.9), Inches(3.4), series).chart
    diagram.has_legend=True
    diagram.legend.include_in_layout=False
    diagram.legend.font.name="Arial"
    for axis in (diagram.category_axis,diagram.value_axis):
        axis.tick_labels.font.name="Arial"
        axis.tick_labels.font.size=Pt(11)
    for plotted,ink in zip(diagram.series,(DARK,COPPER,GREEN)):
        plotted.format.line.color.rgb=colour(ink)
        plotted.format.line.width=Pt(2)
    diagram.value_axis.minimum_scale=45
    diagram.value_axis.maximum_scale=65
    box(slide,9.15,3.12,3.2,.55,"Historical error",21,"854C2C",bold=True)
    box(slide,9.15,3.88,3.2,1.71,
        f'Baseline MAE {values["mae"][0]:.2f}\nLinear trend MAE {values["mae"][1]:.2f}\nNext estimate {values["estimate"]:.2f} people',18)

EVIDENCE_NOTES = {
    82: ("0.77 people","Historical mean absolute error for the trend model across four held-out periods. The last-observation baseline averaged 1.75."),
    83: ("Draft > Open","Reviewers can change a vacancy title, skills and description while it is a draft. Opening the vacancy preserves the reviewed text."),
    86: ("Verify the passage","The uploaded synthetic PDF records Python and SQL evidence. Similarity ranks passages for inspection and does not change candidate status."),
    89: ("Three assigned tasks","Account setup at day zero, manager orientation the next day and security training by day seven."),
    93: ("Review the SQL gap","In this example, the confirmed evidence includes Python. The unconfirmed SQL requirement supports a learning conversation."),
    95: ("Policy P01","The local model cites the synthetic security training policy. Users can read the passage before acting on the answer."),
}

def capture(slide,key,number=None):
    file=ROOT/"assets/images"/(key+".png")
    rectangle(slide,.82,2.94,11.72,3.6,PAPER)
    if file.is_file():
        inset=number in EVIDENCE_NOTES or number in (66,68,69)
        picture(slide,file,.98,3.02,7.82 if inset else 11.39,3.16)
        if number in EVIDENCE_NOTES:
            name,detail=EVIDENCE_NOTES[number]
            rule(slide,9.02,3.52,12.15,3.52,COPPER)
            box(slide,9.02,3.69,3.13,.60,name,23,BRONZE,"Georgia")
            box(slide,9.02,4.47,3.12,1.32,detail,15,MUTED)
        box(slide,1.02,6.2,10,.23,"ACTUAL LOCAL BROWSER CAPTURE  /  SYNTHETIC RECORDS",9,BRONZE,bold=True)
    else:
        box(slide,1.02,4,11,1.4,"Browser evidence unavailable for this view.",22)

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

def main():
    slides=[line.split("|",3) for line in SLIDES.read_text(encoding="utf-8-sig").splitlines() if line.strip()]
    assert len(slides)==50
    deck=Presentation(); deck.slide_width=12192000; deck.slide_height=6858000
    notes=[];manifest=["# Day 02 slide manifest","","| Slide | Title | Evidence or layout |","|---|---|---|"]
    for n,(title,caption,kind,data) in enumerate(slides,51):
        slide=deck.slides.add_slide(deck.slide_layouts[6])
        part=1 if n<=57 else 2 if n<=70 else 3 if n<=80 else 4 if n<=95 else 5
        sections=("BUSINESS AND OPERATIONAL THEORY","AI CONCEPTS AND APPLICATIONS",
                  "SOFTWARE PLANNING AND ARCHITECTURE","MY CUSTOM SOFTWARE DEVELOPMENT",
                  "BUSINESS VALUE AND CONCLUSION")
        dark=n in (51,58,71,80,81,96,100)
        slide.background.fill.solid();slide.background.fill.fore_color.rgb=colour(DARK if dark else IVORY)
        ink=IVORY if dark else DARK; accent=LIME if dark else BRONZE
        rectangle(slide,.76,.43,.26,.052,accent)
        box(slide,1.16,.29,11.12,.35,f"DAY 02 / {part:02} / {sections[part-1]}",11,accent,bold=True,spacing=1.5)
        box(slide,.76,.76,11.79,1.23,title,31 if len(title)>57 else 39,ink,"Georgia")
        box(slide,.79,2.09,11.79,.62,caption,19,"D9D5C9" if dark else MUTED)
        if n in (73,74,75,76,77,78):
            {73:module_map,74:permissions,75:architecture,76:service_layers,77:erd,78:pipelines}[n](slide)
        elif kind=="flow":
            flow(slide,data.split(" > "),dark)
        elif kind=="compare":
            comparison(slide,data.split("|"))
        elif kind=="image":
            capture(slide,data,n)
        elif kind=="video":
            movie(slide,data)
        elif kind=="chart":
            chart(slide,data)
        animations={59:"resume-pipeline",60:"embedding-match",61:"local-generation",62:"policy-retrieval",
                    63:"workforce-holdout",64:"recruitment-stages",66:"human-review",68:"onboarding-flow",69:"training-gap"}
        if n in animations:
            gif=ROOT/"assets/gifs"/(animations[n]+".gif")
            if gif.is_file():
                if n in (66,68,69):
                    picture(slide,gif,8.93,4.04,3.19,1.12)
                elif n==63:
                    picture(slide,gif,9.13,5.61,3.22,.98)
                else:
                    picture(slide,gif,4.29,5.22,4.75,1.45)
        if n==57:
            movie(slide,"ambient",silent=True)
        if n in (51,58,71,80,81,96,100):
            fade(slide)
        rule(slide,.76,6.84,12.58,6.84,"515753" if dark else LINE)
        footer="TALENTMATCH AI / ACTUAL CAPTURE / SYNTHETIC DATA" if kind=="image" else "TALENTMATCH AI / INDUSTRIAL INTELLIGENCE"
        box(slide,.76,6.99,7.2,.24,footer,10,accent,bold=True,spacing=.8)
        box(slide,11.53,6.99,1.05,.24,f"{n:03} / 250",10,ink,bold=True,align=PP_ALIGN.RIGHT)
        body=f"Main point: {caption}\nEvidence: {data}.\nAll records in this case are synthetic. Explain the human review boundary and the limitation stated on the slide."
        slide.notes_slide.notes_text_frame.text=body
        notes.append(f"## {n:03}. {title}\n\n{body}\n")
        manifest.append(f"| {n:03} | {title} | {kind}: {data.replace('|', '/')} |")
    write_schema(ROOT/"documentation/DATABASE_ERD.md")
    deck.save(OUTPUT)
    (ROOT/"presentation/notes/PRESENTER_NOTES.md").write_text("# Day 02 speaker notes\n\n"+"\n".join(notes),encoding="utf8")
    (ROOT/"presentation/SLIDE_MANIFEST.md").write_text("\n".join(manifest)+"\n",encoding="utf8")

if __name__=="__main__":
    main()
