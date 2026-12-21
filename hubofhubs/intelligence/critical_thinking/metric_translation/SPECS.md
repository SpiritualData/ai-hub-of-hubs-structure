# Specifications of metric_translation

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Critical Thinking](../SPECS.md#critical_thinking)

## Solutions

### translate-success-into-metrics

<!-- esoi-base: name=e450ba1d approach=784108d4 purpose=c6d81ae9 description=2ca6f27e out_of_scope=0aa19608 measures_of_success=0889530d milestones=0ead7be5 parameters=903ea500 inputs=3288912c outputs=d54314b0 effects=a05c2e34 usage_notes=a500c13f application_question=fd082f0d problem_ids=883c7c44 ideal_ids=f9bd618a metric_ids=bbc2ae50 implementations=a74ef9fe interface_name=2c714dd6 selected=c5c12a3d authoritative_metric_id=bbc2ae50 milestones_sentence=59bf0e51 -->

> Chosen now: [Goal Record with Default Budget](#translate-success-into-metricsgoal_record) (it is the one selected).

**Name:** Translate success into metrics

**Approach:** Turn a statement of success into what would show it: for a request, a goal record with a metric, a target and a budget under its parent's; for a milestone, the tier of the metric that would show it met and a target time its containing milestone allows.

**Purpose:** Make what success means explicit and measurable, for a request or for a milestone.

**Description:** Turns a request into a metric with a target value or an improvement, adjustable in real time, and applies the same step recursively to each sub-goal, rolling each up to its parent objective.

**Out of scope:** Creating the specs (ESOI Application does that), keeping the objectives (Objectives does that) and checking the result (Goal Completion does that).

**Measures of success:** A request is turned into a metric with a target value or improvement that a reviewer accepts.

**Milestones:**
- milestone-translated [metric=metric-metric-translation@tier-2]
  - **Sentence:** A milestone written in the owner's words is given the metric and tier that would show it met, and one that no metric measures is reported so.
- request-turned-into [metric=metric-metric-translation@tier-2]
  - **Sentence:** A request is turned into a metric with a target value or improvement that a reviewer accepts (authoritative metric metric-metric-translation).

**Parameters:** None.

**Inputs:**
- request (a request)
- parent_target (the parent target, when there is one)

**Outputs:** metric (a metric with a target value or improvement for a request or a sub-goal)

**Effects:** delegated_calls (reads and writes nothing itself: it calls the entry points of the parts it uses)

**Usage notes:** `hubofhubs.run("translate-success-into-metrics", {"request": ...})` returns the target, its done-standard and its budget.

**Application question:** What do you want to achieve, and what larger target does it serve, if any?

**Problem ids:**
- [hprob-goal-not-turned-into-a-metric](../SPECS.md#hprob-goal-not-turned-into-a-metric) (Goal not turned into a metric)
- [hprob-judgement-built-into-each-method-and-product](../../../SPECS.md#hprob-judgement-built-into-each-method-and-product) (Judgement built into each method and product)

**Ideal ids:**
- [hideal-every-request-has-a-target](../SPECS.md#hideal-every-request-has-a-target) (Every request has a target)
- [hideal-shared-measured-judgement](../../../SPECS.md#hideal-shared-measured-judgement) (Shared, measured judgement)

**Metric ids:**
- [metric-metric-translation](#metric-for-translate-success-into-metrics)

**Implementations:**
- [goal_record](#translate-success-into-metricsgoal_record) (Goal Record with Default Budget)
- [milestone_tier](#translate-success-into-metricsmilestone_tier) (Milestone Sentence to Metric and Tier)

**Interface name:** MetricTranslating

**Selected:** [goal_record](#translate-success-into-metricsgoal_record) (Goal Record with Default Budget)

**Authoritative metric id:** [metric-metric-translation](#metric-for-translate-success-into-metrics)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Knowledge:** text` to fill one): Knowledge, Tags.

## Implementations

### translate-success-into-metrics:goal_record

<!-- esoi-base: name=fe5fb865 description=a5f18c43 advantages=e8467370 disadvantages=6b7a950d artifacts=664a7e8e solution_id=fe1df797 -->

**Name:** Goal Record with Default Budget

**Description:** Turns a request into a goal record: met when the response addresses the request, within the default budget or what its parent has left.

**Advantages:** Every request gets a target, a done-standard and a budget that cannot exceed its parent.

**Disadvantages:** A rule, not a judgment of the right target for a request.

**Artifacts:**
- [hubofhubs/intelligence/critical_thinking/metric_translation/translation.py](translation.py)

**Solution id:** [translate-success-into-metrics](#translate-success-into-metrics) (Translate success into metrics)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### translate-success-into-metrics:milestone_tier

<!-- esoi-base: name=9b355416 description=13442342 advantages=5ea2d30d disadvantages=0cdf45a3 artifacts=c8a067eb solution_id=fe1df797 uses_solution_ids=b6c95c58 -->

**Name:** Milestone Sentence to Metric and Tier

**Description:** A model reads a milestone's sentence in the owner's words, the metrics of its solution with what each tier measures, and the milestone of the containing solution, and names the metric and tier that would show the milestone met and a target time, or says that no metric measures it yet.

**Advantages:** An owner writes priorities in plain words and each one still counts toward a measurement, so the next thing to measure is always known.

**Disadvantages:** One model call for each milestone. A milestone no metric measures needs a metric before it can be translated.

**Artifacts:**
- [hubofhubs/intelligence/critical_thinking/metric_translation/milestone_tier.py](milestone_tier.py)

**Solution id:** [translate-success-into-metrics](#translate-success-into-metrics) (Translate success into metrics)

**Uses solution ids:**
- [send-model-calls-through-one-path](../../../world/SPECS.md#send-model-calls-through-one-path) (Send model calls through one path)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

## Metrics

### Metric for Translate success into metrics

<!-- esoi-base: purpose=097b7d8e limitations=13fd8892 cascading_conditionals=4a64665a formula=99ce181c cascading_conditionals_when=bd11cc73 solution_ids=fe1df797 measuring_solution_ids=ef3edf3e ideal_ids=bd0f7f38 command=4be077bd parent_metric_ids=22b78ed3 -->

**Metric id:** metric-metric-translation · **Measures:** [translate-success-into-metrics](#translate-success-into-metrics)

**Formula:** [(measurement-harness, 0.5), (scripted-check, 0.5)]

> **Measured by:**
>
> - **measurement-harness** ([measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness))
> - **scripted-check** ([scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check))

**Purpose:** Conformance cases written here (tests/test_orchestrate_parts.py): the default record, a child budget capped by its parent and a parent that has no limit. Cannot see: A rule-based translation; whether the target is the right one for a request needs reviewed requests with their intended targets.

**Limitations:** Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:**
- offline [sample=full | real=no | gate=all-pass | tier=2]
  - **When:** tests/test_orchestrate_parts.py passes

**Solution ids:**
- [translate-success-into-metrics](#translate-success-into-metrics) (Translate success into metrics)

**Measuring solution ids:**
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)

**Ideal ids:**
- [hideal-every-request-has-a-target](../SPECS.md#hideal-every-request-has-a-target) (Every request has a target)

**Command:** python3 -m pytest tests/test_orchestrate_parts.py

**Parent metric ids:**
- [metric-critical-thinking](../../SPECS.md#metric-for-think-critically-about-a-request)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters.
