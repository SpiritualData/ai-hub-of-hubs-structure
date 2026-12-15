# Simulated People

**Purpose:** Stand in for the people a measurement needs when the real ones cannot be asked.

Breadcrumb: [Top](../../../esoi/README.md) > [Adapting to the humans the system works with](../README.md) > Simulated People

Part of [Adapting to the humans the system works with](../README.md)

## Simulated People (`simulated-people`)

- Out of scope: Replacing a real person's judgement where one is available, holding an identity over time once a person is cast, and judging the work a simulated person produces.
- Delegates to: representatives, response-quality
- Entry call: `hubofhubs.run("simulated-people", ...)`
- Selected implementation: Cast spread over stated differences (`attribute_grid_cast`)
- Metric: Simulated people varied, in character and in agreement with real ones
- Implemented by: [`docs/reference/work-trace-event.schema.json`](../../../docs/reference/work-trace-event.schema.json), [`hubofhubs/consciousness/__init__.py`](../__init__.py), [`hubofhubs/consciousness/ai_session_experience/__init__.py`](../ai_session_experience/__init__.py), [`hubofhubs/consciousness/ai_session_experience/acp_agent/__init__.py`](../ai_session_experience/acp_agent/__init__.py), [`hubofhubs/consciousness/ai_session_experience/acp_agent/__main__.py`](../ai_session_experience/acp_agent/__main__.py), [`hubofhubs/consciousness/ai_session_experience/acp_agent/mapping.py`](../ai_session_experience/acp_agent/mapping.py), [`hubofhubs/consciousness/ai_session_experience/acp_agent/server.py`](../ai_session_experience/acp_agent/server.py), [`hubofhubs/consciousness/ai_session_experience/acp_agent/tests/test_acp_agent.py`](../ai_session_experience/acp_agent/tests/test_acp_agent.py) and 191 more

### Top implementations of Simulated People

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Cast spread over stated differences (`attribute_grid_cast`) | score 0.99 (20 of 20 cases) | free | selected |

**How it is scored:** Simulated people varied, in character and in agreement with real ones. Ensures the people who stand in for real ones differ as the real ones do and judge as the real ones would, so a result that names them can be relied on until real people are asked.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Cast spread over stated differences | `simulated-people:attribute_grid_cast` | Lays the stated differences of the population out as a grid, gives each person a cell of their own, and has a model write that person's background, intent and way of deciding from the cell and the real examples given. | [`attribute_grid_cast.py`](attribute_grid_cast.py) | selected |
| Cast written in one pass | `simulated-people:free_cast` | One model call writes the whole set of people from the description of the population, asked to make them differ. | no code yet |  |

## Metrics

- Simulated people varied, in character and in agreement with real ones (`metric-simulated-people`): Ensures the people who stand in for real ones differ as the real ones do and judge as the real ones would, so a result that names them can be relied on until real people are asked. (leader `attribute_grid_cast`, 20 of 20 cases)

## Problems

- Measurements that need people are not run (`hprob-measurement-waits-for-people`): A measurement that needs people (owners who apply a method, delegates who act from a specification, newcomers who read a page) is left unrun because the people cannot be gathered, so whether the work serves people stays unknown.

## Ideals

- Present people (`hideal-present-people`): A measurement that concerns people is only as true as the people present in it, and people simulated honestly are present enough to learn from before real ones are asked.

## Where to go next

- Up: [hubofhubs](../../README.md)
- Intent: [Adapting to the humans the system works with](../README.md)
- Repository: [top README](../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
