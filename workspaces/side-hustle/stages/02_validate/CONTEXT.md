# 02_validate - prove ads have run 60+ days

One job: check each shortlisted candidate against gate G6 and pick one product.

## Inputs
- Working (this run): `../01_find/output/shortlist.md`
- Reference (every run): `../../_shared/gates.md`

Do NOT load: `candidates/` files not on the shortlist, `_shared/fit.md` (already applied in 01).

## Process
1. If the shortlist is missing or empty, stop and say so.
2. For each candidate, search Meta's free Ad Library (https://www.facebook.com/ads/library/) through the Claude Chrome extension with the candidate's search terms. Record every advertiser selling a comparable product, the ad's start date, and whether it is still active.
3. A candidate passes G6 with 2+ advertisers whose ad has been live 60+ days. Write the result into its `candidates/` file; set `status: validated` or `status: rejected: <reason>`.
4. Pick the validated candidate with the strongest G1 plus G6 evidence and set it to `status: picked`. Ties go to the higher G7 fit.
5. Download or note the 3 longest-running competitor ads; stage 05 starts from them.

## Outputs
- `validation.md` -> `output/` (table per candidate, the pick, the reason, links to the 3 reference ads)

## Check
Kyle opens 2 of the ad library links himself and confirms the ads exist and match (the video's rule: cross-reference anything an AI found). If no candidate passes, return to 01_find with the next niches, or fall back to `candidates/debt-payoff-planner.md`.
