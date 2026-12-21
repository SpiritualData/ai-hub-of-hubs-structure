# Specifications of metric_upkeep

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Critical Thinking](../SPECS.md#critical_thinking)

## Solutions

### keep-milestones-measurable

<!-- esoi-base: name=071ed07f approach=71939809 purpose=35b10e66 description=ea648a6c out_of_scope=acf8449a measures_of_success=c0b95263 milestones=9c2802d7 parameters=ac816fde inputs=33d2e833 outputs=9d3a9c22 effects=b696b77b usage_notes=a28fd0d6 application_question=2a8ed324 problem_ids=e761637b ideal_ids=bd0f7f38 metric_ids=acff9c3b implementations=06ba14aa interface_name=2b569fbe selected=06ba14aa authoritative_metric_id=acff9c3b milestones_sentence=10b3ea1e -->

> Chosen now: [Record Fields](#keep-milestones-measurablerecord_fields) (it is the one selected).

**Name:** Keep milestones measurable

**Approach:** Decide each metric's state from its record fields, read a stale or unmeasured metric through the reader its source names, and add one intermediate child metric, checked by independent views to track the parent's done test, when the parent moves only through a person.

**Purpose:** Keep every milestone measurable by the AI's own work, so a turn asked to make progress never has the excuse of waiting on a person.

**Description:** Keeps a milestone's metrics able to show progress: decides by code from each metric record's fields whether it is fresh, stale, unmeasured or without a source, reads what it can read, and adds one intermediate metric the AI can move when the milestone's own metric moves only through a person.

**Out of scope:** Choosing a request's metric (Metric Translation does that), writing the records (ESOI Application does that), checking a decision (Decision Check does that) and doing the work the metric counts (the consumer's work step does that).

**Measures of success:** States match the record fields, a reading is recorded once, and an intermediate metric is added once and only when the check agrees.

**Milestones:**
- metric-s-state [metric=metric-metric-upkeep@tier-2]
  - **Sentence:** A metric's state is decided from its fields alone and an intermediate metric is added once, only after the check agrees it tracks the parent (metric-metric-upkeep).

**Parameters:** today (today's date, the current date when none is given)

**Inputs:**
- milestone (the milestone: solution id, name, done-when, moved_by)
- metric_records (its metric records)
- readers (readers by source name)
- model_call (a model call)

**Outputs:** metric_actions (one action per metric of the milestone: its state, the action taken, one of none, read, propose_source or define_intermediate, and the reading, the child metric or why not)

**Effects:** record_writes (writes a reading or one child metric record through ESOI Application at the records location the consumer gave it)

**Usage notes:** Construct with the ESOI Application and Decision Check seats; call `upkeep(spec, metrics, readers, today, ask)`. A metric with no readable source gets a checked proposal for how it becomes readable, kept as knowledge on the milestone's record. Justification against siblings: Metric Translation turns a request into a target, ESOI Application edits records, Goal Completion judges a goal met; none keeps the metrics themselves measurable over time.

**Application question:** What milestone do you want kept measurable, and where can its numbers be read from?

**Problem ids:**
- [hprob-goal-not-turned-into-a-metric](../SPECS.md#hprob-goal-not-turned-into-a-metric) (Goal not turned into a metric)

**Ideal ids:**
- [hideal-every-request-has-a-target](../SPECS.md#hideal-every-request-has-a-target) (Every request has a target)

**Metric ids:**
- [metric-metric-upkeep](#metric-for-keep-milestones-measurable)

**Implementations:**
- [record_fields](#keep-milestones-measurablerecord_fields) (Record Fields)

**Interface name:** MetricUpkeeping

**Selected:** [record_fields](#keep-milestones-measurablerecord_fields) (Record Fields)

**Authoritative metric id:** [metric-metric-upkeep](#metric-for-keep-milestones-measurable)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Knowledge:** text` to fill one): Knowledge, Tags.

## Implementations

### keep-milestones-measurable:record_fields

<!-- esoi-base: name=37bde7cd description=4565b47c advantages=235f7841 disadvantages=a82d82cd artifacts=d2af9bb6 solution_id=2ba1b2d7 uses_solution_ids=e426061e -->

**Name:** Record Fields

**Description:** Decides each metric's state from its record fields by code, reads a stale or unmeasured metric through the reader its source names, and adds one intermediate metric for a milestone whose metric moves only through a person, written through ESOI Application after Decision Check agrees the child tracks the parent's done test.

**Advantages:** States come from fields, never from reading text; the intermediate metric is added once and only with independent agreement, so it cannot quietly game progress.

**Disadvantages:** A source proposal and the intermediate metric each rest on one cheap proposal call, checked by independent views.

**Artifacts:**
- [hubofhubs/intelligence/critical_thinking/metric_upkeep/upkeep.py](upkeep.py)

**Solution id:** [keep-milestones-measurable](#keep-milestones-measurable) (Keep milestones measurable)

**Uses solution ids:**
- [check-a-decision-with-independent-views](../decision_check/SPECS.md#check-a-decision-with-independent-views) (Check a decision with independent views)
- [apply-changes-to-esoi-specifications](../esoi_application/SPECS.md#apply-changes-to-esoi-specifications) (Apply changes to ESOI specifications)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

## Metrics

### Metric for Keep milestones measurable

<!-- esoi-base: purpose=ec8cab04 limitations=13fd8892 cascading_conditionals=d0d53fab formula=99ce181c cascading_conditionals_when=168863b4 solution_ids=2ba1b2d7 measuring_solution_ids=ef3edf3e ideal_ids=bd0f7f38 parent_metric_ids=22b78ed3 -->

**Metric id:** metric-metric-upkeep · **Measures:** [keep-milestones-measurable](#keep-milestones-measurable)

**Formula:** [(measurement-harness, 0.5), (scripted-check, 0.5)]

> **Measured by:**
>
> - **measurement-harness** ([measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness))
> - **scripted-check** ([scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check))

**Purpose:** The share of the unit-test cases (hubofhubs/intelligence/critical_thinking/metric_upkeep/tests) whose actions equal what is expected: the four states, a read recorded, an intermediate added after agreement, refused on disagreement, reused on repeat. Cannot see: The cases are written and generic; whether an intermediate metric helps a real milestone is measured by the consumer's progress cases.

**Limitations:** Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:**
- free [sample=full | real=no | gate=competitive | tier=2]
  - **When:** a change to the arm

**Solution ids:**
- [keep-milestones-measurable](#keep-milestones-measurable) (Keep milestones measurable)

**Measuring solution ids:**
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)

**Ideal ids:**
- [hideal-every-request-has-a-target](../SPECS.md#hideal-every-request-has-a-target) (Every request has a target)

**Parent metric ids:**
- [metric-critical-thinking](../../SPECS.md#metric-for-think-critically-about-a-request)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters, Command.
