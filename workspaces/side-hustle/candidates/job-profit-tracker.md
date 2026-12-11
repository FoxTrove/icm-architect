---
title: Contractor Job Costing & Estimate Tracker
description: small contractors and trades price jobs and see what each job really made, in Excel or Google Sheets
status: picked
---

# Contractor Job Costing & Estimate Tracker - price the job, then prove it made money

Gates are defined in `_shared/gates.md`; record evidence, not opinions. Researched 11 Dec 2026 (run 1).

| Gate | Result | Evidence |
|---|---|---|
| G1 Already sells | pass (estimate) | MightyTemplate: 2,813 lifetime sales, 9 listings, job costing $39, bundle $97 (etsy.com/shop/MightyTemplate). Jobspan: 2,920 sales, estimate calculator at $69.99 (etsy.com/shop/Jobspan). About 11 reviews each in the last 12 months x 20 to 30 sales per review = roughly 220 to 330 sales a year per shop, or about $800 to $1,900 a month. Estimate, not Everbee data. |
| G2 Price $20+ | pass | leaders at $39, $56.99 (SpreadWiseCo), $69.99, $97; long tail at $5 to $15 |
| G3 100+ reviews | pass | MightyTemplate 142, Jobspan 98, SpreadWiseCo 105, BocaBocaTemplates 674 (at $8.47) |
| G4 Boring problem | pass | every job, every week: contractors finish below their estimated margin and find out too late |
| G5 Buildable in a day | pass | a priced estimate that turns into a budget-vs-actual job record, plus a profit dashboard |
| G6 Ads live 60+ days | **fail** | 1 advertiser with an ad live 60+ days (coatandquote, 67 days); 6 others switched off within hours to 7 weeks. See `stages/02_validate/output/validation.md` |
| G7 FoxTrove fit | pass, high | job costing and margin control are core ops; contractors are the owners FoxTrove serves |

## What buyers complain about (for 03_buyer)

From competitors' 2 to 4 star reviews:
- breaks when you add rows or sort jobs after entering data ("kept breaking the functions"): MightyTemplate project management template
- slows down with a lot of data ("heavy document"): MightyTemplate project tracker
- too simple for real estimating ("not for comprehensive cost estimations"): Jobspan estimate calculator
- the schedule is incomplete and has no column to set which task comes first: Jobspan Gantt
- buyers need help setting it up; the 5-star reviews praise fast support: both shops

These become features: a table that survives inserting and sorting, a light file, an estimate that carries into the job's actuals, a guided setup tab.

## Notes

Buyer research: `stages/03_buyer/output/buyer.md` (run 1); recommended launch buyer is the small remodeler or trade who loses money on estimates.


Shortlisted in run 1; G6 fails. Kyle picked it on 11 Dec 2026, to be sold through Etsy search and LinkedIn with no paid ads.
