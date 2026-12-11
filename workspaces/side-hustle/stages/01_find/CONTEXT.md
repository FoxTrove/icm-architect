# 01_find - shortlist products that already sell

One job: turn Etsy sales data into a shortlist of candidates that pass gates G1 to G5 and G7.

## Inputs
- Reference (every run): `../../_shared/gates.md`
- Reference (every run): `../../_shared/fit.md`
- Reference (every run): `../../candidates/_index.md`

Do NOT load: `_shared/source-video.md`, `_shared/economics.md`, other stages' outputs.

## Process
1. Read the candidates index so no idea is researched twice.
2. With Everbee connected to Claude (or by hand in Etsy search if not), pull the top digital listings and search keywords for small-business templates: profit, pricing, job costing, cash flow, client tracker, invoice, bookkeeping. Add any niche the data surfaces.
3. For each promising product, copy `_templates/candidate.md` into `candidates/<slug>.md` (or update the existing file) and fill G1 to G5 and G7 with evidence. Mark revenue figures that are estimates.
4. Set `status: shortlisted` for each candidate that passes those gates, `status: rejected: <reason>` for each that fails.
5. Run `python -I _tools/index.py candidates`.
6. Write the shortlist: up to 5 candidates, best first, one line each on why.

## Outputs
- `shortlist.md` -> `output/`
- updated files in `candidates/`

## Check
Kyle opens the top listing for each shortlisted candidate on Etsy and confirms it exists, the price is right and the reviews are real. At least 3 candidates must survive; if not, widen the niche list and rerun step 2.
