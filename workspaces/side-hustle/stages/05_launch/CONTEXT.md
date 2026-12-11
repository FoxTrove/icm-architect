# 05_launch - listing, store page, first posts

One job: put the tested product in front of buyers through Etsy search and Kyle's LinkedIn.

## Inputs
- Working (this run): `../04_build/output/test-log.md`
- Working (this run): `../03_buyer/output/buyer.md`
- Working (this run): `../02_validate/output/validation.md` (the 3 competitor ads to model)
- Reference (every run): `../../_shared/economics.md`

Do NOT load: `candidates/`, `_shared/source-video.md`.

## Process
1. If test-log.md does not start with `pass`, stop.
2. Write the Etsy listing in the chosen buyer's words: title with the search terms from 01, 13 tags, description that leads with the buyer's complaint and answers it, price from economics.md. Opt out of Offsite Ads.
3. Make 5 preview images and a 30 to 60 second walkthrough video (screen recording, or Claude plus Higgsfield, modelled on the 3 competitor ads).
4. Set up a direct checkout page for LinkedIn traffic.
5. Draft 3 LinkedIn posts that teach the problem the product solves (the product is the last line, not the first), in the existing content system's voice.
6. Kyle publishes the listing and the checkout page himself.

## Outputs
- `launch.md` -> `output/` (listing copy, tags, price, image and video files or links, checkout link, the 3 post drafts)

## Check
Kyle confirms the Etsy listing and the checkout page are live by buying nothing and viewing both in a logged-out browser window, then pastes both live URLs at the top of `launch.md`.
