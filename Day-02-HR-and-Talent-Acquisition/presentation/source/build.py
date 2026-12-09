"""Generate the editable Day 02 deck. Evidence is captured before this build."""
from pathlib import Path
from PIL import Image
from pptx import Presentation
from pptx.chart.data import CategoryChartData
from pptx.dml.color import RGBColor
from pptx.enum.chart import XL_CHART_TYPE
from pptx.enum.shapes import MSO_SHAPE
from pptx.util import Inches, Pt

ROOT=Path(__file__).resolve().parents[2]
SLIDES=ROOT/"presentation/source/slides.txt"
OUTPUT=ROOT/"presentation/output/Day_02_TalentMatch_AI.pptx"
DARK="191D20"; IVORY="F5F0E6"; COPPER="B77950"; LIME="C3DD78"; PAPER="FFFBF3"; LINE="DDD2C3"

def colour(hex_value): return RGBColor.from_string(hex_value)

def box(slide,x,y,w,h,value,size=18,ink=DARK,font="Arial",bold=False):
    text=slide.shapes.add_textbox(Inches(x),Inches(y),Inches(w),Inches(h)).text_frame
    text.clear(); text.word_wrap=True
    text.margin_left=Inches(.02); text.margin_right=Inches(.02)
    p=text.paragraphs[0]; p.text=value
    p.font.name=font; p.font.size=Pt(size); p.font.bold=bold; p.font.color.rgb=colour(ink)

def rectangle(slide,x,y,w,h,fill):
    shape=slide.shapes.add_shape(MSO_SHAPE.RECTANGLE,Inches(x),Inches(y),Inches(w),Inches(h))
    shape.fill.solid(); shape.fill.fore_color.rgb=colour(fill); shape.line.fill.background()

def picture(slide,file,x,y,w,h):
    with Image.open(file) as im: iw,ih=im.size
    width=min(w,h*iw/ih); height=width*ih/iw
    return slide.shapes.add_picture(str(file),Inches(x+(w-width)/2),Inches(y+(h-height)/2),Inches(width),Inches(height))

def flow(slide, steps):
    width=11.7/len(steps)
    for n, step in enumerate(steps):
        x=.83+n*width
        rectangle(slide,x,3.08,width-.26,.04,COPPER)
        box(slide,x,3.26,width-.28,.34,f"{n+1:02}",14,"854C2C",bold=True)
        box(slide,x,3.83,width-.28,1.25,step,20,DARK,bold=True)
        if n<len(steps)-1: box(slide,x+width-.28,4.06,.3,.35,"→",12,"854C2C")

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
    diagram.value_axis.minimum_scale=45
    diagram.value_axis.maximum_scale=65
    box(slide,9.15,3.12,3.2,.55,"Historical error",21,"854C2C",bold=True)
    box(slide,9.15,3.88,3.2,1.71,
        f'Baseline MAE {values["mae"][0]:.2f}\nLinear trend MAE {values["mae"][1]:.2f}\nNext estimate {values["estimate"]:.2f} people',18)

def capture(slide,key):
    file=ROOT/"assets/images"/(key+".png")
    rectangle(slide,.82,2.94,11.72,3.6,PAPER)
    if file.is_file():
        picture(slide,file,.98,3.02,8.10 if key=="09-onboarding" else 11.39,3.16)
        box(slide,1.02,6.2,10,.23,"ACTUAL LOCAL BROWSER CAPTURE  /  SYNTHETIC RECORDS",9,"854C2C",bold=True)
    else:
        box(slide,1.02,4,11,1.4,"Browser evidence unavailable for this view.",22)

def movie(slide,name):
    path=ROOT/"assets/videos"/(name+".mp4")
    poster=path.with_suffix(".png")
    if not path.is_file() or not poster.is_file():
        box(slide,1,3.2,10,1.01,"Multimedia unavailable in this build.",23,DARK)
        return
    slide.shapes.add_movie(str(path), Inches(3.17), Inches(2.72), Inches(7.0), Inches(3.94),
                            poster_frame_image=str(poster), mime_type="video/mp4")
    for cond in slide._element.xpath(".//p:video/p:cMediaNode/p:cTn/p:stCondLst/p:cond"):
        cond.set("delay","0")
    for media in slide._element.xpath(".//p:video/p:cMediaNode"):
        media.set("vol","0")

def main():
    slides=[line.split("|",3) for line in SLIDES.read_text(encoding="utf-8-sig").splitlines() if line.strip()]
    assert len(slides)==50
    deck=Presentation(); deck.slide_width=Inches(13.333333); deck.slide_height=Inches(7.5)
    notes=[];manifest=["# Day 02 slide manifest","","| Slide | Title | Evidence or layout |","|---|---|---|"]
    for n,(title,caption,kind,data) in enumerate(slides,51):
        slide=deck.slides.add_slide(deck.slide_layouts[6])
        part=1 if n<=57 else 2 if n<=70 else 3 if n<=80 else 4 if n<=95 else 5
        dark=n in (51,58,71,80)
        slide.background.fill.solid();slide.background.fill.fore_color.rgb=colour(DARK if dark else IVORY)
        ink=IVORY if dark else DARK; accent=LIME if dark else "854C2C"
        rectangle(slide,.76,.44,.27,.055,accent)
        box(slide,1.12,.28,11,.33,f"DAY 02  /  PART {part}  /  HUMAN RESOURCES AND TALENT ACQUISITION",11,accent,bold=True)
        box(slide,.78,.8,11.7,1.12,title,36 if len(title)<50 else 30,ink,"Georgia")
        box(slide,.8,1.98,11.63,.66,caption,17,ink)
        if kind=="flow":
            flow(slide,data.split(" > "))
        elif kind=="compare":
            comparison(slide,data.split("|"))
        elif kind=="image":
            capture(slide,data)
        elif kind=="video":
            movie(slide,data)
        elif kind=="chart":
            chart(slide,data)
        if n in (59,68):
            gif=ROOT/"assets/gifs"/("resume-pipeline.gif" if n==59 else "onboarding-flow.gif")
            if gif.is_file(): picture(slide,gif,9.2 if n==68 else 4.96,3.75 if n==68 else 5.08,3.0,1.66)
        rectangle(slide,.77,6.86,11.81,.01,COPPER if dark else LINE)
        box(slide,.79,6.99,10,.25,"TALENTMATCH AI  /  INDUSTRIAL INTELLIGENCE",10,accent,bold=True)
        box(slide,11.65,6.99,.9,.25,f"{n:03} / 250",10,ink,bold=True)
        body=f"Main point: {caption}\nEvidence: {data}.\nAll records in this case are synthetic. Explain the human review boundary and the limitation stated on the slide."
        slide.notes_slide.notes_text_frame.text=body
        notes.append(f"## {n:03}. {title}\n\n{body}\n")
        manifest.append(f"| {n:03} | {title} | {kind}: {data.replace('|', '/')} |")
    deck.save(OUTPUT)
    (ROOT/"presentation/notes/PRESENTER_NOTES.md").write_text("# Day 02 speaker notes\n\n"+"\n".join(notes),encoding="utf8")
    (ROOT/"presentation/SLIDE_MANIFEST.md").write_text("\n".join(manifest)+"\n",encoding="utf8")

if __name__=="__main__":
    main()
