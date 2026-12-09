"""Refine a generated portfolio deck in place structurally, preserving its media.

Usage: python refine_reference.py INPUT.pptx COPY.json OUTPUT.pptx [DAY1_EVIDENCE_DIR]
Use the pre-refinement output of the existing departmental generator.
Requires python-pptx and Pillow.
"""
from io import BytesIO
import json
from pathlib import Path
import sys

from PIL import Image
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.util import Inches, Pt


def put(shape,value,minimum_height=None):
    paragraph=shape.text_frame.paragraphs[0]
    run=paragraph.runs[0]
    old_size=run.font.size.pt if run.font.size else 16
    font=old_size if shape.top < Inches(1.9) else min(old_size, 15 if len(value)>120 else 17)
    if shape.width < Inches(4) and len(value)>70:
        font=min(font, 13)
    run.text=value.replace("\n","\v")
    run.font.size=Pt(font)
    for other in paragraph.runs[1:]:
        other.text=""
    for other in shape.text_frame.paragraphs[1:]:
        element=other._p
        element.getparent().remove(element)
    shape.text_frame.word_wrap=True
    if minimum_height:
        shape.height=max(shape.height, Inches(minimum_height))


def caption(slide,text,x,y,w,h,size=14,color="191D20"):
    box=slide.shapes.add_textbox(*map(Inches,(x,y,w,h)))
    tf=box.text_frame
    tf.word_wrap=True
    tf.margin_left=tf.margin_right=tf.margin_top=tf.margin_bottom=0
    for i,line in enumerate(text.split("\n")):
        para=tf.add_paragraph() if i else tf.paragraphs[0]
        run=para.add_run()
        run.text=line
        run.font.name="Arial"
        run.font.size=Pt(size)
        run.font.color.rgb=RGBColor.from_string(color)
    return box


def crop(slide,image,bounds,x,y,w,h):
    cropped=image.crop(bounds)
    factor=min(w/cropped.width,h/cropped.height)
    buffer=BytesIO()
    cropped.save(buffer,format="PNG")
    buffer.seek(0)
    img_w,img_h=cropped.width*factor,cropped.height*factor
    slide.shapes.add_picture(buffer,Inches(x+(w-img_w)/2),Inches(y),Inches(img_w),Inches(img_h))


def n8n_workflow(slide,evidence):
    overview=slide.shapes[8]
    overview.left,overview.top,overview.width,overview.height=map(Inches,(3.59,2.76,6.15,1.93))
    for shape in list(slide.shapes)[9:17]:
        shape._element.getparent().remove(shape._element)
    stages=[
        ("1 · Inventory calculation","Compute trigger and target.",(112,109,174,166)),
        ("2 · Stock risk","Branch by low-stock flag.",(161,105,220,169)),
        ("3 · Local Ollama","Summarise verified facts.",(435,105,494,169)),
        ("4 · Approval form","Wait for the manager.",(539,104,601,169)),
        ("5 · Final report","Simulated order or no order.",(712,106,793,167)),
    ]
    with Image.open(evidence/"n8n_live_approval_workflow.png") as image:
        for i,(title,body,region) in enumerate(stages):
            x=.82+i*2.36
            crop(slide,image,region,x,4.79,2.18,1.04)
            caption(slide,title,x,5.9,2.18,.29,12,"854C2C")
            caption(slide,body,x,6.22,2.18,.36,11)


def day_one(slide,n,evidence):
    if n==23:
        n8n_workflow(slide,evidence)
    if n==15:
        caption(slide,"When triggered, draft the positive difference between target and on-hand (n8n) or inventory position (website).",1.02,6.46,11.25,.28,11,"854C2C")
    if n==30:
        put(slide.shapes[-1],"A third vehicle saves 4.88 km versus replacement and adds vehicle and staffing cost.",.65)
    if n==32:
        caption(slide,"Lagged demand + shifted rolling averages + calendar features.\nOne-day test predictions use available actuals. The seven-day forecast feeds predictions back into later days.",.85,2.84,7.3,.66,12)
        caption(slide,"Mean absolute error (MAE) averages misses. Root mean squared error (RMSE) gives larger misses more weight. Both are in units.",.85,6.13,7.25,.51,12,"854C2C")
    if n==33:
        caption(slide,"Correct: (37 + 10) ÷ 50. Precision: 10 ÷ 13 flags. Recall: 10 ÷ 10 anomalies. F1 is their harmonic mean. An alert cannot confirm failure or a failure date.",.85,6.03,7.25,.61,12,"854C2C")
    if n==43:
        caption(slide,"Score = 65 × (1 − OTIF) + 25 × min(reject rate ÷ 10%, 1) + 10 × clamp((mean days − 6) ÷ 6, 0, 1). Continuous ranking; no categorical threshold.",6.91,5.26,5.42,.64,11)
    if n==44:
        caption(slide,"Fallback checks candidate allocations and stop orders against capacity and shift constraints.",.95,5.37,5.4,.47,11,"854C2C")


def zoom_picture(image,x,y,max_width,max_height,fraction):
    with Image.open(BytesIO(image.image.blob)) as original:
        visible_height=original.height*fraction
        scale=min(max_width/original.width,max_height/visible_height)
        width,height=original.width*scale,visible_height*scale
    image.left=Inches(x+(max_width-width)/2)
    image.top=Inches(y)
    image.width=Inches(width)
    image.height=Inches(height)
    image.crop_bottom=1-fraction


HR_ACTIONS = [
    "HR lead · Open the queue with the largest backlog.",
    "Workforce planner · Compare errors before opening a staffing request.",
    "Recruiter · Save the reviewed description before opening applications.",
    "Applicant · Check the stored submission after uploading a text PDF.",
    "Recruiter · Verify evidence before moving the record to interview.",
    "Recruiter · Read the matched passage before saving the review.",
    "Recruiter · Record completion or cancellation before the next step.",
    "Hiring manager · Review the completed interview before approving an offer.",
    "Task owner · Open overdue tasks and update completion.",
    "HR administrator · Verify the accepted offer and confirm employee skills.",
    "Manager · Check the dates and save a leave decision.",
    "Manager · Agree a development goal and record follow-up.",
    "Development lead · Check the gap and assign a suitable course.",
    "HR analyst · Trace a workforce count to its underlying records.",
    "Employee · Open the cited policy before acting on a model answer.",
]


def day_two(slide,n):
    if n==62:
        caption(slide,"If no policy supports the question, abstain and refer the employee to HR.",.98,6.2,8.28,.35,12,"854C2C")
    if n==70:
        caption(slide,"Similarity is advisory. There is no automatic rejection or personality inference. Real deployment needs privacy, fairness and employment-law review.",.87,6.12,11.6,.55,13,"854C2C")
    if 81<=n<=95:
        caption(slide,HR_ACTIONS[n-81],9.15,5.87,3.12,.61,12,"854C2C")
        image=slide.shapes[5]
        if n in {81,82,86,89,93,95}:
            zoom_picture(image,1.02,3.15,7.86,3.19,.76)


def day_three(slide,n):
    if n in {135,137,140,142,146,148}:
        picture=next(shape for shape in slide.shapes if hasattr(shape,"image"))
        zoom_picture(picture,.98,3.17,5.95,3.06,.79)


def apply(source,config,target,evidence=None):
    deck=Presentation(source)
    offset=0
    # The folio is not always the final object on the first slide.
    for shape in deck.slides[0].shapes:
        if shape.has_text_frame and shape.text in {"001 / 250","051 / 250","101 / 250","01 / 50"}:
            offset=int(shape.text.split("/")[0])-1
            break
    changes=json.loads(config.read_text(encoding="utf8"))
    for index,slide in enumerate(deck.slides,1):
        n=index+offset
        edits=changes.get(str(n),{})
        for shape_id,value in edits.items():
            put(slide.shapes[int(shape_id)],value,.78 if len(value)>125 else None)
        if offset==0:
            day_one(slide,n,evidence)
        elif offset==50:
            day_two(slide,n)
        elif offset==100:
            day_three(slide,n)
        notes=slide.notes_slide.notes_text_frame
        if edits:
            notes.add_paragraph().text="Reference refinement. "+next(iter(edits.values()))
    assert len(deck.slides)==50
    deck.save(target)


if __name__=="__main__":
    apply(*map(Path,sys.argv[1:]))
