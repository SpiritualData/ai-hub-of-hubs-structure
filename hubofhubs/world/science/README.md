# science

Breadcrumb: [Top](../../../esoi/README.md) > [The World](../README.md) > science

Part of [The World](../README.md)

### Top implementations of Bring in public science

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | OpenAlex Semantic Search (`openalex_semantic`) | score 0.53 (52 of 150 cases) | free | selected |
| 2 | Semantic and Web Paper Search (`openalex_semantic_and_web`) | score 0.51 (49 of 150 cases) | $0.0003 |  |
| 3 | Web Research (`web_research`) | score 0.37 (18 of 150 cases) | $0.0007 |  |

How sure: not yet. The lead of `openalex_semantic` over `openalex`, `openalex_keywords`, `openalex_keywords_model` could be chance, and more cases would settle it.

3 more compared; the full list is in the results log.

**How it is scored:** **[Measure implementations on real cases](../SPECS.md#metric-for-bring-in-public-science)**. Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[OpenAlex Keyword Search](SPECS.md#bring-in-public-scienceopenalex)** | `bring-in-public-science:openalex` | Searches scholarly works in OpenAlex by keyword and looks up a DOI. | [`openalex.py`](openalex.py) |  | none |
| **[OpenAlex Semantic Search](SPECS.md#bring-in-public-scienceopenalex_semantic)** | `bring-in-public-science:openalex_semantic` | Matches the question to titles and abstracts by meaning, using OpenAlex's own embeddings. | [`openalex_semantic.py`](openalex_semantic.py) | selected | none |
| **[OpenAlex Keywords, Rule Rewrite](SPECS.md#bring-in-public-scienceopenalex_keywords)** | `bring-in-public-science:openalex_keywords` | Cuts the question to a short keyword query by rule, then runs the keyword search. | [`openalex_keywords.py`](openalex_keywords.py) |  | none |
| **[OpenAlex Keywords, Model Rewrite](SPECS.md#bring-in-public-scienceopenalex_keywords_model)** | `bring-in-public-science:openalex_keywords_model` | Has a cheap model write the keyword query through the model-call seat, then runs the keyword search. | [`openalex_keywords.py`](openalex_keywords.py) |  | [Send model calls through one path](../SPECS.md#send-model-calls-through-one-path) |
| **[Semantic and Web Paper Search](SPECS.md#bring-in-public-scienceopenalex_semantic_and_web)** | `bring-in-public-science:openalex_semantic_and_web` | Finds papers by meaning through OpenAlex and adds a web search for what the index lacks. | [`openalex_semantic_and_web.py`](openalex_semantic_and_web.py) |  | [Search the web](../tools/web_search/README.md) |

## Where to go next

- Up: [hubofhubs](../../README.md)
- Intent: [The World](../README.md)
- Repository: [top README](../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
