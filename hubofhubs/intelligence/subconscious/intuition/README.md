# Intuition

**Purpose:** Let useful information surface unasked.

Breadcrumb: [Top](../../../../esoi/README.md) > [How the AI processes information](../../README.md) > [Finding and preparing information for the Mind](../README.md) > Intuition

Part of [Finding and preparing information for the Mind](../README.md)

## Intuition (`intuition`)

- Out of scope: Answering a query (the Context Retriever does that).
- Delegates to: internal-context
- Entry call: `hubofhubs.run("intuition", {'request': 'what is the latest Rust version?'})`
- Selected implementation: What was taken for similar requests (`co_taken`)
- Metric: Unasked items are taken and useful
- Implemented by: [`hubofhubs/intelligence/__init__.py`](../../__init__.py), [`hubofhubs/intelligence/critical_thinking/__init__.py`](../../critical_thinking/__init__.py), [`hubofhubs/intelligence/critical_thinking/decision_check/__init__.py`](../../critical_thinking/decision_check/__init__.py), [`hubofhubs/intelligence/critical_thinking/decision_check/agreement.py`](../../critical_thinking/decision_check/agreement.py), [`hubofhubs/intelligence/critical_thinking/decision_check/checks.py`](../../critical_thinking/decision_check/checks.py), [`hubofhubs/intelligence/critical_thinking/decision_check/interface.py`](../../critical_thinking/decision_check/interface.py), [`hubofhubs/intelligence/critical_thinking/decision_check/mistakes.py`](../../critical_thinking/decision_check/mistakes.py), [`hubofhubs/intelligence/critical_thinking/decision_check/remainder.py`](../../critical_thinking/decision_check/remainder.py) and 328 more

### Top implementations of Intuition

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | What was taken for similar requests (`co_taken`) | 100% (20 of 20 cases) | free | selected |
| 2 | Nearest items by wording (`nearest_cards`) | 50% (10 of 20 cases) | free |  |

**How it is scored:** Unasked items are taken and useful. An offered item is useful often enough that it is kept, and nothing is offered when nothing bears on the request.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Nearest items by wording | `intuition:nearest_cards` | TF-IDF cosine between the request and every item Internal Context can read; the closest items above a floor, best first, within the limit. | [`nearest_cards.py`](nearest_cards.py) |  |
| What was taken for similar requests | `intuition:co_taken` | Nearest items by wording, plus the items the Mind took for similar earlier requests, each take fading with a 14-day half-life. | [`co_taken.py`](co_taken.py) | selected |

## Metrics

- Unasked items are taken and useful (`metric-intuition`): An offered item is useful often enough that it is kept, and nothing is offered when nothing bears on the request. (leader `co_taken`, 20 of 20 cases)

## Where to go next

- Up: [hubofhubs](../../../README.md)
- Intent: [Finding and preparing information for the Mind](../README.md)
- Repository: [top README](../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
