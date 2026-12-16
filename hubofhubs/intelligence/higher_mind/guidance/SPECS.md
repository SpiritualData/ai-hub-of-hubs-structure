# Specifications of guidance

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [The long view across requests](../SPECS.md#higher_mind)

## Solutions

### guidance

<!-- esoi-base: name=10af9928 description=7b10c02f purpose=51286321 approach=33d981bd out_of_scope=44f3099e measures_of_success=923040ac milestones=4cdae450 parameters=903ea500 inputs=bd1eea11 outputs=475a61f0 effects=f798d6d9 usage_notes=b35e9780 application_question=00ff091d problem_ids=99de7ebb ideal_ids=870cd1cc metric_ids=a86888be implementations=3dc8bf17 interface_name=81854c52 selected=875ac5c7 authoritative_metric_id=a86888be delegates_to=819d3d74 milestones_sentence=fbc5ba0c -->

> Chosen now: [Rule gate](#guidancerule_gate) (it is the one selected and the metric determines it best, 24 of 24 cases).

**Name**: Guidance

**Description**: An infrequent, longer-term nudge to the Planner, drawn from the objectives, and the context-specific criteria for what a good response is in this situation.

**Purpose**: Keep the Planner pointed at the longer-term outcome without taking over the request.

**Approach**: Decide first whether this is a moment for the answer alone (urgent, upset, asked to stop, unrelated to the objectives, raised lately); otherwise name the next target of the focused or most related objective with where it stands now, in one sentence made only of what the objective holds, and carry the quality criteria the objective states.

**Out of scope**: Planning (the Planner does that), a person's own preferences (the Representative carries those) and translating implied priorities (Prioritization does that).

**Measures of success**: A nudge is infrequent and moves the Planner toward the longer-term outcome.

**Milestones**:
- nudge-infrequent-moves [metric=metric-planner-guidance@tier-2]
  - **Sentence**: A nudge is infrequent and moves the Planner toward the longer-term outcome (authoritative metric metric-planner-guidance).

**Parameters**: None.

**Inputs**: A request and the objectives (id, name, next target, reading, in focus, raised lately, criteria).

**Outputs**: `None` when no nudge is due, else the nudge sentence, the objective it points at and the quality criteria that belong to it.

**Effects**: Reads and writes nothing itself: it calls the entry points of the parts it uses.

**Usage notes**: `hubofhubs.run("guidance", {"request": ..., "objectives": [...]})` returns the nudge or nothing; Higher Mind calls it after Objectives. Consumer-specific wording of a nudge stays in the consumer as its own arm.

**Application question**: What longer-term goals should this request be pointed toward, and how close is each?

**Problem ids**:
- [hprob-long-view-lost-between-requests](../SPECS.md#hprob-long-view-lost-between-requests) (Long view lost between requests)

**Ideal ids**:
- [hideal-the-long-view-is-kept](../../SPECS.md#hideal-the-long-view-is-kept) (The long view is kept)

**Metric ids**:
- [metric-planner-guidance](#metric-planner-guidance)

**Implementations**:
- [rule_gate](#guidancerule_gate) (Rule gate)
- [overlap_only](#guidanceoverlap_only) (Overlap only)
- [always_nudge](#guidancealways_nudge) (Always nudge)

**Interface name**: Guiding

**Selected**: [rule_gate](#guidancerule_gate) (Rule gate)

**Authoritative metric id**: [metric-planner-guidance](#metric-planner-guidance)

**Delegates to**:
- [planner](../../mind/planner/SPECS.md#planner) (Planner)
- [representatives](../../../consciousness/representatives/SPECS.md#representatives) (Representatives)
- [prioritization](../../../consciousness/prioritization/SPECS.md#prioritization) (Prioritization)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Knowledge**: text` to fill one): Knowledge, Tags, Change driver.

## Implementations

### guidance:rule_gate

<!-- esoi-base: solution_id=f8aac527 name=1f02049c description=6f8dcc1a advantages=b1d10d9a disadvantages=cf9b8146 artifacts=a9e61eb2 -->

**Solution id**: [guidance](#guidance) (Guidance)

**Name**: Rule gate

**Description**: Holds back when the moment calls for the answer alone (urgent, upset, asked to stop, nothing to do with the objectives, raised lately) and otherwise points at the focused or most related objective with one sentence holding its next target and reading, plus the criteria the objective states.

**Advantages**: No model call, no cost, repeatable; every silence and every nudge can be explained from the request and the objective's own fields.

**Disadvantages**: Phrase lists catch only wording they name, and relatedness is shared words, so a paraphrased urgent matter or a related request with no shared word is missed; a model arm may read tone better.

**Artifacts**:
- [hubofhubs/intelligence/higher_mind/guidance/nudging.py](nudging.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent, Baseline.

### guidance:overlap_only

<!-- esoi-base: solution_id=f8aac527 name=7a454f81 description=b94f413d advantages=9837d835 disadvantages=91f777ea artifacts=a9e61eb2 -->

**Solution id**: [guidance](#guidance) (Guidance)

**Name**: Overlap only

**Description**: Points at the objective that shares the most words with the request and says nothing when it shares none: retrieval of the objective with no rules about when to hold back.

**Advantages**: Free and simple; stays quiet on topics that have nothing to do with the work.

**Disadvantages**: Nudges urgent and upset messages that mention the work, and never nudges a thank you, a goodbye or a what-next.

**Artifacts**:
- [hubofhubs/intelligence/higher_mind/guidance/nudging.py](nudging.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent, Baseline.

## Baselines

### guidance:always_nudge

<!-- esoi-base: solution_id=f8aac527 name=5c51e1af description=c27b3b88 advantages=c49e8b91 disadvantages=b2b403c5 artifacts=a9e61eb2 baseline=4ac5034a -->

**Solution id**: [guidance](#guidance) (Guidance)

**Name**: Always nudge

**Description**: Points at the first objective with a next target on every request.

**Advantages**: Free and instant.

**Disadvantages**: Nags on every urgent, upset and unrelated message: the bound the gate has to beat.

**Artifacts**:
- [hubofhubs/intelligence/higher_mind/guidance/nudging.py](nudging.py)

**Baseline**: 2026-12-14: A comparison that does not carry out the approach of its solution, kept to measure against.

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

## Metrics

### metric-planner-guidance

<!-- esoi-base: record=9d38c3f2 cascading_conditionals=d0d53fab cascading_conditionals_when=2b7ff49e solution_ids=f8aac527 measuring_solution_ids=df7138e5 parameters=dddd25ea ideal_ids=870cd1cc command=ce745863 parent_metric_ids=17e64993 -->

**Name**:

**Purpose**:

**Record**: Twenty-four invented cases with neutral objectives (evaluation/guidance/build_cases.py), each tagged with the clause of the decision rule it exercises (the rule Quest AI Runner's measured long-term guidance states: speak only when it fits, one grounded sentence, never when urgent, upset, unrelated, asked to stop or raised lately). Twelve nudge cases and twelve restraint cases; one number: the share answered correctly, which is the mean of the nudge and restraint pass rates. Balanced with cost and time by [balance.guidance], weights and budgets fixed before any arm was scored. Cheap offline stage only; no model call. Cannot see: Invented cases written from one system's stated rule, so a pass shows the rule is carried out, not that nudges help people. The grounding check is by code (target and reading present, one sentence, no dash); whether a person feels nagged, and a model-call arm that writes the sentence, have no stage yet.

**Cascading conditionals**:
- free [sample=full | real=no | gate=competitive | tier=2]
  - **When**: the arm and its rivals were recorded on the same cases

**Solution ids**:
- [guidance](#guidance) (Guidance)

**Measuring solution ids**:
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [labelled-answer-check](../../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)
- [resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)

**Parameters**: {"measurement-harness": "A case passes when the nudge decision is right: speak only when it fits, one grounded sentence, never when urgent, upset, unrelated, asked to stop or raised lately. Twenty-four invented cases with neutral objectives, twelve nudge and twelve restraint; the result is the mean of the nudge and restraint pass rates.", "labelled-answer-check": "The expected nudge or restraint of each case, tagged with the clause of the decision rule it exercises, fixed before scoring. The grounding check is by code (target and reading present, one sentence, no dash).", "resource-metering": "Per case at most $0.001 and 1 seconds ([balance.guidance] in esoi.toml); an arm that spends the whole of either gets zero for it."}

**Ideal ids**:
- [hideal-the-long-view-is-kept](../../SPECS.md#hideal-the-long-view-is-kept) (The long view is kept)

**Command**: esoi run guidance --impl rule_gate; esoi run guidance --impl overlap_only; esoi run guidance --impl always_nudge

**Parent metric ids**:
- [metric-higher-mind](../../SPECS.md#metric-higher-mind)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration.
