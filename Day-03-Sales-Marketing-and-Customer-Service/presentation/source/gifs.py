"""Creates six small animated process exhibits using captured Batch 02 cases."""
import json
from pathlib import Path
import os
from PIL import Image, ImageDraw, ImageFont
root=Path(__file__).resolve().parents[2]
e=json.loads((root/"data/batch02_evidence.json").read_text(encoding="utf8"))
fonts=Path(os.environ.get("WINDIR","C:/Windows"))/"Fonts"
head=ImageFont.truetype(str(fonts/"georgia.ttf"),28)
detail=ImageFont.truetype(str(fonts/"arial.ttf"),18)
cases={
 "lead":(("Enter lead signals","Engagement, visits, fit and idle days"),("Apply fitted weights","Compare signed contributions"),("Review the result","Inspect the account before outreach")),
 "sentiment":(("Collect feedback","Synthetic export issue"),("Weight text terms","TF-IDF and fitted logistic coefficients"),("Route for review","Uncertainty is not a trained neutral class")),
 "generation":(("Approved brief","Audience, campaign facts and requested format"),("Generate locally","Qwen returns an editable response"),("Review before publishing","Correct unsupported details")),
 "retrieval":(("Embed the question","all-minilm represents question and policies"),("Rank policy evidence","Cosine similarity selects passages"),("Cite the approved source","Verify the output or escalate")),
 "http":(("Browser form","POST /?module=scoring"),("Validate fields","Reject invalid values with HTTP 422"),("Return the result","HTTP 200 renders the HTML result")),
 "service":(("Urgent ticket","Critical export exception in the queue"),("Review the policy","Use relevant passages and their citations"),("Escalate when needed","A person owns the resolution")),
}
for key,steps in cases.items():
    frames=[]
    for i,(heading,text) in enumerate(steps):
        image=Image.new("RGB",(900,168),"#191d20")
        d=ImageDraw.Draw(image)
        for j in range(3):
            d.rectangle((25+j*280,139,270+j*280,144),fill="#c3dd78" if i==j else "#515753")
        d.text((24,19),heading,font=head,fill="#f5f0e6")
        d.text((25,68),text,font=detail,fill="#c3dd78")
        frames.append(image)
    frames[0].save(root/"assets/gifs"/(key+".gif"),save_all=True,append_images=frames[1:],duration=1550,loop=0)
