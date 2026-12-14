# Working with the AI while it works

**Vision statement:** A person works with the AI while it works: they see what it does and which structure it serves, and can stop, steer and approve, on any surface and with any harness.

Breadcrumb: [Top](../../../esoi/README.md) > [Adapting to the humans the system works with](../README.md) > Working with the AI while it works

This sub-intent is an implementation of the solution `ai-session-experience` of its parent intent [`consciousness`](../README.md). Opportunities: The terminal, a separate frontend and the view of how ESOI is involved each improve on their own measure without changing the contract between a harness and a surface, so a new surface or a better way to show sub-agents on solutions never needs a new harness adapter.

## How the solutions fit together

AI Session Experience keeps one contract: typed events going out of a run and typed controls going back, with the adapters that make any harness satisfy it. Structure In View reads the events and the ESOI records and shows which solutions the AI is working on, which sub-agent is on which, and, only when a person opens a solution, its fields and connections. Frontend Interface carries the events, the controls, the run facts and that structure as plain data for a separate web or mobile frontend. Terminal Experience is the reference surface: it draws the run and the structure as lines, reads keys and is the interactive entry.

## One level below

This intent is implemented by the sub-intents and solutions below it; each shows whether it goes deeper.

- [Frontend Interface](frontend_interface/README.md) (solution with implementations): Let any frontend that is not a terminal draw and steer an AI session from plain data, without knowing the harness or the terminal.
- [Structure In View](structure_in_view/README.md) (solution with implementations): Let a person see which solutions the AI is working on and what each sub-agent does there, on any interface, with detail only when they look for it.
- [Terminal Experience](terminal_experience/README.md) (solution with implementations): Let a person converse with the hub and watch, stop, resume and steer the AI from a plain terminal, with any harness.

## Solutions at a glance

| Solution | Handle | Entry call | Selected implementation | Metric |
|---|---|---|---|---|
| Frontend Interface: Carry each event and control as the data form the contract defines, fold them into one picture of the run, and keep everything specific to a terminal out of it. | `frontend-interface` | `hubofhubs.run("frontend-interface", ...)` | Plain JSON picture of the session (`json_wire`) | Every event and control reaches a frontend as plain data, with the run facts and no terminal leaks |
| Structure In View: Arrange the session's agents by the solution each works on and read the records only for the solutions a person opens, so the overview stays small and the depth is one action away. | `structure-in-view` | `hubofhubs.run("structure-in-view", ...)` | Agents arranged by solution, records read on request (`event_tree`) | Right solution per sub-agent, detail only when opened |
| Terminal Experience: Draw the session's events and read keys and lines back as the session's controls, through one shared driver: in place with the standard library (live_session), as a full-screen Textual screen with a scrolling transcript, input history, command completion and a rendered answer (textual_session), or as plain lines (line_repl). Built on the strongest open-source parts, and the decision for every reviewed terminal (arm, part or not adopted with its reason) is recorded in the registry. | `terminal-session` | `hubofhubs.run("terminal-session", {'lines': ['/quit']})` | opencode client session (the stock opencode terminal draws the hub over its own HTTP API) (`opencode_client_session`) | Terminal screen as drawn (presentation) after the correctness gate, Scripted sessions that end right and requirements met |

## Problems and ideals

**Problems**

- A separate frontend cannot draw the AI session (`hprob-a-separate-frontend-cannot-draw-the-ai-session`): A web or mobile frontend that is not the terminal cannot show a session: the harness events and controls are Python objects, and each consumer's backend invents its own wire, so each screen drops cost, helpers, changed files, the acknowledgement of a steer or the pending question, or carries terminal wording it cannot draw.
- The person cannot see how structure is in the work (`hprob-the-person-cannot-see-how-structure-is-in-the-work`): When sub-agents work on specific solutions, the person cannot tell which solutions are being worked on, which sub-agent is on which, what each does, or what a solution is for and how it connects, so the structure that guides the work is invisible while it runs.
- The hub runs one input per command (`hprob-the-hub-runs-one-input-at-a-time-from-a-command-line`): The hub can be run from a command line one input at a time, and each run starts without the earlier ones, so a person cannot try it or steer it by talking with it, answer a question it asks, or see what it is doing between one line and the next.
- The same update is shown twice while the AI works (`hprob-the-same-update-is-shown-twice-while-the-ai-works`): While a run is in progress the same update appears at the bottom and at the top of the terminal: in the full-screen arm each finished step, helper and queued message was written to the transcript and kept in the live panel, and in the reference terminal a row wider than the screen wrapped, so the in-place redraw erased too few rows and left the previous frame above the new one.
- Every app rebuilds the terminal rules people settled on (`hprob-every-app-rebuilds-the-terminal-rules-people-settled-on`): An app that polishes its terminal over many rounds of use ends with rules the hub's thin screen does not have: a note typed while the AI works is queued, counted and sent as one next message, a stopped run flushes it and a failed one does not, one closing line comes from structured fields, warnings fold to one line with the rest in a file, a clock shows at every wait over three seconds, the prompt stays at the bottom and everything fits 80 columns. The next app, and the hub's own screen, start again from none of it.

**Ideals**

- Any frontend draws the session from plain data (`hideal-any-frontend-draws-the-session-from-plain-data`): Any frontend can draw, steer and approve an AI session from plain data that names no harness and no terminal.
- Structure in view, detail one action away (`hideal-structure-is-in-view-and-detail-is-one-action-away`): A person sees at a glance which solutions the AI is working on and what each sub-agent does there, and reaches a solution's fields and connections only by asking.
- Converse with the hub in a plain terminal (`hideal-a-person-can-converse-with-the-hub-in-a-terminal`): A person can converse with the hub in a plain terminal and always see what it is doing and what it asks.
- A terminal screen keeps the rules people settled on (`hideal-a-terminal-screen-keeps-the-rules-people-settled-on`): A terminal for working with the AI keeps every rule its users settled on over many rounds of use and any app on the hub gets them without rebuilding them.

## Metrics and their leaders

- Every event and control reaches a frontend as plain data, with the run facts and no terminal leaks (`metric-frontend-interface`): A separate frontend gets every event and control of a session, and the facts a person looks for (cost, helpers, changed files, steer acknowledgement, pending input), as plain data that names nothing of a terminal.: leader `json_wire`, 28 of 28 cases
- Right solution per sub-agent, detail only when opened (`metric-structure-in-view`): The tree shows each sub-agent on the solution it works on in the right hierarchy, stays free of field detail until a solution is opened, then carries that solution's named fields and connections, and an unknown solution is handled.: leader `event_tree`, 20 of 20 cases
- Scripted sessions that end right and requirements met (`metric-terminal-session`): A scripted session answers every turn and ends cleanly, and a person working with the AI while it works can watch, stop, resume, steer, see helpers, approve and read the result on two harnesses.: leader `live_session`, 58 of 58 cases
- Terminal screen as drawn (presentation) after the correctness gate (`metric-terminal-presentation`): A terminal arm is ranked by how its screen is drawn for a person working with the AI, once it does what the requirements say: every update shown once, the current step in view, finished work kept across a stop, a correction shown as sent then taken up, a risky step waiting with its preview, a complete closing report, rows that fit, calm redraw, readable contrast, plain output when not a terminal, whole key hints, a quick first output, and every control reaching the harness with an acknowledgement or a plain notice that it is not available. It ensures the arm that opens bare `ahohs` is chosen on the screen a person sees, not on a script that cannot see it.: leader `opencode_client_session`, 5 of 6 cases

## Where to go next

- Parent intent: [Adapting to the humans the system works with](../README.md)
- Repository: [top README](../../../README.md)
- Specifications beside the code: [hubofhubs/consciousness/ai_session_experience/frontend_interface](frontend_interface/README.md), [hubofhubs/consciousness/ai_session_experience/structure_in_view](structure_in_view/README.md), [hubofhubs/consciousness/ai_session_experience/terminal_experience](terminal_experience/README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)
- Specifications: [intent.csv](intent.csv)
- This intent's solutions, problems and ideals are kept in the folders beside the code listed above; `esoi specs where ID` names the file of any specification

---

## The full specifications

### Problems

- A separate frontend cannot draw the AI session (`hprob-a-separate-frontend-cannot-draw-the-ai-session`): A web or mobile frontend that is not the terminal cannot show a session: the harness events and controls are Python objects, and each consumer's backend invents its own wire, so each screen drops cost, helpers, changed files, the acknowledgement of a steer or the pending question, or carries terminal wording it cannot draw.
- The person cannot see how structure is in the work (`hprob-the-person-cannot-see-how-structure-is-in-the-work`): When sub-agents work on specific solutions, the person cannot tell which solutions are being worked on, which sub-agent is on which, what each does, or what a solution is for and how it connects, so the structure that guides the work is invisible while it runs.
- The hub runs one input per command (`hprob-the-hub-runs-one-input-at-a-time-from-a-command-line`): The hub can be run from a command line one input at a time, and each run starts without the earlier ones, so a person cannot try it or steer it by talking with it, answer a question it asks, or see what it is doing between one line and the next.
- The same update is shown twice while the AI works (`hprob-the-same-update-is-shown-twice-while-the-ai-works`): While a run is in progress the same update appears at the bottom and at the top of the terminal: in the full-screen arm each finished step, helper and queued message was written to the transcript and kept in the live panel, and in the reference terminal a row wider than the screen wrapped, so the in-place redraw erased too few rows and left the previous frame above the new one.
- Every app rebuilds the terminal rules people settled on (`hprob-every-app-rebuilds-the-terminal-rules-people-settled-on`): An app that polishes its terminal over many rounds of use ends with rules the hub's thin screen does not have: a note typed while the AI works is queued, counted and sent as one next message, a stopped run flushes it and a failed one does not, one closing line comes from structured fields, warnings fold to one line with the rest in a file, a clock shows at every wait over three seconds, the prompt stays at the bottom and everything fits 80 columns. The next app, and the hub's own screen, start again from none of it.

### Ideals

- Any frontend draws the session from plain data (`hideal-any-frontend-draws-the-session-from-plain-data`): Any frontend can draw, steer and approve an AI session from plain data that names no harness and no terminal.
- Structure in view, detail one action away (`hideal-structure-is-in-view-and-detail-is-one-action-away`): A person sees at a glance which solutions the AI is working on and what each sub-agent does there, and reaches a solution's fields and connections only by asking.
- Converse with the hub in a plain terminal (`hideal-a-person-can-converse-with-the-hub-in-a-terminal`): A person can converse with the hub in a plain terminal and always see what it is doing and what it asks.
- A terminal screen keeps the rules people settled on (`hideal-a-terminal-screen-keeps-the-rules-people-settled-on`): A terminal for working with the AI keeps every rule its users settled on over many rounds of use and any app on the hub gets them without rebuilding them.

### Solutions

| Solution | Handle | Selected | Metric |
|---|---|---|---|
| Frontend Interface: Carry each event and control as the data form the contract defines, fold them into one picture of the run, and keep everything specific to a terminal out of it. | `frontend-interface` | Plain JSON picture of the session (`json_wire`) | Every event and control reaches a frontend as plain data, with the run facts and no terminal leaks |
| Structure In View: Arrange the session's agents by the solution each works on and read the records only for the solutions a person opens, so the overview stays small and the depth is one action away. | `structure-in-view` | Agents arranged by solution, records read on request (`event_tree`) | Right solution per sub-agent, detail only when opened |
| Terminal Experience: Draw the session's events and read keys and lines back as the session's controls, through one shared driver: in place with the standard library (live_session), as a full-screen Textual screen with a scrolling transcript, input history, command completion and a rendered answer (textual_session), or as plain lines (line_repl). Built on the strongest open-source parts, and the decision for every reviewed terminal (arm, part or not adopted with its reason) is recorded in the registry. | `terminal-session` | opencode client session (the stock opencode terminal draws the hub over its own HTTP API) (`opencode_client_session`) | Terminal screen as drawn (presentation) after the correctness gate, Scripted sessions that end right and requirements met |

### Implementations

| Implementation | Handle | Where | Sub-intent |
|---|---|---|---|
| Plain JSON picture of the session | `frontend-interface:json_wire` | [hubofhubs/consciousness/ai_session_experience/frontend_interface/wire.py](frontend_interface/wire.py) |  |
| Event deltas for a live stream (not built) | `frontend-interface:event_deltas` |  |  |
| Agents arranged by solution, records read on request | `structure-in-view:event_tree` | [hubofhubs/consciousness/ai_session_experience/structure_in_view/tree.py](structure_in_view/tree.py) |  |
| Whole delegation tree from the records (not built) | `structure-in-view:records_overlay` |  |  |
| Line REPL (ahohs chat) | `terminal-session:line_repl` | [hubofhubs/consciousness/ai_session_experience/terminal_experience/repl.py](terminal_experience/repl.py) |  |
| Live session (reference terminal) | `terminal-session:live_session` | [hubofhubs/consciousness/ai_session_experience/terminal_experience/live.py](terminal_experience/live.py) |  |
| Textual session (full-screen terminal) | `terminal-session:textual_session` | [hubofhubs/consciousness/ai_session_experience/terminal_experience/textual_session.py](terminal_experience/textual_session.py) |  |
| Polished session (full-screen terminal with the settled screen rules) | `terminal-session:polished_session` | [hubofhubs/consciousness/ai_session_experience/terminal_experience/polished/session.py](terminal_experience/polished/session.py) |  |
| ACP client session (an existing agent terminal draws the hub) | `terminal-session:acp_client_session` | [hubofhubs/consciousness/ai_session_experience/terminal_experience/acp_client_session.py](terminal_experience/acp_client_session.py) |  |
| Adopted session (the interface of an existing terminal agent) | `terminal-session:adopted_session` | [hubofhubs/consciousness/ai_session_experience/terminal_experience/adopted_session/session.py](terminal_experience/adopted_session/session.py) |  |
| opencode client session (the stock opencode terminal draws the hub over its own HTTP API) | `terminal-session:opencode_client_session` | [hubofhubs/consciousness/ai_session_experience/terminal_experience/opencode_client_session.py](terminal_experience/opencode_client_session.py) |  |

### Metrics

- Every event and control reaches a frontend as plain data, with the run facts and no terminal leaks (`metric-frontend-interface`): A separate frontend gets every event and control of a session, and the facts a person looks for (cost, helpers, changed files, steer acknowledgement, pending input), as plain data that names nothing of a terminal.; `esoi run frontend_interface --impl json_wire`
- Right solution per sub-agent, detail only when opened (`metric-structure-in-view`): The tree shows each sub-agent on the solution it works on in the right hierarchy, stays free of field detail until a solution is opened, then carries that solution's named fields and connections, and an unknown solution is handled.; `esoi run structure_in_view --impl event_tree`
- Scripted sessions that end right and requirements met (`metric-terminal-session`): A scripted session answers every turn and ends cleanly, and a person working with the AI while it works can watch, stop, resume, steer, see helpers, approve and read the result on two harnesses.; `esoi run terminal_session --impl line_repl`
- Terminal screen as drawn (presentation) after the correctness gate (`metric-terminal-presentation`): A terminal arm is ranked by how its screen is drawn for a person working with the AI, once it does what the requirements say: every update shown once, the current step in view, finished work kept across a stop, a correction shown as sent then taken up, a risky step waiting with its preview, a complete closing report, rows that fit, calm redraw, readable contrast, plain output when not a terminal, whole key hints, a quick first output, and every control reaching the harness with an acknowledgement or a plain notice that it is not available. It ensures the arm that opens bare `ahohs` is chosen on the screen a person sees, not on a script that cannot see it.; `esoi run terminal_presentation --impl live_session; esoi run terminal_presentation --impl textual_session; esoi run terminal_trial --impl live_session; esoi run terminal_session --impl live_session`


*Generated from the CSV files beside this page by `esoi readmes`. Edit the CSV files, not this page.*
