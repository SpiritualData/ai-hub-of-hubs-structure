# Find relevant solutions

**Purpose:** Find, for any request, every solution of the consumer's records that deserves its own consideration, so none is skipped.

Breadcrumb: [Top](../../../../esoi/README.md) > [Intelligence](../../README.md) > [The Subconscious](../README.md) > Find relevant solutions

Part of [The Subconscious](../README.md)

## [Find relevant solutions](README.md) ([`find-relevant-solutions`](SPECS.md#find-relevant-solutions))

**Approach:** Rank the records the request matches in the records' own specification index, carry each match to the solution it belongs to or links to, and add each solution's chain of parents and its dependents.

**Out of scope:** Forming each solution's prompt and picking its knowledge (the Subconscious composition does that with Cards From Files and Context Retriever), judging the request against a solution (Solution Passes does that) and ranking cards for an answer (Context Retriever does that).

- **Problems:**
  - **[Context too broad or missing](../SPECS.md#hprob-context-too-broad-or-missing):** A task is shown too much of a codebase, the wrong part of it, or context it never needed, so the model pays for noise or misses the file that matters.
  - **[Solution skipped or judged broadly](../../critical_thinking/SPECS.md#hprob-solution-skipped-or-judged-broadly):** Work that touches several solutions is judged in one broad pass from general knowledge, or a relevant solution, a scope above it or a solution relying on it is never considered at all.
- **Ideals:**
  - **[Each solution considered on its own records](../../critical_thinking/SPECS.md#hideal-each-solution-considered-on-its-own-records):** Every relevant solution, every scope above it that the change affects and every solution relying on it gets its own consideration, reading its own records first.
- **Uses:** [Send model calls through one path](../../../world/SPECS.md#send-model-calls-through-one-path)
- **Used by:** [Carry an ask to a person and the answer back](../../../consciousness/asks_and_answers/README.md), [Specify what work settles](../../critical_thinking/what_work_settles/README.md), [Prepare information for the Mind](../../SPECS.md#prepare-information-for-the-mind)
- **Entry call:** `hubofhubs.run("find-relevant-solutions", ...)`
- **Selected implementation:** **[Records Index](SPECS.md#find-relevant-solutionsrecords_index):** The esoi library's classifier over the consumer's specification index (lexical hits plus the records each hit links to), each solution with its chain of parents and its dependents from the records' own edges.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-find-relevant-solutions):** Per arm, cases passed (every gold solution named and at least a quarter of the named ones gold) out of cases run, with mean recall and mean precision, on the hub's relevance cases (evaluation/relevant_solutions: mined from the hub's history and hand-labelled requests). Cannot see: A commit subject is shorter and more technical than a request; a commit that touched a file for an unrelated reason labels a solution that did not need consideration.
  - **Formula:** [(measurement-harness, 0.25), (reference-set-check, 0.25), (resource-metering, 0.25), (when-metrics-are-run, 0.25)]
  - **Measured by:**
    - **[measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[reference-set-check](../../../self/integrity/measuring_methods/SPECS.md#reference-set-check)**
    - **[resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)**
    - **[when-metrics-are-run](../../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)**
- Implemented by: [`hubofhubs/intelligence/subconscious/relevant_solutions/__init__.py`](__init__.py), [`hubofhubs/intelligence/subconscious/relevant_solutions/gate.py`](gate.py), [`hubofhubs/intelligence/subconscious/relevant_solutions/interface.py`](interface.py), [`hubofhubs/intelligence/subconscious/relevant_solutions/network.py`](network.py), [`hubofhubs/intelligence/subconscious/relevant_solutions/records_index.py`](records_index.py), [`hubofhubs/intelligence/subconscious/relevant_solutions/records_then_model.py`](records_then_model.py), [`hubofhubs/intelligence/subconscious/relevant_solutions/tests/test_relevant_solutions.py`](tests/test_relevant_solutions.py), [`hubofhubs/intelligence/__init__.py`](../../__init__.py) and 430 more

### Top implementations of Find relevant solutions

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Records Index (`records_index`) | score 0.77 (49 of 62 cases) | free | selected |
| 2 | Records Index, Then a Cheap Model (`records_then_model`) | score not known (51 of 62 cases) | free |  |

How sure: no verdict between records_then_model and records_index: of records_then_model, the score isn't known: an earlier version worked it out on the averages of the run, [balance.relevant_solutions] counts each case, and what is kept of its cases doesn't give that score. Next: `esoi run relevant_solutions --impl records_then_model --record`.

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-find-relevant-solutions)**. Per arm, cases passed (every gold solution named and at least a quarter of the named ones gold) out of cases run, with mean recall and mean precision, on the hub's relevance cases (evaluation/relevant_solutions: mined from the hub's history and hand-labelled requests).
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Records Index](SPECS.md#find-relevant-solutionsrecords_index)** | `find-relevant-solutions:records_index` | The esoi library's classifier over the consumer's specification index (lexical hits plus the records each hit links to), each solution with its chain of parents and its dependents from the records' own edges. | [`records_index.py`](records_index.py) | selected | none |
| **[Records Index, Then a Cheap Model](SPECS.md#find-relevant-solutionsrecords_then_model)** | `find-relevant-solutions:records_then_model` | The library's lexical arm gives three times as many candidate solutions as asked for, and one cheap model call through Model Plumbing picks among them from each candidate's name and purpose; each pick then gets its chain of parents and its dependents. | [`records_then_model.py`](records_then_model.py) |  | [Send model calls through one path](../../../world/SPECS.md#send-model-calls-through-one-path) |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-find-relevant-solutions):** Per arm, cases passed (every gold solution named and at least a quarter of the named ones gold) out of cases run, with mean recall and mean precision, on the hub's relevance cases (evaluation/relevant_solutions: mined from the hub's history and hand-labelled requests). Cannot see: A commit subject is shorter and more technical than a request; a commit that touched a file for an unrelated reason labels a solution that did not need consideration. (leader `records_index`, 49 of 62 cases)

## Where to go next

- Up: [hubofhubs](../../../README.md)
- Intent: [The Subconscious](../README.md)
- Repository: [top README](../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
