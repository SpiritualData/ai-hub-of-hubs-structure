# Plan a request into pieces

**Purpose:** Turn a request into pieces that can be done and checked, each with the worker category that fits it, and replan from what failed.

Breadcrumb: [Top](../../../../esoi/README.md) > [Intelligence](../../README.md) > [The Mind](../README.md) > Plan a request into pieces

Part of [The Mind](../README.md)

## [Plan a request into pieces](README.md) (`plan-a-request-into-pieces`)

**Approach:** Break the request into pieces, each with the sub-goal it must meet and one worker category, and plan again only the pieces that failed when the goal was unmet; the arms differ in how they read the request (by its words, or by a model), not in what they return.

**Application question:** What do you want done, and what must the plan achieve?

**Out of scope:** Doing a piece (Delegation hands it on), and setting the target of the request (Metric Translation).

- **Problems:**
  - **[One prompt carries every instruction](../SPECS.md#hprob-one-prompt-carries-every-instruction):** As standing instructions and corrections pile up, they are often all added to every task's prompt, so cost grows and quality can fall.
- **Ideals:**
  - **[Only the instructions a task needs](../SPECS.md#hideal-only-the-instructions-a-task-needs):** Each task is given the instructions that bear on it and no others, so quality holds and cost stays low as the system learns more.
- **Uses:** [Send model calls through one path](../../../world/SPECS.md#send-model-calls-through-one-path)
- **Used by:** [Route a request](../request_router/README.md), [Plan and respond to a request](../../SPECS.md#plan-and-respond-to-a-request)
- **Entry call:** `hubofhubs.run("plan-a-request-into-pieces", {'request': 'what is the latest Rust version?'})`
- **Selected implementation:** **[Split and Route by Cues](SPECS.md#plan-a-request-into-piecescue_router):** Splits a request at numbered or bulleted steps and at "then", and routes each piece to a worker category by the words it uses (an edit verb, a literature word, a question or freshness word); on a replan it plans only the pieces that failed.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-plan-a-request-into-pieces):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.5), (labelled-answer-check, 0.5)]
  - **Measured by:**
    - **[measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[labelled-answer-check](../../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)**
- Implemented by: [`hubofhubs/intelligence/__init__.py`](../../__init__.py), [`hubofhubs/intelligence/critical_thinking/__init__.py`](../../critical_thinking/__init__.py), [`hubofhubs/intelligence/critical_thinking/context_sufficiency/__init__.py`](../../critical_thinking/context_sufficiency/__init__.py), [`hubofhubs/intelligence/critical_thinking/context_sufficiency/interface.py`](../../critical_thinking/context_sufficiency/interface.py), [`hubofhubs/intelligence/critical_thinking/context_sufficiency/judge.py`](../../critical_thinking/context_sufficiency/judge.py), [`hubofhubs/intelligence/critical_thinking/context_sufficiency/tests/test_judge.py`](../../critical_thinking/context_sufficiency/tests/test_judge.py), [`hubofhubs/intelligence/critical_thinking/decision_check/__init__.py`](../../critical_thinking/decision_check/__init__.py), [`hubofhubs/intelligence/critical_thinking/decision_check/agreement.py`](../../critical_thinking/decision_check/agreement.py) and 340 more

### Top implementations of Plan a request into pieces

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Split and Route by Cues (`cue_router`) | 64% (67 of 105 cases) | free | selected |
| 2 | One Piece, No Worker (`one_piece`) | 23% (24 of 105 cases) | free |  |

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-plan-a-request-into-pieces)**. Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Split and Route by Cues](SPECS.md#plan-a-request-into-piecescue_router)** | `plan-a-request-into-pieces:cue_router` | Splits a request at numbered or bulleted steps and at "then", and routes each piece to a worker category by the words it uses (an edit verb, a literature word, a question or freshness word); on a replan it plans only the pieces that failed. | [`planning.py`](planning.py) | selected | none |
| **[One Piece, No Worker](SPECS.md#plan-a-request-into-piecesone_piece)** | `plan-a-request-into-pieces:one_piece` | The whole request as one piece with no worker. | [`planning.py`](planning.py) |  | none |
| **[Plan by a Model](SPECS.md#plan-a-request-into-piecesmodel_planner)** | `plan-a-request-into-pieces:model_planner` | Asks one model call, through Model Plumbing, to break the request into pieces and name the worker category of each from a closed list, reading the request, the context view, the target, the guidance and what failed last time; a reply that is not a usable plan raises an error and is never repaired by guessing. | [`model_planner.py`](model_planner.py) |  | [Send model calls through one path](../../../world/SPECS.md#send-model-calls-through-one-path) |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-plan-a-request-into-pieces):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use. (leader `cue_router`, 67 of 105 cases)

## Where to go next

- Up: [hubofhubs](../../../README.md)
- Intent: [The Mind](../README.md)
- Repository: [top README](../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
