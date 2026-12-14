# The long view across requests

**Vision statement:** The AI keeps a long view that spans requests: what it remembers, the objectives it is serving, and an infrequent longer-term nudge for the Planner.

Breadcrumb: [Top](../../../esoi/README.md) > [How the AI processes information](../README.md) > The long view across requests

This sub-intent is an implementation of the solution `higher-mind` of its parent intent [`intelligence`](../README.md). Opportunities: Retention and recall over what the system stores, the live hierarchy of intents and goals, and the nudge each improve on their own measure, so a request is planned in the light of what came before.

## How the solutions fit together

Higher Mind is the long view across requests. Objectives keeps the live hierarchy of intents and goals and their state, as the solution milestones of the person's intents. Which of those matter most to the person is read from Prioritization, so the order of the goals is known to the rest of the system. Long-Term Memory keeps what is remembered and says what bears on a request. Guidance gives an infrequent, longer-term nudge to the planning of a request, and the quality criteria that belong to the context.

## One level below

This intent is implemented by the sub-intents and solutions below it; each shows whether it goes deeper.

- [Guidance](guidance/README.md) (solution with implementations): Keep the Planner pointed at the longer-term outcome without taking over the request.
- [Long-Term Memory](long_term_memory/README.md) (solution with implementations): Let the AI keep and recall what happened across requests for each subject it serves, a person or a representative, showing each asker only what they may see.
- [Objectives](objectives/README.md) (solution with implementations): Let the AI keep working toward a goal over many requests and know which objective a request serves.

## Solutions at a glance

| Solution | Handle | Entry call | Selected implementation | Metric |
|---|---|---|---|---|
| Guidance: Decide first whether this is a moment for the answer alone (urgent, upset, asked to stop, unrelated to the objectives, raised lately); otherwise name the next target of the focused or most related objective with where it stands now, in one sentence made only of what the objective holds, and carry the quality criteria the objective states. | `guidance` | `hubofhubs.run("guidance", ...)` | Rule gate (`rule_gate`) | A nudge that helps the Planner |
| Long-Term Memory: Keep dated records of what happened and recall them by relevance and recency. | `long-term-memory` | `hubofhubs.run("long-term-memory", {'query': 'rust release', 'person': ''})` | File recall (`file_recall`) | A later request uses what an earlier one learned |
| Objectives: Read each objective's done-standard (its criteria), roll progress up from goals to their parents, and place a request under the live objective whose own words it shares most. | `live-objectives` | `hubofhubs.run("live-objectives", '')` | Rolled-up hierarchy and word placement (`rolled_up`) | An objective persists until it is met |

## Problems and ideals

**Problems**

- Long view lost between requests (`hprob-long-view-lost-between-requests`): In many assistants each request starts mostly fresh: what happened before, what stays true and what the AI is working toward are kept only as far as the chat history or a few saved notes reach.

## Metrics and their leaders

- A nudge that helps the Planner (`metric-planner-guidance`): A nudge is infrequent and moves the Planner toward the longer-term outcome.: leader `rule_gate`, 24 of 24 cases
- A later request uses what an earlier one learned (`metric-long-term-memory`): A later request can use what an earlier one learned.: leader `file_recall`, 24 of 25 cases
- An objective persists until it is met (`metric-live-objectives`): An objective persists and progress is checked against its done-standard.: leader `rolled_up`, 20 of 20 cases

## Where to go next

- Parent intent: [How the AI processes information](../README.md)
- Repository: [top README](../../../README.md)
- Specifications beside the code: [hubofhubs/intelligence/higher_mind/guidance](guidance/README.md), [hubofhubs/intelligence/higher_mind/long_term_memory](long_term_memory/README.md), [hubofhubs/intelligence/higher_mind/objectives](objectives/README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)
- Specifications: [intent.csv](intent.csv), [problems.csv](problems.csv), [ideals.csv](ideals.csv)
- This intent's solutions, problems and ideals are kept in the folders beside the code listed above; `esoi specs where ID` names the file of any specification

---

## The full specifications

### Problems

- Long view lost between requests (`hprob-long-view-lost-between-requests`): In many assistants each request starts mostly fresh: what happened before, what stays true and what the AI is working toward are kept only as far as the chat history or a few saved notes reach.

### Solutions

| Solution | Handle | Selected | Metric |
|---|---|---|---|
| Guidance: Decide first whether this is a moment for the answer alone (urgent, upset, asked to stop, unrelated to the objectives, raised lately); otherwise name the next target of the focused or most related objective with where it stands now, in one sentence made only of what the objective holds, and carry the quality criteria the objective states. | `guidance` | Rule gate (`rule_gate`) | A nudge that helps the Planner |
| Long-Term Memory: Keep dated records of what happened and recall them by relevance and recency. | `long-term-memory` | File recall (`file_recall`) | A later request uses what an earlier one learned |
| Objectives: Read each objective's done-standard (its criteria), roll progress up from goals to their parents, and place a request under the live objective whose own words it shares most. | `live-objectives` | Rolled-up hierarchy and word placement (`rolled_up`) | An objective persists until it is met |

### Implementations

| Implementation | Handle | Where | Sub-intent |
|---|---|---|---|
| Rule gate | `guidance:rule_gate` | [hubofhubs/intelligence/higher_mind/guidance/nudging.py](guidance/nudging.py) |  |
| Overlap only | `guidance:overlap_only` | [hubofhubs/intelligence/higher_mind/guidance/nudging.py](guidance/nudging.py) |  |
| Always nudge | `guidance:always_nudge` | [hubofhubs/intelligence/higher_mind/guidance/nudging.py](guidance/nudging.py) |  |
| File recall | `long-term-memory:file_recall` | [hubofhubs/intelligence/higher_mind/long_term_memory/recall.py](long_term_memory/recall.py) |  |
| Card Store recall | `long-term-memory:card_store_recall` | [hubofhubs/intelligence/higher_mind/long_term_memory/recall.py](long_term_memory/recall.py) |  |
| Recent window | `long-term-memory:recent_window` | [hubofhubs/intelligence/higher_mind/long_term_memory/recall.py](long_term_memory/recall.py) |  |
| Rolled-up hierarchy and word placement | `live-objectives:rolled_up` | [hubofhubs/intelligence/higher_mind/objectives/hierarchy.py](objectives/hierarchy.py) |  |
| Flat list | `live-objectives:flat_list` | [hubofhubs/intelligence/higher_mind/objectives/hierarchy.py](objectives/hierarchy.py) |  |
| Next unmet milestone | `live-objectives:next_milestone` | [hubofhubs/intelligence/higher_mind/objectives/next_milestone.py](objectives/next_milestone.py) |  |

### Metrics

- A nudge that helps the Planner (`metric-planner-guidance`): A nudge is infrequent and moves the Planner toward the longer-term outcome.; `esoi run guidance --impl rule_gate; esoi run guidance --impl overlap_only; esoi run guidance --impl always_nudge`
- A later request uses what an earlier one learned (`metric-long-term-memory`): A later request can use what an earlier one learned.; `esoi run long_term_memory --impl file_recall; esoi run long_term_memory --impl card_store_recall; esoi run long_term_memory --impl recent_window`
- An objective persists until it is met (`metric-live-objectives`): An objective persists and progress is checked against its done-standard.; `esoi run live_objectives --impl rolled_up; esoi run live_objectives --impl flat_list`


*Generated from the CSV files beside this page by `esoi readmes`. Edit the CSV files, not this page.*
