# Merge context into one view

**Purpose:** Give the Planner one view of what is known for a request, whatever its source.

Breadcrumb: [Top](../../../../esoi/README.md) > [Intelligence](../../README.md) > [The Mind](../README.md) > Merge context into one view

Part of [The Mind](../README.md)

## [Merge context into one view](README.md) ([`merge-context-into-one-view`](SPECS.md#merge-context-into-one-view))

**Approach:** Merge what was prepared, what the world brought and the instructions chosen for the request within a token budget into one labelled view, each line naming where it came from; picking information stays with the Subconscious.

**Application question:** What are you asking, and where should its background be gathered from?

**Out of scope:** Finding or preparing the information, which is the Subconscious and the World.

- **Problems:**
  - **[Two intakes wired by hand](../SPECS.md#hprob-mind-has-two-intakes-wired-by-hand):** What the Mind sees for a request comes from two sources, the system's internal context and the outside, and each product wires both to the Mind its own way.
- **Ideals:**
  - **[Answers draw on inside and outside together](../../SPECS.md#hideal-one-intake-two-sources):** Every request is answered from the best of what the system knows and what the outside offers, weighed together.
  - **[The Mind sees what the request needs](../../SPECS.md#hideal-the-mind-sees-what-the-request-needs):** What the Mind sees for a request is fitted to that request, within a budget, and draws on the long view, the system's own data and the outside.
- **Used by:** [Plan and respond to a request](../../SPECS.md#plan-and-respond-to-a-request)
- **Entry call:** `hubofhubs.run("merge-context-into-one-view", {'request': 'what is the latest Rust version?'})`
- **Selected implementation:** **[Merge into One Labelled View](SPECS.md#merge-context-into-one-viewone_view):** Merges the cards, picked file pieces and offered items the Subconscious prepared with the answer and sources the World brought into one view, each line naming where it came from.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-merge-context-into-one-view):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.5), (scripted-check, 0.5)]
  - **Measured by:**
    - **[measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
- Implemented by: [`hubofhubs/intelligence/__init__.py`](../../__init__.py), [`hubofhubs/intelligence/critical_thinking/__init__.py`](../../critical_thinking/__init__.py), [`hubofhubs/intelligence/critical_thinking/approach_choice/__init__.py`](../../critical_thinking/approach_choice/__init__.py), [`hubofhubs/intelligence/critical_thinking/approach_choice/design_choice_scale.csv`](../../critical_thinking/approach_choice/design_choice_scale.csv), [`hubofhubs/intelligence/critical_thinking/approach_choice/forecast_choice.py`](../../critical_thinking/approach_choice/forecast_choice.py), [`hubofhubs/intelligence/critical_thinking/approach_choice/interface.py`](../../critical_thinking/approach_choice/interface.py), [`hubofhubs/intelligence/critical_thinking/approach_choice/tests/test_forecast_choice.py`](../../critical_thinking/approach_choice/tests/test_forecast_choice.py), [`hubofhubs/intelligence/critical_thinking/context_sufficiency/__init__.py`](../../critical_thinking/context_sufficiency/__init__.py) and 370 more

### Top implementations of Merge context into one view

| Implementation | Result | In use |
|---|---|---|
| Merge into One Labelled View (`one_view`) | not measured | selected |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-merge-context-into-one-view)**. Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Merge into One Labelled View](SPECS.md#merge-context-into-one-viewone_view)** | `merge-context-into-one-view:one_view` | Merges the cards, picked file pieces and offered items the Subconscious prepared with the answer and sources the World brought into one view, each line naming where it came from. | [`intake.py`](intake.py) | selected | none |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-merge-context-into-one-view):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.

## Where to go next

- Up: [hubofhubs](../../../README.md)
- Intent: [The Mind](../README.md)
- Repository: [top README](../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
