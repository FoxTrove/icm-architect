# 04_build - Claude builds it; Kyle tests it

One job: build the spreadsheet for the chosen buyer and prove it works before anyone pays for it.

## Inputs
- Working (this run): `../03_buyer/output/buyer.md`

Do NOT load: `_shared/source-video.md`, ad research, other candidates.

## Process
1. If buyer.md has no chosen buyer or no feature list, stop and say so.
2. Build the workbook to the feature list. It must: open with a "Start here" tab; keep inputs in one colour and formulas shaded in another (no sheet protection: it blocks sorting); include a check tab that proves the totals tie out; work in both Excel (.xlsx) and Google Sheets (no Excel-only functions).
3. Write a one-page quick-start guide (PDF) the buyer gets with the file. The current build is scripted: run `python _tools/make_tracker.py stages/04_build/output/contractor-job-costing-tracker.xlsx` and `python _tools/make_quickstart.py stages/04_build/output/quick-start.pdf`.
4. Write a test log: enter one real month of job data (Kyle's own, or a FoxTrove client's with names removed), change three inputs, and record what each output did.

## Outputs
- `contractor-job-costing-tracker.xlsx` -> `output/`
- `quick-start.pdf` -> `output/`
- `test-log.md` -> `output/`

## Check
Kyle opens the file in Excel and in Google Sheets, runs the test log's steps, and writes `pass` as the first line of `test-log.md`, or `fail: <what broke>` to send it back to step 2.
