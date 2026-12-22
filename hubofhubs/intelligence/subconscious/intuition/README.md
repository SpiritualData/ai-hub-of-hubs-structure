# Surface useful information unasked

**Purpose:** Let useful information surface unasked.

Breadcrumb: [Top](../../../../esoi/README.md) > [Intelligence](../../README.md) > [The Subconscious](../README.md) > Surface useful information unasked

Part of [The Subconscious](../README.md)

## [Surface useful information unasked](README.md) ([`surface-useful-information-unasked`](SPECS.md#surface-useful-information-unasked))

**Approach:** Offer the closest items to a request, within a budget, and let the Mind take or ignore them.

**Application question:** What are you working on, and how many suggestions do you want unasked?

**Out of scope:** Answering a query (the Context Retriever does that).

- **Problems:**
  - **[Too much or too little context](../../../SPECS.md#hprob-one-request-answered-from-too-much-or-too-little):** A request is often answered from whatever context is at hand (the recent chat, a fixed set of files), so the AI sees too much to use well or too little to answer.
  - **[Context too broad or missing](../SPECS.md#hprob-context-too-broad-or-missing):** A task is shown too much of a codebase, the wrong part of it, or context it never needed, so the model pays for noise or misses the file that matters.
- **Ideals:**
  - **[The context a task needs, and little else](../../SPECS.md#hideal-context-needed-and-little-else):** A task is shown the pieces it needs, in order of need, within a budget, and nothing when it needs nothing.
- **Uses:** [Give the AI a system's internal context](../../../body/internal_context/README.md)
- **Used by:** [Prepare information for the Mind](../../SPECS.md#prepare-information-for-the-mind)
- **Entry call:** `hubofhubs.run("surface-useful-information-unasked", {'request': 'what is the latest Rust version?'})`
- **Selected implementation:** **[What Was Taken for Similar Requests](SPECS.md#surface-useful-information-unaskedco_taken):** Nearest items by wording, plus the items the Mind took for similar earlier requests, each take fading with a 14-day half-life.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-surface-useful-information-unasked):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.25), (reference-set-check, 0.25), (when-metrics-are-run, 0.25), (resource-metering, 0.25)]
  - **Measured by:**
    - **[measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[reference-set-check](../../../self/integrity/measuring_methods/SPECS.md#reference-set-check)**
    - **[when-metrics-are-run](../../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)**
    - **[resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)**
- Implemented by: [`hubofhubs/intelligence/__init__.py`](../../__init__.py), [`hubofhubs/intelligence/critical_thinking/__init__.py`](../../critical_thinking/__init__.py), [`hubofhubs/intelligence/critical_thinking/approach_choice/__init__.py`](../../critical_thinking/approach_choice/__init__.py), [`hubofhubs/intelligence/critical_thinking/approach_choice/design_choice_scale.csv`](../../critical_thinking/approach_choice/design_choice_scale.csv), [`hubofhubs/intelligence/critical_thinking/approach_choice/forecast_choice.py`](../../critical_thinking/approach_choice/forecast_choice.py), [`hubofhubs/intelligence/critical_thinking/approach_choice/interface.py`](../../critical_thinking/approach_choice/interface.py), [`hubofhubs/intelligence/critical_thinking/approach_choice/tests/test_forecast_choice.py`](../../critical_thinking/approach_choice/tests/test_forecast_choice.py), [`hubofhubs/intelligence/critical_thinking/context_sufficiency/__init__.py`](../../critical_thinking/context_sufficiency/__init__.py) and 380 more

### Top implementations of Surface useful information unasked

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | What Was Taken for Similar Requests (`co_taken`) | 100% (20 of 20 cases) | free | selected |
| 2 | Nearest Items by Wording (`nearest_cards`) | 50% (10 of 20 cases) | free |  |

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-surface-useful-information-unasked)**. Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Nearest Items by Wording](SPECS.md#surface-useful-information-unaskednearest_cards)** | `surface-useful-information-unasked:nearest_cards` | TF-IDF cosine between the request and every item Internal Context can read; the closest items above a floor, best first, within the limit. | [`nearest_cards.py`](nearest_cards.py) |  | [Give the AI a system's internal context](../../../body/internal_context/README.md) |
| **[What Was Taken for Similar Requests](SPECS.md#surface-useful-information-unaskedco_taken)** | `surface-useful-information-unasked:co_taken` | Nearest items by wording, plus the items the Mind took for similar earlier requests, each take fading with a 14-day half-life. | [`co_taken.py`](co_taken.py) | selected | [Give the AI a system's internal context](../../../body/internal_context/README.md) |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-surface-useful-information-unasked):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use. (leader `co_taken`, 20 of 20 cases)

## Where to go next

- Up: [hubofhubs](../../../README.md)
- Intent: [The Subconscious](../README.md)
- Repository: [top README](../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
