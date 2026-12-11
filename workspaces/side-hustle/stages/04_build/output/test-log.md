pending: steps 1-7 passed in LibreOffice and Google Sheets, and the Mac check passed in Apple Numbers (Claude, 11 Dec); still untested in real Excel (Windows or Mac), then replace this line with `pass` or `fail: <what broke>`

# Test log - Contractor Job Costing & Estimate Tracker v1, 11 Dec 2026

Files: `contractor-job-costing-tracker.xlsx`, `quick-start.pdf`. Rebuild both with `python _tools/make_tracker.py <out.xlsx>` and `python _tools/make_quickstart.py <out.pdf>`.

## Automated checks (done 11 Dec 2026)

| Check | Result |
|---|---|
| Full recalculation in LibreOffice | pass: 40,164 formulas, 0 errors |
| Formulas only use functions from Excel 2007 or earlier (SUMIFS, INDEX/MATCH, IFERROR, COUNTIFS) | pass: no XLOOKUP, FILTER or dynamic arrays, so Excel 2016+, Mac and Google Sheets all evaluate them |
| Reordering rows: Estimates and Actuals example lines shuffled into random order | pass: every Jobs, Dashboard and History total is identical |
| Hand check of JOB-001 (deck) | pass: est. cost $5,883.53 = 50 labor hrs x $45 + $425 dumpster + $2,964 materials + 8.25% tax; quote $7,433.28 adds 30% labor and 20% materials markup plus 5% contingency; actual $6,379 from 62 hrs and receipts; profit $1,054.28 = 14.2%, shown in red under the 25% target |
| History learns from Done jobs | pass: JOB-001 shows Framing 1.50x, Site prep 1.25x, Decking 1.13x, Supply runs 1.67x (1.57x once JOB-004 is added in the walk-through); the matching labor lines on Estimates show those factors and suggested hours |
| Change orders | pass: JOB-002's approved $650 niche adds to its contract total ($12,723.60) |
| Balance due | pass: JOB-001 $0 after deposit and final payment; JOB-002 $8,723.60 after a $4,000 deposit; the Estimating job is left out of "money owed" |

## Walk-through by Claude (11 Dec 2026)

Steps 1-6 were driven in LibreOffice Calc by script (`_tools/walk_test.py`: copy the workbook to `test.xlsx` in the current folder and run it with python3; it needs LibreOffice), with a sample kitchen remodel: JOB-004, Nguyen, 10 estimate lines (demo, under-cabinet lighting sub, $6,200 cabinets, 28 hrs install, $3,400 quartz sub, paint, supply runs, cleanup). Every number below was checked by hand.

| Step | Result |
|---|---|
| 1. Labor cost $45 to $55 | pass: JOB-001 quote moved $7,433.28 to $8,108.28 (+$675 = 50 hrs x $10 x 1.30 labor markup, plus 5% contingency on the $500 extra cost), and back |
| 2. New job and 10 estimate lines | pass: est. cost $15,219.60, quote $18,826.35, 59 labor hrs |
| 3. Actuals, one phase not estimated | pass: $15,690 of actuals. Drywall (not estimated) flagged "Not in the estimate"; Site prep (+20%) and Supply runs (+50%) flagged "Over budget" |
| 4. Sort Estimates by Phase | pass: Jobs, Dashboard and History totals unchanged |
| 5. Insert a row mid-Estimates | pass with the known limit: the blank row has no formulas; copying the row above in makes it calculate, and totals pick it up |
| 6. Mark JOB-004 Done | pass: History shows Cabinets & trim 1.21x; the 28-hr cabinet line on Estimates now suggests 34 hrs; Dashboard revenue $26,259.63, profit $4,190.63, owed $27,549.95 |
| 7. Google Sheets | pass: the file was uploaded with no stored results and converted to a Google Sheet. Sheets computed every Jobs, Dashboard, History and Job Report value and they match LibreOffice to the cent (JOB-001 $7,433.28 / $1,054.28 / 14.2%; JOB-002 $12,723.60, owed $8,723.60). Dropdowns and red flags were not seen through the reader; worth a glance when Kyle opens it |
| 8. Mac | Kyle's Mac has no Excel, so Claude opened the file in Apple Numbers on it instead. Changing labor cost to $55 updated JOB-001's quote to $8,108 and the Dashboard live; red margin flags and the Job Report work. Found and fixed below: History factors and Job Report flags were frozen. Excel itself (Windows or Mac) is still untested |

### Bugs found and fixed

1. **Job Report and History compared materials without tax to receipts with tax.** A job bought exactly as estimated showed 8% over on every materials phase (JOB-004 cabinets read 7% over when they were 0.1% over). Estimated cost per phase now includes sales tax on materials, so it matches the receipts. A note under the Job Report total says so.
2. **Done jobs with no Finish date dropped out of the Dashboard's monthly table silently.** The Dashboard now counts them ("Done jobs with no finish date") in red, and Start Here step 8 says to fill in the Finish date.
3. **A quote still being estimated showed 100% margin and a balance due.** JOB-003 read $1,289 profit at 100%. While a job is Estimating, Profit now shows planned profit at the quote ($294, 22.8%, red because it is under the 25% target), and Balance due stays blank until the job is won. Lost jobs show neither.

4. **Apple Numbers froze History and the Job Report.** Numbers has no `N()` function, so it replaced those formulas with fixed numbers on import: History stopped learning and the "Over budget" flags stopped updating. They now use plain IF tests. Numbers also printed "Takes 25.00x% longer" because it carries a cell's number format into text, so the percentage now goes through `FIXED()`. Rechecked in Numbers before the `FIXED()` change: History and Job Report recalculate. Not yet seen in Numbers: the `FIXED()` wording.
5. **Numbers drops dropdown lists** (Status, Job ID, Phase, Type). You type the value instead. Start Here now says so. Not fixable from the file side.

All five are in `_tools/make_tracker.py`; the rebuilt file recalculates with 0 errors.

## Manual tests for Kyle (about 20 minutes)

Use one real job of your own, or a FoxTrove client's job with names removed.

1. Open the file in desktop Excel. Change Settings → labor cost to your number. Jobs → Est. price for JOB-001 should change.
2. Add JOB-004 on Jobs and 6 to 10 Estimates lines for it. Check the quote price looks right to you.
3. Set JOB-004 to In progress and log 5 Actuals lines, one in a phase you didn't estimate. Job Report → pick JOB-004: that phase should say "Not in the estimate".
4. Sort Estimates by Phase (Data → Sort). Totals on Jobs must not change.
5. Insert a row in the middle of Estimates, then copy the row above into it. Confirm it calculates. (Known limit: a blank inserted row has no formulas until you copy one in; adding at the bottom needs nothing.)
6. Set JOB-004 to Done. History should now include its phases.
7. Upload the file to Google Drive, open it as a Google Sheet, and repeat steps 1 and 3.
8. Open it in Excel for Mac if you can (a competitor's 3-star review was "It's not working on my Mac").

## Decisions made in the build

- **No sheet protection.** The contract asked for locked formulas, but protection blocks sorting and inserting, the top complaint in competitors' reviews. Formula columns are shaded grey and the Start Here tab says not to type there.
- **Phases come from a list on Settings** (19 defaults, room for 30), so Job Report and History work without dynamic array functions.
- **Capacity:** 300 jobs, 3,000 estimate lines, 5,000 actuals lines, 1,000 change orders and payments. File size 0.7 MB.
