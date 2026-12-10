from pathlib import Path
from zipfile import ZipFile
import re
from PIL import Image
import pypdfium2 as pdfium
from pptx import Presentation
root=Path('.day5-redesign')
p=root/'output/Day_05_Enterprise360_AI.pptx'
deck=Presentation(p)
pdf=pdfium.PdfDocument(p.with_suffix('.pdf'))
assert len(deck.slides)==len(pdf)==50
with ZipFile(p) as z:
    assert not z.testzip()
    assert len([x for x in z.namelist() if re.fullmatch(r'ppt/notesSlides/notesSlide\d+\.xml',x)])==50
    assert not any(x.endswith('.mp4') for x in z.namelist())
folder=root/'renders'
folder.mkdir(exist_ok=True)
for i,(slide,page) in enumerate(zip(deck.slides,pdf)):
    txt=page.get_textpage().get_text_range()
    assert f'{201+i} / 250' in txt
    assert slide.notes_slide.notes_text_frame.text.strip()
    image=page.render(scale=1280/page.get_width()).to_pil().convert('RGB')
    image.save(folder/f'{i+201}.png')
    if i%4==0: sheet=Image.new('RGB',(1280,720),'white')
    thumb=image.resize((640,360),Image.Resampling.LANCZOS)
    sheet.paste(thumb,((i%2)*640,((i%4)//2)*360))
    if i%4==3 or i==49: sheet.save(folder/f'panel-{i//4+1:02}.jpg',quality=92)
print('PASS: 50 editable slides, notes, PDF pages and folios; individual slide rendering at 1280px width')
