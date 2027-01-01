# planner

Breadcrumb: [Top](../../../../esoi/README.md) > [Intelligence](../../README.md) > [The Mind](../README.md) > planner

Part of [The Mind](../README.md)

## [Plan a request into pieces](README.md) ([`plan-a-request-into-pieces`](SPECS.md#plan-a-request-into-pieces))

**Purpose:** Turn a request into pieces that can be done and checked, each with the worker category that fits it, and replan from what failed.

**Approach:** Break the request into pieces, each with the sub-goal it must meet and one worker category, and plan again only the pieces that failed when the goal was unmet; the arms differ in how they read the request, not in what they return.

**Out of scope:** Doing a piece (Delegation hands it on), and setting the target of the request (Metric Translation).

- **Problems:**
  - **[One prompt carries every instruction](../SPECS.md#hprob-one-prompt-carries-every-instruction):** As standing instructions and corrections pile up, they are often all added to every task's prompt, so cost grows and quality can fall.
- **Ideals:**
  - **[Only the instructions a task needs](../SPECS.md#hideal-only-the-instructions-a-task-needs):** Each task is given the instructions that bear on it and no others, so quality holds and cost stays low as the system learns more.
- **Uses:** [Send model calls through one path](../../../world/SPECS.md#send-model-calls-through-one-path)
- **Used by:** [Replan the pieces that did not deliver](README.md), [Route a request](../request_router/README.md), [Plan and respond to a request](../../SPECS.md#plan-and-respond-to-a-request)
- **Entry call:** `hubofhubs.run("plan-a-request-into-pieces", {'request': 'what is the latest Rust version?'})`
- **Selected implementation:** **[Split and Route by Cues](SPECS.md#plan-a-request-into-piecescue_router):** Splits a request at numbered or bulleted steps and at "then", and routes each piece to a worker category by the words it uses (an edit verb, a literature word, a question or freshness word); on a replan it plans only the pieces that failed.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-plan-a-request-into-pieces):** Eighty-one requests taken from other seats' own case sets (evaluation/request_planning/build_cases.py): twenty search-the-web questions, twenty literature questions, twenty coding goals, twenty requests that need no context and one two-step request. One number: the share routed to the right worker. Cannot see: The labels are the seat each request came from, not a person's judgment of the best worker; a request that needs several workers is one case.
  - **Formula:** [(measurement-harness, 0.5), (labelled-answer-check, 0.5)]
  - **Measured by:**
    - **[measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[labelled-answer-check](../../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)**
- Implemented by: [`hubofhubs/intelligence/mind/planner/__init__.py`](__init__.py), [`hubofhubs/intelligence/mind/planner/interface.py`](interface.py), [`hubofhubs/intelligence/mind/planner/plan.py`](plan.py), [`hubofhubs/intelligence/mind/planner/planning.py`](planning.py), [`hubofhubs/intelligence/mind/planner/replan.py`](replan.py), [`hubofhubs/intelligence/mind/planner/schema.py`](schema.py), [`hubofhubs/intelligence/mind/planner/solution_pieces.py`](solution_pieces.py), [`hubofhubs/intelligence/mind/planner/staged_plan.py`](staged_plan.py) and 430 more

### Top implementations of Plan a request into pieces

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Split and Route by Cues (`cue_router`) | 64% (67 of 105 cases) | free | selected |
| 2 | One Piece, No Worker (`one_piece`) | 23% (24 of 105 cases) | free |  |

How sure: the lead of `cue_router` is large enough to expect it on other cases like these.

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-plan-a-request-into-pieces)**. Eighty-one requests taken from other seats' own case sets (evaluation/request_planning/build_cases.py): twenty search-the-web questions, twenty literature questions, twenty coding goals, twenty requests that need no context and one two-step request.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## [Replan the pieces that did not deliver](README.md) ([`replan-the-pieces-that-did-not-deliver`](SPECS.md#replan-the-pieces-that-did-not-deliver))

**Purpose:** Turn an attempt that fell short into a new plan for what is left, without redoing what worked.

**Approach:** Read from the last attempt's results which pieces were refused, failed or fell short of their sub-goal, tell the Planner those and why, and plan only them again.

**Out of scope:** Deciding whether another attempt is worth making, setting the target of the request, and doing a piece.

- **Problems:**
  - **[A retry forgets what already worked](../SPECS.md#hprob-a-retry-forgets-what-already-worked):** After an attempt that fell short, a plan is made again for the whole request, so work that succeeded is done twice or the failure is not told to the Planner.
- **Ideals:**
  - **[A retry does only what is left](../SPECS.md#hideal-a-retry-does-only-what-is-left):** A second attempt plans only the pieces the first did not deliver, and says why.
  - **[The Mind only applies solutions](../SPECS.md#hideal-the-mind-only-applies-solutions):** Every action of the Mind is the application of a solution, and what the Mind itself does is choose which one.
- **Uses:** [Plan a request into pieces](README.md)
- **Used by:** [Plan and respond to a request](../../SPECS.md#plan-and-respond-to-a-request)
- **Entry call:** `hubofhubs.run("replan-the-pieces-that-did-not-deliver", ...)`
- **Selected implementation:** **[Plan Again What Failed](SPECS.md#replan-the-pieces-that-did-not-deliverplan_again_what_failed):** Collects the pieces of the last attempt that were refused, failed or said they did not meet their sub-goal, adds the pieces that fell short of their own solution's target, and calls the Planner with that list and the reason as what is unmet, so a piece that met its sub-goal is not planned again.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-replan-the-pieces-that-did-not-deliver):** Written cases (hubofhubs/intelligence/mind/planner/tests/test_replanning.py) over a recording Planner: a refused, a failed and an unmet result each count as not delivered and a met one and one with no answer do not, the Planner is given the failed and the short pieces with the reason and plans only those, and a plain plan call passes through. One number: the share of cases that pass. Cannot see: how well a real Planner uses the list it is given.
  - **Formula:** [(measurement-harness, 0.5), (scripted-check, 0.5)]
  - **Measured by:**
    - **[measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
- Implemented by: [`hubofhubs/intelligence/mind/planner/__init__.py`](__init__.py), [`hubofhubs/intelligence/mind/planner/interface.py`](interface.py), [`hubofhubs/intelligence/mind/planner/plan.py`](plan.py), [`hubofhubs/intelligence/mind/planner/planning.py`](planning.py), [`hubofhubs/intelligence/mind/planner/replan.py`](replan.py), [`hubofhubs/intelligence/mind/planner/schema.py`](schema.py), [`hubofhubs/intelligence/mind/planner/solution_pieces.py`](solution_pieces.py), [`hubofhubs/intelligence/mind/planner/staged_plan.py`](staged_plan.py) and 430 more

### Top implementations of Replan the pieces that did not deliver

| Implementation | Result | In use |
|---|---|---|
| Plan Again What Failed (`plan_again_what_failed`) | not measured | selected |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-replan-the-pieces-that-did-not-deliver)**. Written cases (hubofhubs/intelligence/mind/planner/tests/test_replanning.py) over a recording Planner: a refused, a failed and an unmet result each count as not delivered and a met one and one with no answer do not, the Planner is given the failed and the short pieces with the reason and plans only those, and a plain plan call passes through.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## [Carry out dependent tasks in order](README.md) ([`carry-out-dependent-tasks-in-order`](SPECS.md#carry-out-dependent-tasks-in-order))

**Purpose:** Let one message ask for several things that build on each other and get them done in the right order.

**Approach:** Say for each task of a request which tasks it needs, start each as soon as all of those have succeeded, run the rest side by side, and hold every task whose need failed or is still waiting for a yes.

**Out of scope:** Choosing which worker does a task, and requests sent as separate messages.

- **Problems:**
  - **[Dependent tasks run out of order](SPECS.md#hprob-dependent-tasks-run-out-of-order):** One message asks for several things that build on each other, and a later one runs before an earlier one finished, after it failed or while it still waits for a yes.
- **Ideals:**
  - **[One ask, finished in order](SPECS.md#hideal-one-ask-finished-in-order):** A person says everything they want at once and the order it needs is taken care of.
- **Used by:** [Plan and respond to a request](../../SPECS.md#plan-and-respond-to-a-request)
- **Entry call:** `hubofhubs.run("carry-out-dependent-tasks-in-order", ...)`
- **Selected implementation:** **[Needs Graph](SPECS.md#carry-out-dependent-tasks-in-orderneeds_graph):** Each task names the tasks it needs; readiness is computed from their outcomes by rule, with staged lists read as the same graph.
- **Metric:** **[Judge response quality](SPECS.md#metric-for-carry-out-dependent-tasks-in-order):** Judge a piece of work against the criteria that apply to it.
  - **Formula:** [(measurement-harness, 0.5), (judge-response-quality, 0.5)]
  - **Measured by:**
    - **[measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[Judge response quality](../../critical_thinking/response_quality/README.md):** Judge a piece of work against the criteria that apply to it.
- Implemented by: [`hubofhubs/intelligence/mind/planner/staged_plan.py`](staged_plan.py)

### Top implementations of Carry out dependent tasks in order

| Implementation | Result | In use |
|---|---|---|
| Needs Graph (`needs_graph`) | not measured | selected |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Judge response quality](SPECS.md#metric-for-carry-out-dependent-tasks-in-order)**. Judge a piece of work against the criteria that apply to it.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Diagram

Each arrow points to a solution that uses the outputs of the one it comes from, and its label names those outputs.

```mermaid
flowchart LR
    accTitle: How the solutions of mind connect
    accDescr: 2 solutions and 1 arrow. Each arrow runs from a solution to one that uses what it gives. The list below the diagram says the same in words.
    s0["Plan a request into pieces<br/>(plan-a-request-into-pieces)"]
    s1["Replan the pieces that did not deliver<br/>(replan-the-pieces-that-did-not-deliver)"]
    s0 -->|"pieces"| s1
```

The same in words:

- Plan a request into pieces gives pieces to Replan the pieces that did not deliver

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Split and Route by Cues](SPECS.md#plan-a-request-into-piecescue_router)** | `plan-a-request-into-pieces:cue_router` | Splits a request at numbered or bulleted steps and at "then", and routes each piece to a worker category by the words it uses (an edit verb, a literature word, a question or freshness word); on a replan it plans only the pieces that failed. | [`planning.py`](planning.py) | selected | none |
| **[One Piece, No Worker](SPECS.md#plan-a-request-into-piecesone_piece)** | `plan-a-request-into-pieces:one_piece` | The whole request as one piece with no worker. | [`planning.py`](planning.py) |  | none |
| **[Plan by a Model](SPECS.md#plan-a-request-into-piecesmodel_planner)** | `plan-a-request-into-pieces:model_planner` | Asks one model call, through Model Plumbing, to break the request into pieces and name the worker category of each from a closed list, reading the request, the context view, the target, the guidance and what failed last time; a reply that is not a usable plan raises an error and is never repaired by guessing. | no code yet |  | [Send model calls through one path](../../../world/SPECS.md#send-model-calls-through-one-path) |
| **[Plan Again What Failed](SPECS.md#replan-the-pieces-that-did-not-deliverplan_again_what_failed)** | `replan-the-pieces-that-did-not-deliver:plan_again_what_failed` | Collects the pieces of the last attempt that were refused, failed or said they did not meet their sub-goal, adds the pieces that fell short of their own solution's target, and calls the Planner with that list and the reason as what is unmet, so a piece that met its sub-goal is not planned again. | [`replan.py`](replan.py) | selected | [Plan a request into pieces](README.md) |
| **[Needs Graph](SPECS.md#carry-out-dependent-tasks-in-orderneeds_graph)** | `carry-out-dependent-tasks-in-order:needs_graph` | Each task names the tasks it needs; readiness is computed from their outcomes by rule, with staged lists read as the same graph. | [`staged_plan.py`](staged_plan.py) | selected | none |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-plan-a-request-into-pieces):** Eighty-one requests taken from other seats' own case sets (evaluation/request_planning/build_cases.py): twenty search-the-web questions, twenty literature questions, twenty coding goals, twenty requests that need no context and one two-step request. One number: the share routed to the right worker. Cannot see: The labels are the seat each request came from, not a person's judgment of the best worker; a request that needs several workers is one case. (leader `cue_router`, 67 of 105 cases)
- **[Measure implementations on real cases](SPECS.md#metric-for-replan-the-pieces-that-did-not-deliver):** Written cases (hubofhubs/intelligence/mind/planner/tests/test_replanning.py) over a recording Planner: a refused, a failed and an unmet result each count as not delivered and a met one and one with no answer do not, the Planner is given the failed and the short pieces with the reason and plans only those, and a plain plan call passes through. One number: the share of cases that pass. Cannot see: how well a real Planner uses the list it is given.
- **[Judge response quality](SPECS.md#metric-for-carry-out-dependent-tasks-in-order):** Judge a piece of work against the criteria that apply to it.

## Problems

- **[Dependent tasks run out of order](SPECS.md#hprob-dependent-tasks-run-out-of-order):** One message asks for several things that build on each other, and a later one runs before an earlier one finished, after it failed or while it still waits for a yes.

## Ideals

- **[One ask, finished in order](SPECS.md#hideal-one-ask-finished-in-order):** A person says everything they want at once and the order it needs is taken care of.

## Where to go next

- Up: [hubofhubs](../../../README.md)
- Intent: [The Mind](../README.md)
- Repository: [top README](../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
