import sys
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, ListFlowable, ListItem
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.colors import HexColor
ss = getSampleStyleSheet()
H1 = ParagraphStyle("h1", parent=ss["Title"], fontName="Helvetica-Bold", fontSize=18, textColor=HexColor("#1F3A5F"), alignment=0, spaceAfter=4)
H2 = ParagraphStyle("h2", parent=ss["Heading2"], fontName="Helvetica-Bold", fontSize=12, textColor=HexColor("#1F3A5F"), spaceBefore=8, spaceAfter=3)
B = ParagraphStyle("b", parent=ss["BodyText"], fontName="Helvetica", fontSize=9.5, leading=13)
doc = SimpleDocTemplate(sys.argv[1], pagesize=letter, leftMargin=54, rightMargin=54, topMargin=48, bottomMargin=48,
                        title="Contractor Job Costing & Estimate Tracker: Quick Start")
def ol(items): return ListFlowable([ListItem(Paragraph(t, B), leftIndent=12) for t in items], bulletType="1", leftIndent=14)
story = [
  Paragraph("Contractor Job Costing &amp; Estimate Tracker", H1),
  Paragraph("Quick start: price the job, track the job, and let every finished job make your next estimate more accurate.", B),
  Paragraph("Open it", H2),
  Paragraph("<b>Excel</b> (Windows or Mac): open the .xlsx file. <b>Google Sheets</b>: in Google Drive choose New, File upload, then open the file and pick File, Save as Google Sheets. No macros, nothing to enable.", B),
  Paragraph("Set up once (10 minutes)", H2),
  ol(["<b>Settings</b>: your labor cost per crew hour (wages plus payroll tax and insurance), materials, labor and sub markups, contingency, sales tax and target margin. Rename the phases to fit your trade.",
      "Look through the three example jobs to see how it works, then delete their rows from Jobs, Estimates, Actuals, Change Orders and Payments."]),
  Paragraph("Every job", H2),
  ol(["<b>Jobs</b>: add a row with a Job ID (for example JOB-004), the client, and status Estimating.",
      "<b>Estimates</b>: one line per material, labor task or subcontractor. For labor, Qty is hours. Don't forget the hours nobody pays you for: estimating, supply runs, dump runs, permits. Your quote price appears on Jobs.",
      "Won it? Set the status to Won, then In progress. The estimate is now the job's budget, with nothing to retype.",
      "<b>Actuals</b>: log crew hours and receipts by job and phase as you go. <b>Change Orders</b>: log every extra and mark it Yes when the client approves. <b>Payments</b>: log deposits and progress payments.",
      "<b>Job Report</b>: pick the job to see estimate vs actual by phase. Red means over budget.",
      "Finished? Set the status to <b>Done</b> and fill in the Finish date, so the job lands in the right month on the Dashboard."]),
  Paragraph("Why your estimates get better", H2),
  Paragraph("<b>History</b> compares estimated and actual hours on every Done job, phase by phase, for example \"Framing takes 50% longer than you estimate\". On Estimates, each labor line shows that factor and suggests padded hours. After a few jobs, your quotes stop coming in low.", B),
  Paragraph("Rules of thumb", H2),
  Paragraph("Cream cells are yours to type in; grey cells calculate themselves, so don't type over them. Add new lines at the bottom; there's room for thousands. Sorting and filtering are safe, because totals match by Job ID and Phase, not by row. The Dashboard shows win rate, profit, margin by month and money still owed to you.", B),
]
doc.build(story)
