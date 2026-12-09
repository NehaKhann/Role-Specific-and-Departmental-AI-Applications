"""Create reproducible fictional documents using Pillow and ReportLab."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from reportlab.pdfgen import canvas

folder = Path(__file__).resolve().parent / "samples"
folder.mkdir(exist_ok=True)
lines = [
    "Meridian Office Systems — Synthetic supplier",
    "Invoice Number: FG-2401", "Supplier: S100", "Purchase Order: PO4401",
    "Invoice Date: 2026-12-08", "Due Date: 2027-01-08", "Currency: MYR",
    "Item: Office supplies | 800.00", "Item: Binding service | 300.00",
    "Subtotal: 1100.00", "Tax: 88.00", "Total: 1188.00",
]


def pdf(name, rows):
    file=canvas.Canvas(str(folder/name))
    y=775
    for i,line in enumerate(rows):
        file.setFont("Helvetica-Bold" if i==0 else "Helvetica", 17 if i==0 else 12)
        file.drawString(52,y,line)
        y-=30
    file.save()


pdf("meridian-invoice.pdf",lines)
pdf("invalid-invoice.pdf",[l if not l.startswith("Tax:") else "Tax: 80.00" for l in lines])
pdf("selat-high-value.pdf",[
    "Selat Cloud Services — Synthetic supplier","Invoice Number: FG-2402","Supplier: S200",
    "Purchase Order: PO4402","Invoice Date: 2026-12-08","Due Date: 2027-01-08","Currency: MYR",
    "Item: Annual hosting | 8000.00","Subtotal: 8000.00","Tax: 500.00","Total: 8500.00",
])
image=Image.new("L",(1200,950),245)
draw=ImageDraw.Draw(image)
font=ImageFont.truetype("arial.ttf",39)
for i,line in enumerate(lines):
    draw.text((65,50+i*64),line.replace(" | ","   "),font=font,fill=20)
image.save(folder/"meridian-scan.png")
supplier=[
    "Supplier Framework Agreement","Parties: Fable Works and Meridian Office Systems","Expiry: 2026-12-28",
    "1. The buyer shall pay each accepted invoice within 30 calendar days.",
    "2. The supplier has unlimited liability for all losses under this agreement.",
    "3. The service automatically renews annually unless notice is given 60 days before expiry.",
    "4. The buyer may terminate at any time without a cure period.",
    "5. Both parties shall protect confidential information for three years.",
    "6. The supplier shall indemnify the buyer for third-party intellectual property claims.",
]
pdf("supplier-agreement.pdf",supplier)
(folder/"service-agreement.txt").write_text(
    "Service Agreement\nParties: Fable Works and Selat Cloud Services\nExpiry: 2027-06-30\n"
    "1. Fees to be determined after service starts.\n2. Provider shall deliver a monthly status report.\n",encoding="utf-8")
(folder/"confidentiality-agreement.txt").write_text(
    "Mutual Confidentiality Agreement\nParties: Fable Works and Puncak Pilot Trading\nExpiry: 2027-10-30\n"
    "1. Both parties shall protect confidential information for two years.\n"
    "2. Publicly available information is excluded.\n",encoding="utf-8")
