# Specify what work settles

**Purpose:** Let people say a thing once, and let whoever works next start from everything the work has already taught.

Breadcrumb: [Top](../../../../esoi/README.md) > [Intelligence](../../README.md) > [Critical Thinking](../README.md) > Specify what work settles

Part of [Critical Thinking](../README.md)

## [Specify what work settles](README.md) ([`specify-what-work-settles`](SPECS.md#specify-what-work-settles))

**Approach:** Before any work, read what is specified that bears on it; after it, write into the specifications what was settled beyond the request, each thing resting on words that were said.

**Application question:** Where do the specifications of this work live?

**Out of scope:** Facts about a person that belong to no piece of work, the record of what was said, and choosing between ways to do the work.

- **Problems:**
  - **[Settled things are said again](../SPECS.md#hprob-settled-things-are-said-again):** A person tells an AI how they want something, why they do it or what they ruled out, and the next session knows none of it, so they say it again or get the old mistake back.
  - **[Work starts without its priorities](../SPECS.md#hprob-work-starts-without-its-priorities):** The next session can't tell what success is, what comes first or what was already found out, so it does the task as it is worded and misses what matters.
- **Ideals:**
  - **[Settled understanding that lasts](../SPECS.md#hideal-said-once-and-held):** What a person has settled once is part of the work from then on, whoever works on it.
- **Uses:** [Send model calls through one path](../../../world/SPECS.md#send-model-calls-through-one-path), [Apply changes to ESOI specifications](../esoi_application/README.md), [Brief a worker session](../../../world/model_plumbing/solution_prompts/README.md), [Find relevant solutions](../../subconscious/relevant_solutions/README.md)
- **Used by:** [Think critically about a request](../../SPECS.md#think-critically-about-a-request)
- **Entry call:** `hubofhubs.run("specify-what-work-settles", ...)`
- **Selected implementation:** **[One Reading, Then the Writer](SPECS.md#specify-what-work-settlesone_reading_then_the_writer):** Before the work, no model is called: everything specified is shown while it is short, and otherwise the solutions that ESOI's search finds for the request, whole with their priorities and what success is, then what is known of them and what is newest, and of every further solution its next open milestone, so that what comes first is told also when the request doesn't mention it. After it, one call to a small model names what should hold, with the words each thing rests on; code checks the words and the places and writes through Apply changes to ESOI specifications, and gives back, at most twice, what it refused and what a plan still lacks, with why. A whole plan is read by a middle model instead, since its many texts have to agree with each other. At the front door the reading runs beside the reply.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-specify-what-work-settles):** Ensures that ESOI is applied in real work without being asked for: what deserves to last is specified well and in its place, what is specified guides later work, and nothing else is kept.
  - **Formula:** [(measurement-harness, 0.3333), (labelled-answer-check, 0.3333), (when-metrics-are-run, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[labelled-answer-check](../../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)**
    - **[when-metrics-are-run](../../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)**
- Implemented by: [`hubofhubs/intelligence/critical_thinking/what_work_settles/__init__.py`](__init__.py), [`hubofhubs/intelligence/critical_thinking/what_work_settles/around_work.py`](around_work.py), [`hubofhubs/intelligence/critical_thinking/what_work_settles/interface.py`](interface.py), [`hubofhubs/intelligence/critical_thinking/what_work_settles/settle.py`](settle.py), [`hubofhubs/intelligence/critical_thinking/what_work_settles/tests/__init__.py`](tests/__init__.py), [`hubofhubs/intelligence/critical_thinking/what_work_settles/tests/test_what_work_settles.py`](tests/test_what_work_settles.py), [`hubofhubs/intelligence/critical_thinking/what_work_settles/view.py`](view.py), [`hubofhubs/intelligence/__init__.py`](../../__init__.py) and 417 more

### Top implementations of Specify what work settles

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | One Reading, Then the Writer (`one_reading_then_the_writer`) | score 0.87 (26 of 30 cases), may not be adopted | $0.0092 | selected |

`one_reading_then_the_writer` may not be adopted, whatever its result: its pass rate is below the stage's minimum of 0.9. It is in use all the same.

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-specify-what-work-settles)**. Ensures that ESOI is applied in real work without being asked for: what deserves to last is specified well and in its place, what is specified guides later work, and nothing else is kept.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[One Reading, Then the Writer](SPECS.md#specify-what-work-settlesone_reading_then_the_writer)** | `specify-what-work-settles:one_reading_then_the_writer` | Before the work, no model is called: everything specified is shown while it is short, and otherwise the solutions that ESOI's search finds for the request, whole with their priorities and what success is, then what is known of them and what is newest, and of every further solution its next open milestone, so that what comes first is told also when the request doesn't mention it. After it, one call to a small model names what should hold, with the words each thing rests on; code checks the words and the places and writes through Apply changes to ESOI specifications, and gives back, at most twice, what it refused and what a plan still lacks, with why. A whole plan is read by a middle model instead, since its many texts have to agree with each other. At the front door the reading runs beside the reply. | [`settle.py`](settle.py) | selected | [Send model calls through one path](../../../world/SPECS.md#send-model-calls-through-one-path), [Apply changes to ESOI specifications](../esoi_application/README.md), [Brief a worker session](../../../world/model_plumbing/solution_prompts/README.md), [Find relevant solutions](../../subconscious/relevant_solutions/README.md) |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-specify-what-work-settles):** Ensures that ESOI is applied in real work without being asked for: what deserves to last is specified well and in its place, what is specified guides later work, and nothing else is kept. (leader `one_reading_then_the_writer`, 26 of 30 cases)

## Where to go next

- Up: [hubofhubs](../../../README.md)
- Intent: [Critical Thinking](../README.md)
- Repository: [top README](../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
