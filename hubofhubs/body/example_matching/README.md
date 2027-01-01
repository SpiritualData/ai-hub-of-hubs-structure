# Match requests to labeled examples

**Purpose:** Give a system the few labels a request most likely asks for, from how people have really worded such requests.

Breadcrumb: [Top](../../../esoi/README.md) > [The Body](../README.md) > Match requests to labeled examples

Part of [The Body](../README.md)

## [Match requests to labeled examples](README.md) ([`match-requests-to-labeled-examples`](SPECS.md#match-requests-to-labeled-examples))

**Approach:** Embed a request the same way as the labeled examples, rank each label by its nearest examples, return the few best labels as candidates, and hold the example set to a measured share of fresh requests whose label is among them.

**Out of scope:** Deciding whether a request asks for any label at all (nearness cannot tell, so whoever uses the candidates decides), what a label does once chosen, and hosting the vectors.

- **Problems:**
  - **[A request is matched to examples with nothing measured](SPECS.md#hprob-request-matched-to-examples-unmeasured):** A product matches a person's request to labeled example requests by nearness in meaning, yet whether the right label is among the candidates stays unknown until a person is served wrongly.
- **Ideals:**
  - **[Dependable candidates](SPECS.md#hideal-dependable-candidates):** The label a request asks for is among the few candidates nearest it in meaning.
- **Used by:** [Fit the hub to a system](../../README.md)
- **Entry call:** `hubofhubs.run("match-requests-to-labeled-examples", {'request': 'what is on my schedule tomorrow?'})`
- **Selected implementation:** **[Vote of the Nearest Three](SPECS.md#match-requests-to-labeled-examplesvoted_examples):** A label is ranked by the mean nearness of its three nearest labeled examples, through the same search.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-match-requests-to-labeled-examples):** On labelled requests that are not examples: the share whose label is among the candidates returned, five unless set otherwise (this is the number compared). Also recorded: the share ranked first, how well the best score separates requests that have a label from requests that have none, the count of test requests copied from an example (the bar is none), and the median seconds per search. Requests with no label are run only for the separation and are left out of the shares. Cannot see: It cannot say whether a request should get a label at all. Invented requests differ from a product's own, so each product records its own number on its own requests.
  - **Formula:** [(measurement-harness, 0.25), (reference-set-check, 0.25), (labelled-answer-check, 0.25), (resource-metering, 0.25)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[reference-set-check](../../self/integrity/measuring_methods/SPECS.md#reference-set-check)**
    - **[labelled-answer-check](../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)**
    - **[resource-metering](../../self/integrity/measuring_methods/SPECS.md#resource-metering)**
- Implemented by: [`hubofhubs/body/example_matching/__init__.py`](__init__.py), [`hubofhubs/body/example_matching/embedded_search.py`](embedded_search.py), [`hubofhubs/body/example_matching/example_set.py`](example_set.py), [`hubofhubs/body/example_matching/improve_examples.py`](improve_examples.py), [`hubofhubs/body/example_matching/interface.py`](interface.py), [`hubofhubs/body/example_matching/masked_examples.py`](masked_examples.py), [`hubofhubs/body/example_matching/masking.py`](masking.py), [`hubofhubs/body/example_matching/matching_report.py`](matching_report.py) and 111 more

### Top implementations of Match requests to labeled examples

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Vote of the Nearest Three (`voted_examples`) | 98% (94 of 96 cases) | 1.1 calls | selected |
| 2 | Plain and Masked Rankings Fused (`fused_masked_examples`) | 96% (92 of 96 cases) | 2.2 calls |  |
| 3 | Nearest Example over Masked Requests (`masked_examples`) | 96% (92 of 96 cases) | 1.1 calls |  |

How sure: not yet. The lead of `voted_examples` over `fused_masked_examples`, `masked_examples`, `nearest_example` isn't enough to expect the same on other cases, and more would settle it.

2 more compared; the full list is in the results log.

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-match-requests-to-labeled-examples)**. On labelled requests that are not examples: the share whose label is among the candidates returned, five unless set otherwise (this is the number compared).
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[One Nearest Example](SPECS.md#match-requests-to-labeled-examplesnearest_example)** | `match-requests-to-labeled-examples:nearest_example` | A label is ranked by the single labeled example nearest the request, found through the system's own vector search or, without one, by comparing the request with every example in memory. | [`nearest_example.py`](nearest_example.py) |  | none |
| **[Vote of the Nearest Three](SPECS.md#match-requests-to-labeled-examplesvoted_examples)** | `match-requests-to-labeled-examples:voted_examples` | A label is ranked by the mean nearness of its three nearest labeled examples, through the same search. | [`voted_examples.py`](voted_examples.py) | selected | none |
| **[Nearest Example over Masked Requests](SPECS.md#match-requests-to-labeled-examplesmasked_examples)** | `match-requests-to-labeled-examples:masked_examples` | A label is ranked by the single labeled example nearest the request after names, titles, quoted text, links, dates and amounts in both are replaced by neutral placeholders, so what is asked for outweighs what it is about. | [`masked_examples.py`](masked_examples.py) |  | none |
| **[Plain and Masked Rankings Fused](SPECS.md#match-requests-to-labeled-examplesfused_masked_examples)** | `match-requests-to-labeled-examples:fused_masked_examples` | A label is ranked by reciprocal rank fusion of two rankings, one over the plain texts and one over the masked texts, each by the single nearest example, with no tuned weight. | [`masked_examples.py`](masked_examples.py) |  | none |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-match-requests-to-labeled-examples):** On labelled requests that are not examples: the share whose label is among the candidates returned, five unless set otherwise (this is the number compared). Also recorded: the share ranked first, how well the best score separates requests that have a label from requests that have none, the count of test requests copied from an example (the bar is none), and the median seconds per search. Requests with no label are run only for the separation and are left out of the shares. Cannot see: It cannot say whether a request should get a label at all. Invented requests differ from a product's own, so each product records its own number on its own requests. (leader `voted_examples`, 94 of 96 cases)

## Problems

- **[A request is matched to examples with nothing measured](SPECS.md#hprob-request-matched-to-examples-unmeasured):** A product matches a person's request to labeled example requests by nearness in meaning, yet whether the right label is among the candidates stays unknown until a person is served wrongly.

## Ideals

- **[Dependable candidates](SPECS.md#hideal-dependable-candidates):** The label a request asks for is among the few candidates nearest it in meaning.

## Where to go next

- Up: [hubofhubs](../../README.md)
- Intent: [The Body](../README.md)
- Repository: [top README](../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
