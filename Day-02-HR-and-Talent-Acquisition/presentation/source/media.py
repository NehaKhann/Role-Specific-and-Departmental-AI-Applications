"""Create silent offline motion graphics and browser-capture sequences."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps
import os
import subprocess

ROOT=Path(__file__).resolve().parents[2]
SIZE=(960,540)
FPS=12
DARK="#191d20"; IVORY="#f5f0e6"; LIME="#c3dd78"; COPPER="#b77950"
FONTS=Path(os.environ.get("WINDIR", "C:/Windows"))/"Fonts"
HEAD=ImageFont.truetype(str(FONTS/"georgia.ttf"),42)
SMALL=ImageFont.truetype(str(FONTS/"arial.ttf"),22)
LABEL=ImageFont.truetype(str(FONTS/"arialbd.ttf"),15)

def illustration(draw, progress, calm=False):
    for i in range(5):
        x=610+i*48; y=340-i*15 if calm else 240+(i%3)*48
        draw.rounded_rectangle((x,y,x+68,y+91),radius=5,fill=IVORY,outline=COPPER,width=2)
        for j in range(3): draw.line((x+10,y+18+11*j,x+54,y+18+11*j),fill=COPPER,width=2)
    x=591+int(14*progress)
    draw.ellipse((x-28,173,x+28,229),fill="#d5a37c")
    draw.rounded_rectangle((x-46,230,x+46,330),radius=24,fill=LIME if calm else COPPER)
    draw.arc((x-10,198,x+10,214),0 if calm else 180,180 if calm else 360,fill=DARK,width=2)
    draw.rounded_rectangle((555,321,904,344),radius=4,fill="#755844")

def frame(title, caption, image, progress, calm):
    canvas=Image.new("RGB",SIZE,DARK)
    d=ImageDraw.Draw(canvas)
    d.text((42,29),"TALENTMATCH AI  /  HUMAN RESOURCES",font=LABEL,fill=LIME)
    d.line((42,57,918,57),fill=COPPER,width=2)
    if image:
        fitted=ImageOps.contain(image,(844,351))
        canvas.paste(fitted,((960-fitted.width)//2,75+(351-fitted.height)//2))
        d.text((42,437),title,font=SMALL,fill=IVORY)
        d.text((42,474),caption,font=LABEL,fill=LIME)
    else:
        illustration(d,progress,calm)
        d.multiline_text((42,160),title,font=HEAD,fill=IVORY,spacing=12)
        d.multiline_text((44,320),caption,font=SMALL,fill=LIME,spacing=6)
    d.rectangle((42,523,42+int(876*progress),527),fill=COPPER)
    return canvas

def video(name, scenes):
    output=ROOT/"assets/videos"/(name+".mp4")
    ffmpeg=os.environ["TALENT_FFMPEG"]
    args=[ffmpeg,"-hide_banner","-loglevel","error","-y","-f","image2pipe","-vcodec","mjpeg",
          "-r",str(FPS),"-i","pipe:0","-an","-c:v","libx264","-preset","fast","-crf","20","-pix_fmt","yuv420p","-movflags","+faststart",str(output)]
    total=sum(scene[0] for scene in scenes)*FPS
    with subprocess.Popen(args,stdin=subprocess.PIPE) as process:
        elapsed=0
        for seconds,title,caption,asset,calm in scenes:
            image=None
            if asset:
                with Image.open(ROOT/"assets/images"/(asset+".png")) as source: image=source.convert("RGB")
            recorded=sorted((ROOT/"recording-frames"/(asset or "missing")).glob("*.jpg"))
            segment=[]
            for source in recorded:
                with Image.open(source) as shot:
                    segment.append(shot.convert("RGB"))
            for step in range(seconds*FPS):
                shown=segment[min(len(segment)-1,step*len(segment)//(seconds*FPS))] if segment else image
                rendered=frame(title,caption,shown,elapsed/(total-1),calm)
                if elapsed==0: rendered.save(output.with_suffix(".png"))
                from io import BytesIO
                buffer=BytesIO()
                rendered.save(buffer,format="JPEG",quality=88)
                process.stdin.write(buffer.getvalue())
                elapsed+=1
        process.stdin.close()
        if process.wait():
            raise RuntimeError("Encoding failed: "+name)
    print(f"{name}: {total/FPS:.0f}s, no audio")

def gif(name, scenes):
    frames=[frame(title,caption,None,i/(len(scenes)-1),i==len(scenes)-1).resize((480,270)) for i,(title,caption) in enumerate(scenes)]
    frames[0].save(ROOT/"assets/gifs"/(name+".gif"),save_all=True,append_images=frames[1:],duration=1350,loop=0)

if __name__=="__main__":
    video("opening",[
      (6,"A busy HR office","Applications arrive across channels.",None,False),
      (6,"Work awaits a decision","Manual checks and onboarding hand-offs stack up.",None,False),
      (6,"A shared workflow","Record evidence and assign a human reviewer.",None,True),
      (6,"Day 02\nTalentMatch AI","Human Resources and Talent Acquisition",None,True)])
    video("product",[
      (5,"Work keeps piling up","Illustrative synthetic HR scenario.",None,False),
      (4,"TalentMatch AI","A local, connected HR workspace.","01-dashboard",True),
      (4,"Draft a vacancy","Actual editable local draft.","16-local-draft",True),
      (4,"Submit a synthetic résumé","Actual candidate portal with document upload.","04-portal",True),
      (4,"Review evidence","Actual skills and semantic passage comparison.","06-skills",True),
      (4,"Record a human review","Actual applicant tracking record.","05-applications",True),
      (4,"Schedule an interview","Actual interview workflow.","07-interviews",True),
      (4,"Onboard after approval","Actual assigned tasks and simulated reminders.","09-onboarding",True),
      (4,"Plan development","Actual skills gap evidence.","13-learning",True),
      (4,"Monitor the workforce","Actual staffing evaluation and audit view.","02-planning",True),
      (4,"Ask a policy question","Actual source-grounded response.","15-assistant",True),
      (5,"More visible decisions","Illustrative workflow outcome, not measured savings.",None,True)])
    gif("resume-pipeline",[("Extract","Read synthetic PDF or text."),("Compare","Check skills and related passages."),("Review","A person confirms relevant evidence.")])
    gif("onboarding-flow",[("Approve","A human reviews the synthetic offer."),("Assign","Create the employee and tasks."),("Complete","Track deadlines, ownership and progress.")])
