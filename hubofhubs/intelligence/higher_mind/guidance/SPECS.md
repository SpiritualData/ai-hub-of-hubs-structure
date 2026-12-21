# Specifications of guidance

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [The Higher Mind](../SPECS.md#higher_mind)

## Solutions

### guide-toward-longer-term-outcomes

<!-- esoi-base: name=6c7a0e88 approach=33d981bd purpose=51286321 description=7b10c02f out_of_scope=44f3099e measures_of_success=923040ac milestones=4cdae450 parameters=903ea500 inputs=0063e933 outputs=b786e033 effects=a05c2e34 usage_notes=e0a664e2 application_question=00ff091d problem_ids=99de7ebb ideal_ids=870cd1cc metric_ids=a86888be implementations=3dc8bf17 interface_name=81854c52 selected=875ac5c7 authoritative_metric_id=a86888be milestones_sentence=fbc5ba0c -->

> Chosen now: [Rule Gate](#guide-toward-longer-term-outcomesrule_gate) (it is the one selected and the metric determines it best, 24 of 24 cases).

**Name:** Guide toward longer-term outcomes

**Approach:** Decide first whether this is a moment for the answer alone (urgent, upset, asked to stop, unrelated to the objectives, raised lately); otherwise name the next target of the focused or most related objective with where it stands now, in one sentence made only of what the objective holds, and carry the quality criteria the objective states.

**Purpose:** Keep the Planner pointed at the longer-term outcome without taking over the request.

**Description:** An infrequent, longer-term nudge to the Planner, drawn from the objectives, and the context-specific criteria for what a good response is in this situation.

**Out of scope:** Planning (the Planner does that), a person's own preferences (the Representative carries those) and translating implied priorities (Prioritization does that).

**Measures of success:** A nudge is infrequent and moves the Planner toward the longer-term outcome.

**Milestones:**
- nudge-infrequent-moves [metric=metric-planner-guidance@tier-2]
  - **Sentence:** A nudge is infrequent and moves the Planner toward the longer-term outcome (authoritative metric metric-planner-guidance).

**Parameters:** None.

**Inputs:**
- request (a request)
- objectives (the objectives: id, name, next target, reading, in focus, raised lately, criteria)

**Outputs:**
- no_nudge (`None` when no nudge is due)
- nudge (otherwise the nudge sentence)
- nudged_objective (the objective it points at)
- quality_criteria (the quality criteria that belong to it)

**Effects:** delegated_calls (reads and writes nothing itself: it calls the entry points of the parts it uses)

**Usage notes:** `hubofhubs.run("guide-toward-longer-term-outcomes", {"request": ..., "objectives": [...]})` returns the nudge or nothing; Higher Mind calls it after Objectives. Consumer-specific wording of a nudge stays in the consumer as its own arm.

**Application question:** What longer-term goals should this request be pointed toward, and how close is each?

**Problem ids:**
- [hprob-long-view-lost-between-requests](../SPECS.md#hprob-long-view-lost-between-requests) (Long view lost between requests)

**Ideal ids:**
- [hideal-the-long-view-is-kept](../../SPECS.md#hideal-the-long-view-is-kept) (The long view is kept)

**Metric ids:**
- [metric-planner-guidance](#metric-for-guide-toward-longer-term-outcomes)

**Implementations:**
- [rule_gate](#guide-toward-longer-term-outcomesrule_gate) (Rule Gate)
- [overlap_only](#guide-toward-longer-term-outcomesoverlap_only) (Overlap Only)
- [always_nudge](#guide-toward-longer-term-outcomesalways_nudge) (Always Nudge)

**Interface name:** Guiding

**Selected:** [rule_gate](#guide-toward-longer-term-outcomesrule_gate) (Rule Gate)

**Authoritative metric id:** [metric-planner-guidance](#metric-for-guide-toward-longer-term-outcomes)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Knowledge:** text` to fill one): Knowledge, Tags.

## Implementations

### guide-toward-longer-term-outcomes:rule_gate

<!-- esoi-base: name=9367683c description=6f8dcc1a advantages=b1d10d9a disadvantages=cf9b8146 artifacts=a9e61eb2 solution_id=46417f79 -->

**Name:** Rule Gate

**Description:** Holds back when the moment calls for the answer alone (urgent, upset, asked to stop, nothing to do with the objectives, raised lately) and otherwise points at the focused or most related objective with one sentence holding its next target and reading, plus the criteria the objective states.

**Advantages:** No model call, no cost, repeatable; every silence and every nudge can be explained from the request and the objective's own fields.

**Disadvantages:** Phrase lists catch only wording they name, and relatedness is shared words, so a paraphrased urgent matter or a related request with no shared word is missed; a model arm may read tone better.

**Artifacts:**
- [hubofhubs/intelligence/higher_mind/guidance/nudging.py](nudging.py)

**Solution id:** [guide-toward-longer-term-outcomes](#guide-toward-longer-term-outcomes) (Guide toward longer-term outcomes)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent, Baseline.

### guide-toward-longer-term-outcomes:overlap_only

<!-- esoi-base: name=a721b0b2 description=b94f413d advantages=9837d835 disadvantages=91f777ea artifacts=a9e61eb2 solution_id=46417f79 -->

**Name:** Overlap Only

**Description:** Points at the objective that shares the most words with the request and says nothing when it shares none: retrieval of the objective with no rules about when to hold back.

**Advantages:** Free and simple; stays quiet on topics that have nothing to do with the work.

**Disadvantages:** Nudges urgent and upset messages that mention the work, and never nudges a thank you, a goodbye or a what-next.

**Artifacts:**
- [hubofhubs/intelligence/higher_mind/guidance/nudging.py](nudging.py)

**Solution id:** [guide-toward-longer-term-outcomes](#guide-toward-longer-term-outcomes) (Guide toward longer-term outcomes)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent, Baseline.

## Baselines

### guide-toward-longer-term-outcomes:always_nudge

<!-- esoi-base: name=bbf0c7ce description=c27b3b88 advantages=c49e8b91 disadvantages=b2b403c5 artifacts=a9e61eb2 solution_id=46417f79 baseline=4ac5034a -->

**Name:** Always Nudge

**Description:** Points at the first objective with a next target on every request.

**Advantages:** Free and instant.

**Disadvantages:** Nags on every urgent, upset and unrelated message: the bound the gate has to beat.

**Artifacts:**
- [hubofhubs/intelligence/higher_mind/guidance/nudging.py](nudging.py)

**Solution id:** [guide-toward-longer-term-outcomes](#guide-toward-longer-term-outcomes) (Guide toward longer-term outcomes)

**Baseline:** 2026-12-14: A comparison that does not carry out the approach of its solution, kept to measure against.

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

## Metrics

### Metric for Guide toward longer-term outcomes

<!-- esoi-base: purpose=9d38c3f2 limitations=13fd8892 cascading_conditionals=d0d53fab formula=b802b04e cascading_conditionals_when=2b7ff49e solution_ids=46417f79 measuring_solution_ids=df7138e5 ideal_ids=870cd1cc command=ce745863 parent_metric_ids=17e64993 -->

**Metric id:** metric-planner-guidance · **Measures:** [guide-toward-longer-term-outcomes](#guide-toward-longer-term-outcomes)

**Formula:** [(measurement-harness, 0.3333), (labelled-answer-check, 0.3333), (resource-metering, 0.3333)]

> **Measured by:**
>
> - **measurement-harness** ([measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness))
> - **labelled-answer-check** ([labelled-answer-check](../../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check))
> - **resource-metering** ([resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering))

**Purpose:** Twenty-four invented cases with neutral objectives (evaluation/guidance/build_cases.py), each tagged with the clause of the decision rule it exercises (the rule Quest AI Runner's measured long-term guidance states: speak only when it fits, one grounded sentence, never when urgent, upset, unrelated, asked to stop or raised lately). Twelve nudge cases and twelve restraint cases; one number: the share answered correctly, which is the mean of the nudge and restraint pass rates. Balanced with cost and time by [balance.guidance], weights and budgets fixed before any arm was scored. Cheap offline stage only; no model call. Cannot see: Invented cases written from one system's stated rule, so a pass shows the rule is carried out, not that nudges help people. The grounding check is by code (target and reading present, one sentence, no dash); whether a person feels nagged, and a model-call arm that writes the sentence, have no stage yet.

**Limitations:** Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:**
- free [sample=full | real=no | gate=competitive | tier=2]
  - **When:** the arm and its rivals were recorded on the same cases

**Solution ids:**
- [guide-toward-longer-term-outcomes](#guide-toward-longer-term-outcomes) (Guide toward longer-term outcomes)

**Measuring solution ids:**
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [labelled-answer-check](../../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)
- [resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)

**Ideal ids:**
- [hideal-the-long-view-is-kept](../../SPECS.md#hideal-the-long-view-is-kept) (The long view is kept)

**Command:** esoi run guidance --impl rule_gate; esoi run guidance --impl overlap_only; esoi run guidance --impl always_nudge

**Parent metric ids:**
- [metric-higher-mind](../../SPECS.md#metric-for-keep-working-toward-what-matters-beyond-the-request)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters.
