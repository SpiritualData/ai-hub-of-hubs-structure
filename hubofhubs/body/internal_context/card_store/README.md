# Card Store

**Purpose:** Keep cards and find them again.

Breadcrumb: [Top](../../../../esoi/README.md) > [The form and internal context of a system](../../README.md) > [Internal Context](../README.md) > Card Store

Part of [Internal Context](../README.md)

## Card Store (`card-store`)

- Out of scope: Building the cards from files (Cards From Files does that) and choosing which cards a request needs (the Context Retriever does that).
- Delegates to: cards-from-files, context-retriever
- Entry call: `hubofhubs.run("card-store", 'rust release')`
- Selected implementation: Local card store (`local_card_store`)
- Metric: Cards found again, none lost
- Implemented by: [`hubofhubs/body/__init__.py`](../../__init__.py), [`hubofhubs/body/example_matching/__init__.py`](../../example_matching/__init__.py), [`hubofhubs/body/example_matching/embedded_search.py`](../../example_matching/embedded_search.py), [`hubofhubs/body/example_matching/example_set.py`](../../example_matching/example_set.py), [`hubofhubs/body/example_matching/interface.py`](../../example_matching/interface.py), [`hubofhubs/body/example_matching/matching_report.py`](../../example_matching/matching_report.py), [`hubofhubs/body/example_matching/nearest_example.py`](../../example_matching/nearest_example.py), [`hubofhubs/body/example_matching/tests/test_example_matching.py`](../../example_matching/tests/test_example_matching.py) and 90 more

### Top implementations of Card Store

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Local card store (`local_card_store`) | 100% (35 of 35 cases) | free | selected |

**How it is scored:** Cards found again, none lost. A card that was added is found again by its words, and adding the same id twice loses nothing.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Local card store | `card-store:local_card_store` | Keeps the hub's cards in SQLite, in memory or in one file; search matches every word of the query as a substring. | [`cardstore.py`](cardstore.py) | selected |

## Metrics

- Cards found again, none lost (`metric-card-store`): A card that was added is found again by its words, and adding the same id twice loses nothing. (leader `local_card_store`, 35 of 35 cases)

## Where to go next

- Up: [hubofhubs/body/internal_context](../README.md)
- Intent: [The form and internal context of a system](../../README.md)
- Repository: [top README](../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
