"""Create a fictional specimen PDF with a back-dated clock (simulates a file produced on 10 August 2002)."""
import time, sys
FAKE = 1028967300  # 2002-08-10 08:15:00 UTC (10:15 local)
_real = time.time
time.time = lambda: FAKE + (_real() - START)
START = _real()
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
out = sys.argv[1]
c = canvas.Canvas(out, pagesize=A4, pageCompression=1)
c.setTitle("SPECIMEN-0042"); c.setAuthor("Front Office"); c.setCreator("Writer")
W, H = A4
def header():
    c.setFont("Helvetica-Bold", 13); c.drawString(60, H-70, "Example Training Institute")
    c.setFont("Helvetica", 9); c.drawString(60, H-84, "1 Sample Street, Exampletown  -  fictional organisation")
    c.setFont("Helvetica-Oblique", 8); c.setFillGray(0.45)
    c.drawString(60, 40, "SPECIMEN - fictional document created for a PDF forensics demonstration")
    c.setFillGray(0)
header()
c.setFont("Helvetica", 11)
c.drawRightString(W-60, H-130, "Exampletown, 10 August 2002")
c.setFont("Helvetica-Bold", 14); c.drawString(60, H-180, "Certificate of registration")
c.setFont("Helvetica", 11)
y = H-215
for line in ["This is to certify that Jane Example is entered in the register",
             "of members of the Example Training Institute under no. 0042.",
             "Date of issue: 06/08/2002,",
             "as recorded in the original register held by the Institute.",
             "", "Issued on request of the member for permitted uses."]:
    c.drawString(60, y, line); y -= 18
c.drawString(W-220, 180, "The Registrar")
c.showPage()
header()
c.setFont("Helvetica-Bold", 13); c.drawString(60, H-140, "Annex A - register extract")
c.setFont("Helvetica", 11)
c.drawString(60, H-170, "Member: Jane Example, no. 0042, Date of issue: 06/08/2002")
c.drawString(60, H-188, "Membership status: activ, in good standing")
c.showPage(); c.save()
