# Response Writer

**Purpose:** Write what the Mind outputs for its reader.

Breadcrumb: [Top](../../../../esoi/README.md) > [How the AI processes information](../../README.md) > [What the Mind sees and does for one request](../README.md) > Response Writer

Part of [What the Mind sees and does for one request](../README.md)

## Response Writer (`response-writer`)

- Out of scope: Judging the response against the quality profile (Response Quality does that) and deciding what to say (the Planner and workers do that).
- Delegates to: response-quality, planner
- Entry call: `hubofhubs.run("response-writer", {'results': [], 'profile': None})`
- Selected implementation: Cited results (`cited_results`)
- Metric: Responses that say what the results hold
- Implemented by: [`hubofhubs/intelligence/__init__.py`](../../__init__.py), [`hubofhubs/intelligence/critical_thinking/__init__.py`](../../critical_thinking/__init__.py), [`hubofhubs/intelligence/critical_thinking/decision_check/__init__.py`](../../critical_thinking/decision_check/__init__.py), [`hubofhubs/intelligence/critical_thinking/decision_check/agreement.py`](../../critical_thinking/decision_check/agreement.py), [`hubofhubs/intelligence/critical_thinking/decision_check/checks.py`](../../critical_thinking/decision_check/checks.py), [`hubofhubs/intelligence/critical_thinking/decision_check/interface.py`](../../critical_thinking/decision_check/interface.py), [`hubofhubs/intelligence/critical_thinking/decision_check/mistakes.py`](../../critical_thinking/decision_check/mistakes.py), [`hubofhubs/intelligence/critical_thinking/decision_check/remainder.py`](../../critical_thinking/decision_check/remainder.py) and 307 more

### Top implementations of Response Writer

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Cited results (`cited_results`) | 100% (44 of 44 cases) | free | selected |

**How it is scored:** Responses that say what the results hold. The response contains the answer, names only links the results hold, names at least one of them, and says plainly when a piece was not done.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Cited results | `response-writer:cited_results` | Writes the results in order, one paragraph each, then the sources by title and link, and says plainly when a piece was refused or failed. | [`writer.py`](writer.py) | selected |
| Model synthesis | `response-writer:model_synthesis` | One model call writes the reply from the results under the profile's criteria. | [`writer.py`](writer.py) |  |

## Metrics

- Responses that say what the results hold (`metric-response-writer`): The response contains the answer, names only links the results hold, names at least one of them, and says plainly when a piece was not done. (leader `cited_results`, 44 of 44 cases)

## Where to go next

- Up: [hubofhubs](../../../README.md)
- Intent: [What the Mind sees and does for one request](../README.md)
- Repository: [top README](../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
