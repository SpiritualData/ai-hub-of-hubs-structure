# Connect a frontend to an AI session

**Purpose:** Let any frontend that is not a terminal draw and steer an AI session from plain data, without knowing the harness or the terminal.

Breadcrumb: [Top](../../../../esoi/README.md) > [Consciousness](../../README.md) > [AI Session Experience](../README.md) > Connect a frontend to an AI session

Part of [AI Session Experience](../README.md)

## [Connect a frontend to an AI session](README.md) ([`connect-a-frontend-to-an-ai-session`](SPECS.md#connect-a-frontend-to-an-ai-session))

**Approach:** Carry each event and control as the data form the contract defines, fold them into one picture of the run, and keep everything specific to a terminal out of it.

**Out of scope:** How a screen looks, the transport (a socket, a stream, polling), a consumer's data model and settings, drawing as text (Terminal Experience), and choosing which structure to show (Structure In View, whose result it carries).

- **Problems:**
  - **[A separate frontend cannot draw the AI session](SPECS.md#hprob-a-separate-frontend-cannot-draw-the-ai-session):** A web or mobile frontend that is not the terminal cannot show a session: the harness events and controls are Python objects, and each consumer's backend invents its own wire, so each screen drops cost, helpers, changed files, the acknowledgement of a steer or the pending question, or carries terminal wording it cannot draw.
- **Ideals:**
  - **[Any frontend draws the session from plain data](SPECS.md#hideal-any-frontend-draws-the-session-from-plain-data):** Any frontend can draw, steer and approve an AI session from plain data that names no harness and no terminal.
- **Used by:** [Work with the AI during a session](../../SPECS.md#work-with-the-ai-during-a-session)
- **Entry call:** `hubofhubs.run("connect-a-frontend-to-an-ai-session", ...)`
- **Selected implementation:** **[Plain JSON Picture of the Session](SPECS.md#connect-a-frontend-to-an-ai-sessionjson_wire):** The contract's own dict forms for each event and control, and one snapshot folded from the events and controls: status, goal, what the work serves, latest of each step, helpers with parent and solution, cost, files changed, messages with taken-up marks, the open question, the outcome. An unknown event type is kept apart and never stops the picture.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-connect-a-frontend-to-an-ai-session):** One number: the share of scripted cases right, balanced with time by [balance.frontend_interface]; weights and budgets fixed in esoi.toml before any arm was scored. Kinds of case (evaluation/frontend_interface/build_cases.py): event (each of the eight event kinds round-trips through JSON to an equal event), control (each of the five control kinds does), facts (cost, helpers with parent and solution, changed files, steer sent then taken up, pending question, outcome with blocked and unseen), leak (no escape code, key hint or terminal wording in the data) and unknown (an event of a type nobody knows is kept apart). All free: events and expected values are written by hand from the contract. Cannot see: Scripted cases prove the data is complete and plain, not that a real frontend draws it well; a real web page on a real harness is the later stage. The leak check looks for a fixed list of terminal markers.
  - **Formula:** [(measurement-harness, 0.3333), (scripted-check, 0.3333), (resource-metering, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)**
- Implemented by: [`hubofhubs/consciousness/ai_session_experience/frontend_interface/__init__.py`](__init__.py), [`hubofhubs/consciousness/ai_session_experience/frontend_interface/interface.py`](interface.py), [`hubofhubs/consciousness/ai_session_experience/frontend_interface/tests/test_wire.py`](tests/test_wire.py), [`hubofhubs/consciousness/ai_session_experience/frontend_interface/wire.py`](wire.py), [`docs/reference/work-trace-event.schema.json`](../../../../docs/reference/work-trace-event.schema.json), [`hubofhubs/consciousness/__init__.py`](../../__init__.py), [`hubofhubs/consciousness/ai_session_experience/__init__.py`](../__init__.py), [`hubofhubs/consciousness/ai_session_experience/acp_agent/__init__.py`](../acp_agent/__init__.py) and 246 more

### Top implementations of Connect a frontend to an AI session

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Plain JSON Picture of the Session (`json_wire`) | score 1.00 (28 of 28 cases) | free | selected |

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-connect-a-frontend-to-an-ai-session)**. One number: the share of scripted cases right, balanced with time by [balance.frontend_interface]; weights and budgets fixed in esoi.toml before any arm was scored.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Plain JSON Picture of the Session](SPECS.md#connect-a-frontend-to-an-ai-sessionjson_wire)** | `connect-a-frontend-to-an-ai-session:json_wire` | The contract's own dict forms for each event and control, and one snapshot folded from the events and controls: status, goal, what the work serves, latest of each step, helpers with parent and solution, cost, files changed, messages with taken-up marks, the open question, the outcome. An unknown event type is kept apart and never stops the picture. | [`wire.py`](wire.py) | selected | none |
| **[Event Deltas for a Live Stream (not built)](SPECS.md#connect-a-frontend-to-an-ai-sessionevent_deltas)** | `connect-a-frontend-to-an-ai-session:event_deltas` | Would send each event once as it happens with the change it makes to the picture, so a live page redraws only what changed. | no code yet |  | none |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-connect-a-frontend-to-an-ai-session):** One number: the share of scripted cases right, balanced with time by [balance.frontend_interface]; weights and budgets fixed in esoi.toml before any arm was scored. Kinds of case (evaluation/frontend_interface/build_cases.py): event (each of the eight event kinds round-trips through JSON to an equal event), control (each of the five control kinds does), facts (cost, helpers with parent and solution, changed files, steer sent then taken up, pending question, outcome with blocked and unseen), leak (no escape code, key hint or terminal wording in the data) and unknown (an event of a type nobody knows is kept apart). All free: events and expected values are written by hand from the contract. Cannot see: Scripted cases prove the data is complete and plain, not that a real frontend draws it well; a real web page on a real harness is the later stage. The leak check looks for a fixed list of terminal markers. (leader `json_wire`, 28 of 28 cases)

## Problems

- **[A separate frontend cannot draw the AI session](SPECS.md#hprob-a-separate-frontend-cannot-draw-the-ai-session):** A web or mobile frontend that is not the terminal cannot show a session: the harness events and controls are Python objects, and each consumer's backend invents its own wire, so each screen drops cost, helpers, changed files, the acknowledgement of a steer or the pending question, or carries terminal wording it cannot draw.

## Ideals

- **[Any frontend draws the session from plain data](SPECS.md#hideal-any-frontend-draws-the-session-from-plain-data):** Any frontend can draw, steer and approve an AI session from plain data that names no harness and no terminal.

## Where to go next

- Up: [hubofhubs](../../../README.md)
- Intent: [AI Session Experience](../README.md)
- Repository: [top README](../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
