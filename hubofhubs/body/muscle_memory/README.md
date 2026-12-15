# Muscle Memory

**Purpose:** Let a common request be answered by the operation the system already supports for it, with the reply it supports, instead of being planned or coded again.

Breadcrumb: [Top](../../../esoi/README.md) > [The form and internal context of a system](../README.md) > Muscle Memory

Part of [The form and internal context of a system](../README.md)

## Muscle Memory (`muscle-memory`)

- Out of scope: Running a step (the system's own governed path does that, with its consent and guards), anything a request asks beyond one practiced operation (the Mind does that), and saying where a system's data lives or where its requests arrive.
- Delegates to: hands, internal-context, intake-sources, the-tools, example-matching
- Entry call: `hubofhubs.run("muscle-memory", {'request': 'what is on my schedule tomorrow?'})`
- Selected implementation: Declared operations by wording (`declared_operations`)
- Metric: Practiced requests carried out directly, rightly and fast
- Implemented by: [`hubofhubs/body/__init__.py`](../__init__.py), [`hubofhubs/body/example_matching/__init__.py`](../example_matching/__init__.py), [`hubofhubs/body/example_matching/embedded_search.py`](../example_matching/embedded_search.py), [`hubofhubs/body/example_matching/example_set.py`](../example_matching/example_set.py), [`hubofhubs/body/example_matching/interface.py`](../example_matching/interface.py), [`hubofhubs/body/example_matching/matching_report.py`](../example_matching/matching_report.py), [`hubofhubs/body/example_matching/nearest_example.py`](../example_matching/nearest_example.py), [`hubofhubs/body/example_matching/tests/test_example_matching.py`](../example_matching/tests/test_example_matching.py) and 90 more

### Top implementations of Muscle Memory

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Declared operations by wording (`declared_operations`) | score 1.00 (20 of 20 cases) | free | selected |

**How it is scored:** Practiced requests carried out directly, rightly and fast. Ensures a request a system practices is carried out directly, in seconds, and only when it was what the request asked for, so everyday requests stay cheap and the Mind is kept for what is new.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Declared operations by wording | `muscle-memory:declared_operations` | The consumer declares its operations with the requests each serves; a request is ranked against each operation's `when` and `examples` text by TF-IDF cosine, and the operations above a floor are returned, best first, within the limit. | [`declared_operations.py`](declared_operations.py) | selected |
| Nearest labeled examples | `muscle-memory:labeled_examples` | Recalls the operations whose labeled example requests lie nearest the request by meaning, through a vector search the system supplies, with the best example of each operation deciding its rank. | [`labeled_examples.py`](labeled_examples.py) |  |
| Candidates confirmed by a model | `muscle-memory:confirmed_recall` | Every way of recalling proposes candidates (shared wording, nearness to a labeled example), and one fast model call names the candidate the request asks for, or none. | [`confirmed_recall.py`](confirmed_recall.py) |  |
| Confirmed operation carried out directly | `muscle-memory:carried_out` | One model call confirms which candidate operation the request asks for and fills what its first steps need; each step then runs through the system's own governed path, a second small call fills any step that depends on what the first steps returned, and the reply is the one the operation declares. | [`carried_out.py`](carried_out.py) |  |

## Metrics

- Practiced requests carried out directly, rightly and fast (`metric-muscle-memory`): Ensures a request a system practices is carried out directly, in seconds, and only when it was what the request asked for, so everyday requests stay cheap and the Mind is kept for what is new. (leader `declared_operations`, 20 of 20 cases)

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
