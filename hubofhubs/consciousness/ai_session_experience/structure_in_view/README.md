# Show which solutions the AI works on

**Purpose:** Let a person see which solutions the AI is working on and what each sub-agent does there, on any interface, with detail only when they look for it.

Breadcrumb: [Top](../../../../esoi/README.md) > [Consciousness](../../README.md) > [AI Session Experience](../README.md) > Show which solutions the AI works on

Part of [AI Session Experience](../README.md)

## [Show which solutions the AI works on](README.md) ([`show-which-solutions-the-ai-works-on`](SPECS.md#show-which-solutions-the-ai-works-on))

**Approach:** Arrange the session's agents by the solution each works on and read the records only for the solutions a person opens, so the overview stays small and the depth is one action away.

**Application question:** Where are your structure records, and what solutions do you want opened in detail?

**Out of scope:** Drawing the tree on a surface (Terminal Experience, Frontend Interface), choosing which solution a sub-agent works on (Delegation and the solution workers), editing records, and running metrics.

- **Problems:**
  - **[The person cannot see how structure is in the work](SPECS.md#hprob-the-person-cannot-see-how-structure-is-in-the-work):** When sub-agents work on specific solutions, the person cannot tell which solutions are being worked on, which sub-agent is on which, what each does, or what a solution is for and how it connects, so the structure that guides the work is invisible while it runs.
- **Ideals:**
  - **[Structure in view, detail one action away](SPECS.md#hideal-structure-is-in-view-and-detail-is-one-action-away):** A person sees at a glance which solutions the AI is working on and what each sub-agent does there, and reaches a solution's fields and connections only by asking.
- **Used by:** [Work with the AI during a session](../../SPECS.md#work-with-the-ai-during-a-session)
- **Entry call:** `hubofhubs.run("show-which-solutions-the-ai-works-on", ...)`
- **Selected implementation:** **[Agents Arranged by Solution, Records Read on Request](SPECS.md#show-which-solutions-the-ai-works-onevent_tree):** Folds the events into agents, places each solution under the solution of its nearest ancestor agent, and for an opened solution reads its fields and connections from the records tables (esoi.read_tree) with the latest recorded result of its authoritative metric.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-show-which-solutions-the-ai-works-on):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.3333), (scripted-check, 0.3333), (resource-metering, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)**
- Implemented by: [`docs/reference/work-trace-event.schema.json`](../../../../docs/reference/work-trace-event.schema.json), [`hubofhubs/consciousness/__init__.py`](../../__init__.py), [`hubofhubs/consciousness/ai_session_experience/__init__.py`](../__init__.py), [`hubofhubs/consciousness/ai_session_experience/acp_agent/__init__.py`](../acp_agent/__init__.py), [`hubofhubs/consciousness/ai_session_experience/acp_agent/__main__.py`](../acp_agent/__main__.py), [`hubofhubs/consciousness/ai_session_experience/acp_agent/mapping.py`](../acp_agent/mapping.py), [`hubofhubs/consciousness/ai_session_experience/acp_agent/server.py`](../acp_agent/server.py), [`hubofhubs/consciousness/ai_session_experience/acp_agent/tests/test_acp_agent.py`](../acp_agent/tests/test_acp_agent.py) and 226 more

### Top implementations of Show which solutions the AI works on

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Agents Arranged by Solution, Records Read on Request (`event_tree`) | score 1.00 (20 of 20 cases) | free | selected |

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-show-which-solutions-the-ai-works-on)**. Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Agents Arranged by Solution, Records Read on Request](SPECS.md#show-which-solutions-the-ai-works-onevent_tree)** | `show-which-solutions-the-ai-works-on:event_tree` | Folds the events into agents, places each solution under the solution of its nearest ancestor agent, and for an opened solution reads its fields and connections from the records tables (esoi.read_tree) with the latest recorded result of its authoritative metric. | [`tree.py`](tree.py) | selected | none |
| **[Whole Delegation Tree from the Records (not built)](SPECS.md#show-which-solutions-the-ai-works-onrecords_overlay)** | `show-which-solutions-the-ai-works-on:records_overlay` | Would draw the full hierarchy of the solution being worked on from the solutions each implementation uses, and mark the solutions an agent is on, so a person sees the part not started yet. | no code yet |  | none |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-show-which-solutions-the-ai-works-on):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use. (leader `event_tree`, 20 of 20 cases)

## Problems

- **[The person cannot see how structure is in the work](SPECS.md#hprob-the-person-cannot-see-how-structure-is-in-the-work):** When sub-agents work on specific solutions, the person cannot tell which solutions are being worked on, which sub-agent is on which, what each does, or what a solution is for and how it connects, so the structure that guides the work is invisible while it runs.

## Ideals

- **[Structure in view, detail one action away](SPECS.md#hideal-structure-is-in-view-and-detail-is-one-action-away):** A person sees at a glance which solutions the AI is working on and what each sub-agent does there, and reaches a solution's fields and connections only by asking.

## Where to go next

- Up: [hubofhubs](../../../README.md)
- Intent: [AI Session Experience](../README.md)
- Repository: [top README](../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
