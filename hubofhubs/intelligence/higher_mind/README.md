# The Higher Mind

**Vision statement:** The AI keeps a long view that spans requests: what it remembers, the objectives it is serving, and an infrequent longer-term nudge for the Planner.

Breadcrumb: [Top](../../../esoi/README.md) > [Intelligence](../README.md) > The Higher Mind

This sub-intent is an implementation of the solution `keep-working-toward-what-matters-beyond-the-request` of its parent intent [`intelligence`](../README.md).

**Opportunities:** Retention and recall over what the system stores, the live hierarchy of intents and goals, and the nudge each improve on their own measure, so a request is planned in the light of what came before.

**Description:** The long view across requests. Reads the objectives, the memory and the guidance for a request and reports every step.

**Advantages:** One view of the long view.

**Disadvantages:** No part has an arm yet.

**Artifacts:** [hubofhubs/intelligence/higher_mind/flow.py](flow.py)

## How the solutions fit together

Higher Mind is the long view across requests. Objectives keeps the live hierarchy of intents and goals and their state, as the solution milestones of the person's intents. Which of those matter most to the person is read from Prioritization, so the order of the goals is known to the rest of the system. Long-Term Memory keeps what is remembered and says what bears on a request. Guidance gives an infrequent, longer-term nudge to the planning of a request, and the quality criteria that belong to the context.

## Code view

Each solution as a function call: inputs by position, parameters by name, outputs on the left.

```python
no_nudge, nudge, nudged_objective, quality_criteria = guide_toward_longer_term_outcomes(request, objectives)
recalled_items = remember_across_requests(query, subject, turn_scope, affinity_tags, item_to_retain, scope_tags, recall_limit=recall_limit, time=time)
hierarchy, served_objective = track_live_objectives(person, objectives, request)
```

## Problems and ideals

**Problems**

- **[Long view lost between requests](SPECS.md#hprob-long-view-lost-between-requests):** In many assistants each request starts mostly fresh: what happened before, what stays true and what the AI is working toward are kept only as far as the chat history or a few saved notes reach.

## Solutions

### [Guide toward longer-term outcomes](guidance/README.md) ([`guide-toward-longer-term-outcomes`](guidance/SPECS.md#guide-toward-longer-term-outcomes))

**Purpose:** Keep the Planner pointed at the longer-term outcome without taking over the request.

**Approach:** Decide first whether this is a moment for the answer alone (urgent, upset, asked to stop, unrelated to the objectives, raised lately); otherwise name the next target of the focused or most related objective with where it stands now, in one sentence made only of what the objective holds, and carry the quality criteria the objective states.

**Application question:** What longer-term goals should this request be pointed toward, and how close is each?

**Out of scope:** Planning (the Planner does that), a person's own preferences (the Representative carries those) and translating implied priorities (Prioritization does that).

- **Problems:**
  - **[Long view lost between requests](SPECS.md#hprob-long-view-lost-between-requests):** In many assistants each request starts mostly fresh: what happened before, what stays true and what the AI is working toward are kept only as far as the chat history or a few saved notes reach.
- **Ideals:**
  - **[The long view is kept](../SPECS.md#hideal-the-long-view-is-kept):** What happened, what stays true and what the AI is working toward survive from one request to the next.
- **Used by:** [Keep working toward what matters beyond the request](../SPECS.md#keep-working-toward-what-matters-beyond-the-request)
- **Entry call:** `hubofhubs.run("guide-toward-longer-term-outcomes", ...)`
- **Selected implementation:** **[Rule Gate](guidance/SPECS.md#guide-toward-longer-term-outcomesrule_gate):** Holds back when the moment calls for the answer alone (urgent, upset, asked to stop, nothing to do with the objectives, raised lately) and otherwise points at the focused or most related objective with one sentence holding its next target and reading, plus the criteria the objective states.
- **Latest result:** Rule Gate (`rule_gate`), score 1.00 (24 of 24 cases), 2026-11-05
- **Metric:** **[Measure implementations on real cases](guidance/SPECS.md#metric-for-guide-toward-longer-term-outcomes):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.3333), (labelled-answer-check, 0.3333), (resource-metering, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[labelled-answer-check](../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)**
    - **[resource-metering](../../self/integrity/measuring_methods/SPECS.md#resource-metering)**

### [Remember across requests](long_term_memory/README.md) ([`remember-across-requests`](long_term_memory/SPECS.md#remember-across-requests))

**Purpose:** Let the AI keep and recall what happened across requests for each subject it serves, a person or a representative, showing each asker only what they may see.

**Approach:** Keep dated records of what happened and recall them by relevance and recency.

**Application question:** What do you want the AI to remember or recall, and who may see it?

**Out of scope:** Where the data is stored (Internal Context declares that) and finding information for one request (Subconscious does that).

- **Problems:**
  - **[Long view lost between requests](SPECS.md#hprob-long-view-lost-between-requests):** In many assistants each request starts mostly fresh: what happened before, what stays true and what the AI is working toward are kept only as far as the chat history or a few saved notes reach.
  - **[A representative forgets its own past](../../consciousness/SPECS.md#hprob-a-representative-forgets-its-own-past):** An AI representative that works for several people across many projects keeps no history of its own (what it was asked, what it produced, which sources it used, how it was corrected), so each request meets a stranger; and what it does keep can reach an asker who may not see the project it came from.
- **Ideals:**
  - **[The long view is kept](../SPECS.md#hideal-the-long-view-is-kept):** What happened, what stays true and what the AI is working toward survive from one request to the next.
  - **[One continuous representative](../../consciousness/SPECS.md#hideal-a-representative-is-one-continuous-self):** A representative remembers its own work, sources and corrections across requests and askers, and shows each asker only what that asker may see.
- **Uses:** [Store and find cards](../../body/internal_context/card_store/README.md)
- **Used by:** [Keep working toward what matters beyond the request](../SPECS.md#keep-working-toward-what-matters-beyond-the-request)
- **Entry call:** `hubofhubs.run("remember-across-requests", {'query': 'rust release', 'person': ''})`
- **Selected implementation:** **[File Recall](long_term_memory/SPECS.md#remember-across-requestsfile_recall):** One JSON file per person, a retention period after which items are dropped, and recall by the share of the request's keywords an item contains, damped by age with the newer ahead on a tie; an item that shares no keyword is not recalled.
- **Latest result:** File Recall (`file_recall`), score 0.97 (24 of 25 cases), 2026-11-11
- **Metric:** **[Measure implementations on real cases](long_term_memory/SPECS.md#metric-for-remember-across-requests):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.3333), (labelled-answer-check, 0.3333), (resource-metering, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[labelled-answer-check](../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)**
    - **[resource-metering](../../self/integrity/measuring_methods/SPECS.md#resource-metering)**

### [Track live objectives](objectives/README.md) ([`track-live-objectives`](objectives/SPECS.md#track-live-objectives))

**Purpose:** Let the AI keep working toward a goal over many requests and know which objective a request serves.

**Approach:** Read each objective's done-standard (its criteria), roll progress up from goals to their parents, and place a request under the live objective whose own words it shares most.

**Application question:** What are you working toward over many requests, and what shows each step is met?

**Out of scope:** Turning a request into a metric (Metric Translation does that) nudging the Planner (Guidance does that) and deciding which milestones matter most to the person (Prioritization does that).

- **Problems:**
  - **[Long view lost between requests](SPECS.md#hprob-long-view-lost-between-requests):** In many assistants each request starts mostly fresh: what happened before, what stays true and what the AI is working toward are kept only as far as the chat history or a few saved notes reach.
- **Ideals:**
  - **[The long view is kept](../SPECS.md#hideal-the-long-view-is-kept):** What happened, what stays true and what the AI is working toward survive from one request to the next.
- **Used by:** [Keep working toward what matters beyond the request](../SPECS.md#keep-working-toward-what-matters-beyond-the-request)
- **Entry call:** `hubofhubs.run("track-live-objectives", '')`
- **Selected implementation:** **[Rolled-Up Hierarchy and Word Placement](objectives/SPECS.md#track-live-objectivesrolled_up):** Reads the recorded objectives as a hierarchy: an objective's progress is the share of its units met, its units being its own criteria and its children (each counting its own progress), so a goal rolls up to its parent; it is met only when every unit is, and one with no criteria and no children is met only when it says so. A request is placed under the live (not met) objective whose title and criteria share the most meaningful words with it, the deeper one on a tie, and the answer carries the path from the top.
- **Latest result:** Rolled-Up Hierarchy and Word Placement (`rolled_up`), score 1.00 (20 of 20 cases), 2026-11-05
- **Metric:** **[Measure implementations on real cases](objectives/SPECS.md#metric-for-track-live-objectives):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.3333), (scripted-check, 0.3333), (resource-metering, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[resource-metering](../../self/integrity/measuring_methods/SPECS.md#resource-metering)**

## One level below

This intent is implemented by the sub-intents and solutions below it; each shows whether it goes deeper.

- **[Guide toward longer-term outcomes](guidance/README.md)** (solution with implementations): Keep the Planner pointed at the longer-term outcome without taking over the request.
- **[Remember across requests](long_term_memory/README.md)** (solution with implementations): Let the AI keep and recall what happened across requests for each subject it serves, a person or a representative, showing each asker only what they may see.
- **[Track live objectives](objectives/README.md)** (solution with implementations): Let the AI keep working toward a goal over many requests and know which objective a request serves.

## Specification files

- Specifications beside the code: [hubofhubs/intelligence/higher_mind/guidance](guidance/README.md), [hubofhubs/intelligence/higher_mind/long_term_memory](long_term_memory/README.md), [hubofhubs/intelligence/higher_mind/objectives](objectives/README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)
- Specifications: [intent.csv](intent.csv), [problems.csv](problems.csv), [ideals.csv](ideals.csv)
- This intent's solutions, problems and ideals are kept in the folders beside the code listed above; `esoi specs where ID` names the file of any specification

*Generated from the CSV files beside this page by `esoi readmes`. Edit the CSV files, not this page.*
