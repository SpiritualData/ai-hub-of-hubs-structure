# Specifications of planner

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [What the Mind sees and does for one request](../SPECS.md#mind)

## Solutions

### planner

<!-- esoi-base: name=38581d18 description=74e28510 purpose=fcaebb2b approach=e358c8bf out_of_scope=e8b5b82b measures_of_success=29858a0e milestones=516a09d9 parameters=903ea500 inputs=ea3bf573 outputs=06475a0f effects=f798d6d9 usage_notes=1de72971 application_question=71fd63a4 problem_ids=a13ac673 ideal_ids=6b6d74b6 metric_ids=6fd917f4 implementations=32655fac interface_name=21cc3050 selected=2a194f98 authoritative_metric_id=6fd917f4 delegates_to=78cddffa milestones_sentence=55ba183b -->

> Chosen now: [Split and route by cues](#plannercue_router) (it is the one selected and the metric determines it best, 67 of 105 cases).

**Name**: Planner

**Description**: Breaks a request into pieces, each with the sub-goal it must meet and the worker category that fits it; on a replan it plans again only what failed. The arms are a rule router that reads the words of the request, a single-piece baseline and a model planner.

**Purpose**: Turn a request into pieces that can be done and checked, each with the worker category that fits it, and replan from what failed.

**Approach**: Break the request into pieces, each with the sub-goal it must meet and one worker category, and plan again only the pieces that failed when the goal was unmet; the arms differ in how they read the request (by its words, or by a model), not in what they return.

**Out of scope**: Doing a piece (Delegation hands it on), and setting the target of the request (Metric Translation).

**Measures of success**: Each piece of a request has a sub-goal that can be done and checked.

**Milestones**:
- piece-request-has [metric=metric-request-planner@tier-2]
  - **Sentence**: Each piece of a request has a sub-goal that can be done and checked (authoritative metric metric-request-planner).

**Parameters**: None.

**Inputs**: A request, its context, its target and the guidance, when there is some.

**Outputs**: The pieces of a request, each with the sub-goal it must meet.

**Effects**: Reads and writes nothing itself: it calls the entry points of the parts it uses.

**Usage notes**: `hubofhubs.run("planner", {"request": ...})` returns the pieces.

**Application question**: What do you want done, and what must the plan achieve?

**Problem ids**:
- [hprob-one-prompt-carries-every-instruction](../SPECS.md#hprob-one-prompt-carries-every-instruction) (One prompt carries every instruction)

**Ideal ids**:
- [hideal-only-the-instructions-a-task-needs](../SPECS.md#hideal-only-the-instructions-a-task-needs) (Only the instructions a task needs)

**Metric ids**:
- [metric-request-planner](#metric-request-planner)

**Implementations**:
- [cue_router](#plannercue_router) (Split and route by cues)
- [one_piece](#plannerone_piece) (One piece, no worker)
- [model_planner](#plannermodel_planner) (Plan by a model)

**Interface name**: Planning

**Selected**: [cue_router](#plannercue_router) (Split and route by cues)

**Authoritative metric id**: [metric-request-planner](#metric-request-planner)

**Delegates to**:
- [delegation](../delegation/SPECS.md#delegation) (Delegation)
- [metric-translation](../../critical_thinking/metric_translation/SPECS.md#metric-translation) (Metric Translation)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Knowledge**: text` to fill one): Knowledge, Tags, Change driver.

## Implementations

### planner:cue_router

<!-- esoi-base: solution_id=244b8435 name=33452301 description=1aadb704 advantages=d88db57b disadvantages=da738e21 artifacts=c2e8eedd -->

**Solution id**: [planner](#planner) (Planner)

**Name**: Split and route by cues

**Description**: Splits a request at numbered or bulleted steps and at "then", and routes each piece to a worker category by the words it uses (an edit verb, a literature word, a question or freshness word); on a replan it plans only the pieces that failed.

**Advantages**: Free, instant and readable; each piece carries its sub-goal.

**Disadvantages**: Cues are generic English words; a request phrased without them gets no worker.

**Artifacts**:
- [hubofhubs/intelligence/mind/planner/planning.py](planning.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### planner:one_piece

<!-- esoi-base: solution_id=244b8435 name=017da7b1 description=00c8c296 advantages=5a9e5266 disadvantages=09648a9b artifacts=c2e8eedd -->

**Solution id**: [planner](#planner) (Planner)

**Name**: One piece, no worker

**Description**: The whole request as one piece with no worker.

**Advantages**: Free.

**Disadvantages**: Plans nothing: the bound the router has to beat.

**Artifacts**:
- [hubofhubs/intelligence/mind/planner/planning.py](planning.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### planner:model_planner

<!-- esoi-base: solution_id=244b8435 name=e877b132 description=9f128e82 advantages=44db6161 disadvantages=304db99f artifacts=9e18dd44 uses_solution_ids=a154addd -->

**Solution id**: [planner](#planner) (Planner)

**Name**: Plan by a model

**Description**: Asks one model call, through Model Plumbing, to break the request into pieces and name the worker category of each from a closed list, reading the request, the context view, the target, the guidance and what failed last time; a reply that is not a usable plan raises an error and is never repaired by guessing.

**Advantages**: Reads what the request means rather than which words it uses, so a request phrased without the cue words still gets the right worker.

**Disadvantages**: Costs a model call and some seconds per request, and its plan can only be as good as the model; it has no recorded run on the planner cases yet.

**Artifacts**:
- [hubofhubs/intelligence/mind/planner/model_planner.py](model_planner.py)

**Uses solution ids**:
- [model-plumbing](../../../world/SPECS.md#model-plumbing) (Model Plumbing)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent.

## Metrics

### metric-request-planner

<!-- esoi-base: record=cb2dd455 cascading_conditionals=d0d53fab cascading_conditionals_when=2b7ff49e solution_ids=244b8435 measuring_solution_ids=cd4c6f6b parameters=dde10b22 ideal_ids=6b6d74b6 command=ceb53d58 parent_metric_ids=1660c6b4 -->

**Name**:

**Purpose**:

**Record**: Eighty-one requests taken from other seats' own case sets (evaluation/request_planning/build_cases.py): twenty web-search questions, twenty literature questions, twenty coding goals, twenty requests that need no context and one two-step request. One number: the share routed to the right worker. Cannot see: The labels are the seat each request came from, not a person's judgment of the best worker; a request that needs several workers is one case.

**Cascading conditionals**:
- free [sample=full | real=no | gate=competitive | tier=2]
  - **When**: the arm and its rivals were recorded on the same cases

**Solution ids**:
- [planner](#planner) (Planner)

**Measuring solution ids**:
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [labelled-answer-check](../../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)

**Parameters**: {"measurement-harness": "A case passes when the request is routed to the worker category the seat that owns that kind of request measures on (web search, Science, file editing, or none). Eighty-one requests taken from other seats' own case sets: twenty web-search questions, twenty literature questions, twenty coding goals, twenty requests that need no context, one two-step request.", "labelled-answer-check": "The label of each request is the seat it came from, fixed before scoring; a request that needs several workers is one case. Labels and the decisions the readers accept are fixed before any implementation is scored; an implementation that learns from labelled requests is scored only on requests it did not learn from."}

**Ideal ids**:
- [hideal-only-the-instructions-a-task-needs](../SPECS.md#hideal-only-the-instructions-a-task-needs) (Only the instructions a task needs)

**Command**: esoi run request_planning --impl cue_router; esoi run request_planning --impl one_piece

**Parent metric ids**:
- [metric-the-mind](../../SPECS.md#metric-the-mind)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration.
