import uno, time, subprocess, os, sys, json
from com.sun.star.beans import PropertyValue
from com.sun.star.table import CellRangeAddress
here = os.path.abspath(".")
proc = subprocess.Popen(["soffice", "--headless", "--invisible", "--norestore",
    '--accept=socket,host=localhost,port=2002;urp;', f"-env:UserInstallation=file://{here}/lo_profile"])
local = uno.getComponentContext()
resolver = local.ServiceManager.createInstanceWithContext("com.sun.star.bridge.UnoUrlResolver", local)
for _ in range(60):
    try:
        ctx = resolver.resolve("uno:socket,host=localhost,port=2002;urp;StarOffice.ComponentContext"); break
    except Exception: time.sleep(1)
desktop = ctx.ServiceManager.createInstanceWithContext("com.sun.star.frame.Desktop", ctx)
def P(n, v): p = PropertyValue(); p.Name = n; p.Value = v; return p
doc = desktop.loadComponentFromURL(f"file://{here}/test.xlsx", "_blank", 0, (P("Hidden", True),))
sh = doc.Sheets
def g(s, a): doc.calculateAll(); c = sh.getByName(s).getCellRangeByName(a); return c.getString() if c.getType().value == "TEXT" or c.getFormula().startswith("=") and c.getString() and not c.getString().replace('.','',1).replace('-','',1).replace(',','').replace('$','').strip().isdigit() and c.getValue()==0 else c.getValue()
def v(s, a): doc.calculateAll(); return sh.getByName(s).getCellRangeByName(a).getValue()
def t(s, a): doc.calculateAll(); return sh.getByName(s).getCellRangeByName(a).getString()
def setv(s, a, val):
    c = sh.getByName(s).getCellRangeByName(a)
    if isinstance(val, str): c.setString(val)
    else: c.setValue(val)
def setd(s, a, d): sh.getByName(s).getCellRangeByName(a).setFormula(f"=DATE({d})")  # avoid; use value
R = {}
# Step 1: labor rate change
before = v("Jobs", "J5"); setv("Settings", "B5", 55); after = v("Jobs", "J5")
R["step1"] = {"JOB-001 quote at $45/hr": before, "at $55/hr": after}
setv("Settings", "B5", 45)
# Step 2: new job + estimate lines
J = "Jobs"
for col, val in zip("ABCDE", ["JOB-004", "Nguyen", "Kitchen refresh, 22 Birch Rd", "Remodel", "Estimating"]): setv(J, f"{col}8", val)
lines = [("Estimating & admin","Labor","Walkthrough and quote",3,"hr",None),
 ("Site prep & demo","Labor","Remove upper and lower cabinets",10,"hr",None),
 ("Electrical","Subcontractor","Add under-cabinet lighting circuit",1,"job",1800),
 ("Cabinets & trim","Material","Shaker cabinets, 14 boxes",1,"lot",6200),
 ("Cabinets & trim","Labor","Install cabinets and crown",28,"hr",None),
 ("Fixtures & finish","Subcontractor","Quartz countertop, template and install",1,"job",3400),
 ("Painting","Material","Paint and supplies",1,"lot",280),
 ("Painting","Labor","Prime and paint walls and ceiling",14,"hr",None),
 ("Supply runs","Labor","Supplier pickups",4,"hr",None),
 ("Cleanup & dump runs","Other","Dump fees",1,"ea",350)]
E = "Estimates"
for i, (ph, ty, de, q, u, uc) in enumerate(lines, 27):
    setv(E, f"A{i}", "JOB-004"); setv(E, f"B{i}", ph); setv(E, f"C{i}", ty); setv(E, f"D{i}", de); setv(E, f"E{i}", q); setv(E, f"F{i}", u)
    if uc is not None: setv(E, f"G{i}", uc)
R["step2"] = {"est cost": v(J, "I8"), "quote": v(J, "J8"), "est hours": v(J, "P8")}
# Step 3: in progress + actuals incl. an unplanned phase
setv(J, "E8", "In progress")
acts = [("Estimating & admin","Labor","Quote",3,None),("Site prep & demo","Labor","Demo",12,None),
 ("Cabinets & trim","Material","Cabinets (2 boxes upgraded)",None,6450),("Cabinets & trim","Labor","Install",34,None),
 ("Fixtures & finish","Subcontractor","Countertop",None,3400),("Electrical","Subcontractor","Lighting circuit",None,1800),
 ("Painting","Material","Paint",None,310),("Painting","Labor","Paint",12,None),("Supply runs","Labor","Pickups",6,None),
 ("Drywall","Labor","Patch walls behind old cabinets",6,None),("Drywall","Material","Patch materials",None,95),
 ("Cleanup & dump runs","Other","Dump fees",None,350)]
A = "Actuals"
for i, (ph, ty, de, h, amt) in enumerate(acts, 19):
    sh.getByName(A).getCellRangeByName(f"A{i}").setValue(46350 + i)
    setv(A, f"B{i}", "JOB-004"); setv(A, f"C{i}", ph); setv(A, f"D{i}", ty); setv(A, f"E{i}", de)
    if h is not None: setv(A, f"F{i}", h)
    if amt is not None: setv(A, f"G{i}", amt)
setv("Job Report", "B4", "JOB-004")
rep = {}
for r in range(15, 45):
    ph = t("Job Report", f"A{r}")
    if ph and (v("Job Report", f"D{r}") or v("Job Report", f"E{r}")):
        rep[ph] = [v("Job Report", f"B{r}"), v("Job Report", f"C{r}"), v("Job Report", f"D{r}"), v("Job Report", f"E{r}"), t("Job Report", f"H{r}")]
R["step3"] = {"actual cost": v(J, "M8"), "profit so far": v(J, "N8"), "report": rep}
snap = lambda: [round(v(J, f"{c}{r}"), 2) for r in range(5, 9) for c in "IJLMNPQT"] + [round(v("Dashboard", f"B{r}"), 4) for r in range(5, 12)]
base = snap()
# Step 4: sort Estimates by Phase
rng = sh.getByName(E).getCellRangeByName("A5:N3004")
fld = uno.createUnoStruct("com.sun.star.table.TableSortField"); fld.Field = 1; fld.IsAscending = True
desc = rng.createSortDescriptor()
for p in desc:
    if p.Name == "SortFields": p.Value = uno.Any("[]com.sun.star.table.TableSortField", (fld,))
    if p.Name == "ContainsHeader": p.Value = False
rng.sort(desc)
R["step4"] = {"first rows after sort": [t(E, f"B{r}") + " / " + t(E, f"A{r}") for r in range(5, 9)], "totals unchanged": snap() == base}
# Step 5: insert a row at 10 and copy row 9 into it
es = sh.getByName(E); es.Rows.insertByIndex(9, 1)  # new row 10
blank_formula = es.getCellRangeByName("H10").getFormula()
src = es.getCellRangeByName("A9:N9").getRangeAddress(); dst = es.getCellRangeByName("A10").getCellAddress()
es.copyRange(dst, src)
dup = [t(E, f"{c}10") for c in "ABCH"]
after_copy = snap()
sumifs = sh.getByName(J).getCellRangeByName("I5").getFormula()
es.Rows.removeByIndex(9, 1)
R["step5"] = {"inserted blank row H formula": blank_formula or "(empty)", "copied row": dup,
              "totals changed by the copy (expected, one extra line)": after_copy != base,
              "Jobs range after insert": sumifs[:80], "totals back after removing": snap() == base}
# Step 6: mark Done -> History
setv(J, "E8", "Done")
hist = {}
for r in range(5, 35):
    ph = t("History", f"A{r}")
    if ph and v("History", f"B{r}"): hist[ph] = [round(v("History", f"D{r}"), 2), t("History", f"E{r}")]
R["step6"] = {"history": hist, "Estimates suggested hrs for JOB-004 cabinets": None}
for r in range(5, 40):
    if t(E, f"A{r}") == "JOB-004" and t(E, f"B{r}") == "Cabinets & trim" and t(E, f"C{r}") == "Labor":
        R["step6"]["Estimates suggested hrs for JOB-004 cabinets"] = [v(E, f"E{r}"), v(E, f"L{r}"), v(E, f"M{r}")]
R["dashboard"] = {t("Dashboard", f"A{r}"): round(v("Dashboard", f"B{r}"), 4) for r in range(5, 12)}
# Save a copy for Google Sheets test
doc.storeToURL(f"file://{here}/after_walk.xlsx", (P("FilterName", "Calc MS Excel 2007 XML"),))
doc.close(True); proc.terminate()
print(json.dumps(R, indent=1, default=str))
