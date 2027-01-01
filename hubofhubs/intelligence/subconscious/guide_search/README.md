# Find the guide sections that answer a question

**Purpose:** Put in front of an assistant the sections of a product's published guide that answer a person's question, with only links the person can open.

Breadcrumb: [Top](../../../../esoi/README.md) > [Intelligence](../../README.md) > [The Subconscious](../README.md) > Find the guide sections that answer a question

Part of [The Subconscious](../README.md)

## [Find the guide sections that answer a question](README.md) ([`find-the-guide-sections-that-answer-a-question`](SPECS.md#find-the-guide-sections-that-answer-a-question))

**Approach:** Cut the guide at its headings, let code read it before the reply is planned, rank by the question's words and let a model choose from the shortlist by meaning, and give each section its public address only when the page opens.

**Out of scope:** Writing the reply, publishing the guide and checking the links in a written reply (the link check of response quality does that). Picking from files, cards or memory (Retrieve context within a token budget does that).

- **Problems:**
  - **[How-to questions are answered without the guide](../SPECS.md#hprob-how-to-answered-without-the-guide):** A person asks how to do something in a product and is told it is not there, is given steps the product does not have, or is sent to a page that is not published.
- **Ideals:**
  - **[A how-to answer rests on the published guide](../SPECS.md#hideal-a-how-to-answer-rests-on-the-published-guide):** What a person is told about using a product comes from its guide, with links they can open.
- **Used by:** [Prepare information for the Mind](../../SPECS.md#prepare-information-for-the-mind)
- **Entry call:** `hubofhubs.run("find-the-guide-sections-that-answer-a-question", ...)`
- **Selected implementation:** **[A Word Shortlist and a Model's Choice](SPECS.md#find-the-guide-sections-that-answer-a-questionshortlist_model_choice):** The best sections by words and the opening of every how-to page are offered one line each, and one small model call chooses by meaning and says whether the message is outside the scope.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-find-the-guide-sections-that-answer-a-question):** Twenty-two written questions about a made-up reading app's guide (evaluation/guide_search): in the guide's words, in the person's own words, and not covered. A case passes when the answering section is among those read, or nothing is read for a question not covered. One number: the share that pass.
  - **Formula:** [(measurement-harness, 0.3333), (labelled-answer-check, 0.3333), (resource-metering, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[labelled-answer-check](../../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)**
    - **[resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)**
- Implemented by: [`hubofhubs/intelligence/subconscious/guide_search/__init__.py`](__init__.py), [`hubofhubs/intelligence/subconscious/guide_search/interface.py`](interface.py), [`hubofhubs/intelligence/subconscious/guide_search/pages.py`](pages.py), [`hubofhubs/intelligence/subconscious/guide_search/published.py`](published.py), [`hubofhubs/intelligence/subconscious/guide_search/ranking.py`](ranking.py), [`hubofhubs/intelligence/subconscious/guide_search/searching.py`](searching.py), [`hubofhubs/intelligence/subconscious/guide_search/tests/test_guide_search.py`](tests/test_guide_search.py), [`hubofhubs/intelligence/subconscious/guide_search/tests/test_published_pages.py`](tests/test_published_pages.py) and 430 more

### Top implementations of Find the guide sections that answer a question

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | A Word Shortlist and a Model's Choice (`shortlist_model_choice`) | score 0.70 (22 of 22 cases) | $0.0043 | selected |
| 2 | The Words Alone (`words_alone`) | score 0.68 (12 of 22 cases) | free |  |

How sure: not yet. The lead of `shortlist_model_choice` over `words_alone` isn't enough to expect the same on other cases, and more would settle it.

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-find-the-guide-sections-that-answer-a-question)**. Twenty-two written questions about a made-up reading app's guide (evaluation/guide_search): in the guide's words, in the person's own words, and not covered.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[The Words Alone](SPECS.md#find-the-guide-sections-that-answer-a-questionwords_alone)** | `find-the-guide-sections-that-answer-a-question:words_alone` | BM25 over each heading section, heading weighted, with the product's synonyms and a typo's closest word. | [`searching.py`](searching.py) |  | none |
| **[A Word Shortlist and a Model's Choice](SPECS.md#find-the-guide-sections-that-answer-a-questionshortlist_model_choice)** | `find-the-guide-sections-that-answer-a-question:shortlist_model_choice` | The best sections by words and the opening of every how-to page are offered one line each, and one small model call chooses by meaning and says whether the message is outside the scope. | [`searching.py`](searching.py) | selected | none |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-find-the-guide-sections-that-answer-a-question):** Twenty-two written questions about a made-up reading app's guide (evaluation/guide_search): in the guide's words, in the person's own words, and not covered. A case passes when the answering section is among those read, or nothing is read for a question not covered. One number: the share that pass. (leader `shortlist_model_choice`, 22 of 22 cases)

## Where to go next

- Up: [hubofhubs](../../../README.md)
- Intent: [The Subconscious](../README.md)
- Repository: [top README](../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
