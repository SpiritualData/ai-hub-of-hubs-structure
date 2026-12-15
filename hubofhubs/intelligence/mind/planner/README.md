# Planner

**Purpose:** Turn a request into pieces that can be done and checked, each with the worker category that fits it, and replan from what failed.

Breadcrumb: [Top](../../../../esoi/README.md) > [How the AI processes information](../../README.md) > [What the Mind sees and does for one request](../README.md) > Planner

Part of [What the Mind sees and does for one request](../README.md)

## Planner (`planner`)

- Out of scope: Doing a piece (Delegation hands it on), and setting the target of the request (Metric Translation).
- Delegates to: delegation, metric-translation
- Entry call: `hubofhubs.run("planner", {'request': 'what is the latest Rust version?'})`
- Selected implementation: Split and route by cues (`cue_router`)
- Metric: Requests routed to the right worker
- Implemented by: [`hubofhubs/intelligence/__init__.py`](../../__init__.py), [`hubofhubs/intelligence/critical_thinking/__init__.py`](../../critical_thinking/__init__.py), [`hubofhubs/intelligence/critical_thinking/decision_check/__init__.py`](../../critical_thinking/decision_check/__init__.py), [`hubofhubs/intelligence/critical_thinking/decision_check/agreement.py`](../../critical_thinking/decision_check/agreement.py), [`hubofhubs/intelligence/critical_thinking/decision_check/checks.py`](../../critical_thinking/decision_check/checks.py), [`hubofhubs/intelligence/critical_thinking/decision_check/interface.py`](../../critical_thinking/decision_check/interface.py), [`hubofhubs/intelligence/critical_thinking/decision_check/mistakes.py`](../../critical_thinking/decision_check/mistakes.py), [`hubofhubs/intelligence/critical_thinking/decision_check/remainder.py`](../../critical_thinking/decision_check/remainder.py) and 323 more

### Top implementations of Planner

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Split and route by cues (`cue_router`) | 64% (67 of 105 cases) | free | selected |
| 2 | One piece, no worker (`one_piece`) | 23% (24 of 105 cases) | free |  |

**How it is scored:** Requests routed to the right worker. Each request goes to the worker category the seat that owns that kind of request measures on (web search, Science, file editing, or none).
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Split and route by cues | `planner:cue_router` | Splits a request at numbered or bulleted steps and at "then", and routes each piece to a worker category by the words it uses (an edit verb, a literature word, a question or freshness word); on a replan it plans only the pieces that failed. | [`planning.py`](planning.py) | selected |
| One piece, no worker | `planner:one_piece` | The whole request as one piece with no worker. | [`planning.py`](planning.py) |  |
| Plan by a model | `planner:model_planner` | Asks one model call, through Model Plumbing, to break the request into pieces and name the worker category of each from a closed list, reading the request, the context view, the target, the guidance and what failed last time; a reply that is not a usable plan raises an error and is never repaired by guessing. | [`model_planner.py`](model_planner.py) |  |

## Metrics

- Requests routed to the right worker (`metric-request-planner`): Each request goes to the worker category the seat that owns that kind of request measures on (web search, Science, file editing, or none). (leader `cue_router`, 67 of 105 cases)

## Where to go next

- Up: [hubofhubs](../../../README.md)
- Intent: [What the Mind sees and does for one request](../README.md)
- Repository: [top README](../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
