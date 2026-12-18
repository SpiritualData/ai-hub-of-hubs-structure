# Search specifications

Breadcrumb: [Top](../../../../esoi/README.md) > [How the AI Processes Information](../../README.md) > [Finding and Preparing Information for the Mind](../README.md) > Search specifications

Part of [Finding and Preparing Information for the Mind](../README.md)

## [Search specifications](README.md) (`spec-search`)

- **Used by:** [Prepare information for the Mind](../../SPECS.md#the-subconscious)
- **Entry call:** No entry declared
- **Selected implementation:** None selected
- Implemented by: [`hubofhubs/intelligence/subconscious/spec_search/ranking.py`](ranking.py)

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Problems Then Ideals by Fused Retrieval](SPECS.md#spec-searchproblems_then_ideals)** | `spec-search:problems_then_ideals` | The hub's ranking of specifications, which ESOI adopts for Specification search and for the candidates Consider existing solutions lists for a new solution. Every specification is given one similarity to the request by fusing a lexical ranking with a dense (embedding) ranking by reciprocal rank, with the Context Retriever's fusion code. Each specification then takes a problem similarity and an ideal similarity from the problems and ideals it links to, and the order is the problem similarity in bands of a tenth first and the ideal similarity within a band. A request that nothing is close to returns nothing, which the search reads as nothing bears. | [`ranking.py`](ranking.py) |  | none |

## Where to go next

- Up: [hubofhubs](../../../README.md)
- Intent: [Finding and Preparing Information for the Mind](../README.md)
- Repository: [top README](../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
