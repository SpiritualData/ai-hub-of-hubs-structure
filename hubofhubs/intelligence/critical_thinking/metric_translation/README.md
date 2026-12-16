# Metric Translation

**Purpose:** Make what success means explicit and measurable, for a request or for a milestone.

Breadcrumb: [Top](../../../../esoi/README.md) > [How the AI processes information](../../README.md) > [Holding a request to a measure by reasoned judgement](../README.md) > Metric Translation

Part of [Holding a request to a measure by reasoned judgement](../README.md)

## Metric Translation (`metric-translation`)

- Out of scope: Creating the specs (ESOI Application does that), keeping the objectives (Objectives does that) and checking the result (Goal Completion does that).
- Delegates to: esoi-application, live-objectives, goal-completion
- Entry call: `hubofhubs.run("metric-translation", {'request': 'what is the latest Rust version?'})`
- Selected implementation: Goal record with default budget (`goal_record`)
- Metric: A goal record with a target and a budget
- Implemented by: [`hubofhubs/intelligence/__init__.py`](../../__init__.py), [`hubofhubs/intelligence/critical_thinking/__init__.py`](../__init__.py), [`hubofhubs/intelligence/critical_thinking/decision_check/__init__.py`](../decision_check/__init__.py), [`hubofhubs/intelligence/critical_thinking/decision_check/agreement.py`](../decision_check/agreement.py), [`hubofhubs/intelligence/critical_thinking/decision_check/checks.py`](../decision_check/checks.py), [`hubofhubs/intelligence/critical_thinking/decision_check/interface.py`](../decision_check/interface.py), [`hubofhubs/intelligence/critical_thinking/decision_check/mistakes.py`](../decision_check/mistakes.py), [`hubofhubs/intelligence/critical_thinking/decision_check/remainder.py`](../decision_check/remainder.py) and 329 more

### Top implementations of Metric Translation

No implementation has a recorded result yet, so the choice is not backed by a measurement.

**How it is scored:** A goal record with a target and a budget. A request becomes a goal record: metric, target, done-standard and a budget no larger than its parent has left.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Goal record with default budget | `metric-translation:goal_record` | Turns a request into a goal record: met when the response addresses the request, within the default budget or what its parent has left. | [`translation.py`](translation.py) | selected |
| Milestone sentence to metric and tier | `metric-translation:milestone_tier` | A model reads a milestone's sentence in the owner's words, the metrics of its solution with what each tier measures, and the milestone of the containing solution, and names the metric and tier that would show the milestone met and a target time, or says that no metric measures it yet. | [`milestone_tier.py`](milestone_tier.py) |  |

## Metrics

- A goal record with a target and a budget (`metric-metric-translation`): A request becomes a goal record: metric, target, done-standard and a budget no larger than its parent has left.

## Where to go next

- Up: [hubofhubs](../../../README.md)
- Intent: [Holding a request to a measure by reasoned judgement](../README.md)
- Repository: [top README](../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
