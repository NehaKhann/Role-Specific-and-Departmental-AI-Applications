"""Compose original scored films and teaching animations from local evidence."""
from io import BytesIO
from pathlib import Path
from tempfile import TemporaryDirectory
import math
import os
import subprocess
import wave

import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parents[2]
SIZE = 1920, 1080
FPS = 24
DARK, IVORY, LIME, COPPER = "#191d20", "#f5f0e6", "#c3dd78", "#b77950"
FONTS = Path(os.environ.get("WINDIR", "C:/Windows")) / "Fonts"
TITLE = ImageFont.truetype(str(FONTS / "georgia.ttf"), 68)
BODY = ImageFont.truetype(str(FONTS / "arial.ttf"), 40)
LABEL = ImageFont.truetype(str(FONTS / "arialbd.ttf"), 28)
VIDEOS = ROOT / "assets/videos"
STILLS = ROOT / "assets/images"
RECORDINGS = ROOT / "recording-frames"

OPENING = [
    (7, "Recruitment under pressure", "Applications arrive faster than teams can review them.", "industry-office"),
    (7, "Manual screening creates queues", "People cross-check evidence and coordinate interviews across disconnected records.", "industry-paper"),
    (10, "Artificial intelligence in HR", "Extract evidence, draft communications and identify development needs. People decide.", "industry-team"),
]
PRODUCT = [
    (8, "Every decision needs attention", "Illustrated scenario   /   Recruitment and onboarding overlap.", "pressure"),
    (7, "TalentMatch AI", "A single workspace for recruitment and workforce decisions.", "01-dashboard"),
    (7, "Draft a job description", "Start with a local model draft and edit the final text.", "16-local-draft"),
    (7, "Read a synthetic resume", "Submit a document and extract readable text.", "04-portal"),
    (7, "Review matching evidence", "Compare direct matches and semantically related passages.", "06-skills"),
    (7, "Record the recruiter review", "A person records the evidence and advances the application.", "05-applications"),
    (7, "Schedule an interview", "Track the appointment and the human decision.", "07-interviews"),
    (7, "Assign onboarding work", "Generate due dates and simulated reminders after offer approval.", "09-onboarding"),
    (7, "Identify a training need", "Compare required skills with confirmed work evidence.", "13-learning"),
    (7, "Plan future staffing", "Compare the trend model with a historical baseline.", "02-planning"),
    (7, "Ask an HR policy question", "Read the local answer alongside its retrieved citations.", "15-assistant"),
    (12, "TalentMatch AI", "Intelligent human resources and workforce management.", "calm"),
]

def score(path, scenes, documentary=False):
    """Original synthesized underscore with cues at each scene cut."""
    rate = 24000
    seconds = sum(scene[0] for scene in scenes)
    t = np.arange(seconds * rate, dtype=np.float64) / rate
    signal = np.zeros_like(t)
    chords = [(130.81,155.56,196.0), (103.83,130.81,155.56),
              (116.54,146.83,174.61), (98,123.47,146.83)]
    if documentary:
        chords=[(110,130.81,164.81),(87.31,130.81,174.61),(98,146.83,196)]
    start = 0
    for i, (length, _, _, _) in enumerate(scenes):
        section = slice(start * rate, (start + length) * rate)
        x = t[section] - start
        frequencies = chords[i % len(chords)] if i < len(scenes)-1 else (130.81,164.81,196.0)
        envelope = np.minimum(1,x*2) * np.minimum(1,(length-x)*2)
        pulse = np.exp(-(x % .5) * 6)
        texture = sum(np.sin(2*np.pi*f*x) + .14*np.sin(4*np.pi*f*x) for f in frequencies)
        bell = .085*np.sin(2*np.pi*frequencies[2]*4*x)*np.exp(-x*3)
        if documentary:
            swell=.68+.32*np.sin(np.pi*x/length)**2
            signal[section]=.074*texture*envelope*swell + .24*bell
        else:
            bass=.045*np.sin(2*np.pi*frequencies[0]*.5*x)*np.exp(-(x % .5)*5)
            signal[section]=.085*texture*envelope*(.63+.37*pulse)+bell+bass
        start += length
    fade = np.minimum(t*2, 1) * np.minimum((seconds-t)/1.5, 1)
    with wave.open(str(path), "wb") as out:
        out.setparams((1,2,rate,0,"NONE",""))
        out.writeframes((np.clip(signal*fade,-1,1)*32767).astype("<i2").tobytes())

def scene_images(asset, office):
    if asset in office:
        return [office[asset]]
    files = sorted((RECORDINGS / asset).glob("*.jpg"))
    return [Image.open(f).convert("RGB") for f in files] or [Image.open(STILLS / (asset+".png")).convert("RGB")]

def documentary_frame(source,title,summary,phase,chapter):
    import textwrap
    width=round(source.width/(1+.14*phase))
    height=round(source.height/(1+.14*phase))
    x=max(0,round((source.width-width)*(.28+.44*phase)))
    y=max(0,(source.height-height)//2)
    photo=source.crop((x,y,x+width,y+height))
    canvas=Image.new("RGB",SIZE,"#18242c")
    canvas.paste(ImageOps.fit(photo,(1000,1080),centering=(.50,.39)),(920,0))
    d=ImageDraw.Draw(canvas)
    d.rectangle((75,86,215,94),fill="#7fc5bc")
    d.text((75,122),"HUMAN RESOURCES  /  INDUSTRY OVERVIEW",font=LABEL,fill="#a4ded7")
    d.multiline_text((72,295),textwrap.fill(title,23),font=TITLE,fill="#f1f6f7",spacing=16)
    d.multiline_text((78,625),textwrap.fill(summary,37),font=BODY,fill="#c1d4db",spacing=13)
    d.text((78,1002),"ILLUSTRATED INDUSTRY SCENE",font=LABEL,fill="#a4ded7")
    return canvas

def frame(source, title, summary, asset, phase, chapter):
    if asset.startswith("industry-"):
        return documentary_frame(source,title,summary,phase,chapter)
    canvas = Image.new("RGB", SIZE, DARK)
    ill = asset in ("pressure","calm")
    if ill:
        zoom = 1 + phase*.13
        width = int(source.width/zoom)
        height = int(source.height/zoom)
        left, top = (source.width-width)//2, (source.height-height)//2
        portrait = source.crop((left,top,left+width,top+height))
        canvas.paste(ImageOps.fit(portrait,(920,1080),centering=(.53,.35)), (1000,0))
    else:
        shown = ImageOps.contain(source, (1688,760), Image.Resampling.BICUBIC)
        canvas.paste(shown, ((1920-shown.width)//2, 94+(760-shown.height)//2))
    d = ImageDraw.Draw(canvas)
    d.text((64,35),"TALENTMATCH AI  /  HUMAN RESOURCES",font=LABEL,fill=LIME)
    d.line((64,78,950 if ill else 1856,78),fill=COPPER,width=3)
    if ill:
        import textwrap
        d.multiline_text((64,275),textwrap.fill(title, 22),font=TITLE,fill=IVORY,spacing=17)
        d.multiline_text((68,625),textwrap.fill(summary, 37),font=BODY,fill=LIME,spacing=12)
        d.text((68,980),"ILLUSTRATIVE SCENE",font=LABEL,fill=IVORY)
    else:
        d.text((112,875),title,font=TITLE,fill=IVORY)
        d.text((116,973),summary,font=BODY,fill=LIME)
    d.rectangle((66,1045,66+int((850 if ill else 1788)*chapter),1050),fill=COPPER)
    return canvas

def movie(name, scenes, office, silent=False):
    output=VIDEOS/(name+".mp4")
    frames=sum(x[0] for x in scenes)*FPS
    with TemporaryDirectory() as temp:
        args=[os.environ["TALENT_FFMPEG"],"-hide_banner","-loglevel","error","-y",
              "-f","image2pipe","-vcodec","mjpeg","-r",str(FPS),"-i","pipe:0"]
        if silent:
            args += ["-an"]
        else:
            music=Path(temp)/"original.wav"
            score(music,scenes,documentary=name=="opening")
            args += ["-i",str(music),"-c:a","aac","-b:a","128k"]
        args += ["-c:v","libx264","-preset","veryfast","-crf","23","-threads","3",
                 "-pix_fmt","yuv420p","-movflags","+faststart",str(output)]
        elapsed=0
        preceding=None
        with subprocess.Popen(args,stdin=subprocess.PIPE) as process:
            for length,title,caption,asset in scenes:
                sources=scene_images(asset,office)
                for i in range(length*FPS):
                    phase=i/(length*FPS-1)
                    frame_source=sources[min(len(sources)-1,int(phase*len(sources)))]
                    rendered=frame(frame_source,title,caption,asset,phase,elapsed/(frames-1))
                    if elapsed==0:
                        rendered.save(output.with_suffix(".png"))
                    if preceding is not None and i<12:
                        rendered=Image.blend(preceding,rendered,i/12)
                    if i==length*FPS-1:
                        preceding=rendered
                    buffer=BytesIO()
                    rendered.save(buffer,format="JPEG",quality=84)
                    process.stdin.write(buffer.getvalue())
                    elapsed+=1
            process.stdin.close()
            if process.wait():
                raise RuntimeError("Encoding failed: "+name)
    print(name, frames/FPS, "seconds", "silent" if silent else "original score")

GIFS = {
 "resume-pipeline": ("Extract document text","Find job-related evidence","Review before acting"),
 "onboarding-flow": ("Approve simulated offer","Assign tasks and due dates","Track completion"),
 "embedding-match": ("Embed a job requirement","Compare passage vectors","Check the source text"),
 "local-generation": ("Write a role brief","Draft with local Qwen","Edit before approval"),
 "policy-retrieval": ("Retrieve policy passages","Generate with context","Cite or abstain"),
 "workforce-holdout": ("Train on earlier periods","Predict the next holdout","Compare absolute errors"),
 "human-review": ("Read the extracted evidence","Document clarifications","Record a human review"),
 "training-gap": ("Set expected work skills","Compare confirmed skills","Agree a learning activity"),
 "recruitment-stages": ("Create a staffing plan","Review interviews and offers","Onboard after approval"),
}

def gif(name, steps):
    frames=[]
    title=ImageFont.truetype(str(FONTS/"georgia.ttf"),31)
    regular=ImageFont.truetype(str(FONTS/"arialbd.ttf"),16)
    for index,step in enumerate(steps):
        for tick in range(8):
            canvas=Image.new("RGB",(720,220),DARK)
            d=ImageDraw.Draw(canvas)
            d.text((26,23),"TALENTMATCH AI",font=regular,fill=LIME)
            d.text((26,84),step,font=title,fill=IVORY)
            for stage in range(3):
                x=26+stage*222
                d.rectangle((x,176,x+207,180),fill=COPPER if stage==index else "#515753")
                if stage==index:
                    d.rectangle((x,176,x+int(207*(tick+1)/8),181),fill=LIME)
            frames.append(canvas)
    frames[0].save(ROOT/"assets/gifs"/(name+".gif"),save_all=True,append_images=frames[1:],duration=160,loop=0)

if __name__=="__main__":
    import argparse
    cli=argparse.ArgumentParser()
    cli.add_argument("films",nargs="*",choices=("opening","product","ambient","gifs"))
    chosen=cli.parse_args().films
    office_image=Image.open(STILLS/"illustrative-hr-scenes.png").convert("RGB")
    w,h=office_image.size
    office={"pressure":office_image.crop((0,0,w//2,h)), "calm":office_image.crop((w//2,0,w,h))}
    industry=Image.open(STILLS/"hr-industry-documentary.png").convert("RGB")
    iw,ih=industry.size
    for index,scene in enumerate(("industry-office","industry-paper","industry-team")):
        office[scene]=industry.crop((iw*index//3,0,iw*(index+1)//3,ih))
    if "opening" in chosen:
        movie("opening",OPENING,office)
    if "product" in chosen:
        required={asset for _,_,_,asset in PRODUCT if asset not in office}
        missing=[asset for asset in sorted(required) if not any((RECORDINGS/asset).glob("*.jpg"))]
        if missing:
            raise SystemExit("Record the required browser scenes first: "+", ".join(missing))
        movie("product",PRODUCT,office)
    if "ambient" in chosen:
        movie("ambient",[(4,"A shared workflow","Illustrative office scene","calm")],office,silent=True)
    if "gifs" in chosen:
        for name,steps in GIFS.items():
            gif(name,steps)
