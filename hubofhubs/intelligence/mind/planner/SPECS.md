# Specifications of planner

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [The Mind](../SPECS.md#mind)

## Problems

### hprob-dependent-tasks-run-out-of-order

<!-- esoi-base: name=58817b8d description=89d058ea who_has_it=335eb0a5 significance=2b13607f solution_ids=c883eeee ideal_ids=c1e3bedb -->

**Name:** Dependent tasks run out of order

**Description:** One message asks for several things that build on each other, and a later one runs before an earlier one finished, after it failed or while it still waits for a yes.

**Who has it:** People who ask for more than one thing at once.

**Significance:** An invitation sent for a booking that never happened costs trust that is hard to win back.

**Solution ids:**
- [carry-out-dependent-tasks-in-order](#carry-out-dependent-tasks-in-order) (Carry out dependent tasks in order)

**Ideal ids:**
- [hideal-one-ask-finished-in-order](#hideal-one-ask-finished-in-order) (One ask, finished in order)

> Not filled in (add a line such as `**Impediment:** text` to fill one): Impediment, Constraints, Workarounds, Parent problem ids.

## Ideals

### hideal-one-ask-finished-in-order

<!-- esoi-base: name=eb1f0df5 principle=c25f0533 state_description=10c5dc17 hints_of_measurement=a4758a41 problem_ids=6390be28 solution_ids=c883eeee -->

**Name:** One ask, finished in order

**Principle:** A person says everything they want at once and the order it needs is taken care of.

**State description:** I ask for all of it in one breath. What can start starts, what has to wait waits, and I hear plainly what is held and why.

**Hints of measurement:** Tasks started only after their needs succeeded; held tasks reported.

**Problem ids:**
- [hprob-dependent-tasks-run-out-of-order](#hprob-dependent-tasks-run-out-of-order) (Dependent tasks run out of order)

**Solution ids:**
- [carry-out-dependent-tasks-in-order](#carry-out-dependent-tasks-in-order) (Carry out dependent tasks in order)

> Not filled in (add a line such as `**Parent ideal ids:** text` to fill one): Parent ideal ids.

## Solutions

### plan-a-request-into-pieces

<!-- esoi-base: name=e9bde20f approach=a77f3bb9 purpose=fcaebb2b description=0b0310e3 out_of_scope=e8b5b82b measures_of_success=29858a0e milestones=516a09d9 knowledge=e2086c7d parameters=903ea500 inputs=0687626c outputs=db38500b effects=a05c2e34 usage_notes=43b3db72 problem_ids=a13ac673 ideal_ids=6b6d74b6 metric_ids=6fd917f4 implementations=32655fac interface_name=21cc3050 selected=2a194f98 authoritative_metric_id=6fd917f4 milestones_sentence=55ba183b -->

> Chosen now: [Split and Route by Cues](#plan-a-request-into-piecescue_router) (it is the one selected and it leads the metric, 67 of 105 cases).
> - Ruled out: Plan by a Model, because: Its code went with the older request path: nothing selected it or imported it. Last commit that holds it: c8d16086

**Name:** Plan a request into pieces

**Approach:** Break the request into pieces, each with the sub-goal it must meet and one worker category, and plan again only the pieces that failed when the goal was unmet; the arms differ in how they read the request, not in what they return.

**Purpose:** Turn a request into pieces that can be done and checked, each with the worker category that fits it, and replan from what failed.

**Description:** Breaks a request into pieces, each with the sub-goal it must meet and the worker category that fits it; on a replan it plans again only what failed. The arms are a rule router that reads the words of the request and a single-piece baseline.

**Out of scope:** Doing a piece (Delegation hands it on), and setting the target of the request (Metric Translation).

**Measures of success:** Each piece of a request has a sub-goal that can be done and checked.

**Milestones:**
- piece-request-has [metric=metric-request-planner@tier-2]
  - **Sentence:** Each piece of a request has a sub-goal that can be done and checked (authoritative metric metric-request-planner).

**Knowledge:** knowledge.csv: k-planner-1, k-planner-2

**Parameters:** None.

**Inputs:**
- request (a request)
- context (its context)
- target (its target)
- guidance (the guidance, when there is some)

**Outputs:** pieces (the pieces of a request, each with the sub-goal it must meet)

**Effects:** delegated_calls (reads and writes nothing itself: it calls the entry points of the parts it uses)

**Usage notes:** `hubofhubs.run("plan-a-request-into-pieces", {"request": ...})` returns the pieces.

**Problem ids:**
- [hprob-one-prompt-carries-every-instruction](../SPECS.md#hprob-one-prompt-carries-every-instruction) (One prompt carries every instruction)

**Ideal ids:**
- [hideal-only-the-instructions-a-task-needs](../SPECS.md#hideal-only-the-instructions-a-task-needs) (Only the instructions a task needs)

**Metric ids:**
- [metric-request-planner](#metric-for-plan-a-request-into-pieces)

**Implementations:**
- [cue_router](#plan-a-request-into-piecescue_router) (Split and Route by Cues)
- [one_piece](#plan-a-request-into-piecesone_piece) (One Piece, No Worker)
- [model_planner](#plan-a-request-into-piecesmodel_planner) (Plan by a Model)

**Interface name:** Planning

**Selected:** [cue_router](#plan-a-request-into-piecescue_router) (Split and Route by Cues)

**Authoritative metric id:** [metric-request-planner](#metric-for-plan-a-request-into-pieces)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Tags:** text` to fill one): Tags, Application question, Specializes.

### replan-the-pieces-that-did-not-deliver

<!-- esoi-base: name=ea93315d approach=7b02f080 purpose=74854f18 description=9b20bb92 out_of_scope=a4b4f47f measures_of_success=83e406c8 milestones=3fc8cc22 parameters=903ea500 inputs=3bb2142f outputs=12cc77ad effects=a05c2e34 usage_notes=a3ecbd0f problem_ids=f99a83e7 ideal_ids=a53a5712 metric_ids=d46bf08b implementations=be5e189c interface_name=3055a89c selected=be5e189c authoritative_metric_id=d46bf08b milestones_sentence=ee2425ad -->

> Chosen now: [Plan Again What Failed](#replan-the-pieces-that-did-not-deliverplan_again_what_failed) (it is the one selected).

**Name:** Replan the pieces that did not deliver

**Approach:** Read from the last attempt's results which pieces were refused, failed or fell short of their sub-goal, tell the Planner those and why, and plan only them again.

**Purpose:** Turn an attempt that fell short into a new plan for what is left, without redoing what worked.

**Description:** Uses Plan a request into pieces for the second and later attempts at one request: it takes the last attempt's results, the pieces that delivered but fell short of their own solution's target and the reason the goal was unmet, names the pieces that did not deliver, and gives the Planner that list as what is unmet. A piece that met its sub-goal is not planned again. It decides nothing about whether to try again (the budget and the checks of the flow do) and it plans nothing itself: the pieces come from the Planner.

**Out of scope:** Deciding whether another attempt is worth making, setting the target of the request, and doing a piece.

**Measures of success:** A replan names exactly the pieces that did not deliver and gives the Planner what it needs to plan only them.

**Milestones:**
- replan-names-failures [metric=metric-replan-failed-pieces@tier-2]
  - **Sentence:** A replan names exactly the pieces that did not deliver (authoritative metric metric-replan-failed-pieces).

**Parameters:** None.

**Inputs:**
- request (the request)
- results (one per piece of the last attempt)
- short (pieces that delivered but fell short of their own solution's target)
- reason (why the goal was unmet)
- context (its context)
- target (its target)
- guidance (the guidance, when there is some)

**Outputs:** pieces (the pieces to do next, each with the sub-goal it must meet)

**Effects:** delegated_calls (reads and writes nothing itself: it calls the entry points of the parts it uses)

**Usage notes:** `hubofhubs.run("replan-the-pieces-that-did-not-deliver", {"request": ..., "results": [...], "reason": ...})` returns the pieces to do next. The Mind calls it when it is handed what the last attempt left unmet.

**Problem ids:**
- [hprob-a-retry-forgets-what-already-worked](../SPECS.md#hprob-a-retry-forgets-what-already-worked) (A retry forgets what already worked)

**Ideal ids:**
- [hideal-a-retry-does-only-what-is-left](../SPECS.md#hideal-a-retry-does-only-what-is-left) (A retry does only what is left)
- [hideal-the-mind-only-applies-solutions](../SPECS.md#hideal-the-mind-only-applies-solutions) (The Mind only applies solutions)

**Metric ids:**
- [metric-replan-failed-pieces](#metric-for-replan-the-pieces-that-did-not-deliver)

**Implementations:**
- [plan_again_what_failed](#replan-the-pieces-that-did-not-deliverplan_again_what_failed) (Plan Again What Failed)

**Interface name:** Replanning

**Selected:** [plan_again_what_failed](#replan-the-pieces-that-did-not-deliverplan_again_what_failed) (Plan Again What Failed)

**Authoritative metric id:** [metric-replan-failed-pieces](#metric-for-replan-the-pieces-that-did-not-deliver)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Knowledge:** text` to fill one): Knowledge, Tags, Application question, Specializes.

### carry-out-dependent-tasks-in-order

<!-- esoi-base: name=817d1ffe approach=a5fc1b3c purpose=8cf7ad1d description=83b997c2 out_of_scope=ffa31af3 measures_of_success=95015069 milestones=f3cd29f0 inputs=2a9eb7ee outputs=64ccf2e8 effects=17850754 usage_notes=c24b0cca problem_ids=6390be28 ideal_ids=c1e3bedb metric_ids=3bdabfb6 implementations=11b94bca interface_name=437c1129 selected=11b94bca authoritative_metric_id=3bdabfb6 milestones_sentence=e9e27bdf -->

> Chosen now: [Needs Graph](#carry-out-dependent-tasks-in-orderneeds_graph) (it is the one selected).

**Name:** Carry out dependent tasks in order

**Approach:** Say for each task of a request which tasks it needs, start each as soon as all of those have succeeded, run the rest side by side, and hold every task whose need failed or is still waiting for a yes.

**Purpose:** Let one message ask for several things that build on each other and get them done in the right order.

**Description:** A request becomes tasks with their needs. A task starts only when everything it needs has succeeded and receives what each of those found. Tasks that need nothing from each other do not wait for each other. A failed need, or one waiting for a person, holds the tasks that depend on it for as long as that lasts, and the person is told what was held and why. A task that is meant to run after a failure says so. Time alone never releases a held task.

**Out of scope:** Choosing which worker does a task, and requests sent as separate messages.

**Measures of success:** Across requests with chains, branches, joins, failures and waits: no task starts before what it needs has succeeded, independent tasks do not wait, results reach the tasks that need them, and the report says truthfully what was done and what was held.

**Milestones:**
- chains-held-right [metric=metric-dependent-tasks@tier-2]
  - **Sentence:** On written chains, branches and joins with no model call, no task starts before what it needs has succeeded, and a task whose need failed is held.
- diverse-requests-done-in-order [metric=metric-dependent-tasks@tier-4]
  - **Sentence:** On a diverse set of real messages that ask for several things, everything is done in the right order and the report says truthfully what was done and what was held.

**Inputs:**
- tasks (each with its goal and the tasks it needs)
- outcomes (how each finished task ended)

**Outputs:**
- ready (the tasks that may start now)
- held (the tasks waiting and what each waits for)
- skipped (the tasks that will not run and why)
- after (for each task, the tasks whose results it receives)

**Effects:** None: whoever runs the tasks starts and records them.

**Usage notes:** `hubofhubs.run("carry-out-dependent-tasks-in-order", {"tasks": [{"id": "book", "needs": []}, {"id": "invite", "needs": ["book"]}], "outcomes": {"book": "succeeded"}})` gives plain data. Ask again each time an outcome changes.

**Problem ids:**
- [hprob-dependent-tasks-run-out-of-order](#hprob-dependent-tasks-run-out-of-order) (Dependent tasks run out of order)

**Ideal ids:**
- [hideal-one-ask-finished-in-order](#hideal-one-ask-finished-in-order) (One ask, finished in order)

**Metric ids:**
- [metric-dependent-tasks](#metric-for-carry-out-dependent-tasks-in-order)

**Implementations:**
- [needs_graph](#carry-out-dependent-tasks-in-orderneeds_graph) (Needs Graph)

**Interface name:** DependentTasks

**Selected:** [needs_graph](#carry-out-dependent-tasks-in-orderneeds_graph) (Needs Graph)

**Authoritative metric id:** [metric-dependent-tasks](#metric-for-carry-out-dependent-tasks-in-order)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Knowledge:** text` to fill one): Knowledge, Tags, Parameters, Application question, Specializes.

## Implementations

### plan-a-request-into-pieces:cue_router

<!-- esoi-base: name=7b83eece description=1aadb704 advantages=d88db57b disadvantages=da738e21 artifacts=c2e8eedd solution_id=52ff1c49 -->

**Name:** Split and Route by Cues

**Description:** Splits a request at numbered or bulleted steps and at "then", and routes each piece to a worker category by the words it uses (an edit verb, a literature word, a question or freshness word); on a replan it plans only the pieces that failed.

**Advantages:** Free, instant and readable; each piece carries its sub-goal.

**Disadvantages:** Cues are generic English words; a request phrased without them gets no worker.

**Artifacts:**
- [hubofhubs/intelligence/mind/planner/planning.py](planning.py)

**Solution id:** [plan-a-request-into-pieces](#plan-a-request-into-pieces) (Plan a request into pieces)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent, Archived.

### plan-a-request-into-pieces:one_piece

<!-- esoi-base: name=ce3ba943 description=00c8c296 advantages=5a9e5266 disadvantages=09648a9b artifacts=c2e8eedd solution_id=52ff1c49 -->

**Name:** One Piece, No Worker

**Description:** The whole request as one piece with no worker.

**Advantages:** Free.

**Disadvantages:** Plans nothing: the bound the router has to beat.

**Artifacts:**
- [hubofhubs/intelligence/mind/planner/planning.py](planning.py)

**Solution id:** [plan-a-request-into-pieces](#plan-a-request-into-pieces) (Plan a request into pieces)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent, Archived.

### plan-a-request-into-pieces:model_planner

<!-- esoi-base: name=e7ee959d description=9f128e82 advantages=44db6161 disadvantages=304db99f solution_id=52ff1c49 uses_solution_ids=b6c95c58 archived=0bb454b5 -->

**Name:** Plan by a Model

**Description:** Asks one model call, through Model Plumbing, to break the request into pieces and name the worker category of each from a closed list, reading the request, the context view, the target, the guidance and what failed last time; a reply that is not a usable plan raises an error and is never repaired by guessing.

**Advantages:** Reads what the request means rather than which words it uses, so a request phrased without the cue words still gets the right worker.

**Disadvantages:** Costs a model call and some seconds per request, and its plan can only be as good as the model; it has no recorded run on the planner cases yet.

**Solution id:** [plan-a-request-into-pieces](#plan-a-request-into-pieces) (Plan a request into pieces)

**Uses solution ids:**
- [send-model-calls-through-one-path](../../../world/SPECS.md#send-model-calls-through-one-path) (Send model calls through one path)

**Archived:** 2026-12-25: retired; Its code went with the older request path: nothing selected it or imported it. Last commit that holds it: c8d16086.

> Not filled in (add a line such as `**Artifacts:** text` to fill one): Artifacts, Sub intent.

### replan-the-pieces-that-did-not-deliver:plan_again_what_failed

<!-- esoi-base: name=1ddc6c29 description=e9377eec advantages=48766c79 disadvantages=cf0e0b0a artifacts=ac040bd5 solution_id=c769e0cb uses_solution_ids=52ff1c49 -->

**Name:** Plan Again What Failed

**Description:** Collects the pieces of the last attempt that were refused, failed or said they did not meet their sub-goal, adds the pieces that fell short of their own solution's target, and calls the Planner with that list and the reason as what is unmet, so a piece that met its sub-goal is not planned again.

**Advantages:** The Planner keeps one contract (a request and what is unmet), and which pieces failed is read in one place with its own cases.

**Disadvantages:** A piece named only by its words can be matched wrongly when two pieces share a wording.

**Artifacts:**
- [hubofhubs/intelligence/mind/planner/replan.py](replan.py)

**Solution id:** [replan-the-pieces-that-did-not-deliver](#replan-the-pieces-that-did-not-deliver) (Replan the pieces that did not deliver)

**Uses solution ids:**
- [plan-a-request-into-pieces](#plan-a-request-into-pieces) (Plan a request into pieces)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent, Archived.

### carry-out-dependent-tasks-in-order:needs_graph

<!-- esoi-base: name=d29d90e5 description=417122f6 advantages=4ac62487 disadvantages=f54cce9a artifacts=a029184e solution_id=c883eeee -->

**Name:** Needs Graph

**Description:** Each task names the tasks it needs; readiness is computed from their outcomes by rule, with staged lists read as the same graph.

**Advantages:** Chains, branches and joins are one case, and no model is asked to decide what may start.

**Disadvantages:** A need the planner failed to name is not seen, and a misspelled need keeps its task held until someone corrects it.

**Artifacts:**
- [hubofhubs/intelligence/mind/planner/staged_plan.py](staged_plan.py)

**Solution id:** [carry-out-dependent-tasks-in-order](#carry-out-dependent-tasks-in-order) (Carry out dependent tasks in order)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent, Archived.

## Metrics

### Metric for Plan a request into pieces

<!-- esoi-base: purpose=7175822b limitations=13fd8892 cascading_conditionals=d0d53fab formula=16033b7b cascading_conditionals_when=2b7ff49e solution_ids=52ff1c49 measuring_solution_ids=cd4c6f6b ideal_ids=6b6d74b6 command=ceb53d58 parent_metric_ids=1660c6b4 -->

**Metric id:** metric-request-planner · **Measures:** [plan-a-request-into-pieces](#plan-a-request-into-pieces)

**Formula:** [(measurement-harness, 0.5), (labelled-answer-check, 0.5)]

> **Measured by:**
>
> - **measurement-harness** ([measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness))
> - **labelled-answer-check** ([labelled-answer-check](../../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check))

**Purpose:** Eighty-one requests taken from other seats' own case sets (evaluation/request_planning/build_cases.py): twenty search-the-web questions, twenty literature questions, twenty coding goals, twenty requests that need no context and one two-step request. One number: the share routed to the right worker. Cannot see: The labels are the seat each request came from, not a person's judgment of the best worker; a request that needs several workers is one case.

**Limitations:** Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:**
- free [sample=full | real=no | gate=competitive | tier=2]
  - **When:** the arm and its rivals were recorded on the same cases

**Solution ids:**
- [plan-a-request-into-pieces](#plan-a-request-into-pieces) (Plan a request into pieces)

**Measuring solution ids:**
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [labelled-answer-check](../../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)

**Ideal ids:**
- [hideal-only-the-instructions-a-task-needs](../SPECS.md#hideal-only-the-instructions-a-task-needs) (Only the instructions a task needs)

**Command:** esoi run request_planning --impl cue_router; esoi run request_planning --impl one_piece

**Parent metric ids:**
- [metric-the-mind](../../SPECS.md#metric-for-plan-and-respond-to-a-request)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters.

### Metric for Replan the pieces that did not deliver

<!-- esoi-base: purpose=81303bba limitations=13fd8892 cascading_conditionals=4a64665a formula=99ce181c cascading_conditionals_when=136e0f42 solution_ids=c769e0cb measuring_solution_ids=ef3edf3e ideal_ids=46e2df23 command=fd8a7451 parent_metric_ids=1660c6b4 -->

**Metric id:** metric-replan-failed-pieces · **Measures:** [replan-the-pieces-that-did-not-deliver](#replan-the-pieces-that-did-not-deliver)

**Formula:** [(measurement-harness, 0.5), (scripted-check, 0.5)]

> **Measured by:**
>
> - **measurement-harness** ([measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness))
> - **scripted-check** ([scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check))

**Purpose:** Written cases (hubofhubs/intelligence/mind/planner/tests/test_replanning.py) over a recording Planner: a refused, a failed and an unmet result each count as not delivered and a met one and one with no answer do not, the Planner is given the failed and the short pieces with the reason and plans only those, and a plain plan call passes through. One number: the share of cases that pass. Cannot see: how well a real Planner uses the list it is given.

**Limitations:** Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:**
- offline [sample=full | real=no | gate=all-pass | tier=2]
  - **When:** hubofhubs/intelligence/mind/planner/tests/test_replanning.py passes

**Solution ids:**
- [replan-the-pieces-that-did-not-deliver](#replan-the-pieces-that-did-not-deliver) (Replan the pieces that did not deliver)

**Measuring solution ids:**
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)

**Ideal ids:**
- [hideal-a-retry-does-only-what-is-left](../SPECS.md#hideal-a-retry-does-only-what-is-left) (A retry does only what is left)

**Command:** python3 -m pytest hubofhubs/intelligence/mind/planner/tests/test_replanning.py

**Parent metric ids:**
- [metric-the-mind](../../SPECS.md#metric-for-plan-and-respond-to-a-request)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters.

### Metric for Carry out dependent tasks in order

<!-- esoi-base: purpose=4acc1ee0 limitations=8de99aa8 cascading_conditionals=666b9f55 formula=b3b14172 solution_ids=c883eeee measuring_solution_ids=afa50aff ideal_ids=c1e3bedb command=bea03a52 -->

**Metric id:** metric-dependent-tasks · **Measures:** [carry-out-dependent-tasks-in-order](#carry-out-dependent-tasks-in-order)

**Formula:** [(measurement-harness, 0.5), (judge-response-quality, 0.5)]

> **Measured by:**
>
> - **measurement-harness** ([measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness))
> - **Judge response quality** ([judge-response-quality](../../critical_thinking/response_quality/SPECS.md#judge-response-quality)): Judge a piece of work against the criteria that apply to it.

**Purpose:** One message asking for several dependent things ends with each done in order or truthfully held.

**Limitations:** Cannot see whether a task that reported success truly did its work.

**Cascading conditionals:**
- idea [kind=idea | scale=default | tier=1]
- rules [sample=full | real=no | gate=all-pass | tier=2]
- thirty [sample=sample:30 | real=yes | gate=all-pass | tier=4]

**Solution ids:**
- [carry-out-dependent-tasks-in-order](#carry-out-dependent-tasks-in-order) (Carry out dependent tasks in order)

**Measuring solution ids:**
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [judge-response-quality](../../critical_thinking/response_quality/SPECS.md#judge-response-quality) (Judge response quality)

**Ideal ids:**
- [hideal-one-ask-finished-in-order](#hideal-one-ask-finished-in-order) (One ask, finished in order)

**Command:** python3 -m pytest hubofhubs/intelligence/mind/planner/tests/test_dependent_tasks.py

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters, Parent metric ids.
