# Side Hustle - a $1,000/month digital product, run as a pipeline

This workspace finds, validates, builds and sells one spreadsheet product until it nets $1,000 a month for Kyle (FoxTrove), outside client hours.

## Where things live

| Folder | What it holds |
|---|---|
| `stages/` | the pipeline, in execution order (see [CONTEXT.md](CONTEXT.md)) |
| `candidates/` | shelf: one file per product idea, with its gate scores and status |
| `_shared/` | factory: the pick, the gates, the money math, Kyle's fit, the source video |
| `_templates/` | blank starters: a new candidate is a copy of `candidate.md` |
| `_tools/` | `links.py` checks links and input paths; `index.py` rebuilds `candidates/_index.md` |

## Route by what just happened

| If | Go to | Then stop at |
|---|---|---|
| asking "what are we doing and why" | [recommendation](_shared/recommendation.md) | nothing to check |
| starting a new run | [01_find](stages/01_find/CONTEXT.md) | the stage's check |
| a stage passed its check | the next numbered stage | that stage's check |
| a new product idea comes up | copy `_templates/candidate.md` into `candidates/`, then run `python -I _tools/index.py candidates` | Kyle reads it |
| asked for status | scan `stages/*/output/`, any `check.md`, and `candidates/_index.md` | report what exists |
| it's Sunday | [06_measure](stages/06_measure/CONTEXT.md) | the keep/fix/kill call |

## The one rule

Nothing moves to the next stage until the last one's check passes. No ad money is spent before `05_launch` has produced organic sales (see [gates](_shared/gates.md)).
