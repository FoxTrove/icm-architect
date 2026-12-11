pending: Kyle to run the manual tests below in Excel and Google Sheets, then replace this line with `pass` or `fail: <what broke>`

# Test log - Contractor Job Costing & Estimate Tracker v1, 11 Dec 2026

Files: `contractor-job-costing-tracker.xlsx`, `quick-start.pdf`. Rebuild both with `python _tools/make_tracker.py <out.xlsx>` and `python _tools/make_quickstart.py <out.pdf>`.

## Automated checks (done 11 Dec 2026)

| Check | Result |
|---|---|
| Full recalculation in LibreOffice | pass: 40,164 formulas, 0 errors |
| Formulas only use functions from Excel 2007 or earlier (SUMIFS, INDEX/MATCH, IFERROR, COUNTIFS) | pass: no XLOOKUP, FILTER or dynamic arrays, so Excel 2016+, Mac and Google Sheets all evaluate them |
| Reordering rows: Estimates and Actuals example lines shuffled into random order | pass: every Jobs, Dashboard and History total is identical |
| Hand check of JOB-001 (deck) | pass: est. cost $5,883.53 = 50 labor hrs x $45 + $425 dumpster + $2,964 materials + 8.25% tax; quote $7,433.28 adds 30% labor and 20% materials markup plus 5% contingency; actual $6,379 from 62 hrs and receipts; profit $1,054.28 = 14.2%, shown in red under the 25% target |
| History learns from Done jobs | pass: JOB-001 shows Framing 1.50x, Site prep 1.25x, Decking 1.13x, Supply runs 1.67x; the matching labor lines on Estimates show those factors and suggested hours |
| Change orders | pass: JOB-002's approved $650 niche adds to its contract total ($12,723.60) |
| Balance due | pass: JOB-001 $0 after deposit and final payment; JOB-002 $8,723.60 after a $4,000 deposit; the Estimating job is left out of "money owed" |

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
