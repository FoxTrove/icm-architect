# Side Hustle - the pipeline

The flow in one line: find what already sells, prove someone keeps paying to advertise it, find the buyer nobody serves, build it with Claude, sell it, measure weekly.

| Stage | Job |
|---|---|
| `01_find` | shortlist products that already sell |
| `02_validate` | prove ads have run 60+ days |
| `03_buyer` | pick one buyer and their complaints |
| `04_build` | Claude builds it; Kyle tests it |
| `05_launch` | listing, store page, first posts |
| `06_measure` | weekly scorecard; keep, fix or kill |

Each stage's own `CONTEXT.md` holds its inputs, outputs and check. Stages 01 to 05 run once per product. Stage 06 runs every week. After the first product is live, a second product re-enters at `01_find` with the same factory.

Factory (stable, every run): `_shared/recommendation.md`, `_shared/gates.md`, `_shared/economics.md`, `_shared/fit.md`, `_shared/source-video.md`
Shelf (accumulates): `candidates/`, one file per idea, status `idea → shortlisted → validated → picked → live`, or `rejected`
Product (new each run): each stage's `output/`

Status is whatever exists: a stage is complete when its `output/` holds an artifact and any `check.md` there says pass. The `.gitkeep` placeholder does not count.
