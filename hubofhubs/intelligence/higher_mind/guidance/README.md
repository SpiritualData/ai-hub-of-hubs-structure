# Guide toward longer-term outcomes

**Purpose:** Keep the Planner pointed at the longer-term outcome without taking over the request.

Breadcrumb: [Top](../../../../esoi/README.md) > [Intelligence](../../README.md) > [The Higher Mind](../README.md) > Guide toward longer-term outcomes

Part of [The Higher Mind](../README.md)

## [Guide toward longer-term outcomes](README.md) ([`guide-toward-longer-term-outcomes`](SPECS.md#guide-toward-longer-term-outcomes))

**Approach:** Decide first whether this is a moment for the answer alone (urgent, upset, asked to stop, unrelated to the objectives, raised lately); otherwise name the next target of the focused or most related objective with where it stands now, in one sentence made only of what the objective holds, and carry the quality criteria the objective states.

**Out of scope:** Planning (the Planner does that), a person's own preferences (the Representative carries those) and translating implied priorities (Prioritization does that).

- **Problems:**
  - **[Long view lost between requests](../SPECS.md#hprob-long-view-lost-between-requests):** In many assistants each request starts mostly fresh: what happened before, what stays true and what the AI is working toward are kept only as far as the chat history or a few saved notes reach.
- **Ideals:**
  - **[The long view is kept](../../SPECS.md#hideal-the-long-view-is-kept):** What happened, what stays true and what the AI is working toward survive from one request to the next.
- **Used by:** [Keep working toward what matters beyond the request](../../SPECS.md#keep-working-toward-what-matters-beyond-the-request)
- **Entry call:** `hubofhubs.run("guide-toward-longer-term-outcomes", ...)`
- **Selected implementation:** **[Rule Gate](SPECS.md#guide-toward-longer-term-outcomesrule_gate):** Holds back when the moment calls for the answer alone (urgent, upset, asked to stop, nothing to do with the objectives, raised lately) and otherwise points at the focused or most related objective with one sentence holding its next target and reading, plus the criteria the objective states.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-guide-toward-longer-term-outcomes):** Twenty-four invented cases with neutral objectives (evaluation/guidance/build_cases.py), each tagged with the clause of the decision rule it exercises (the rule Quest AI Runner's measured long-term guidance states: speak only when it fits, one grounded sentence, never when urgent, upset, unrelated, asked to stop or raised lately). Twelve nudge cases and twelve restraint cases; one number: the share answered correctly, which is the mean of the nudge and restraint pass rates. Balanced with cost and time by [balance.guidance], weights and budgets fixed before any arm was scored. Cheap offline stage only; no model call. Cannot see: Invented cases written from one system's stated rule, so a pass shows the rule is carried out, not that nudges help people. The grounding check is by code (target and reading present, one sentence, no dash); whether a person feels nagged, and a model-call arm that writes the sentence, have no stage yet.
  - **Formula:** [(measurement-harness, 0.3333), (labelled-answer-check, 0.3333), (resource-metering, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[labelled-answer-check](../../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)**
    - **[resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)**
- Implemented by: [`hubofhubs/intelligence/higher_mind/guidance/__init__.py`](__init__.py), [`hubofhubs/intelligence/higher_mind/guidance/guidance_provider.py`](guidance_provider.py), [`hubofhubs/intelligence/higher_mind/guidance/interface.py`](interface.py), [`hubofhubs/intelligence/higher_mind/guidance/nudging.py`](nudging.py), [`hubofhubs/intelligence/higher_mind/guidance/tests/test_guidance.py`](tests/test_guidance.py), [`hubofhubs/intelligence/higher_mind/guidance/tests/test_guidance_ranking.py`](tests/test_guidance_ranking.py), [`hubofhubs/intelligence/__init__.py`](../../__init__.py), [`hubofhubs/intelligence/critical_thinking/__init__.py`](../../critical_thinking/__init__.py) and 430 more

### Top implementations of Guide toward longer-term outcomes

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Rule Gate (`rule_gate`) | score 1.00 (24 of 24 cases) | free | selected |
| 2 | Overlap Only (`overlap_only`) | score 0.59 (10 of 24 cases) | free |  |
| 3 | Always Nudge (`always_nudge`) | score 0.47 (6 of 24 cases) | free |  |

How sure: the lead of `rule_gate` is large enough to expect it on other cases like these.

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-guide-toward-longer-term-outcomes)**. Twenty-four invented cases with neutral objectives (evaluation/guidance/build_cases.py), each tagged with the clause of the decision rule it exercises (the rule Quest AI Runner's measured long-term guidance states: speak only when it fits, one grounded sentence, never when urgent, upset, unrelated, asked to stop or raised lately).
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Rule Gate](SPECS.md#guide-toward-longer-term-outcomesrule_gate)** | `guide-toward-longer-term-outcomes:rule_gate` | Holds back when the moment calls for the answer alone (urgent, upset, asked to stop, nothing to do with the objectives, raised lately) and otherwise points at the focused or most related objective with one sentence holding its next target and reading, plus the criteria the objective states. | [`nudging.py`](nudging.py) | selected | none |
| **[Overlap Only](SPECS.md#guide-toward-longer-term-outcomesoverlap_only)** | `guide-toward-longer-term-outcomes:overlap_only` | Points at the objective that shares the most words with the request and says nothing when it shares none: retrieval of the objective with no rules about when to hold back. | [`nudging.py`](nudging.py) |  | none |
| **[Always Nudge](SPECS.md#guide-toward-longer-term-outcomesalways_nudge)** | `guide-toward-longer-term-outcomes:always_nudge` | Points at the first objective with a next target on every request. | [`nudging.py`](nudging.py) |  | none |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-guide-toward-longer-term-outcomes):** Twenty-four invented cases with neutral objectives (evaluation/guidance/build_cases.py), each tagged with the clause of the decision rule it exercises (the rule Quest AI Runner's measured long-term guidance states: speak only when it fits, one grounded sentence, never when urgent, upset, unrelated, asked to stop or raised lately). Twelve nudge cases and twelve restraint cases; one number: the share answered correctly, which is the mean of the nudge and restraint pass rates. Balanced with cost and time by [balance.guidance], weights and budgets fixed before any arm was scored. Cheap offline stage only; no model call. Cannot see: Invented cases written from one system's stated rule, so a pass shows the rule is carried out, not that nudges help people. The grounding check is by code (target and reading present, one sentence, no dash); whether a person feels nagged, and a model-call arm that writes the sentence, have no stage yet. (leader `rule_gate`, 24 of 24 cases)

## Where to go next

- Up: [hubofhubs](../../../README.md)
- Intent: [The Higher Mind](../README.md)
- Repository: [top README](../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
