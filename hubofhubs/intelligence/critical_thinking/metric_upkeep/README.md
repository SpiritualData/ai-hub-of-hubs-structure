# Keep milestones measurable

**Purpose:** Keep every milestone measurable by the AI's own work, so a turn asked to make progress never has the excuse of waiting on a person.

Breadcrumb: [Top](../../../../esoi/README.md) > [Intelligence](../../README.md) > [Critical Thinking](../README.md) > Keep milestones measurable

Part of [Critical Thinking](../README.md)

## [Keep milestones measurable](README.md) ([`keep-milestones-measurable`](SPECS.md#keep-milestones-measurable))

**Approach:** Decide each metric's state from its record fields, read a stale or unmeasured metric through the reader its source names, and add one intermediate child metric, checked by independent views to track the parent's done test, when the parent moves only through a person.

**Out of scope:** Choosing a request's metric (Metric Translation does that), writing the records (ESOI Application does that), checking a decision (Decision Check does that) and doing the work the metric counts (the consumer's work step does that).

- **Problems:**
  - **[Goal not turned into a metric](../SPECS.md#hprob-goal-not-turned-into-a-metric):** Most requests are answered without a stated target, so it is hard to say whether the goal was met or whether a second try was better.
- **Ideals:**
  - **[Every request has a target](../SPECS.md#hideal-every-request-has-a-target):** For every request and sub-goal, the AI and the person can tell whether the goal was met and how close it came, in terms that roll up to the objective it serves.
- **Uses:** [Check a decision with independent views](../decision_check/README.md), [Apply changes to ESOI specifications](../esoi_application/README.md)
- **Used by:** [Think critically about a request](../../SPECS.md#think-critically-about-a-request)
- **Entry call:** `hubofhubs.run("keep-milestones-measurable", ...)`
- **Selected implementation:** **[Record Fields](SPECS.md#keep-milestones-measurablerecord_fields):** Decides each metric's state from its record fields by code, reads a stale or unmeasured metric through the reader its source names, and adds one intermediate metric for a milestone whose metric moves only through a person, written through ESOI Application after Decision Check agrees the child tracks the parent's done test.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-keep-milestones-measurable):** The share of the unit-test cases (hubofhubs/intelligence/critical_thinking/metric_upkeep/tests) whose actions equal what is expected: the four states, a read recorded, an intermediate added after agreement, refused on disagreement, reused on repeat. Cannot see: The cases are written and generic; whether an intermediate metric helps a real milestone is measured by the consumer's progress cases.
  - **Formula:** [(measurement-harness, 0.5), (scripted-check, 0.5)]
  - **Measured by:**
    - **[measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
- Implemented by: [`hubofhubs/intelligence/critical_thinking/metric_upkeep/upkeep.py`](upkeep.py)

### Top implementations of Keep milestones measurable

| Implementation | Result | In use |
|---|---|---|
| Record Fields (`record_fields`) | not measured | selected |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-keep-milestones-measurable)**. The share of the unit-test cases (hubofhubs/intelligence/critical_thinking/metric_upkeep/tests) whose actions equal what is expected: the four states, a read recorded, an intermediate added after agreement, refused on disagreement, reused on repeat.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Record Fields](SPECS.md#keep-milestones-measurablerecord_fields)** | `keep-milestones-measurable:record_fields` | Decides each metric's state from its record fields by code, reads a stale or unmeasured metric through the reader its source names, and adds one intermediate metric for a milestone whose metric moves only through a person, written through ESOI Application after Decision Check agrees the child tracks the parent's done test. | [`upkeep.py`](upkeep.py) | selected | [Check a decision with independent views](../decision_check/README.md), [Apply changes to ESOI specifications](../esoi_application/README.md) |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-keep-milestones-measurable):** The share of the unit-test cases (hubofhubs/intelligence/critical_thinking/metric_upkeep/tests) whose actions equal what is expected: the four states, a read recorded, an intermediate added after agreement, refused on disagreement, reused on repeat. Cannot see: The cases are written and generic; whether an intermediate metric helps a real milestone is measured by the consumer's progress cases.

## Where to go next

- Up: [hubofhubs](../../../README.md)
- Intent: [Critical Thinking](../README.md)
- Repository: [top README](../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
