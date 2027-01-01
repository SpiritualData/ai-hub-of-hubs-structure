# Surface useful information unasked

**Purpose:** Let useful information surface unasked.

Breadcrumb: [Top](../../../../esoi/README.md) > [Intelligence](../../README.md) > [The Subconscious](../README.md) > Surface useful information unasked

Part of [The Subconscious](../README.md)

## [Surface useful information unasked](README.md) ([`surface-useful-information-unasked`](SPECS.md#surface-useful-information-unasked))

**Approach:** Offer the closest items to a request, within a budget, and let the Mind take or ignore them.

**Application question:** How many suggestions do you want without asking for them?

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
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-surface-useful-information-unasked):** Twenty invented neutral cases (evaluation/intuition/build_cases.py, source tag invented-neutral), five domains of four kinds: wording (the useful card shares words with the request), companion (it shares none but was taken for a similar earlier request), stale (a recent take is useful and a months-old one is not), none (offer nothing). Per case the F1 of the offered ids against the useful ids, equal weight on precision and recall, fixed before any arm was scored; a none case scores 1 for offering nothing. A case passes at F1 0.5. One number: the share of cases passed; details carry the mean F1 and the share per kind. Cannot see: Invented cases: the hub holds no consumer's record of what a person kept, and a consumer's real takes would test the weights and the half-life; the number is accuracy only (no cost or time term, no balance table), which is honest while both arms are free and local.
  - **Formula:** [(measurement-harness, 0.25), (reference-set-check, 0.25), (when-metrics-are-run, 0.25), (resource-metering, 0.25)]
  - **Measured by:**
    - **[measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[reference-set-check](../../../self/integrity/measuring_methods/SPECS.md#reference-set-check)**
    - **[when-metrics-are-run](../../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)**
    - **[resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)**
- Implemented by: [`hubofhubs/intelligence/subconscious/intuition/__init__.py`](__init__.py), [`hubofhubs/intelligence/subconscious/intuition/anticipation_learner.py`](anticipation_learner.py), [`hubofhubs/intelligence/subconscious/intuition/co_taken.py`](co_taken.py), [`hubofhubs/intelligence/subconscious/intuition/interface.py`](interface.py), [`hubofhubs/intelligence/subconscious/intuition/nearest_cards.py`](nearest_cards.py), [`hubofhubs/intelligence/subconscious/intuition/similarity.py`](similarity.py), [`hubofhubs/intelligence/subconscious/intuition/tests/test_intuition.py`](tests/test_intuition.py), [`hubofhubs/intelligence/__init__.py`](../../__init__.py) and 430 more

### Top implementations of Surface useful information unasked

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | What Was Taken for Similar Requests (`co_taken`) | 100% (20 of 20 cases) | free | selected |
| 2 | Nearest Items by Wording (`nearest_cards`) | 50% (10 of 20 cases) | free |  |

How sure: the lead of `co_taken` is large enough to expect it on other cases like these.

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-surface-useful-information-unasked)**. Twenty invented neutral cases (evaluation/intuition/build_cases.py, source tag invented-neutral), five domains of four kinds: wording (the useful card shares words with the request), companion (it shares none but was taken for a similar earlier request), stale (a recent take is useful and a months-old one is not), none (offer nothing).
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Nearest Items by Wording](SPECS.md#surface-useful-information-unaskednearest_cards)** | `surface-useful-information-unasked:nearest_cards` | TF-IDF cosine between the request and every item Internal Context can read; the closest items above a floor, best first, within the limit. | [`nearest_cards.py`](nearest_cards.py) |  | [Give the AI a system's internal context](../../../body/internal_context/README.md) |
| **[What Was Taken for Similar Requests](SPECS.md#surface-useful-information-unaskedco_taken)** | `surface-useful-information-unasked:co_taken` | Nearest items by wording, plus the items the Mind took for similar earlier requests, each take fading with a 14-day half-life. | [`co_taken.py`](co_taken.py) | selected | [Give the AI a system's internal context](../../../body/internal_context/README.md) |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-surface-useful-information-unasked):** Twenty invented neutral cases (evaluation/intuition/build_cases.py, source tag invented-neutral), five domains of four kinds: wording (the useful card shares words with the request), companion (it shares none but was taken for a similar earlier request), stale (a recent take is useful and a months-old one is not), none (offer nothing). Per case the F1 of the offered ids against the useful ids, equal weight on precision and recall, fixed before any arm was scored; a none case scores 1 for offering nothing. A case passes at F1 0.5. One number: the share of cases passed; details carry the mean F1 and the share per kind. Cannot see: Invented cases: the hub holds no consumer's record of what a person kept, and a consumer's real takes would test the weights and the half-life; the number is accuracy only (no cost or time term, no balance table), which is honest while both arms are free and local. (leader `co_taken`, 20 of 20 cases)

## Where to go next

- Up: [hubofhubs](../../../README.md)
- Intent: [The Subconscious](../README.md)
- Repository: [top README](../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
