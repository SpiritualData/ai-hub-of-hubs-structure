# Simulate people for measurement

**Purpose:** Stand in for the people a measurement needs when the real ones cannot be asked.

Breadcrumb: [Top](../../../esoi/README.md) > [Consciousness](../README.md) > Simulate people for measurement

Part of [Consciousness](../README.md)

## [Simulate people for measurement](README.md) ([`simulate-people-for-measurement`](SPECS.md#simulate-people-for-measurement))

**Approach:** Cast each person from the stated population and the real examples given, spread the set across the ways such people differ, and have every person act as a Representative of its own.

**Application question:** How many people do you want to hear from?

**Out of scope:** Replacing a real person's judgement where one is available, estimating how many people want something, comparing groups of people, showing that there is no problem, holding an identity over time once a person is cast, and judging the work a simulated person produces.

- **Problems:**
  - **[Measurements that need people are not run](SPECS.md#hprob-measurement-waits-for-people):** A measurement that needs people (owners who apply a method, delegates who act from a specification, newcomers who read a page) is left unrun because the people cannot be gathered, so whether the work serves people stays unknown.
  - **[Judgement built into each method and product](../../SPECS.md#hprob-judgement-built-into-each-method-and-product):** A method or a product that needs an AI's judgement (a rating against criteria, a person simulated, a correction recognised) builds its own model calls for it, so the same judgement is made differently in each place and improves in none.
- **Ideals:**
  - **[Present people](SPECS.md#hideal-present-people):** A measurement that concerns people is only as true as the people present in it, and people simulated honestly are present enough to learn from before real ones are asked.
  - **[Shared, measured judgement](../../SPECS.md#hideal-shared-measured-judgement):** A judgement is most trustworthy when its question belongs to whoever asks and its answer comes from the best measured way of answering that anyone knows.
- **Uses:** [Send model calls through one path](../../world/SPECS.md#send-model-calls-through-one-path)
- **Used by:** [Align with the people served](../../README.md)
- **Entry call:** `hubofhubs.run("simulate-people-for-measurement", ...)`
- **Selected implementation:** **[Cast Spread over Stated Differences](SPECS.md#simulate-people-for-measurementattribute_grid_cast):** Lays the stated differences of the population out as a grid, gives each person a cell of their own, and has a model write that person's background, intent and way of deciding from the cell and the real examples given.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-simulate-people-for-measurement):** The share of cases passed: a cast spread across the stated differences with no two alike, each person staying in character, and agreement with the real conclusion where one is known. Cannot see: Cannot show agreement where no real conclusion exists. A population described wrongly is simulated faithfully.
  - **Formula:** [(measurement-harness, 0.25), (labelled-answer-check, 0.25), (when-metrics-are-run, 0.25), (resource-metering, 0.25)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[labelled-answer-check](../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)**
    - **[when-metrics-are-run](../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)**
    - **[resource-metering](../../self/integrity/measuring_methods/SPECS.md#resource-metering)**
- Implemented by: [`hubofhubs/consciousness/simulated_people/__init__.py`](__init__.py), [`hubofhubs/consciousness/simulated_people/attribute_grid_cast.py`](attribute_grid_cast.py), [`hubofhubs/consciousness/simulated_people/interface.py`](interface.py), [`hubofhubs/consciousness/simulated_people/tests/test_simulated_people.py`](tests/test_simulated_people.py), [`docs/reference/work-trace-event.schema.json`](../../../docs/reference/work-trace-event.schema.json), [`hubofhubs/consciousness/__init__.py`](../__init__.py), [`hubofhubs/consciousness/ai_session_experience/__init__.py`](../ai_session_experience/__init__.py), [`hubofhubs/consciousness/ai_session_experience/acp_agent/__init__.py`](../ai_session_experience/acp_agent/__init__.py) and 246 more

### Top implementations of Simulate people for measurement

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Cast Spread over Stated Differences (`attribute_grid_cast`) | score 0.99 (20 of 20 cases) | free | selected |

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-simulate-people-for-measurement)**. The share of cases passed: a cast spread across the stated differences with no two alike, each person staying in character, and agreement with the real conclusion where one is known.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Cast Spread over Stated Differences](SPECS.md#simulate-people-for-measurementattribute_grid_cast)** | `simulate-people-for-measurement:attribute_grid_cast` | Lays the stated differences of the population out as a grid, gives each person a cell of their own, and has a model write that person's background, intent and way of deciding from the cell and the real examples given. | [`attribute_grid_cast.py`](attribute_grid_cast.py) | selected | [Send model calls through one path](../../world/SPECS.md#send-model-calls-through-one-path) |
| **[Cast Written in One Pass](SPECS.md#simulate-people-for-measurementfree_cast)** | `simulate-people-for-measurement:free_cast` | One model call writes the whole set of people from the description of the population, asked to make them differ. | no code yet |  | none |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-simulate-people-for-measurement):** The share of cases passed: a cast spread across the stated differences with no two alike, each person staying in character, and agreement with the real conclusion where one is known. Cannot see: Cannot show agreement where no real conclusion exists. A population described wrongly is simulated faithfully. (leader `attribute_grid_cast`, 20 of 20 cases)

## Problems

- **[Measurements that need people are not run](SPECS.md#hprob-measurement-waits-for-people):** A measurement that needs people (owners who apply a method, delegates who act from a specification, newcomers who read a page) is left unrun because the people cannot be gathered, so whether the work serves people stays unknown.

## Ideals

- **[Present people](SPECS.md#hideal-present-people):** A measurement that concerns people is only as true as the people present in it, and people simulated honestly are present enough to learn from before real ones are asked.

## Where to go next

- Up: [hubofhubs](../../README.md)
- Intent: [Consciousness](../README.md)
- Repository: [top README](../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
