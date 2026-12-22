# Answer requests with practiced operations

**Purpose:** Let a common request be answered by the operation the system already supports for it, with the reply it supports, instead of being planned or coded again.

Breadcrumb: [Top](../../../esoi/README.md) > [The Body](../README.md) > Answer requests with practiced operations

Part of [The Body](../README.md)

## [Answer requests with practiced operations](README.md) ([`answer-requests-with-practiced-operations`](SPECS.md#answer-requests-with-practiced-operations))

**Approach:** Declare each operation a system practices with the requests it serves, its steps, its reply and how it is corrected or undone; confirm with one model call which operation a request asks for and what it needs, ask only for what is missing, carry it out directly or hold it for the person's approval, and leave everything else to the Mind.

**Application question:** What requests does your system get every day, and what does it already do for each?

**Out of scope:** Running a step (the system's own governed path does that, with its consent and guards), anything a request asks beyond one practiced operation (the Mind does that), and saying where a system's data lives or where its requests arrive.

- **Problems:**
  - **[A common request is planned from scratch each time](SPECS.md#hprob-common-request-replanned-each-time):** A request the system handles every day, such as asking what is on tomorrow's schedule, is planned again by the model or coded again by a person each time, even though the system already has an operation that serves it and a known reply.
- **Ideals:**
  - **[A common request runs its practiced operation](SPECS.md#hideal-a-common-request-runs-its-practiced-operation):** A request the system already supports is carried out by its practiced operation, and the conscious step is only choosing the goal.
- **Used by:** [Select knowledge for a slot](../../world/model_plumbing/solution_prompts/README.md), [Fit the hub to a system](../../README.md)
- **Entry call:** `hubofhubs.run("answer-requests-with-practiced-operations", {'request': 'what is on my schedule tomorrow?'})`
- **Selected implementation:** **[Declared Operations by Wording](SPECS.md#answer-requests-with-practiced-operationsdeclared_operations):** The consumer declares its operations with the requests each serves; a request is ranked against each operation's `when` and `examples` text by TF-IDF cosine, and the operations above a floor are returned, best first, within the limit. An operation also declares its documentation as named documents (some always handed, the rest ranked against the request by the same cosine and cut to a limit, never the whole set) and its variables, so what a reader needs to use the operation well travels with it instead of in a prompt.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-answer-requests-with-practiced-operations):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.25), (labelled-answer-check, 0.25), (outcome-observation, 0.25), (resource-metering, 0.25)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[labelled-answer-check](../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)**
    - **[outcome-observation](../../self/integrity/measuring_methods/SPECS.md#outcome-observation)**
    - **[resource-metering](../../self/integrity/measuring_methods/SPECS.md#resource-metering)**
- Implemented by: [`hubofhubs/body/__init__.py`](../__init__.py), [`hubofhubs/body/example_matching/__init__.py`](../example_matching/__init__.py), [`hubofhubs/body/example_matching/embedded_search.py`](../example_matching/embedded_search.py), [`hubofhubs/body/example_matching/example_set.py`](../example_matching/example_set.py), [`hubofhubs/body/example_matching/improve_examples.py`](../example_matching/improve_examples.py), [`hubofhubs/body/example_matching/interface.py`](../example_matching/interface.py), [`hubofhubs/body/example_matching/masked_examples.py`](../example_matching/masked_examples.py), [`hubofhubs/body/example_matching/masking.py`](../example_matching/masking.py) and 105 more

### Top implementations of Answer requests with practiced operations

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Declared Operations by Wording (`declared_operations`) | score 1.00 (20 of 20 cases) | free | selected |

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-answer-requests-with-practiced-operations)**. Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Declared Operations by Wording](SPECS.md#answer-requests-with-practiced-operationsdeclared_operations)** | `answer-requests-with-practiced-operations:declared_operations` | The consumer declares its operations with the requests each serves; a request is ranked against each operation's `when` and `examples` text by TF-IDF cosine, and the operations above a floor are returned, best first, within the limit. An operation also declares its documentation as named documents (some always handed, the rest ranked against the request by the same cosine and cut to a limit, never the whole set) and its variables, so what a reader needs to use the operation well travels with it instead of in a prompt. | [`declared_operations.py`](declared_operations.py) | selected | none |
| **[Nearest Labeled Examples](SPECS.md#answer-requests-with-practiced-operationslabeled_examples)** | `answer-requests-with-practiced-operations:labeled_examples` | Recalls the operations whose labeled example requests lie nearest the request by meaning, through a vector search the system supplies, with the best example of each operation deciding its rank. | [`labeled_examples.py`](labeled_examples.py) |  | none |
| **[Candidates Confirmed by a Model](SPECS.md#answer-requests-with-practiced-operationsconfirmed_recall)** | `answer-requests-with-practiced-operations:confirmed_recall` | Every way of recalling proposes candidates (shared wording, nearness to a labeled example), and one fast model call names the candidate the request asks for, or none. | [`confirmed_recall.py`](confirmed_recall.py) |  | none |
| **[Confirmed Operation Carried Out Directly](SPECS.md#answer-requests-with-practiced-operationscarried_out)** | `answer-requests-with-practiced-operations:carried_out` | One model call confirms which candidate operation the request asks for and fills what its first steps need; each step then runs through the system's own governed path, a second small call fills any step that depends on what the first steps returned, and the reply is the one the operation declares. | [`carried_out.py`](carried_out.py) |  | none |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-answer-requests-with-practiced-operations):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use. (leader `declared_operations`, 20 of 20 cases)

## Problems

- **[A common request is planned from scratch each time](SPECS.md#hprob-common-request-replanned-each-time):** A request the system handles every day, such as asking what is on tomorrow's schedule, is planned again by the model or coded again by a person each time, even though the system already has an operation that serves it and a known reply.

## Ideals

- **[A common request runs its practiced operation](SPECS.md#hideal-a-common-request-runs-its-practiced-operation):** A request the system already supports is carried out by its practiced operation, and the conscious step is only choosing the goal.

## Where to go next

- Up: [hubofhubs](../../README.md)
- Intent: [The Body](../README.md)
- Repository: [top README](../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
