# Specifications of objectives

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [The long view across requests](../SPECS.md#higher_mind)

## Solutions

### live-objectives

<!-- esoi-base: name=eba92953 description=86e65b3e purpose=9cc5f949 approach=7dab17b6 out_of_scope=9ce46e02 measures_of_success=80000293 milestones=ed102fa8 parameters=903ea500 inputs=20197570 outputs=ffb1fe72 effects=adec2a7d usage_notes=c220fb10 application_question=7b5f9ff1 problem_ids=99de7ebb ideal_ids=870cd1cc metric_ids=6baa1559 implementations=313b2645 interface_name=eba92953 selected=930762ae authoritative_metric_id=6baa1559 delegates_to=1def193c milestones_sentence=befb06ae -->

> Chosen now: [Rolled-up hierarchy and word placement](#live-objectivesrolled_up) (it is the one selected and the metric determines it best, 20 of 20 cases).

**Name**: Objectives

**Description**: The live hierarchy of intents and goals across requests. A new request is placed under the objective it serves, and a goal rolls up to its parent. Which milestones matter most to the person is asked of Prioritization.

**Purpose**: Let the AI keep working toward a goal over many requests and know which objective a request serves.

**Approach**: Read each objective's done-standard (its criteria), roll progress up from goals to their parents, and place a request under the live objective whose own words it shares most.

**Out of scope**: Turning a request into a metric (Metric Translation does that) nudging the Planner (Guidance does that) and deciding which milestones matter most to the person (Prioritization does that).

**Measures of success**: An objective persists and progress is checked against its done-standard.

**Milestones**:
- starts-from-next-milestone [metric=metric-live-objectives@tier-2]
  - **Sentence**: A run with no other instruction starts from the next unmet milestone of its containing solution and ends by rewriting that milestone's latest work.
- objective-persists-progress [metric=metric-live-objectives@tier-2]
  - **Sentence**: An objective persists and progress is checked against its done-standard (metric-live-objectives).

**Parameters**: None.

**Inputs**: A person and the objectives their system recorded (each with an id, a title, a parent, the criteria that say it is done and whether each is met); for a placement, also the request.

**Outputs**: The hierarchy in order, each objective with its depth, state (not started, in progress or met) and progress rolled up from its criteria and children; or, for a request, the live objective it serves with its path from the top, or none.

**Effects**: Reads and writes nothing itself: the arms are pure functions of the objectives they are given, and the system keeps the store.

**Usage notes**: `hubofhubs.run("live-objectives", {"objectives": [...]})` returns the hierarchy with each objective's state and progress; the `place` call puts a request under the objective it serves. In a person's words it is asked for as: keep track of my goals and milestones over weeks, work that runs for days and must survive restarts, where a long-running goal stands; durable job and workflow engines compete here.

**Application question**: What are you working toward over many requests, and what shows each step is met?

**Problem ids**:
- [hprob-long-view-lost-between-requests](../SPECS.md#hprob-long-view-lost-between-requests) (Long view lost between requests)

**Ideal ids**:
- [hideal-the-long-view-is-kept](../../SPECS.md#hideal-the-long-view-is-kept) (The long view is kept)

**Metric ids**:
- [metric-live-objectives](#metric-live-objectives)

**Implementations**:
- [rolled_up](#live-objectivesrolled_up) (Rolled-up hierarchy and word placement)
- [flat_list](#live-objectivesflat_list) (Flat list)
- [next_milestone](#live-objectivesnext_milestone) (Next unmet milestone)

**Interface name**: Objectives

**Selected**: [rolled_up](#live-objectivesrolled_up) (Rolled-up hierarchy and word placement)

**Authoritative metric id**: [metric-live-objectives](#metric-live-objectives)

**Delegates to**:
- [metric-translation](../../critical_thinking/metric_translation/SPECS.md#metric-translation) (Metric Translation)
- [guidance](../guidance/SPECS.md#guidance) (Guidance)
- [prioritization](../../../consciousness/prioritization/SPECS.md#prioritization) (Prioritization)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Knowledge**: text` to fill one): Knowledge, Tags, Change driver.

## Implementations

### live-objectives:rolled_up

<!-- esoi-base: solution_id=bd8c3ed6 name=685c5363 description=44c6aa9e advantages=323480b8 disadvantages=5d89264d artifacts=1da22484 -->

**Solution id**: [live-objectives](#live-objectives) (Objectives)

**Name**: Rolled-up hierarchy and word placement

**Description**: Reads the recorded objectives as a hierarchy: an objective's progress is the share of its units met, its units being its own criteria and its children (each counting its own progress), so a goal rolls up to its parent; it is met only when every unit is, and one with no criteria and no children is met only when it says so. A request is placed under the live (not met) objective whose title and criteria share the most meaningful words with it, the deeper one on a tie, and the answer carries the path from the top.

**Advantages**: No model call, no cost, repeatable; every state and placement can be explained from the objectives' own fields and words.

**Disadvantages**: Placement is by shared words, so a request that names the work in other words is not placed (a paraphrase or another language), and an objective with many words in its criteria can outscore a more specific one with fewer; it never creates an objective.

**Artifacts**:
- [hubofhubs/intelligence/higher_mind/objectives/hierarchy.py](hierarchy.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### live-objectives:flat_list

<!-- esoi-base: solution_id=bd8c3ed6 name=2abb78c9 description=f3fbee59 advantages=c49e8b91 disadvantages=9aacb9e8 artifacts=1da22484 -->

**Solution id**: [live-objectives](#live-objectives) (Objectives)

**Name**: Flat list

**Description**: Returns the objectives as listed with no roll-up (state and progress from each one's own criteria only) and places a request only under the first top-level objective that shares a word.

**Advantages**: Free and instant.

**Disadvantages**: A goal never rolls up to its parent, a parent with met children stays not started, and a request about a sub-goal is placed on the top: the bound the hierarchy-reading arm has to beat.

**Artifacts**:
- [hubofhubs/intelligence/higher_mind/objectives/hierarchy.py](hierarchy.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### live-objectives:next_milestone

<!-- esoi-base: solution_id=bd8c3ed6 name=50861d96 description=81e84a39 advantages=6979c658 disadvantages=c576fa41 artifacts=aab6d234 -->

**Solution id**: [live-objectives](#live-objectives) (Objectives)

**Name**: Next unmet milestone

**Description**: Reads the chain from the next unmet milestone of the containing solution down through its sub-intents, each with its latest work and latest artifacts, and gives it as the objectives a run starts from.

**Advantages**: A run knows what to do next and what was done last from the structure itself, in a note of fixed size, so no run gathers that context again.

**Disadvantages**: Only as good as the milestones: one with no metric and tier, or stale latest work, points the run the wrong way.

**Artifacts**:
- [hubofhubs/intelligence/higher_mind/objectives/next_milestone.py](next_milestone.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

## Metrics

### metric-live-objectives

<!-- esoi-base: record=1542b5b1 cascading_conditionals=d0d53fab cascading_conditionals_when=2b7ff49e solution_ids=bd8c3ed6 measuring_solution_ids=3fbb6d3b parameters=ced4f216 ideal_ids=870cd1cc command=78f3f1c4 parent_metric_ids=17e64993 -->

**Name**:

**Purpose**:

**Record**: Rule cases written with invented neutral objectives (a garden, a house move, a study plan, a trip), every case tagged origin rule and naming the rule it exercises (evaluation/live_objectives/build_cases.py): a goal rolls up to its parent, an objective is met only when every unit is, and a request goes under the live objective it serves with its path from the top. One number: the share of cases whose whole answer equals the reviewed one, balanced with cost and time by [balance.live_objectives], weights and budgets fixed before any arm was scored. Cannot see: Twenty invented cases from the stated rules, none from a recording of real use, so they show that the rules hold and not how often real requests are phrased in other words; a model or retrieval arm for placement is specified and not built.

**Cascading conditionals**:
- free [sample=full | real=no | gate=competitive | tier=2]
  - **When**: the arm and its rivals were recorded on the same cases

**Solution ids**:
- [live-objectives](#live-objectives) (Objectives)

**Measuring solution ids**:
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)
- [resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)

**Parameters**: {"measurement-harness": "A case passes when the whole answer equals the reviewed one: a goal rolls up to its parent, an objective is met only when every unit is, and a request goes under the live objective it serves with its path from the top. Twenty invented cases, each tagged origin rule.", "scripted-check": "Promises: the roll-up rules, one script per rule case. Held-out scripts, written after the implementation last changed by someone other than its implementer: none recorded yet. A script that involves timing, injected failure or concurrency is repeated and fails if its runs disagree. A clause with no script is reported.", "resource-metering": "Per case at most $0.001 and 1 seconds ([balance.live_objectives] in esoi.toml); an arm that spends the whole of either gets zero for it."}

**Ideal ids**:
- [hideal-the-long-view-is-kept](../../SPECS.md#hideal-the-long-view-is-kept) (The long view is kept)

**Command**: esoi run live_objectives --impl rolled_up; esoi run live_objectives --impl flat_list

**Parent metric ids**:
- [metric-higher-mind](../../SPECS.md#metric-higher-mind)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration.
