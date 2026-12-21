# Specifications of planner

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [The Mind](../SPECS.md#mind)

## Solutions

### plan-a-request-into-pieces

<!-- esoi-base: name=e9bde20f approach=e358c8bf purpose=fcaebb2b description=74e28510 out_of_scope=e8b5b82b measures_of_success=29858a0e milestones=516a09d9 knowledge=e2086c7d parameters=903ea500 inputs=0687626c outputs=db38500b effects=a05c2e34 usage_notes=43b3db72 application_question=71fd63a4 problem_ids=a13ac673 ideal_ids=6b6d74b6 metric_ids=6fd917f4 implementations=32655fac interface_name=21cc3050 selected=2a194f98 authoritative_metric_id=6fd917f4 milestones_sentence=55ba183b -->

> Chosen now: [Split and Route by Cues](#plan-a-request-into-piecescue_router) (it is the one selected and it leads the metric, 67 of 105 cases).

**Name:** Plan a request into pieces

**Approach:** Break the request into pieces, each with the sub-goal it must meet and one worker category, and plan again only the pieces that failed when the goal was unmet; the arms differ in how they read the request (by its words, or by a model), not in what they return.

**Purpose:** Turn a request into pieces that can be done and checked, each with the worker category that fits it, and replan from what failed.

**Description:** Breaks a request into pieces, each with the sub-goal it must meet and the worker category that fits it; on a replan it plans again only what failed. The arms are a rule router that reads the words of the request, a single-piece baseline and a model planner.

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

**Application question:** What do you want done, and what must the plan achieve?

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

> Not filled in (add a line such as `**Tags:** text` to fill one): Tags.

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

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### plan-a-request-into-pieces:one_piece

<!-- esoi-base: name=ce3ba943 description=00c8c296 advantages=5a9e5266 disadvantages=09648a9b artifacts=c2e8eedd solution_id=52ff1c49 -->

**Name:** One Piece, No Worker

**Description:** The whole request as one piece with no worker.

**Advantages:** Free.

**Disadvantages:** Plans nothing: the bound the router has to beat.

**Artifacts:**
- [hubofhubs/intelligence/mind/planner/planning.py](planning.py)

**Solution id:** [plan-a-request-into-pieces](#plan-a-request-into-pieces) (Plan a request into pieces)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### plan-a-request-into-pieces:model_planner

<!-- esoi-base: name=e7ee959d description=9f128e82 advantages=44db6161 disadvantages=304db99f artifacts=9e18dd44 solution_id=52ff1c49 uses_solution_ids=b6c95c58 -->

**Name:** Plan by a Model

**Description:** Asks one model call, through Model Plumbing, to break the request into pieces and name the worker category of each from a closed list, reading the request, the context view, the target, the guidance and what failed last time; a reply that is not a usable plan raises an error and is never repaired by guessing.

**Advantages:** Reads what the request means rather than which words it uses, so a request phrased without the cue words still gets the right worker.

**Disadvantages:** Costs a model call and some seconds per request, and its plan can only be as good as the model; it has no recorded run on the planner cases yet.

**Artifacts:**
- [hubofhubs/intelligence/mind/planner/model_planner.py](model_planner.py)

**Solution id:** [plan-a-request-into-pieces](#plan-a-request-into-pieces) (Plan a request into pieces)

**Uses solution ids:**
- [send-model-calls-through-one-path](../../../world/SPECS.md#send-model-calls-through-one-path) (Send model calls through one path)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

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
