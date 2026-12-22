# Guide toward longer-term outcomes

**Purpose:** Keep the Planner pointed at the longer-term outcome without taking over the request.

Breadcrumb: [Top](../../../../esoi/README.md) > [Intelligence](../../README.md) > [The Higher Mind](../README.md) > Guide toward longer-term outcomes

Part of [The Higher Mind](../README.md)

## [Guide toward longer-term outcomes](README.md) ([`guide-toward-longer-term-outcomes`](SPECS.md#guide-toward-longer-term-outcomes))

**Approach:** Decide first whether this is a moment for the answer alone (urgent, upset, asked to stop, unrelated to the objectives, raised lately); otherwise name the next target of the focused or most related objective with where it stands now, in one sentence made only of what the objective holds, and carry the quality criteria the objective states.

**Application question:** What longer-term goals should this request be pointed toward, and how close is each?

**Out of scope:** Planning (the Planner does that), a person's own preferences (the Representative carries those) and translating implied priorities (Prioritization does that).

- **Problems:**
  - **[Long view lost between requests](../SPECS.md#hprob-long-view-lost-between-requests):** In many assistants each request starts mostly fresh: what happened before, what stays true and what the AI is working toward are kept only as far as the chat history or a few saved notes reach.
- **Ideals:**
  - **[The long view is kept](../../SPECS.md#hideal-the-long-view-is-kept):** What happened, what stays true and what the AI is working toward survive from one request to the next.
- **Used by:** [Keep working toward what matters beyond the request](../../SPECS.md#keep-working-toward-what-matters-beyond-the-request)
- **Entry call:** `hubofhubs.run("guide-toward-longer-term-outcomes", ...)`
- **Selected implementation:** **[Rule Gate](SPECS.md#guide-toward-longer-term-outcomesrule_gate):** Holds back when the moment calls for the answer alone (urgent, upset, asked to stop, nothing to do with the objectives, raised lately) and otherwise points at the focused or most related objective with one sentence holding its next target and reading, plus the criteria the objective states.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-guide-toward-longer-term-outcomes):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.3333), (labelled-answer-check, 0.3333), (resource-metering, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[labelled-answer-check](../../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)**
    - **[resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)**
- Implemented by: [`hubofhubs/intelligence/__init__.py`](../../__init__.py), [`hubofhubs/intelligence/critical_thinking/__init__.py`](../../critical_thinking/__init__.py), [`hubofhubs/intelligence/critical_thinking/approach_choice/__init__.py`](../../critical_thinking/approach_choice/__init__.py), [`hubofhubs/intelligence/critical_thinking/approach_choice/design_choice_scale.csv`](../../critical_thinking/approach_choice/design_choice_scale.csv), [`hubofhubs/intelligence/critical_thinking/approach_choice/forecast_choice.py`](../../critical_thinking/approach_choice/forecast_choice.py), [`hubofhubs/intelligence/critical_thinking/approach_choice/interface.py`](../../critical_thinking/approach_choice/interface.py), [`hubofhubs/intelligence/critical_thinking/approach_choice/tests/test_forecast_choice.py`](../../critical_thinking/approach_choice/tests/test_forecast_choice.py), [`hubofhubs/intelligence/critical_thinking/context_sufficiency/__init__.py`](../../critical_thinking/context_sufficiency/__init__.py) and 378 more

### Top implementations of Guide toward longer-term outcomes

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Rule Gate (`rule_gate`) | score 1.00 (24 of 24 cases) | free | selected |
| 2 | Overlap Only (`overlap_only`) | score 0.59 (10 of 24 cases) | free |  |
| 3 | Always Nudge (`always_nudge`) | score 0.47 (6 of 24 cases) | free |  |

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-guide-toward-longer-term-outcomes)**. Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Rule Gate](SPECS.md#guide-toward-longer-term-outcomesrule_gate)** | `guide-toward-longer-term-outcomes:rule_gate` | Holds back when the moment calls for the answer alone (urgent, upset, asked to stop, nothing to do with the objectives, raised lately) and otherwise points at the focused or most related objective with one sentence holding its next target and reading, plus the criteria the objective states. | [`nudging.py`](nudging.py) | selected | none |
| **[Overlap Only](SPECS.md#guide-toward-longer-term-outcomesoverlap_only)** | `guide-toward-longer-term-outcomes:overlap_only` | Points at the objective that shares the most words with the request and says nothing when it shares none: retrieval of the objective with no rules about when to hold back. | [`nudging.py`](nudging.py) |  | none |
| **[Always Nudge](SPECS.md#guide-toward-longer-term-outcomesalways_nudge)** | `guide-toward-longer-term-outcomes:always_nudge` | Points at the first objective with a next target on every request. | [`nudging.py`](nudging.py) |  | none |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-guide-toward-longer-term-outcomes):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use. (leader `rule_gate`, 24 of 24 cases)

## Where to go next

- Up: [hubofhubs](../../../README.md)
- Intent: [The Higher Mind](../README.md)
- Repository: [top README](../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
