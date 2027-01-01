# science

Breadcrumb: [Top](../../../esoi/README.md) > [The World](../README.md) > science

Part of [The World](../README.md)

### Top implementations of Bring in public science

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | OpenAlex Semantic, Local Reorder (`openalex_dense`) | score 0.59 (18 of 40 cases) | free |  |
| 2 | OpenAlex Semantic Search (`openalex_semantic`) | score 0.55 (15 of 40 cases) | free | selected |
| 3 | OpenAlex Keywords, Rule Rewrite (`openalex_keywords`) | 8% (3 of 40 cases) | free |  |

The one in use is chosen at the deciding stage of the cascade (see the leaderboard), which can differ from the latest run ranked here.

4 more compared; the full list is in the results log.

**How it is scored:** **[Measure implementations on real cases](../SPECS.md#metric-for-bring-in-public-science)**. Cases passed over LitSearch questions, matched by exact title.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[OpenAlex Keyword Search](SPECS.md#bring-in-public-scienceopenalex)** | `bring-in-public-science:openalex` | Searches scholarly works in OpenAlex by keyword and looks up a DOI. | [`openalex.py`](openalex.py) |  | none |
| **[OpenAlex Semantic Search](SPECS.md#bring-in-public-scienceopenalex_semantic)** | `bring-in-public-science:openalex_semantic` | Matches the question to titles and abstracts by meaning, using OpenAlex's own embeddings. | [`openalex_semantic.py`](openalex_semantic.py) | selected | none |
| **[OpenAlex Keywords, Rule Rewrite](SPECS.md#bring-in-public-scienceopenalex_keywords)** | `bring-in-public-science:openalex_keywords` | Cuts the question to a short keyword query by rule, then runs the keyword search. | [`openalex_keywords.py`](openalex_keywords.py) |  | none |
| **[OpenAlex Keywords, Model Rewrite](SPECS.md#bring-in-public-scienceopenalex_keywords_model)** | `bring-in-public-science:openalex_keywords_model` | Has a cheap model write the keyword query through the model-call seat, then runs the keyword search. | [`openalex_keywords.py`](openalex_keywords.py) |  | [Send model calls through one path](../SPECS.md#send-model-calls-through-one-path) |
| **[Semantic and Web Paper Search](SPECS.md#bring-in-public-scienceopenalex_semantic_and_web)** | `bring-in-public-science:openalex_semantic_and_web` | Finds papers by meaning through OpenAlex and adds a web search for what the index lacks. | [`openalex_semantic_and_web.py`](openalex_semantic_and_web.py) |  | [Search the web](../tools/web_search/README.md) |
| **[OpenAlex Semantic, Local Reorder](SPECS.md#bring-in-public-scienceopenalex_dense)** | `bring-in-public-science:openalex_dense` | Takes OpenAlex's 25 closest works by meaning and reorders them with a small embedding model run locally. | [`openalex_dense.py`](openalex_dense.py) |  | none |

## Where to go next

- Up: [hubofhubs](../../README.md)
- Intent: [The World](../README.md)
- Repository: [top README](../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
