# Write the response

**Purpose:** Write what the Mind outputs for its reader.

Breadcrumb: [Top](../../../../esoi/README.md) > [How the AI Processes Information](../../README.md) > [What the Mind Sees and Does for One Request](../README.md) > Write the response

Part of [What the Mind Sees and Does for One Request](../README.md)

## [Write the response](README.md) (`response-writer`)

**Approach:** Write the reply from the results of the delegated pieces to the profile's criteria, saying plainly what a step could not do, and nothing a result did not hold.

**Application question:** Who will read the answer, and how should it sound to them?

**Out of scope:** Judging the response against the quality profile (Response Quality does that) and deciding what to say (the Planner and workers do that).

- **Problems:**
  - **[One prompt carries every instruction](../SPECS.md#hprob-one-prompt-carries-every-instruction):** As standing instructions and corrections pile up, they are often all added to every task's prompt, so cost grows and quality can fall.
- **Ideals:**
  - **[Only the instructions a task needs](../SPECS.md#hideal-only-the-instructions-a-task-needs):** Each task is given the instructions that bear on it and no others, so quality holds and cost stays low as the system learns more.
- **Uses:** [Send model calls through one path](../../../world/SPECS.md#model-plumbing)
- **Used by:** [Plan and respond to a request](../../SPECS.md#the-mind)
- **Entry call:** `hubofhubs.run("response-writer", {'results': [], 'profile': None})`
- **Selected implementation:** **[Cited Results](SPECS.md#response-writercited_results):** Writes the results in order, one paragraph each, then the sources by title and link, and says plainly when a piece was refused or failed.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-write-the-response):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.5), (scripted-check, 0.5)]
  - **Measured by:**
    - **[measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
- Implemented by: [`hubofhubs/intelligence/__init__.py`](../../__init__.py), [`hubofhubs/intelligence/critical_thinking/__init__.py`](../../critical_thinking/__init__.py), [`hubofhubs/intelligence/critical_thinking/context_sufficiency/__init__.py`](../../critical_thinking/context_sufficiency/__init__.py), [`hubofhubs/intelligence/critical_thinking/context_sufficiency/interface.py`](../../critical_thinking/context_sufficiency/interface.py), [`hubofhubs/intelligence/critical_thinking/context_sufficiency/judge.py`](../../critical_thinking/context_sufficiency/judge.py), [`hubofhubs/intelligence/critical_thinking/context_sufficiency/tests/test_judge.py`](../../critical_thinking/context_sufficiency/tests/test_judge.py), [`hubofhubs/intelligence/critical_thinking/decision_check/__init__.py`](../../critical_thinking/decision_check/__init__.py), [`hubofhubs/intelligence/critical_thinking/decision_check/agreement.py`](../../critical_thinking/decision_check/agreement.py) and 340 more

### Top implementations of Write the response

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Cited Results (`cited_results`) | 100% (44 of 44 cases) | free | selected |

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-write-the-response)**. Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Cited Results](SPECS.md#response-writercited_results)** | `response-writer:cited_results` | Writes the results in order, one paragraph each, then the sources by title and link, and says plainly when a piece was refused or failed. | [`writer.py`](writer.py) | selected | none |
| **[Model Synthesis](SPECS.md#response-writermodel_synthesis)** | `response-writer:model_synthesis` | One model call writes the reply from the results under the profile's criteria. | [`writer.py`](writer.py) |  | [Send model calls through one path](../../../world/SPECS.md#model-plumbing) |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-write-the-response):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use. (leader `cited_results`, 44 of 44 cases)

## Where to go next

- Up: [hubofhubs](../../../README.md)
- Intent: [What the Mind Sees and Does for One Request](../README.md)
- Repository: [top README](../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
