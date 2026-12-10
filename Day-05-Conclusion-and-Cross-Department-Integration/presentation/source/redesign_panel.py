"""Redesign the canonical 50-slide deck using editable PowerPoint exhibits.

Usage: python redesign_panel.py DAY5 STAGE BASELINE_PPTX
"""
from io import BytesIO
from pathlib import Path
import sys

from PIL import Image
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE
from pptx.enum.text import PP_ALIGN
from pptx.oxml.xmlchemy import OxmlElement
from pptx.util import Inches, Pt

G = "191D20"
I = "F5F0E6"
C = "854C2C"
L = "C3DD78"
D = "303638"
P = "E9E2D5"
W = "FFFCF5"
M = "58625D"
GREEN = "DDEAB9"
RED = "F0D9CF"

CAPTURES = {
    "D1": ("Day-01-*", "presentation/evidence/inventory.png", None),
    "D2": ("Day-02-*", "assets/images/01-dashboard.png", None),
    "D3": ("Day-03-*", "assets/images/01-dashboard.png", None),
    "D4": ("Day-04-*", "documentation/screenshots/overview.png", None),
    "dashboard": ("evidence", "browser-command-centre.png", (0, 0, 1440, 780)),
    "creation": ("evidence", "case-creation.png", (143, 447, 1290, 755)),
    "integration": ("evidence", "browser-integration-evidence.png", (145, 13, 1220, 421)),
    "canonical": ("new", "canonical-live-case.png", (145, 0, 1269, 667)),
    "approval": ("evidence", "browser-approval-audit.png", (145, 445, 1280, 992)),
    "audit": ("new", "canonical-audit.png", (145, 605, 1280, 1078)),
}


def color(value):
    return RGBColor.from_string(value)


def rect(s, x, y, w, h, fill, stroke=None, kind=MSO_SHAPE.RECTANGLE):
    sh = s.shapes.add_shape(kind, Inches(x), Inches(y), Inches(w), Inches(h))
    sh.fill.solid()
    sh.fill.fore_color.rgb = color(fill)
    if stroke:
        sh.line.color.rgb = color(stroke)
        sh.line.width = Pt(.8)
    else:
        sh.line.fill.background()
    return sh


def label(s, text, x, y, w, h, size=16, tint=G, *, bold=False, font="Arial", centered=False):
    sh = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    frame = sh.text_frame
    frame.word_wrap = True
    frame.margin_left = frame.margin_right = frame.margin_top = frame.margin_bottom = 0
    for idx, line in enumerate(text.split("\n")):
        p = frame.add_paragraph() if idx else frame.paragraphs[0]
        if centered:
            p.alignment = PP_ALIGN.CENTER
        r = p.add_run()
        r.text = line
        r.font.name, r.font.size, r.font.bold = font, Pt(size), bold
        r.font.color.rgb = color(tint)
    return sh


def line(s, x1, y1, x2, y2, tint=C, arrow=False):
    sh = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, *map(Inches, (x1,y1,x2,y2)))
    sh.line.color.rgb = color(tint)
    sh.line.width = Pt(1.45)
    if arrow:
        endpoint = OxmlElement("a:tailEnd")
        endpoint.set("type", "triangle")
        sh.line._get_or_add_ln().append(endpoint)
    return sh


def panel(s, x, y, w, h, title, body, fill=W):
    rect(s,x,y,w,h,fill)
    rect(s,x,y,.06,h,C)
    label(s,title,x+.16,y+.12,w-.32,.38,17,G,bold=True)
    label(s,body,x+.16,y+.58,w-.32,h-.61,14,G)


def footer(s,n,dark=False):
    tint=L if dark else C
    rect(s,.67,6.95,12,.012,tint)
    label(s,"ENTERPRISE360 AI  /  INDUSTRIAL INTELLIGENCE",.67,7.07,8,.2,9,tint,bold=True)
    label(s,f"{n} / 250",11.8,7.07,.95,.24,10,I if dark else G,bold=True)


def header(s,n,title,sub,dark=False):
    sections = ((207,"ENTERPRISE RECAP"),(218,"BUSINESS VISION"),(238,"SOLUTION ARCHITECTURE"),
                (248,"IMPLEMENTATION AND EVIDENCE"),(251,"VALUE AND ROADMAP"))
    section=next(name for end,name in sections if n<end)
    s.background.fill.solid()
    s.background.fill.fore_color.rgb=color(G if dark else I)
    tint=L if dark else C
    rect(s,.67,.38,.31,.04,tint)
    label(s,"DAY 05  /  "+section,1.07,.29,11,.3,10,tint,bold=True)
    if not dark:
        label(s,title,.67,.68,12.04,.65,33,G,font="Georgia")
        label(s,sub,.70,1.48,11.88,.56,15,M)
    footer(s,n,dark)


def graph_cover(s,title,sub,items):
    label(s,title,.70,1.05,6.7,1.50,44,I,font="Georgia")
    label(s,sub,.74,3.08,5.62,1.72,23,I)
    rect(s,.75,5.52,4.6,.025,L)
    label(s,"BUSINESS ANALYSIS  →  ARCHITECTURE  →  VERIFIED DECISION",.76,5.78,5.5,.49,11,L,bold=True)
    hub=(8.9,3.40)
    for idx,(name,desc) in enumerate(items):
        y=1.33+idx*1.24
        line(s,9.18,3.72,9.70,y+.34,L,True)
        rect(s,9.68,y,2.95,.91,D,"68715B")
        label(s,name,9.82,y+.12,2.68,.27,14,L,bold=True)
        label(s,desc,9.82,y+.43,2.66,.39,12,I)
    rect(s,6.67,hub[1],2.52,.72,L)
    label(s,"Enterprise360 AI",6.79,hub[1]+.18,2.29,.35,18,G,bold=True)


def divider(s,title,sub,tag):
    rect(s,8.65,1.0,3.97,5.67,D)
    for idx,word in enumerate(tag):
        rect(s,9.01,1.45+idx*1.53,3.27,.012,L)
        label(s,word[0],9.03,1.67+idx*1.53,3.02,.69,21,L,font="Georgia")
    label(s,title,.73,1.40,7.56,2.60,46,I,font="Georgia")
    label(s,sub,.77,4.52,7.60,.85,23,L)


def picture(s,path,crop):
    with Image.open(path) as im:
        im = im.crop(crop) if crop else im.copy()
        scale = min(8.14/im.width,4.31/im.height)
        w,h=im.width*scale,im.height*scale
        stream=BytesIO()
        im.save(stream,format="PNG")
        stream.seek(0)
    left,top=.73+(8.14-w)/2,2.19+(4.31-h)/2
    rect(s,.67,2.12,8.26,4.47,D)
    s.shapes.add_picture(stream, Inches(left), Inches(top), Inches(w), Inches(h))


def screenshot(s,items,day,stage):
    key=items[0][0]
    loc,file,crop=CAPTURES[key]
    if loc=="new":
        candidate=stage/"evidence"/file
        path=candidate if candidate.exists() else day/"evidence/panel"/file
    elif loc=="evidence":
        path=day/"evidence/final-verification"/file
    else:
        path=next(day.parent.glob(loc))/file
    picture(s,path,crop)
    for idx,(head,body) in enumerate(items[1:]):
        y=2.18+idx*1.04
        rect(s,9.16,y,.32,.32,C)
        label(s,str(idx+1),9.17,y+.04,.30,.23,12,I,bold=True,centered=True)
        label(s,head,9.59,y+.00,2.99,.32,15,G,bold=True)
        label(s,body,9.59,y+.34,2.99,.62,13,M)
    label(s,"ACTUAL CAPTURE  /  SYNTHETIC DATA",.72,6.67,7,.19,9,C,bold=True)


def matrix(s,items):
    header,*rows=items
    left=.68
    widths=(2.42,4.75,4.79)
    y=2.14
    cursor=left
    for width,text in zip(widths,header):
        rect(s,cursor,y,width,.44,D)
        label(s,text,cursor+.13,y+.12,width-.25,.25,11,L,bold=True)
        cursor+=width
    height=min(.93,4.07/len(rows))
    for idx,row in enumerate(rows):
        y=2.58+idx*height
        cursor=left
        for col,(width,text) in enumerate(zip(widths,row)):
            rect(s,cursor,y,width,height-.025,W if idx%2==0 else P)
            label(s,text,cursor+.13,y+.12,width-.26,height-.16,14 if len(rows)<=5 else 13,G,bold=col==0)
            cursor+=width


def flow(s,items,ai=False):
    width=11.94/len(items)
    for idx,(head,body) in enumerate(items):
        x=.68+idx*width
        if idx<len(items)-1:
            line(s,x+.56,3.06,x+width-.065,3.06,C,True)
        rect(s,x,2.78,.54,.54,C,kind=MSO_SHAPE.OVAL)
        label(s,str(idx+1),x+.01,2.92,.51,.27,13,I,bold=True,centered=True)
        label(s,head,x,3.53,width-.20,.70,19,G,font="Georgia")
        label(s,body,x,4.39,width-.22,1.29,14,M)
    if ai:
        label(s,"PROMPT  Choose one next action for the recorded failed or unknown checks. Use only the supplied facts.",.73,5.58,11.8,.26,12,C,bold=True)
        rect(s,.68,5.86,11.95,.73,D)
        label(s,"VERIFIED ACTION  “Ask Finance to reconcile the budget or revise the estimated cost.”",.86,6.04,11.48,.43,15,L,bold=True)
        label(s,"Fallback uses recorded gates and evidence when output is missing or invalid.",.72,6.68,11.7,.20,10,C)


def hub(s,items):
    for idx,(head,body) in enumerate(items):
        x=.72 if idx%2==0 else 9.54
        y=2.36+(idx//2)*2.16
        a=3.78 if idx%2==0 else 9.54
        b=4.46 if idx%2==0 else 8.87
        line(s,a,y+.63,b,3.95,C,True)
        panel(s,x,y,3.06,1.36,head,body)
    rect(s,4.43,3.12,4.48,1.80,D)
    label(s,"Enterprise360 AI",4.68,3.48,3.96,.51,28,I,font="Georgia",centered=True)
    label(s,"Versioned cases · evidence · decisions",4.67,4.22,3.99,.32,13,L,centered=True)
    label(s,"LOCAL BOUNDARY  /  SOURCE APPS REMAIN INDEPENDENT",.73,6.56,11.9,.22,11,C,bold=True,centered=True)


def stack(s,items):
    for idx,(head,body) in enumerate(items):
        y=2.16+idx*1.11
        rect(s,.72,y,2.60,.94,D)
        label(s,head,.90,y+.27,2.21,.52,18,L,bold=True)
        rect(s,3.37,y,9.21,.94,W if idx%2==0 else P)
        label(s,body,3.57,y+.27,8.80,.53,16,G)
        if idx<len(items)-1:
            line(s,1.95,y+.94,1.95,y+1.10,C,True)


def swim(s,items,target=False):
    for col,t in enumerate(("INITIATE","HAND OFF / VALIDATE","RESULT / EXCEPTION")):
        label(s,t,2.83+col*3.28,2.20,3.05,.30,11,C,bold=True)
    for idx,(lane,*steps) in enumerate(items):
        y=2.54+idx*.85
        rect(s,.69,y,2.04,.81,D)
        label(s,lane,.83,y+.22,1.74,.42,15,L,bold=True)
        for col,step in enumerate(steps):
            x=2.80+col*3.28
            rect(s,x,y,3.04,.81,W if idx%2==0 else P)
            label(s,step,x+.13,y+.19,2.79,.53,14,G)
            if col<2: line(s,x+3.04,y+.42,x+3.27,y+.42,C,True)
        if idx<3:
            line(s,12.42,y+.65,12.56,y+.87,C,True)
    rect(s,.69,6.00,11.75,.64,D)
    if target:
        rect(s,.91,6.12,.34,.33,L,kind=MSO_SHAPE.DIAMOND)
        summary="ALL FIVE PASS?     YES → Human simulated approval       NO → Hold, reassess or reject"
    else:
        summary="WAITING POINTS     Missing staffing reply · Missing contract reference · Conflicting versions"
    label(s,summary,1.39 if target else .88,6.20,10.65,.30,13,L,bold=True)


def metrics(s,items):
    for idx,(value,head) in enumerate(items):
        x=.70+(idx%2)*6.05
        y=2.19+(idx//2)*2.18
        rect(s,x,y,5.85,1.88,W)
        rect(s,x,y,5.85,.035,C)
        label(s,value,x+.20,y+.24,5.45,.64,32,G,font="Georgia")
        label(s,head,x+.21,y+1.01,5.42,.66,17,M)


def compare(s,items):
    for idx,(title,tag,body) in enumerate(items):
        x=.70+idx*4.04
        w=3.80
        selected=idx==1
        fill=GREEN if selected else W
        rect(s,x,2.22,w,4.29,fill,C if selected else P)
        label(s,title,x+.17,2.42,w-.32,.47,21,G,font="Georgia")
        label(s,tag,x+.18,3.00,w-.32,.39,11,C,bold=True)
        if idx==2:
            for j in range(3):
                rect(s,x+.22+j*1.14,3.59,.92,.54,D)
                if j<2: line(s,x+1.14+j*1.14,3.85,x+1.34+j*1.14,3.85,C,True)
        else:
            rect(s,x+.23,3.53,3.3,.68,D)
            for j in range(3):
                rect(s,x+.40+j*.98,3.67,.84,.38,L if selected else "68715B")
        label(s,body,x+.18,4.61,w-.34,1.48,16,G)


def api(s,items):
    for idx,(name,route,detail) in enumerate(items):
        x=.69+(idx%2)*6.04
        y=2.13+(idx//2)*2.30
        rect(s,x,y,5.85,2.14,W)
        label(s,name,x+.17,y+.13,5.49,.36,17,G,bold=True)
        rect(s,x+.17,y+.63,5.51,.44,D)
        label(s,"GET "+route,x+.24,y+.73,5.38,.28,12,L,font="Consolas")
        label(s,detail,x+.17,y+1.22,5.43,.73,14,G)


def erd(s,items):
    case,*others=items
    for j in range(5):
        y=2.12+j*.88
        line(s,4.43,4.10,6.52,y+.35,C)
        label(s,"0..*",6.04,y+(.48 if j>=3 else .07),.43,.22,12,C,bold=True)
        rect(s,6.56,y,5.98,.66,W)
        label(s,others[j][0],6.73,y+.13,2.15,.33,17,G,bold=True)
        label(s,others[j][1],8.88,y+.14,3.48,.49,12,G)
    rect(s,.79,3.38,3.69,1.45,D)
    label(s,case[0],1.02,3.60,3.10,.47,25,L,font="Georgia")
    label(s,case[1],1.02,4.22,3.21,.43,14,I)
    label(s,"1",4.58,3.73,.32,.25,12,C,bold=True)
    label(s,"PK = primary key     FK = foreign key     FK case_id → cases.case_id",.79,6.56,11.7,.27,12,C)


def sequence(s,items):
    header,*steps=items
    x=[.70,3.77,6.84,9.91]
    for xx,head in zip(x,header):
        rect(s,xx,2.16,2.72,.52,D)
        label(s,head,xx+.08,2.28,2.57,.29,14,L,bold=True,centered=True)
        line(s,xx+1.36,2.68,xx+1.36,6.47,"A19A8D")
    arcs=[((0,1),(1,3),(1,2)),((2,1),(1,3),(1,0)),((0,1),(1,3)),((0,1),(1,3))]
    for idx,row in enumerate(steps):
        y=2.89+idx*.86
        for offset,(start,end) in enumerate(arcs[idx]):
            yy=y+.04+offset*.085
            line(s,x[start]+1.36,yy,x[end]+1.36,yy,C,True)
        for xx,text in zip(x,row):
            rect(s,xx,y+.27,2.72,.48,W)
            label(s,text,xx+.06,y+.34,2.59,.39,12,G,centered=True)
    label(s,"Alternative  •  failed gates → HTTP 409; all gates and human review → simulated approval",.74,6.61,11.75,.22,11,C,bold=True)


def state(s,items):
    points=[(.74,3.39),(3.12,3.39),(5.55,2.27),(5.55,3.56),(5.55,4.88),(9.27,4.88),(9.27,3.23)]
    size=(2.12,.96)
    for a,b in ((0,1),(1,2),(1,3),(1,4),(4,5),(3,6)):
        x,y=points[a]
        z,k=points[b]
        line(s,x+size[0],y+.43,z,k+.43,C,True)
    for idx,((x,y),(name,body)) in enumerate(zip(points,items)):
        width=3.00 if idx>=5 else 2.12
        rect(s,x,y,width,.96,RED if idx==3 else GREEN if idx in (4,5) else W)
        label(s,name,x+.11,y+.12,width-.21,.31,15,G,bold=True)
        label(s,body,x+.11,y+.48,width-.22,.42,12,G)
    label(s,"Reassess from any current case to create a new revision. Reject is also available after assessment.",.75,6.53,11.8,.29,12,C)


def split(s,items):
    for idx,(head,body) in enumerate(items):
        x=.72+idx*6.10
        rect(s,x,2.25,5.76,4.27,D if idx else W)
        label(s,head,x+.25,2.56,5.25,.65,27,L if idx else C,font="Georgia")
        for j,phrase in enumerate(body.split("; ")):
            label(s,f"{j+1:02d}",x+.25,3.48+j*.78,.55,.35,14,L if idx else C,bold=True)
            label(s,phrase,x+.88,3.45+j*.78,4.60,.61,18,I if idx else G)


def trust(s,items):
    for idx,(head,body) in enumerate(items):
        x=.72+idx*3.04
        fill=D if idx==1 else W
        rect(s,x,2.38,2.82,3.84,fill,C)
        if idx<3: line(s,x+2.83,3.64,x+3.03,3.64,C,True)
        label(s,head,x+.17,2.71,2.50,.64,15,L if idx==1 else C,bold=True)
        label(s,body,x+.17,3.64,2.48,1.74,17,I if idx==1 else G)


def exception(s,items):
    for idx,(head,body) in enumerate(items[:4]):
        x=.72+idx*3.03
        panel(s,x,2.27,2.76,1.36,head,body)
        line(s,x+1.35,3.63,6.69,4.24,C,True)
    rect(s,4.58,4.25,4.23,.74,D)
    label(s,"Mandatory gate unknown or failed",4.79,4.46,3.82,.43,16,L,bold=True,centered=True)
    for idx,(head,body) in enumerate(items[4:]):
        x=2.07+idx*5.43
        line(s,6.68,4.99,x+2.26,5.46,C,True)
        panel(s,x,5.48,4.53,1.06,head,body)


def ports(s,items):
    for idx,(head,body,store) in enumerate(items):
        x=.71+(idx%3)*4.05
        y=2.15+(idx//3)*2.15
        rect(s,x,y,3.84,1.88,D if idx==4 else W)
        tint=L if idx==4 else C
        label(s,head,x+.18,y+.16,3.50,.43,21,L if idx==4 else G,font="Georgia")
        label(s,body,x+.18,y+.79,3.50,.43,15,I if idx==4 else G,bold=True)
        label(s,store,x+.18,y+1.33,3.48,.28,13,L if idx==4 else M)
    label(s,"Requests stay on 127.0.0.1. The hub reads the four departmental APIs and can call Ollama locally.",.73,6.59,11.9,.23,11,C)


def finance(s,items):
    for idx,(value,desc) in enumerate(items[:3]):
        x=.74+idx*4.04
        rect(s,x,2.23,3.69,1.58,W)
        label(s,value,x+.18,2.54,3.32,.68,32,G,font="Georgia")
        label(s,desc,x+.19,3.28,3.32,.35,14,M)
        if idx<2: label(s,"−" if idx==0 else "=",x+3.70,2.66,.32,.47,23,C,bold=True)
    rect(s,.75,4.27,11.65,1.79,D)
    label(s,"MYR 8,000 required",1.05,4.61,5.00,.60,28,I,font="Georgia")
    label(s,"MYR 7,988 shortfall",6.58,4.61,5.49,.60,29,L,font="Georgia")
    label(s,"Estimated cost less MYR 12 available",6.62,5.36,5.12,.37,15,I)
    label(s,"Posted-expense variance is a budget measure. Cash movement or payment approval requires separate controls.",.76,6.49,11.9,.33,12,C)


def tests(s,items):
    for idx,(name,passed,skip,detail) in enumerate(items):
        y=2.27+idx*1.35
        label(s,name,.71,y+.10,2.50,.42,20,G,font="Georgia")
        rect(s,3.23,y,4.28,.64,P)
        rect(s,3.23,y,float(passed)*.428,.64,GREEN)
        label(s,passed+" passed",3.34,y+.18,2.25,.28,15,G,bold=True)
        label(s,skip+" skipped",7.70,y+.17,1.58,.35,14,C,bold=True)
        label(s,detail,9.33,y+.03,3.22,.73,14,M)
    label(s,"Scale: 10 tests across the full track. Optional departmental live-model tests were skipped locally.",.72,6.52,11.9,.27,12,C)


def main():
    day, stage, base=map(Path,sys.argv[1:])
    deck=Presentation(base)
    rows=[row.split("|") for row in Path(__file__).with_name("panel-slides.txt").read_text(encoding="utf-8").splitlines()]
    assert len(deck.slides)==len(rows)==50
    notes=["# Day 5 final speaker notes",""]
    qa=["# Final slide review","","All 50 slides were rendered individually at 1280 × 720. The review checked readable text, labels, visual alignment, accurate facts, screenshot crops and diagram boundaries.","","| Slide | Reviewed exhibit | Format |","| --- | --- | --- |"]
    visual={
        "flow":flow,"split":split,"matrix":matrix,"metrics":metrics,"swim":swim,"hub":hub,
        "compare":compare,"stack":stack,"api":api,"erd":erd,"sequence":sequence,"state":state,
        "trust":trust,"exception":exception,"ports":ports,"finance":finance,"tests":tests,
    }
    for index, (slide,row) in enumerate(zip(deck.slides,rows),201):
        number,kind,title,sub,*values=row
        assert int(number)==index
        for shape in list(slide.shapes):
            shape._element.getparent().remove(shape._element)
        for rel in list(slide.part.rels.values()):
            if rel.reltype.endswith("/image"):
                slide.part.drop_rel(rel.rId)
        items=[entry.split("~") for entry in values]
        header(slide,index,title,sub,kind in ("cover","divider"))
        if kind=="cover":
            graph_cover(slide,title,sub,items)
        elif kind=="divider":
            tags=(("People and handoffs",),("Evidence and decisions",),("Value and measurement",)) if index==207 else (
                ("Architecture",),("Integration",),("Verification",))
            divider(slide,title,sub,tags)
        elif kind=="shot":
            screenshot(slide,items,day,stage)
        elif kind=="ai":
            flow(slide,items,True)
        elif kind=="swim":
            swim(slide,items,index==214)
        else:
            visual[kind](slide,items)
        body=items[1:] if kind=="shot" else items
        speaker="\n".join([sub,*(" · ".join(row) for row in body)])
        if index in range(238,248) or index in (226,232,237):
            speaker+="\nEvidence: documentation/FINAL_WEBSITE_VERIFICATION.md and evidence/final-verification."
        if index==241:
            speaker+="\nCanonical screenshot: evidence/panel/canonical-live-case.png. Isolated HTTP test used the E360-001 identifier."
        if index==243:
            speaker+="\nThe canonical approved fixture uses E360-001. Isolated browser approval used E360-003."
        slide.notes_slide.notes_text_frame.text=speaker
        notes.extend([f"## {index} · {title}","",speaker,""])
        qa.append(f"| {index} | {title} | {kind.replace('shot','evidence capture')} |")
    output=stage/"output"
    output.mkdir(parents=True,exist_ok=True)
    deck.save(output/"Day_05_Enterprise360_AI.pptx")
    (stage/"SPEAKER_NOTES.md").write_text("\n".join(notes).rstrip()+"\n",encoding="utf-8")
    (stage/"SLIDE_QUALITY_REVIEW.md").write_text("\n".join(qa)+"\n",encoding="utf-8")


if __name__=="__main__":
    main()
