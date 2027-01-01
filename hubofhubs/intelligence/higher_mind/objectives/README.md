# Track live objectives

**Purpose:** Let the AI keep working toward a goal over many requests and know which objective a request serves.

Breadcrumb: [Top](../../../../esoi/README.md) > [Intelligence](../../README.md) > [The Higher Mind](../README.md) > Track live objectives

Part of [The Higher Mind](../README.md)

## [Track live objectives](README.md) ([`track-live-objectives`](SPECS.md#track-live-objectives))

**Approach:** Read each objective's done-standard (its criteria), roll progress up from goals to their parents, and place a request under the live objective whose own words it shares most.

**Out of scope:** Turning a request into a metric (Metric Translation does that) nudging the Planner (Guidance does that) and deciding which milestones matter most to the person (Prioritization does that).

- **Problems:**
  - **[Long view lost between requests](../SPECS.md#hprob-long-view-lost-between-requests):** In many assistants each request starts mostly fresh: what happened before, what stays true and what the AI is working toward are kept only as far as the chat history or a few saved notes reach.
- **Ideals:**
  - **[The long view is kept](../../SPECS.md#hideal-the-long-view-is-kept):** What happened, what stays true and what the AI is working toward survive from one request to the next.
- **Used by:** [Keep working toward what matters beyond the request](../../SPECS.md#keep-working-toward-what-matters-beyond-the-request)
- **Entry call:** `hubofhubs.run("track-live-objectives", '')`
- **Selected implementation:** **[Rolled-Up Hierarchy and Word Placement](SPECS.md#track-live-objectivesrolled_up):** Reads the recorded objectives as a hierarchy: an objective's progress is the share of its units met, its units being its own criteria and its children (each counting its own progress), so a goal rolls up to its parent; it is met only when every unit is, and one with no criteria and no children is met only when it says so. A request is placed under the live (not met) objective whose title and criteria share the most meaningful words with it, the deeper one on a tie, and the answer carries the path from the top.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-track-live-objectives):** Rule cases written with invented neutral objectives (a garden, a house move, a study plan, a trip), every case tagged origin rule and naming the rule it exercises (evaluation/live_objectives/build_cases.py): a goal rolls up to its parent, an objective is met only when every unit is, and a request goes under the live objective it serves with its path from the top. One number: the share of cases whose whole answer equals the reviewed one, balanced with cost and time by [balance.live_objectives], weights and budgets fixed before any arm was scored. Cannot see: Twenty invented cases from the stated rules, none from a recording of real use, so they show that the rules hold and not how often real requests are phrased in other words; a model or retrieval arm for placement is specified and not built.
  - **Formula:** [(measurement-harness, 0.3333), (scripted-check, 0.3333), (resource-metering, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)**
- Implemented by: [`hubofhubs/intelligence/higher_mind/objectives/__init__.py`](__init__.py), [`hubofhubs/intelligence/higher_mind/objectives/hierarchy.py`](hierarchy.py), [`hubofhubs/intelligence/higher_mind/objectives/interface.py`](interface.py), [`hubofhubs/intelligence/higher_mind/objectives/next_milestone.py`](next_milestone.py), [`hubofhubs/intelligence/higher_mind/objectives/tests/test_next_milestone.py`](tests/test_next_milestone.py), [`hubofhubs/intelligence/higher_mind/objectives/tests/test_objectives.py`](tests/test_objectives.py), [`hubofhubs/intelligence/__init__.py`](../../__init__.py), [`hubofhubs/intelligence/critical_thinking/__init__.py`](../../critical_thinking/__init__.py) and 430 more

### Top implementations of Track live objectives

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Rolled-Up Hierarchy and Word Placement (`rolled_up`) | score 1.00 (20 of 20 cases) | free | selected |
| 2 | Flat List (`flat_list`) | score 0.58 (8 of 20 cases) | free |  |

How sure: the lead of `rolled_up` is large enough to expect it on other cases like these.

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-track-live-objectives)**. Rule cases written with invented neutral objectives (a garden, a house move, a study plan, a trip), every case tagged origin rule and naming the rule it exercises (evaluation/live_objectives/build_cases.py): a goal rolls up to its parent, an objective is met only when every unit is, and a request goes under the live objective it serves with its path from the top.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Rolled-Up Hierarchy and Word Placement](SPECS.md#track-live-objectivesrolled_up)** | `track-live-objectives:rolled_up` | Reads the recorded objectives as a hierarchy: an objective's progress is the share of its units met, its units being its own criteria and its children (each counting its own progress), so a goal rolls up to its parent; it is met only when every unit is, and one with no criteria and no children is met only when it says so. A request is placed under the live (not met) objective whose title and criteria share the most meaningful words with it, the deeper one on a tie, and the answer carries the path from the top. | [`hierarchy.py`](hierarchy.py) | selected | none |
| **[Flat List](SPECS.md#track-live-objectivesflat_list)** | `track-live-objectives:flat_list` | Returns the objectives as listed with no roll-up (state and progress from each one's own criteria only) and places a request only under the first top-level objective that shares a word. | [`hierarchy.py`](hierarchy.py) |  | none |
| **[Next Unmet Milestone](SPECS.md#track-live-objectivesnext_milestone)** | `track-live-objectives:next_milestone` | Reads the chain from the next unmet milestone of the containing solution down through its sub-intents, each with its latest work and latest artifacts, and gives it as the objectives a run starts from. | [`next_milestone.py`](next_milestone.py) |  | none |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-track-live-objectives):** Rule cases written with invented neutral objectives (a garden, a house move, a study plan, a trip), every case tagged origin rule and naming the rule it exercises (evaluation/live_objectives/build_cases.py): a goal rolls up to its parent, an objective is met only when every unit is, and a request goes under the live objective it serves with its path from the top. One number: the share of cases whose whole answer equals the reviewed one, balanced with cost and time by [balance.live_objectives], weights and budgets fixed before any arm was scored. Cannot see: Twenty invented cases from the stated rules, none from a recording of real use, so they show that the rules hold and not how often real requests are phrased in other words; a model or retrieval arm for placement is specified and not built. (leader `rolled_up`, 20 of 20 cases)

## Where to go next

- Up: [hubofhubs](../../../README.md)
- Intent: [The Higher Mind](../README.md)
- Repository: [top README](../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
