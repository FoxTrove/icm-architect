# Gates - what a product must pass before it gets built

The video's six rules, adjusted for Kyle: a candidate passes only with evidence written in its `candidates/` file. One home for these rules: stages link here, never restate them.

| # | Gate | Pass when | Evidence to record |
|---|---|---|---|
| G1 | Already sells | a comparable Etsy listing makes $2,000+/month, or 3+ listings make $500+/month each | listing URLs and the revenue figure from Everbee (or estimate: reviews x ~10 sales per review, flagged as an estimate) |
| G2 | Price | sells at $20 or more | competitor prices |
| G3 | Proof of buyers | the top listings have 100+ reviews between them | review counts |
| G4 | Boring problem | solves a recurring money or operations job, not a trend | one sentence: what job, how often |
| G5 | Buildable in a day | Kyle plus Claude can ship a better version in one working day | the 3 features that make it better |
| G6 | Someone keeps paying to advertise | 2+ advertisers with an ad live 60+ days in Meta's Ad Library | ad library links Kyle opened himself |
| G7 | FoxTrove fit | the buyer is someone Kyle's ops know-how and audience can reach (see [fit.md](fit.md)) | which edge applies |

G6 is checked in `02_validate`; the rest in `01_find`. A candidate that fails any gate gets `status: rejected` and a one-line reason; it stays on the shelf so it is never researched twice.

## Spending rules

- No paid ads until the product has 10 organic sales (Etsy search plus LinkedIn). Then a capped test: $10/day for 14 days, stopped early if cost per sale passes the product's net price.
- No tool subscription unless a stage needs it this week. Free first: Meta Ad Library, Etsy search, Reddit, Google Sheets.
