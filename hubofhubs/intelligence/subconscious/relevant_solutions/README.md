# Find relevant solutions

**Purpose:** Find, for any request, every solution of the consumer's records that deserves its own consideration, so none is skipped.

Breadcrumb: [Top](../../../../esoi/README.md) > [Intelligence](../../README.md) > [The Subconscious](../README.md) > Find relevant solutions

Part of [The Subconscious](../README.md)

## [Find relevant solutions](README.md) ([`find-relevant-solutions`](SPECS.md#find-relevant-solutions))

**Approach:** Rank the records the request matches in the records' own specification index, carry each match to the solution it belongs to or links to, and add each solution's chain of parents and its dependents.

**Application question:** What are you asking about, and where are your specification records?

**Out of scope:** Forming each solution's prompt and picking its knowledge (the Subconscious composition does that with Cards From Files and Context Retriever), judging the request against a solution (Solution Passes does that) and ranking cards for an answer (Context Retriever does that).

- **Problems:**
  - **[Context too broad or missing](../SPECS.md#hprob-context-too-broad-or-missing):** A task is shown too much of a codebase, the wrong part of it, or context it never needed, so the model pays for noise or misses the file that matters.
  - **[Solution skipped or judged broadly](../../critical_thinking/SPECS.md#hprob-solution-skipped-or-judged-broadly):** Work that touches several solutions is judged in one broad pass from general knowledge, or a relevant solution, a scope above it or a solution relying on it is never considered at all.
- **Ideals:**
  - **[Each solution considered on its own records](../../critical_thinking/SPECS.md#hideal-each-solution-considered-on-its-own-records):** Every relevant solution, every scope above it that the change affects and every solution relying on it gets its own consideration, reading its own records first.
- **Uses:** [Send model calls through one path](../../../world/SPECS.md#send-model-calls-through-one-path)
- **Used by:** [Prepare information for the Mind](../../SPECS.md#prepare-information-for-the-mind)
- **Entry call:** `hubofhubs.run("find-relevant-solutions", ...)`
- **Selected implementation:** **[Records Index](SPECS.md#find-relevant-solutionsrecords_index):** The esoi library's classifier over the consumer's specification index (lexical hits plus the records each hit links to), each solution with its chain of parents and its dependents from the records' own edges.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-find-relevant-solutions):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.25), (reference-set-check, 0.25), (resource-metering, 0.25), (when-metrics-are-run, 0.25)]
  - **Measured by:**
    - **[measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[reference-set-check](../../../self/integrity/measuring_methods/SPECS.md#reference-set-check)**
    - **[resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)**
    - **[when-metrics-are-run](../../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)**
- Implemented by: [`hubofhubs/intelligence/__init__.py`](../../__init__.py), [`hubofhubs/intelligence/critical_thinking/__init__.py`](../../critical_thinking/__init__.py), [`hubofhubs/intelligence/critical_thinking/approach_choice/__init__.py`](../../critical_thinking/approach_choice/__init__.py), [`hubofhubs/intelligence/critical_thinking/approach_choice/design_choice_scale.csv`](../../critical_thinking/approach_choice/design_choice_scale.csv), [`hubofhubs/intelligence/critical_thinking/approach_choice/forecast_choice.py`](../../critical_thinking/approach_choice/forecast_choice.py), [`hubofhubs/intelligence/critical_thinking/approach_choice/interface.py`](../../critical_thinking/approach_choice/interface.py), [`hubofhubs/intelligence/critical_thinking/approach_choice/tests/test_forecast_choice.py`](../../critical_thinking/approach_choice/tests/test_forecast_choice.py), [`hubofhubs/intelligence/critical_thinking/context_sufficiency/__init__.py`](../../critical_thinking/context_sufficiency/__init__.py) and 374 more

### Top implementations of Find relevant solutions

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Records Index (`records_index`) | score 0.77 (49 of 62 cases) | free | selected |
| 2 | Records Index, Then a Cheap Model (`records_then_model`) | score 0.62 (51 of 62 cases) | free |  |

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-find-relevant-solutions)**. Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Records Index](SPECS.md#find-relevant-solutionsrecords_index)** | `find-relevant-solutions:records_index` | The esoi library's classifier over the consumer's specification index (lexical hits plus the records each hit links to), each solution with its chain of parents and its dependents from the records' own edges. | [`records_index.py`](records_index.py) | selected | none |
| **[Records Index, Then a Cheap Model](SPECS.md#find-relevant-solutionsrecords_then_model)** | `find-relevant-solutions:records_then_model` | The library's lexical arm gives three times as many candidate solutions as asked for, and one cheap model call through Model Plumbing picks among them from each candidate's name and purpose; each pick then gets its chain of parents and its dependents. | [`records_then_model.py`](records_then_model.py) |  | [Send model calls through one path](../../../world/SPECS.md#send-model-calls-through-one-path) |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-find-relevant-solutions):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use. (leader `records_index`, 49 of 62 cases)

## Where to go next

- Up: [hubofhubs](../../../README.md)
- Intent: [The Subconscious](../README.md)
- Repository: [top README](../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
