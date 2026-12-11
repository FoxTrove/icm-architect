"""Build the Contractor Job Costing & Estimate Tracker workbook."""
import sys, datetime as dt
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.utils import get_column_letter as L
from openpyxl.formatting.rule import CellIsRule

OUT = sys.argv[1]
F = "Arial"
INPUT = PatternFill("solid", fgColor="FFF8DC")   # cream: you type here
AUTO = PatternFill("solid", fgColor="EDEDED")    # grey: calculated
HEAD = PatternFill("solid", fgColor="1F3A5F")
TITLE = Font(name=F, size=16, bold=True, color="1F3A5F")
SUB = Font(name=F, size=10, italic=True, color="555555")
HF = Font(name=F, size=10, bold=True, color="FFFFFF")
BF = Font(name=F, size=10)
BOLD = Font(name=F, size=10, bold=True)
thin = Side(style="thin", color="CCCCCC")
BOX = Border(left=thin, right=thin, top=thin, bottom=thin)
MONEY = '$#,##0.00;($#,##0.00);"-"'
MONEY0 = '$#,##0;($#,##0);"-"'
PCT = '0.0%;(0.0%);"-"'
DATE = 'yyyy-mm-dd'
HRS = '0.0;(0.0);"-"'

wb = Workbook()

def sheet(name, title, subtitle):
    ws = wb.create_sheet(name)
    ws["A1"] = title; ws["A1"].font = TITLE
    ws["A2"] = subtitle; ws["A2"].font = SUB
    ws.sheet_view.showGridLines = False
    return ws

def header(ws, row, cols, widths, auto_from=None):
    for i, (c, w) in enumerate(zip(cols, widths), 1):
        cell = ws.cell(row=row, column=i, value=c)
        cell.font = HF; cell.fill = HEAD; cell.border = BOX
        cell.alignment = Alignment(wrap_text=True, vertical="center")
        ws.column_dimensions[L(i)].width = w
    ws.row_dimensions[row].height = 30
    ws.freeze_panes = ws.cell(row=row + 1, column=1)

def body(ws, r1, r2, ncols, input_cols, fmts):
    for r in range(r1, r2 + 1):
        for c in range(1, ncols + 1):
            cell = ws.cell(row=r, column=c)
            cell.font = BF; cell.border = BOX
            cell.fill = INPUT if c in input_cols else AUTO
            if c in fmts: cell.number_format = fmts[c]

def dv_list(ws, formula, rng):
    dv = DataValidation(type="list", formula1=formula, allow_blank=True, showErrorMessage=False)
    ws.add_data_validation(dv); dv.add(rng)

# ---------------- Settings ----------------
S = sheet("Settings", "Settings", "Set these once. Every estimate and report reads them.")
S.column_dimensions["A"].width = 40; S.column_dimensions["B"].width = 16
settings = [
    ("Business name", "Your Business LLC", None),
    ("Labor cost per crew hour ($): wages, payroll tax, insurance", 45, MONEY),
    ("Materials markup", 0.20, PCT),
    ("Labor markup", 0.30, PCT),
    ("Subcontractor markup", 0.15, PCT),
    ("Contingency (added to price, % of cost)", 0.05, PCT),
    ("Sales tax on materials", 0.0825, PCT),
    ("Target profit margin", 0.25, PCT),
    ("Year shown on the Dashboard", 2026, "0"),
]
for i, (k, v, f) in enumerate(settings, 4):
    S.cell(row=i, column=1, value=k).font = BF
    c = S.cell(row=i, column=2, value=v); c.font = Font(name=F, size=10, color="0000FF"); c.fill = INPUT; c.border = BOX
    if f: c.number_format = f
S["A14"] = "Example values: replace with your own. Markups are on cost; margin is profit ÷ price. \"Other\" lines (dumpsters, permits) pass through at cost."; S["A14"].font = SUB
# lists
lists = {
    "D": ("Phases (rename or add; up to 30)", ["Site prep & demo", "Framing", "Decking", "Roofing", "Electrical", "Plumbing", "HVAC",
           "Insulation", "Drywall", "Tile", "Flooring", "Cabinets & trim", "Painting", "Fixtures & finish",
           "Permits & inspections", "Estimating & admin", "Supply runs", "Cleanup & dump runs", "Other"]),
    "F": ("Line types", ["Material", "Labor", "Subcontractor", "Other"]),
    "H": ("Job statuses", ["Estimating", "Won", "In progress", "Done", "Lost"]),
    "J": ("Payment types", ["Deposit", "Progress", "Final"]),
}
for col, (h, items) in lists.items():
    S[f"{col}3"] = h; S[f"{col}3"].font = BOLD
    S.column_dimensions[col].width = 28 if col == "D" else 16
    n = 30 if col == "D" else len(items)
    for i in range(n):
        c = S[f"{col}{4+i}"]; c.value = items[i] if i < len(items) else None
        c.font = BF; c.fill = INPUT; c.border = BOX
RATE, MAT, LAB, SUBM, CONT, TAX, TARGET, YEAR = ("Settings!$B$5", "Settings!$B$6", "Settings!$B$7", "Settings!$B$8",
                                                 "Settings!$B$9", "Settings!$B$10", "Settings!$B$11", "Settings!$B$12")
PHASES = "Settings!$D$4:$D$33"

# ---------------- Jobs ----------------
J = sheet("Jobs", "Jobs", "One row per job. Type in the cream columns; grey columns fill themselves from Estimates, Actuals, Change Orders and Payments.")
JR1, JR2 = 5, 304
jcols = ["Job ID", "Client", "Job / address", "Trade", "Status", "Quote date", "Start", "Finish",
         "Est. cost", "Est. price (quote)", "Approved change orders", "Contract total", "Actual cost to date",
         "Profit (planned while Estimating; so far until Done)", "Margin", "Est. labor hours", "Actual labor hours", "Hours over (+) / under (-)", "Received", "Balance due"]
header(J, 4, jcols, [10, 16, 24, 12, 12, 11, 11, 11, 12, 12, 12, 12, 12, 12, 9, 10, 10, 11, 12, 12])
body(J, JR1, JR2, 20, {1, 2, 3, 4, 5, 6, 7, 8},
     {6: DATE, 7: DATE, 8: DATE, 9: MONEY0, 10: MONEY0, 11: MONEY0, 12: MONEY0, 13: MONEY0, 14: MONEY0, 15: PCT,
      16: HRS, 17: HRS, 18: PCT, 19: MONEY0, 20: MONEY0})
E_JOB, E_PH, E_TYPE, E_COST, E_HRS, E_PRICE = ("Estimates!$A$5:$A$3004", "Estimates!$B$5:$B$3004", "Estimates!$C$5:$C$3004",
                                              "Estimates!$H$5:$H$3004", "Estimates!$I$5:$I$3004", "Estimates!$K$5:$K$3004")
A_JOB, A_PH, A_TYPE, A_COST, A_HRS = ("Actuals!$B$5:$B$5004", "Actuals!$C$5:$C$5004", "Actuals!$D$5:$D$5004",
                                      "Actuals!$H$5:$H$5004", "Actuals!$I$5:$I$5004")
for r in range(JR1, JR2 + 1):
    a = f"$A{r}"; blank = f'IF({a}="","",'
    matcost = f'SUMIFS({E_COST},{E_JOB},{a},{E_TYPE},"Material")'
    J[f"I{r}"] = f'={blank}SUMIFS({E_COST},{E_JOB},{a})+{TAX}*{matcost})'
    J[f"J{r}"] = f'={blank}SUMIFS({E_PRICE},{E_JOB},{a})+{CONT}*SUMIFS({E_COST},{E_JOB},{a})+{TAX}*{matcost})'
    J[f"K{r}"] = f'={blank}SUMIFS(\'Change Orders\'!$D$5:$D$1004,\'Change Orders\'!$A$5:$A$1004,{a},\'Change Orders\'!$F$5:$F$1004,"Yes"))'
    J[f"L{r}"] = f'={blank}J{r}+K{r})'
    J[f"M{r}"] = f'={blank}SUMIFS({A_COST},{A_JOB},{a}))'
    st = f"$E{r}"
    # Estimating: planned profit at the quote (contract less est. cost). Lost: blank. Otherwise contract less actual cost.
    J[f"N{r}"] = f'={blank}IF({st}="Lost","",IF({st}="Estimating",L{r}-I{r},L{r}-M{r})))'
    J[f"O{r}"] = f'={blank}IF(OR(L{r}=0,N{r}=""),"",N{r}/L{r}))'
    J[f"P{r}"] = f'={blank}SUMIFS({E_HRS},{E_JOB},{a}))'
    J[f"Q{r}"] = f'={blank}SUMIFS({A_HRS},{A_JOB},{a}))'
    J[f"R{r}"] = f'={blank}IF(OR(P{r}=0,Q{r}=0),"",Q{r}/P{r}-1))'
    J[f"S{r}"] = f'={blank}SUMIFS(Payments!$D$5:$D$1004,Payments!$A$5:$A$1004,{a}))'
    J[f"T{r}"] = f'={blank}IF(OR({st}="Estimating",{st}="Lost"),"",L{r}-S{r}))'
dv_list(J, "=Settings!$H$4:$H$8", f"E{JR1}:E{JR2}")
J.conditional_formatting.add(f"O{JR1}:O{JR2}", CellIsRule(operator="lessThan", formula=[TARGET], font=Font(name=F, color="C00000", bold=True)))
JOBIDS = f"Jobs!$A${JR1}:$A${JR2}"

# ---------------- Estimates ----------------
E = sheet("Estimates", "Estimates", "Every line of every quote. For Labor lines, Qty is hours and Unit cost can stay blank (uses your labor rate). This estimate is also the job's budget: no retyping.")
ecols = ["Job ID", "Phase", "Type", "Description", "Qty (hours for Labor)", "Unit", "Unit cost",
         "Cost", "Labor hours", "Markup", "Price", "Your history: actual ÷ estimated hours", "Suggested hours", "Job status"]
header(E, 4, ecols, [10, 18, 13, 32, 10, 8, 10, 12, 9, 9, 12, 14, 10, 12])
body(E, 5, 3004, 14, {1, 2, 3, 4, 5, 6, 7}, {5: "#,##0.00", 7: MONEY, 8: MONEY, 9: HRS, 10: PCT, 11: MONEY, 12: '0.00"x"', 13: HRS})
for r in range(5, 3005):
    blank = f'IF($A{r}="","",'
    E[f"H{r}"] = f'={blank}$E{r}*IF($C{r}="Labor",IF($G{r}="",{RATE},$G{r}),$G{r}))'
    E[f"I{r}"] = f'={blank}IF($C{r}="Labor",$E{r},0))'
    E[f"J{r}"] = f'={blank}IF($C{r}="Labor",{LAB},IF($C{r}="Material",{MAT},IF($C{r}="Subcontractor",{SUBM},0))))'
    E[f"K{r}"] = f'={blank}$H{r}*(1+$J{r}))'
    E[f"L{r}"] = f'=IF($C{r}<>"Labor","",IFERROR(INDEX(History!$D$5:$D$34,MATCH($B{r},History!$A$5:$A$34,0)),""))'
    E[f"M{r}"] = f'=IF(OR($L{r}="",$L{r}=0),"",$E{r}*$L{r})'
    E[f"N{r}"] = f'={blank}IFERROR(INDEX({JOBIDS.replace("$A","$E")},MATCH($A{r},{JOBIDS},0)),"not in Jobs"))'
dv_list(E, f"={JOBIDS}", "A5:A3004"); dv_list(E, f"={PHASES}", "B5:B3004"); dv_list(E, "=Settings!$F$4:$F$7", "C5:C3004")

# ---------------- Actuals ----------------
A = sheet("Actuals", "Actuals", "Log what really happened: crew hours and receipts. Labor rows: enter Hours (cost uses your labor rate unless you type an Amount). Other rows: enter Amount.")
acols = ["Date", "Job ID", "Phase", "Type", "Description", "Hours (Labor)", "Amount ($)", "Cost", "Labor hours", "Job status"]
header(A, 4, acols, [11, 10, 18, 13, 32, 10, 12, 12, 9, 12])
body(A, 5, 5004, 10, {1, 2, 3, 4, 5, 6, 7}, {1: DATE, 6: HRS, 7: MONEY, 8: MONEY, 9: HRS})
for r in range(5, 5005):
    blank = f'IF($B{r}="","",'
    A[f"H{r}"] = f'={blank}IF($D{r}="Labor",IF($G{r}="",$F{r}*{RATE},$G{r}),$G{r}))'
    A[f"I{r}"] = f'={blank}IF($D{r}="Labor",$F{r},0))'
    A[f"J{r}"] = f'={blank}IFERROR(INDEX({JOBIDS.replace("$A","$E")},MATCH($B{r},{JOBIDS},0)),"not in Jobs"))'
dv_list(A, f"={JOBIDS}", "B5:B5004"); dv_list(A, f"={PHASES}", "C5:C5004"); dv_list(A, "=Settings!$F$4:$F$7", "D5:D5004")

# ---------------- Change Orders ----------------
C = sheet("Change Orders", "Change Orders", "Every \"while you're at it\". Only approved ones (Yes) count toward the contract total.")
header(C, 4, ["Job ID", "Date", "Description", "Price to client", "Your est. cost", "Approved?"], [10, 11, 40, 14, 14, 10])
body(C, 5, 1004, 6, {1, 2, 3, 4, 5, 6}, {2: DATE, 4: MONEY, 5: MONEY})
dv_list(C, f"={JOBIDS}", "A5:A1004"); dv_list(C, '"Yes,No"', "F5:F1004")

# ---------------- Payments ----------------
P = sheet("Payments", "Payments", "Deposits and progress payments received. Balance due shows on Jobs.")
header(P, 4, ["Job ID", "Date", "Type", "Amount received", "Note"], [10, 11, 12, 15, 30])
body(P, 5, 1004, 5, {1, 2, 3, 4, 5}, {2: DATE, 4: MONEY})
dv_list(P, f"={JOBIDS}", "A5:A1004"); dv_list(P, "=Settings!$J$4:$J$6", "C5:C1004")

# ---------------- History ----------------
H = sheet("History", "Estimate History", "How your estimates compare with what really happened, from jobs marked Done. Estimates read the factor in column D and suggest padded hours.")
header(H, 4, ["Phase", "Est. labor hours (Done jobs)", "Actual labor hours", "Actual ÷ estimated", "What it means",
              "Est. materials cost (incl. tax)", "Actual materials cost (receipts)", "Materials actual ÷ est."], [22, 13, 13, 12, 34, 14, 14, 12])
body(H, 5, 34, 8, set(), {2: HRS, 3: HRS, 4: '0.00"x"', 6: MONEY0, 7: MONEY0, 8: '0.00"x"'})
E_STAT, A_STAT = "Estimates!$N$5:$N$3004", "Actuals!$J$5:$J$5004"
for i, r in enumerate(range(5, 35)):
    H[f"A{r}"] = f'=IF(Settings!$D${4+i}="","",Settings!$D${4+i})'
    H[f"B{r}"] = f'=IF($A{r}="","",SUMIFS({E_HRS},{E_PH},$A{r},{E_STAT},"Done"))'
    H[f"C{r}"] = f'=IF($A{r}="","",SUMIFS({A_HRS},{A_PH},$A{r},{A_STAT},"Done"))'
    H[f"D{r}"] = f'=IF($A{r}="","",IF(OR($B{r}=0,$C{r}=0),"",$C{r}/$B{r}))'
    H[f"E{r}"] = (f'=IF($A{r}="","",IF($D{r}="","No finished jobs yet",IF($D{r}>1.05,"Takes "&FIXED(($D{r}-1)*100,0)&"%"&" longer than you estimate",'
                  f'IF($D{r}<0.95,"Takes "&FIXED((1-$D{r})*100,0)&"%"&" less time than you estimate","On target"))))')
    H[f"F{r}"] = f'=IF($A{r}="","",(1+{TAX})*SUMIFS({E_COST},{E_PH},$A{r},{E_TYPE},"Material",{E_STAT},"Done"))'
    H[f"G{r}"] = f'=IF($A{r}="","",SUMIFS({A_COST},{A_PH},$A{r},{A_TYPE},"Material",{A_STAT},"Done"))'
    H[f"H{r}"] = f'=IF($A{r}="","",IF(OR($F{r}=0,$G{r}=0),"",$G{r}/$F{r}))'

# ---------------- Job Report ----------------
R = sheet("Job Report", "Job Report", "Pick a job in B4 to see estimate vs actual by phase.")
R.column_dimensions["A"].width = 24
for c, w in zip("BCDEFGH", [14, 14, 14, 14, 14, 14, 30]): R.column_dimensions[c].width = w
R["A4"] = "Job ID"; R["A4"].font = BOLD
R["B4"] = "JOB-002"; R["B4"].fill = INPUT; R["B4"].font = Font(name=F, size=11, bold=True, color="0000FF"); R["B4"].border = BOX
dv_list(R, f"={JOBIDS}", "B4")
summary = [("Client", "B"), ("Job", "C"), ("Status", "E"), ("Contract total", "L"), ("Actual cost to date", "M"),
           ("Profit (planned while Estimating; so far until Done)", "N"), ("Margin", "O"), ("Balance due", "T")]
for i, (lab, col) in enumerate(summary, 5):
    R[f"A{i}"] = lab; R[f"A{i}"].font = BF
    c = R[f"B{i}"]; c.value = f'=IFERROR(INDEX(Jobs!${col}${JR1}:${col}${JR2},MATCH($B$4,{JOBIDS},0)),"")'
    c.font = BOLD; c.fill = AUTO; c.border = BOX
    c.number_format = PCT if col == "O" else (MONEY0 if col in "LMNT" else "General")
hr = 14
for i, h in enumerate(["Phase", "Est. hours", "Actual hours", "Est. cost", "Actual cost", "Over (+) / under (-)", "Over by %", "Flag"]):
    c = R.cell(row=hr, column=i + 1, value=h); c.font = HF; c.fill = HEAD; c.border = BOX; c.alignment = Alignment(wrap_text=True)
for i, r in enumerate(range(hr + 1, hr + 31)):
    R[f"A{r}"] = f'=IF(Settings!$D${4+i}="","",Settings!$D${4+i})'
    R[f"B{r}"] = f'=IF($A{r}="","",SUMIFS({E_HRS},{E_JOB},$B$4,{E_PH},$A{r}))'
    R[f"C{r}"] = f'=IF($A{r}="","",SUMIFS({A_HRS},{A_JOB},$B$4,{A_PH},$A{r}))'
    R[f"D{r}"] = f'=IF($A{r}="","",SUMIFS({E_COST},{E_JOB},$B$4,{E_PH},$A{r})+{TAX}*SUMIFS({E_COST},{E_JOB},$B$4,{E_PH},$A{r},{E_TYPE},"Material"))'
    R[f"E{r}"] = f'=IF($A{r}="","",SUMIFS({A_COST},{A_JOB},$B$4,{A_PH},$A{r}))'
    R[f"F{r}"] = f'=IF($A{r}="","",$E{r}-$D{r})'
    R[f"G{r}"] = f'=IF($A{r}="","",IF($D{r}=0,"",$F{r}/$D{r}))'
    R[f"H{r}"] = f'=IF($A{r}="","",IF(AND($D{r}=0,$E{r}>0),"Not in the estimate",IF($G{r}="","",IF($G{r}>0.1,"Over budget",""))))'
    for col, fmt in zip("ABCDEFGH", ["General", HRS, HRS, MONEY0, MONEY0, MONEY0, PCT, "General"]):
        R[f"{col}{r}"].number_format = fmt; R[f"{col}{r}"].font = BF; R[f"{col}{r}"].border = BOX; R[f"{col}{r}"].fill = AUTO
t = hr + 31
R[f"A{t}"] = "Total"; R[f"A{t}"].font = BOLD
R[f"A{t+2}"] = "Est. cost includes sales tax on materials, so it compares directly with receipts in Actuals."; R[f"A{t+2}"].font = SUB
for col, fmt in zip("BCDEF", [HRS, HRS, MONEY0, MONEY0, MONEY0]):
    R[f"{col}{t}"] = f"=SUM({col}{hr+1}:{col}{hr+30})"; R[f"{col}{t}"].font = BOLD; R[f"{col}{t}"].number_format = fmt
R.conditional_formatting.add(f"F{hr+1}:F{hr+30}", CellIsRule(operator="greaterThan", formula=["0"], font=Font(name=F, color="C00000", bold=True)))
R.freeze_panes = "A15"

# ---------------- Dashboard ----------------
D = sheet("Dashboard", "Dashboard", "Your business at a glance. Year comes from Settings.")
D.column_dimensions["A"].width = 30
for c in "BCDEF": D.column_dimensions[c].width = 15
JE, JL, JN, JH, JT = (f"Jobs!$E${JR1}:$E${JR2}", f"Jobs!$L${JR1}:$L${JR2}", f"Jobs!$N${JR1}:$N${JR2}",
                      f"Jobs!$H${JR1}:$H${JR2}", f"Jobs!$T${JR1}:$T${JR2}")
kpis = [
    ("Jobs quoted (all statuses)", f'=COUNTA({JE})', "0"),
    ("Win rate (won ÷ decided)", f'=IFERROR((COUNTIF({JE},"Won")+COUNTIF({JE},"In progress")+COUNTIF({JE},"Done"))/(COUNTIF({JE},"Won")+COUNTIF({JE},"In progress")+COUNTIF({JE},"Done")+COUNTIF({JE},"Lost")),"")', PCT),
    ("Revenue from finished jobs (all time)", f'=SUMIFS({JL},{JE},"Done")', MONEY0),
    ("Profit from finished jobs (all time)", f'=SUMIFS({JN},{JE},"Done")', MONEY0),
    ("Average margin, finished jobs", f'=IFERROR(B8/B7,"")', PCT),
    ("Target margin", f"={TARGET}", PCT),
    ("Money still owed to you (won, in progress, done)", f'=SUMIFS({JT},{JE},"Won")+SUMIFS({JT},{JE},"In progress")+SUMIFS({JT},{JE},"Done")', MONEY0),
]
for i, (lab, f, fmt) in enumerate(kpis, 5):
    D[f"A{i}"] = lab; D[f"A{i}"].font = BF
    D[f"B{i}"] = f; D[f"B{i}"].number_format = fmt; D[f"B{i}"].font = BOLD; D[f"B{i}"].fill = AUTO; D[f"B{i}"].border = BOX
D["B5"] = f'=COUNTA({JE})'
mr = 14
for i, h in enumerate(["Month (by finish date)", "Jobs finished", "Revenue", "Profit", "Margin"]):
    c = D.cell(row=mr, column=i + 1, value=h); c.font = HF; c.fill = HEAD; c.border = BOX
for m in range(1, 13):
    r = mr + m
    D[f"A{r}"] = f"=DATE({YEAR},{m},1)"; D[f"A{r}"].number_format = "mmm yyyy"
    rng = f'{JH},">="&$A{r},{JH},"<"&DATE(YEAR($A{r}),MONTH($A{r})+1,1)'
    D[f"B{r}"] = f'=COUNTIFS({JE},"Done",{rng})'
    D[f"C{r}"] = f'=SUMIFS({JL},{JE},"Done",{rng})'
    D[f"D{r}"] = f'=SUMIFS({JN},{JE},"Done",{rng})'
    D[f"E{r}"] = f'=IF(C{r}=0,"",D{r}/C{r})'
    for col, fmt in zip("ABCDE", ["mmm yyyy", "0", MONEY0, MONEY0, PCT]):
        D[f"{col}{r}"].number_format = fmt; D[f"{col}{r}"].font = BF; D[f"{col}{r}"].border = BOX; D[f"{col}{r}"].fill = AUTO
D["A12"] = "Done jobs with no finish date (left out of the months below)"; D["A12"].font = BF
D["B12"] = f'=COUNTIFS({JE},"Done",{JH},"")'; D["B12"].number_format = "0"; D["B12"].font = BOLD; D["B12"].fill = AUTO; D["B12"].border = BOX
D.conditional_formatting.add("B12", CellIsRule(operator="greaterThan", formula=["0"], font=Font(name=F, color="C00000", bold=True)))
D[f"A{mr+13}"] = "Total"; D[f"A{mr+13}"].font = BOLD
for col, fmt in zip("BCD", ["0", MONEY0, MONEY0]):
    D[f"{col}{mr+13}"] = f"=SUM({col}{mr+1}:{col}{mr+12})"; D[f"{col}{mr+13}"].number_format = fmt; D[f"{col}{mr+13}"].font = BOLD

# ---------------- Start Here ----------------
st = wb["Sheet"]; st.title = "Start Here"; wb.move_sheet(st, -(len(wb.sheetnames) - 1))
st.sheet_view.showGridLines = False; st.column_dimensions["A"].width = 3; st.column_dimensions["B"].width = 100
st["B1"] = "Contractor Job Costing & Estimate Tracker"; st["B1"].font = TITLE
st["B2"] = "Price the job. Track the job. Let every finished job make your next estimate more accurate."; st["B2"].font = SUB
lines = [
    ("Set up (10 minutes)", True),
    ("1. Settings: enter your labor cost per hour, your markups, contingency and sales tax. Rename the Phases to match your trade.", False),
    ("2. Delete the three example jobs (JOB-001 to JOB-003) from Jobs, Estimates, Actuals, Change Orders and Payments when you're ready. Leave the grey columns alone.", False),
    ("Every job", True),
    ("3. Jobs: add a row with a Job ID (any short code, e.g. JOB-004), the client and status \"Estimating\".", False),
    ("4. Estimates: add one line per material, labor task or sub. For Labor, Qty is hours. Include the hours nobody bills for: estimating, supply runs, dump runs, permits.", False),
    ("5. The quote price appears on Jobs (Est. price). Won the job? Change its status to Won, then In progress. The estimate is now the job's budget: nothing to retype.", False),
    ("6. Actuals: log crew hours and receipts against the job and phase as you go. Change Orders: log every \"while you're at it\" and mark Yes when approved. Payments: log deposits and progress payments.", False),
    ("7. Job Report: pick the job to see estimate vs actual by phase. Red means over budget.", False),
    ("8. When the job is finished, set its status to Done and fill in its Finish date (the Dashboard counts it in that month). History then learns how long each phase really takes you.", False),
    ("The part that pays for itself", True),
    ("History compares your estimated hours with actual hours on every Done job, by phase. Estimates shows that factor next to each labor line and suggests padded hours. After a few jobs, your quotes stop coming in low.", False),
    ("Colours and rules", True),
    ("Cream cells: you type here. Grey cells: calculated, don't type over them. Blue text in Settings: your numbers.", False),
    ("Add new lines at the bottom of any sheet (each sheet has room for thousands). Sorting and filtering are safe: totals match by Job ID and Phase, not by row position.", False),
    ("Works in Excel (Windows and Mac), Google Sheets and Apple Numbers (in Numbers, type statuses and phases instead of picking from a list). No macros.", False),
]
for i, (t, b) in enumerate(lines, 4):
    c = st[f"B{i}"]; c.value = t; c.font = Font(name=F, size=12 if b else 10, bold=b, color="1F3A5F" if b else "000000")
    c.alignment = Alignment(wrap_text=True, vertical="top")
    if not b: st.row_dimensions[i].height = 30

# ---------------- Example data ----------------
jobs = [
    ("JOB-001", "Henderson", "Deck rebuild, 14 Oak St", "Decks", "Done", dt.date(2026, 8, 4), dt.date(2026, 8, 18), dt.date(2026, 8, 29)),
    ("JOB-002", "Patel", "Hall bathroom remodel, 88 Elm Ave", "Remodel", "In progress", dt.date(2026, 10, 6), dt.date(2026, 11, 2), None),
    ("JOB-003", "Ortiz", "Kitchen backsplash, 5 Pine Ct", "Tile", "Estimating", dt.date(2026, 12, 8), None, None),
]
for i, row in enumerate(jobs, JR1):
    for c, v in enumerate(row, 1): J.cell(row=i, column=c, value=v)
est = [
    ("JOB-001", "Estimating & admin", "Labor", "Site visit, takeoff, quote", 3, "hr", None),
    ("JOB-001", "Site prep & demo", "Labor", "Tear off old deck boards and rails", 12, "hr", None),
    ("JOB-001", "Cleanup & dump runs", "Other", "Dumpster rental", 1, "ea", 425),
    ("JOB-001", "Decking", "Material", "Composite deck boards 16ft", 48, "ea", 52),
    ("JOB-001", "Decking", "Material", "Hidden fasteners and screws", 6, "box", 38),
    ("JOB-001", "Decking", "Labor", "Install deck boards", 24, "hr", None),
    ("JOB-001", "Framing", "Material", "Pressure-treated joists 2x8x12", 10, "ea", 24),
    ("JOB-001", "Framing", "Labor", "Replace rotten joists", 8, "hr", None),
    ("JOB-001", "Supply runs", "Labor", "Lumberyard pickups", 3, "hr", None),
    ("JOB-002", "Estimating & admin", "Labor", "Walkthrough, design, quote", 4, "hr", None),
    ("JOB-002", "Site prep & demo", "Labor", "Demo tub surround, vanity, floor", 16, "hr", None),
    ("JOB-002", "Plumbing", "Subcontractor", "Rough and finish plumbing", 1, "job", 2400),
    ("JOB-002", "Tile", "Material", "Wall and floor tile, thinset, grout", 1, "lot", 1350),
    ("JOB-002", "Tile", "Labor", "Tile walls and floor", 32, "hr", None),
    ("JOB-002", "Drywall", "Material", "Cement board and drywall", 1, "lot", 380),
    ("JOB-002", "Drywall", "Labor", "Hang and finish", 12, "hr", None),
    ("JOB-002", "Fixtures & finish", "Material", "Vanity, toilet, mirror, lights", 1, "lot", 1650),
    ("JOB-002", "Fixtures & finish", "Labor", "Set fixtures and trim out", 10, "hr", None),
    ("JOB-002", "Permits & inspections", "Other", "Plumbing permit", 1, "ea", 185),
    ("JOB-003", "Estimating & admin", "Labor", "Site visit and quote", 2, "hr", None),
    ("JOB-003", "Tile", "Material", "Subway tile, 30 sq ft, plus thinset and grout", 30, "sq ft", 14),
    ("JOB-003", "Tile", "Labor", "Prep wall and set backsplash", 10, "hr", None),
]
import os, random
if os.environ.get("SHUFFLE"): random.seed(7); random.shuffle(est)
for i, row in enumerate(est, 5):
    for c, v in enumerate(row, 1): E.cell(row=i, column=c, value=v)
act = [
    (dt.date(2026, 8, 4), "JOB-001", "Estimating & admin", "Labor", "Quote", 3, None),
    (dt.date(2026, 8, 18), "JOB-001", "Site prep & demo", "Labor", "Tear off", 15, None),
    (dt.date(2026, 8, 18), "JOB-001", "Cleanup & dump runs", "Other", "Dumpster", None, 425),
    (dt.date(2026, 8, 18), "JOB-001", "Decking", "Material", "Deck boards (2 extra for waste)", None, 2600),
    (dt.date(2026, 8, 19), "JOB-001", "Decking", "Material", "Fasteners", None, 228),
    (dt.date(2026, 8, 19), "JOB-001", "Framing", "Material", "Joists (needed 14, not 10)", None, 336),
    (dt.date(2026, 8, 20), "JOB-001", "Framing", "Labor", "Joist replacement", 12, None),
    (dt.date(2026, 8, 25), "JOB-001", "Decking", "Labor", "Board install", 27, None),
    (dt.date(2026, 8, 25), "JOB-001", "Supply runs", "Labor", "Three lumberyard trips", 5, None),
    (dt.date(2026, 10, 6), "JOB-002", "Estimating & admin", "Labor", "Walkthrough and quote", 5, None),
    (dt.date(2026, 11, 2), "JOB-002", "Site prep & demo", "Labor", "Demo", 18, None),
    (dt.date(2026, 11, 5), "JOB-002", "Plumbing", "Subcontractor", "Plumber deposit", None, 1200),
    (dt.date(2026, 11, 9), "JOB-002", "Tile", "Material", "Tile order", None, 1415),
    (dt.date(2026, 11, 12), "JOB-002", "Drywall", "Labor", "Cement board", 9, None),
]
if os.environ.get("SHUFFLE"): random.shuffle(act)
for i, row in enumerate(act, 5):
    for c, v in enumerate(row, 1): A.cell(row=i, column=c, value=v)
C["A5"], C["B5"], C["C5"], C["D5"], C["E5"], C["F5"] = "JOB-002", dt.date(2026, 11, 10), "Add recessed niche in shower", 650, 280, "Yes"
pays = [("JOB-001", dt.date(2026, 8, 10), "Deposit", 2500), ("JOB-001", dt.date(2026, 8, 29), "Final", None),
        ("JOB-002", dt.date(2026, 10, 20), "Deposit", 4000)]
for i, row in enumerate(pays, 5):
    for c, v in enumerate(row, 1): P.cell(row=i, column=c, value=v)
P["D6"] = 4933.28; P["E6"] = "Final payment: contract total less deposit"

wb.move_sheet("Dashboard", -(len(wb.sheetnames) - 2))
wb.active = 0
wb.save(OUT)
print("saved", OUT)
