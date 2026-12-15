# Example Matching

**Purpose:** Give a system the few labels a request most likely asks for, from how people have really worded such requests.

Breadcrumb: [Top](../../../esoi/README.md) > [The form and internal context of a system](../README.md) > Example Matching

Part of [The form and internal context of a system](../README.md)

## Example Matching (`example-matching`)

- Out of scope: Deciding whether a request asks for any label at all (nearness cannot tell, so whoever uses the candidates decides), what a label does once chosen, and hosting the vectors.
- Entry call: `hubofhubs.run("example-matching", {'request': 'what is on my schedule tomorrow?'})`
- Selected implementation: Vote of the nearest three (`voted_examples`)
- Metric: Right label among the candidates
- Implemented by: [`hubofhubs/body/__init__.py`](../__init__.py), [`hubofhubs/body/example_matching/__init__.py`](__init__.py), [`hubofhubs/body/example_matching/embedded_search.py`](embedded_search.py), [`hubofhubs/body/example_matching/example_set.py`](example_set.py), [`hubofhubs/body/example_matching/interface.py`](interface.py), [`hubofhubs/body/example_matching/matching_report.py`](matching_report.py), [`hubofhubs/body/example_matching/nearest_example.py`](nearest_example.py), [`hubofhubs/body/example_matching/tests/test_example_matching.py`](tests/test_example_matching.py) and 88 more

### Top implementations of Example Matching

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Vote of the nearest three (`voted_examples`) | 98% (94 of 96 cases) | 1.1 calls | selected |
| 2 | One nearest example (`nearest_example`) | 95% (91 of 96 cases) | 1.1 calls |  |
| 3 | `example_matching.broken.shared_characters:build` | score 0.87 (79 of 96 cases) | free |  |

**How it is scored:** Right label among the candidates. Ensures the label a request asks for is among the few candidates found by meaning, on requests that are not copies of any example, so whatever decides next chooses from the right short list.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| One nearest example | `example-matching:nearest_example` | A label is ranked by the single labeled example nearest the request, found through the system's own vector search or, without one, by comparing the request with every example in memory. | [`nearest_example.py`](nearest_example.py) |  |
| Vote of the nearest three | `example-matching:voted_examples` | A label is ranked by the mean nearness of its three nearest labeled examples, through the same search. | [`voted_examples.py`](voted_examples.py) | selected |

## Metrics

- Right label among the candidates (`metric-example-matching`): Ensures the label a request asks for is among the few candidates found by meaning, on requests that are not copies of any example, so whatever decides next chooses from the right short list. (leader `voted_examples`, 94 of 96 cases)

## Problems

- A request is matched to examples with nothing measured (`hprob-request-matched-to-examples-unmeasured`): A product matches a person's request to labeled example requests by nearness in meaning, yet whether the right label is among the candidates stays unknown until a person is served wrongly.

## Ideals

- Dependable candidates (`hideal-dependable-candidates`): The label a request asks for is among the few candidates nearest it in meaning.

## Where to go next

- Up: [hubofhubs](../../README.md)
- Intent: [The form and internal context of a system](../README.md)
- Repository: [top README](../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
