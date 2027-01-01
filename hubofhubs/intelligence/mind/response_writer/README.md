# Write the response

**Purpose:** Write what the Mind outputs for its reader.

Breadcrumb: [Top](../../../../esoi/README.md) > [Intelligence](../../README.md) > [The Mind](../README.md) > Write the response

Part of [The Mind](../README.md)

## [Write the response](README.md) ([`write-the-response`](SPECS.md#write-the-response))

**Approach:** Write the reply from the results of the delegated pieces to the profile's criteria, saying plainly what a step could not do, and nothing a result did not hold.

**Out of scope:** Judging the response against the quality profile (Response Quality does that) and deciding what to say (the Planner and workers do that).

- **Problems:**
  - **[One prompt carries every instruction](../SPECS.md#hprob-one-prompt-carries-every-instruction):** As standing instructions and corrections pile up, they are often all added to every task's prompt, so cost grows and quality can fall.
- **Ideals:**
  - **[Only the instructions a task needs](../SPECS.md#hideal-only-the-instructions-a-task-needs):** Each task is given the instructions that bear on it and no others, so quality holds and cost stays low as the system learns more.
- **Uses:** [Send model calls through one path](../../../world/SPECS.md#send-model-calls-through-one-path)
- **Used by:** [Plan and respond to a request](../../SPECS.md#plan-and-respond-to-a-request)
- **Entry call:** `hubofhubs.run("write-the-response", {'results': [], 'profile': None})`
- **Selected implementation:** **[Cited Results](SPECS.md#write-the-responsecited_results):** Writes the results in order, one paragraph each, then the sources by title and link, and says plainly when a piece was refused or failed.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-write-the-response):** Forty-four cases (evaluation/response_writing/build_cases.py): forty questions with their gold answer and gold links from the search-the-web set, and four pieces that were refused or failed. One number: the share of cases passed. The model-backed arm costs a call per case and has no run yet. Cannot see: Faithfulness and completeness of the words, not tone or concision, which the quality profile names and no case measures yet.
  - **Formula:** [(measurement-harness, 0.5), (scripted-check, 0.5)]
  - **Measured by:**
    - **[measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
- Implemented by: [`hubofhubs/intelligence/mind/response_writer/__init__.py`](__init__.py), [`hubofhubs/intelligence/mind/response_writer/interface.py`](interface.py), [`hubofhubs/intelligence/mind/response_writer/writer.py`](writer.py), [`hubofhubs/intelligence/__init__.py`](../../__init__.py), [`hubofhubs/intelligence/critical_thinking/__init__.py`](../../critical_thinking/__init__.py), [`hubofhubs/intelligence/critical_thinking/approach_choice/__init__.py`](../../critical_thinking/approach_choice/__init__.py), [`hubofhubs/intelligence/critical_thinking/approach_choice/design_choice_scale.csv`](../../critical_thinking/approach_choice/design_choice_scale.csv), [`hubofhubs/intelligence/critical_thinking/approach_choice/forecast_choice.py`](../../critical_thinking/approach_choice/forecast_choice.py) and 430 more

### Top implementations of Write the response

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Cited Results (`cited_results`) | 94% (83 of 88 in 2 runs of 44 cases) | free | selected |

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-write-the-response)**. Forty-four cases (evaluation/response_writing/build_cases.py): forty questions with their gold answer and gold links from the search-the-web set, and four pieces that were refused or failed.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Cited Results](SPECS.md#write-the-responsecited_results)** | `write-the-response:cited_results` | Writes the results in order, one paragraph each, then the sources by title and link, and says plainly when a piece was refused or failed. | [`writer.py`](writer.py) | selected | none |
| **[Model Synthesis](SPECS.md#write-the-responsemodel_synthesis)** | `write-the-response:model_synthesis` | One model call writes the reply from the results under the profile's criteria. | [`writer.py`](writer.py) |  | [Send model calls through one path](../../../world/SPECS.md#send-model-calls-through-one-path) |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-write-the-response):** Forty-four cases (evaluation/response_writing/build_cases.py): forty questions with their gold answer and gold links from the search-the-web set, and four pieces that were refused or failed. One number: the share of cases passed. The model-backed arm costs a call per case and has no run yet. Cannot see: Faithfulness and completeness of the words, not tone or concision, which the quality profile names and no case measures yet. (leader `cited_results`, 44 of 44 cases)

## Where to go next

- Up: [hubofhubs](../../../README.md)
- Intent: [The Mind](../README.md)
- Repository: [top README](../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
