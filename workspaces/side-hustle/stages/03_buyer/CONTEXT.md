# 03_buyer - pick one buyer and their complaints

One job: find who buys this product and what the existing ones get wrong, then choose one buyer to launch to.

## Inputs
- Working (this run): `../02_validate/output/validation.md`
- Reference (every run): `../../_shared/fit.md`

Do NOT load: other candidates' files, `_shared/economics.md`.

## Process
1. If validation.md is missing or names no pick, stop and say so.
2. Read the 1 to 3 star reviews on the top 10 to 20 competing Etsy listings for the picked product. Quote the complaints word for word with the listing URL.
3. Search Reddit (r/smallbusiness, r/sweatystartup, r/Entrepreneur, trade-specific subs) for people describing the problem who haven't bought a tool yet. Record thread URLs.
4. Group what you found into 3 to 5 buyer types, each backed by at least 2 quotes.
5. Recommend one buyer to launch with, the reason they'd pick this over what exists, and the feature list: every recurring complaint becomes a feature.

## Outputs
- `buyer.md` -> `output/` (buyer types with quotes and links, the recommended buyer, the feature list)

## Check
Kyle picks the launch buyer and edits the feature list in place. A buyer type with fewer than 2 real quotes is cut.
