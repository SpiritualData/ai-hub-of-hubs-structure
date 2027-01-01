# Translate success into metrics

**Purpose:** Make what success means explicit and measurable, for a request or for a milestone.

Breadcrumb: [Top](../../../../esoi/README.md) > [Intelligence](../../README.md) > [Critical Thinking](../README.md) > Translate success into metrics

Part of [Critical Thinking](../README.md)

## [Translate success into metrics](README.md) ([`translate-success-into-metrics`](SPECS.md#translate-success-into-metrics))

**Approach:** Turn a statement of success into what would show it: for a request, a goal record with a metric, a target and a budget under its parent's; for a milestone, the tier of the metric that would show it met and a target time its containing milestone allows.

**Out of scope:** Creating the specs (ESOI Application does that), keeping the objectives (Objectives does that) and checking the result (Goal Completion does that).

- **Problems:**
  - **[Goal not turned into a metric](../SPECS.md#hprob-goal-not-turned-into-a-metric):** Most requests are answered without a stated target, so it is hard to say whether the goal was met or whether a second try was better.
  - **[Judgement built into each method and product](../../../SPECS.md#hprob-judgement-built-into-each-method-and-product):** A method or a product that needs an AI's judgement (a rating against criteria, a person simulated, a correction recognised) builds its own model calls for it, so the same judgement is made differently in each place and improves in none.
- **Ideals:**
  - **[Every request has a target](../SPECS.md#hideal-every-request-has-a-target):** For every request and sub-goal, the AI and the person can tell whether the goal was met and how close it came, in terms that roll up to the objective it serves.
  - **[Shared, measured judgement](../../../SPECS.md#hideal-shared-measured-judgement):** A judgement is most trustworthy when its question belongs to whoever asks and its answer comes from the best measured way of answering that anyone knows.
- **Uses:** [Send model calls through one path](../../../world/SPECS.md#send-model-calls-through-one-path)
- **Used by:** [Think critically about a request](../../SPECS.md#think-critically-about-a-request)
- **Entry call:** `hubofhubs.run("translate-success-into-metrics", {'request': 'what is the latest Rust version?'})`
- **Selected implementation:** **[Goal Record with Default Budget](SPECS.md#translate-success-into-metricsgoal_record):** Turns a request into a goal record: met when the response addresses the request, within the default budget or what its parent has left.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-translate-success-into-metrics):** Conformance cases written here (tests/test_orchestrate_parts.py): the default record, a child budget capped by its parent and a parent that has no limit. Cannot see: A rule-based translation; whether the target is the right one for a request needs reviewed requests with their intended targets.
  - **Formula:** [(measurement-harness, 0.5), (scripted-check, 0.5)]
  - **Measured by:**
    - **[measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
- Implemented by: [`hubofhubs/intelligence/critical_thinking/metric_translation/__init__.py`](__init__.py), [`hubofhubs/intelligence/critical_thinking/metric_translation/interface.py`](interface.py), [`hubofhubs/intelligence/critical_thinking/metric_translation/milestone_tier.py`](milestone_tier.py), [`hubofhubs/intelligence/critical_thinking/metric_translation/tests/test_milestone_tier.py`](tests/test_milestone_tier.py), [`hubofhubs/intelligence/critical_thinking/metric_translation/translation.py`](translation.py), [`hubofhubs/intelligence/__init__.py`](../../__init__.py), [`hubofhubs/intelligence/critical_thinking/__init__.py`](../__init__.py), [`hubofhubs/intelligence/critical_thinking/approach_choice/__init__.py`](../approach_choice/__init__.py) and 430 more

### Top implementations of Translate success into metrics

| Implementation | Result | In use |
|---|---|---|
| Goal Record with Default Budget (`goal_record`) | not measured | selected |
| Milestone Sentence to Metric and Tier (`milestone_tier`) | not measured |  |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-translate-success-into-metrics)**. Conformance cases written here (tests/test_orchestrate_parts.py): the default record, a child budget capped by its parent and a parent that has no limit.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Goal Record with Default Budget](SPECS.md#translate-success-into-metricsgoal_record)** | `translate-success-into-metrics:goal_record` | Turns a request into a goal record: met when the response addresses the request, within the default budget or what its parent has left. | [`translation.py`](translation.py) | selected | none |
| **[Milestone Sentence to Metric and Tier](SPECS.md#translate-success-into-metricsmilestone_tier)** | `translate-success-into-metrics:milestone_tier` | A model reads a milestone's sentence in the owner's words, the metrics of its solution with what each tier measures, and the milestone of the containing solution, and names the metric and tier that would show the milestone met and a target time, or says that no metric measures it yet. | [`milestone_tier.py`](milestone_tier.py) |  | [Send model calls through one path](../../../world/SPECS.md#send-model-calls-through-one-path) |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-translate-success-into-metrics):** Conformance cases written here (tests/test_orchestrate_parts.py): the default record, a child budget capped by its parent and a parent that has no limit. Cannot see: A rule-based translation; whether the target is the right one for a request needs reviewed requests with their intended targets.

## Where to go next

- Up: [hubofhubs](../../../README.md)
- Intent: [Critical Thinking](../README.md)
- Repository: [top README](../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
