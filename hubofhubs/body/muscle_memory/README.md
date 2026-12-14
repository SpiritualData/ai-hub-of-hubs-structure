# Muscle Memory

**Purpose:** Let a common request be answered by the operation the system already supports for it, with the reply it supports, instead of being planned or coded again.

Breadcrumb: [Top](../../../esoi/README.md) > [The form and internal context of a system](../README.md) > Muscle Memory

Part of [The form and internal context of a system](../README.md)

## Muscle Memory (`muscle-memory`)

- Out of scope: Running an operation (the consumer or a tool does that), deciding whether to use a candidate (the Mind does that, never a keyword rule), making the system's integrations reachable (Hands does that), saying where data lives (Internal Context does that), saying where requests come from (Intake Sources does that) and calling a tool in general (Tools does that). Justification against each sibling: Hands keeps enduring integrations accessible and used but does not say which operation serves which request or what reply it supports; Internal Context declares where the data lives, not what can be done with it; Intake Sources declares where requests arrive, not which operation answers one; Tools calls any tool in general and does not know the system's own common operations or their supported replies.
- Delegates to: hands, internal-context, intake-sources, the-tools
- Entry call: `hubofhubs.run("muscle-memory", {'request': 'what is on my schedule tomorrow?'})`
- Selected implementation: Declared operations by wording (`declared_operations`)
- Metric: Supported requests run their practiced operation
- Implemented by: [`hubofhubs/body/__init__.py`](../__init__.py), [`hubofhubs/body/filemodes.py`](../filemodes.py), [`hubofhubs/body/flow.py`](../flow.py), [`hubofhubs/body/hands/__init__.py`](../hands/__init__.py), [`hubofhubs/body/hands/connectors/__init__.py`](../hands/connectors/__init__.py), [`hubofhubs/body/hands/connectors/garmin_connect.py`](../hands/connectors/garmin_connect.py), [`hubofhubs/body/hands/connectors/tests/test_garmin_connect.py`](../hands/connectors/tests/test_garmin_connect.py), [`hubofhubs/body/hands/integrations.py`](../hands/integrations.py) and 78 more

### Top implementations of Muscle Memory

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Declared operations by wording (`declared_operations`) | score 1.00 (20 of 20 cases) | free | selected |

**How it is scored:** Supported requests run their practiced operation. For a request the system supports, its practiced operation is the first one recalled, and for a request it does not support nothing is recalled.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Declared operations by wording | `muscle-memory:declared_operations` | The consumer declares its operations with the requests each serves; a request is ranked against each operation's `when` and `examples` text by TF-IDF cosine, and the operations above a floor are returned, best first, within the limit. | [`declared_operations.py`](declared_operations.py) | selected |
| Nearest labeled examples | `muscle-memory:labeled_examples` | Recalls the operations whose labeled example requests lie nearest the request by meaning, through a vector search the system supplies, with the best example of each operation deciding its rank. | [`labeled_examples.py`](labeled_examples.py) |  |
| Candidates confirmed by a model | `muscle-memory:confirmed_recall` | Every way of recalling proposes candidates (shared wording, nearness to a labeled example), and one fast model call names the candidate the request asks for, or none. | [`confirmed_recall.py`](confirmed_recall.py) |  |

## Metrics

- Supported requests run their practiced operation (`metric-muscle-memory`): For a request the system supports, its practiced operation is the first one recalled, and for a request it does not support nothing is recalled. (leader `declared_operations`, 20 of 20 cases)

## Problems

- A common request is planned from scratch each time (`hprob-common-request-replanned-each-time`): A request the system handles every day, such as asking what is on tomorrow's schedule, is planned again by the model or coded again by a person each time, even though the system already has an operation that serves it and a known reply.

## Ideals

- A common request runs its practiced operation (`hideal-a-common-request-runs-its-practiced-operation`): A request the system already supports is carried out by its practiced operation, and the conscious step is only choosing the goal.

## Where to go next

- Up: [hubofhubs](../../README.md)
- Intent: [The form and internal context of a system](../README.md)
- Repository: [top README](../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
