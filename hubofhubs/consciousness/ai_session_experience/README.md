# AI Session Experience

**Vision statement:** A person works with the AI while it works: they see what it does and which structure it serves, and can stop, steer and approve, on any surface and with any harness.

Breadcrumb: [Top](../../../esoi/README.md) > [Consciousness](../README.md) > AI Session Experience

This sub-intent is an implementation of the solution `work-with-the-ai-during-a-session` of its parent intent [`consciousness`](../README.md).

**Opportunities:** The terminal, a separate frontend and the view of how ESOI is involved each improve on their own measure without changing the contract between a harness and a surface, so a new surface or a better way to show sub-agents on solutions never needs a new harness adapter.

**Description:** Working with the AI while it works. Takes the session's events once and gives Structure In View first, then Frontend Interface (the run and that structure as plain data) and Terminal Experience (the structure as lines), and hands the interactive terminal entry through.

**Advantages:** Each surface improves on its own measure without changing the contract; a new surface is one more child.

**Disadvantages:** A level between the caller and the parts; the structure is computed once per call, so a live surface calls it again on each event.

**Artifacts:** [hubofhubs/consciousness/ai_session_experience/flow.py](flow.py)

## How the solutions fit together

AI Session Experience keeps one contract: typed events going out of a run and typed controls going back, with the adapters that make any harness satisfy it. Structure In View reads the events and the ESOI records and shows which solutions the AI is working on, which sub-agent is on which, and, only when a person opens a solution, its fields and connections. Frontend Interface carries the events, the controls, the run facts and that structure as plain data for a separate web or mobile frontend. Terminal Experience is the reference surface: it draws the run and the structure as lines, reads keys and is the interactive entry. Choose Who Answers a Pending Input tells the session, for an input the work is waiting on, whether to put it to the person (as an open question, as buttons or as one confirmation) or to leave it to the person's AI representative, so the terminal asks only what only the person can answer.

## Code view

Each solution as a function call: inputs by position, parameters by name, outputs on the left.

```python
run_picture, wire_dict, wire_object = connect_a_frontend_to_an_ai_session(events, controls, structure_in_view)
solution_tree, unassigned_agents, unknown_ids, expanded_ids = show_which_solutions_the_ai_works_on(session_events, records_root, open_solution_ids=open_solution_ids)
written_text, session_report, structure_lines = run_an_ai_session_in_a_terminal(harness, goal, text_stream, key_source, earlier_session, lines, front_door, prompt_text=prompt_text, line_width=line_width)
answerer, way, ask, mode, buttons, reason = choose_who_answers_a_pending_input(pending, person, context)
```

## Problems and ideals

**Problems**

- **[A separate frontend cannot draw the AI session](frontend_interface/SPECS.md#hprob-a-separate-frontend-cannot-draw-the-ai-session):** A web or mobile frontend that is not the terminal cannot show a session: the harness events and controls are Python objects, and each consumer's backend invents its own wire, so each screen drops cost, helpers, changed files, the acknowledgement of a steer or the pending question, or carries terminal wording it cannot draw.
- **[The person cannot see how structure is in the work](structure_in_view/SPECS.md#hprob-the-person-cannot-see-how-structure-is-in-the-work):** When sub-agents work on specific solutions, the person cannot tell which solutions are being worked on, which sub-agent is on which, what each does, or what a solution is for and how it connects, so the structure that guides the work is invisible while it runs.
- **[The hub runs one input per command](terminal_experience/SPECS.md#hprob-the-hub-runs-one-input-at-a-time-from-a-command-line):** The hub can be run from a command line one input at a time, and each run starts without the earlier ones, so a person cannot try it or steer it by talking with it, answer a question it asks, or see what it is doing between one line and the next.
- **[The same update is shown twice while the AI works](terminal_experience/SPECS.md#hprob-the-same-update-is-shown-twice-while-the-ai-works):** While a run is in progress the same update appears at the bottom and at the top of the terminal: in the full-screen arm each finished step, helper and queued message was written to the transcript and kept in the live panel, and in the reference terminal a row wider than the screen wrapped, so the in-place redraw erased too few rows and left the previous frame above the new one.
- **[Every app rebuilds the terminal rules people settled on](terminal_experience/SPECS.md#hprob-every-app-rebuilds-the-terminal-rules-people-settled-on):** An app that polishes its terminal over many rounds of use ends with rules the hub's thin screen does not have: a note typed while the AI works is queued, counted and sent as one next message, a stopped run flushes it and a failed one does not, one closing line comes from structured fields, warnings fold to one line with the rest in a file, a clock shows at every wait over three seconds, the prompt stays at the bottom and everything fits 80 columns. The next app, and the hub's own screen, start again from none of it.
- **[A person is asked what an AI could answer](who_answers/SPECS.md#hprob-a-person-is-asked-what-an-ai-could-answer):** Pending inputs of solutions reach a person whether or not only a person can answer them: a rubric already decided, an answer already on record, a free reversible action, a setting with a default, and asks assigned to an account nobody answers.

**Ideals**

- **[Any frontend draws the session from plain data](frontend_interface/SPECS.md#hideal-any-frontend-draws-the-session-from-plain-data):** Any frontend can draw, steer and approve an AI session from plain data that names no harness and no terminal.
- **[Structure in view, detail one action away](structure_in_view/SPECS.md#hideal-structure-is-in-view-and-detail-is-one-action-away):** A person sees at a glance which solutions the AI is working on and what each sub-agent does there, and reaches a solution's fields and connections only by asking.
- **[Converse with the hub in a plain terminal](terminal_experience/SPECS.md#hideal-a-person-can-converse-with-the-hub-in-a-terminal):** A person can converse with the hub in a plain terminal and always see what it is doing and what it asks.
- **[A terminal screen keeps the rules people settled on](terminal_experience/SPECS.md#hideal-a-terminal-screen-keeps-the-rules-people-settled-on):** A terminal for working with the AI keeps every rule its users settled on over many rounds of use and any app on the hub gets them without rebuilding them.
- **[A person answers only what only a person holds](who_answers/SPECS.md#hideal-a-person-answers-only-what-only-a-person-holds):** Money, credentials, calibration verdicts, open reflections and policy preferences are put to the person; everything else is answered by an AI representative in the person's name and told afterwards.

## Solutions

### [Connect a frontend to an AI session](frontend_interface/README.md) ([`connect-a-frontend-to-an-ai-session`](frontend_interface/SPECS.md#connect-a-frontend-to-an-ai-session))

**Purpose:** Let any frontend that is not a terminal draw and steer an AI session from plain data, without knowing the harness or the terminal.

**Approach:** Carry each event and control as the data form the contract defines, fold them into one picture of the run, and keep everything specific to a terminal out of it.

**Application question:** What is happening in the AI session you want to show, and what controls should a person have over it?

**Out of scope:** How a screen looks, the transport (a socket, a stream, polling), a consumer's data model and settings, drawing as text (Terminal Experience), and choosing which structure to show (Structure In View, whose result it carries).

- **Problems:**
  - **[A separate frontend cannot draw the AI session](frontend_interface/SPECS.md#hprob-a-separate-frontend-cannot-draw-the-ai-session):** A web or mobile frontend that is not the terminal cannot show a session: the harness events and controls are Python objects, and each consumer's backend invents its own wire, so each screen drops cost, helpers, changed files, the acknowledgement of a steer or the pending question, or carries terminal wording it cannot draw.
- **Ideals:**
  - **[Any frontend draws the session from plain data](frontend_interface/SPECS.md#hideal-any-frontend-draws-the-session-from-plain-data):** Any frontend can draw, steer and approve an AI session from plain data that names no harness and no terminal.
- **Used by:** [Work with the AI during a session](../SPECS.md#work-with-the-ai-during-a-session)
- **Entry call:** `hubofhubs.run("connect-a-frontend-to-an-ai-session", ...)`
- **Selected implementation:** **[Plain JSON Picture of the Session](frontend_interface/SPECS.md#connect-a-frontend-to-an-ai-sessionjson_wire):** The contract's own dict forms for each event and control, and one snapshot folded from the events and controls: status, goal, what the work serves, latest of each step, helpers with parent and solution, cost, files changed, messages with taken-up marks, the open question, the outcome. An unknown event type is kept apart and never stops the picture.
- **Latest result:** Plain JSON Picture of the Session (`json_wire`), score 1.00 (28 of 28 cases), 2026-11-10
- **Metric:** **[Measure implementations on real cases](frontend_interface/SPECS.md#metric-for-connect-a-frontend-to-an-ai-session):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.3333), (scripted-check, 0.3333), (resource-metering, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[resource-metering](../../self/integrity/measuring_methods/SPECS.md#resource-metering)**

### [Show which solutions the AI works on](structure_in_view/README.md) ([`show-which-solutions-the-ai-works-on`](structure_in_view/SPECS.md#show-which-solutions-the-ai-works-on))

**Purpose:** Let a person see which solutions the AI is working on and what each sub-agent does there, on any interface, with detail only when they look for it.

**Approach:** Arrange the session's agents by the solution each works on and read the records only for the solutions a person opens, so the overview stays small and the depth is one action away.

**Application question:** Where are your structure records, and what solutions do you want opened in detail?

**Out of scope:** Drawing the tree on a surface (Terminal Experience, Frontend Interface), choosing which solution a sub-agent works on (Delegation and the solution workers), editing records, and running metrics.

- **Problems:**
  - **[The person cannot see how structure is in the work](structure_in_view/SPECS.md#hprob-the-person-cannot-see-how-structure-is-in-the-work):** When sub-agents work on specific solutions, the person cannot tell which solutions are being worked on, which sub-agent is on which, what each does, or what a solution is for and how it connects, so the structure that guides the work is invisible while it runs.
- **Ideals:**
  - **[Structure in view, detail one action away](structure_in_view/SPECS.md#hideal-structure-is-in-view-and-detail-is-one-action-away):** A person sees at a glance which solutions the AI is working on and what each sub-agent does there, and reaches a solution's fields and connections only by asking.
- **Used by:** [Work with the AI during a session](../SPECS.md#work-with-the-ai-during-a-session)
- **Entry call:** `hubofhubs.run("show-which-solutions-the-ai-works-on", ...)`
- **Selected implementation:** **[Agents Arranged by Solution, Records Read on Request](structure_in_view/SPECS.md#show-which-solutions-the-ai-works-onevent_tree):** Folds the events into agents, places each solution under the solution of its nearest ancestor agent, and for an opened solution reads its fields and connections from the records tables (esoi.read_tree) with the latest recorded result of its authoritative metric.
- **Latest result:** Agents Arranged by Solution, Records Read on Request (`event_tree`), score 1.00 (20 of 20 cases), 2026-11-10
- **Metric:** **[Measure implementations on real cases](structure_in_view/SPECS.md#metric-for-show-which-solutions-the-ai-works-on):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.3333), (scripted-check, 0.3333), (resource-metering, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[resource-metering](../../self/integrity/measuring_methods/SPECS.md#resource-metering)**

### [Run an AI session in a terminal](terminal_experience/README.md) ([`run-an-ai-session-in-a-terminal`](terminal_experience/SPECS.md#run-an-ai-session-in-a-terminal))

**Purpose:** Let a person converse with the hub and watch, stop, resume and steer the AI from a plain terminal, with any harness.

**Approach:** Draw the session's events and read keys and lines back as the session's controls, through one shared driver: in place with the standard library (live_session), as a full-screen Textual screen with a scrolling transcript, input history, command completion and a rendered answer (textual_session), or as plain lines (line_repl). Built on the strongest open-source parts, and the decision for every reviewed terminal (arm, part or not adopted with its reason) is recorded in the registry.

**Application question:** What do you want the AI to work on, and what earlier session, if any, should it pick back up?

**Out of scope:** The contract of events and controls and the harness adapters (AI Session Experience), plain data for a separate frontend (Frontend Interface), choosing which structure to show and what is inside it (Structure In View), how a run is answered (the front door), and a consumer's own commands, data and words, which stay in its binding (`commands`, `segments`, `panels`, `front_door`, `represent`, `records`).

- **Problems:**
  - **[The hub runs one input per command](terminal_experience/SPECS.md#hprob-the-hub-runs-one-input-at-a-time-from-a-command-line):** The hub can be run from a command line one input at a time, and each run starts without the earlier ones, so a person cannot try it or steer it by talking with it, answer a question it asks, or see what it is doing between one line and the next.
  - **[The same update is shown twice while the AI works](terminal_experience/SPECS.md#hprob-the-same-update-is-shown-twice-while-the-ai-works):** While a run is in progress the same update appears at the bottom and at the top of the terminal: in the full-screen arm each finished step, helper and queued message was written to the transcript and kept in the live panel, and in the reference terminal a row wider than the screen wrapped, so the in-place redraw erased too few rows and left the previous frame above the new one.
  - **[A person cannot work with the AI while it works](../SPECS.md#hprob-a-person-cannot-work-with-the-ai-while-it-works):** While the AI works the person cannot see what it reads, changes and runs or which helper is acting, cannot stop it without losing the work, resume it, send a correction and see it taken up, or approve a risky step before it happens, and each surface and harness does this differently.
  - **[Every app rebuilds the terminal rules people settled on](terminal_experience/SPECS.md#hprob-every-app-rebuilds-the-terminal-rules-people-settled-on):** An app that polishes its terminal over many rounds of use ends with rules the hub's thin screen does not have: a note typed while the AI works is queued, counted and sent as one next message, a stopped run flushes it and a failed one does not, one closing line comes from structured fields, warnings fold to one line with the rest in a file, a clock shows at every wait over three seconds, the prompt stays at the bottom and everything fits 80 columns. The next app, and the hub's own screen, start again from none of it.
- **Ideals:**
  - **[Converse with the hub in a plain terminal](terminal_experience/SPECS.md#hideal-a-person-can-converse-with-the-hub-in-a-terminal):** A person can converse with the hub in a plain terminal and always see what it is doing and what it asks.
  - **[Work with the AI while it works](../SPECS.md#hideal-a-person-can-work-with-the-ai-while-it-works):** A person can watch, stop, resume, steer and approve the AI while it works, and understand what it did, on any surface and with any harness.
  - **[A terminal screen keeps the rules people settled on](terminal_experience/SPECS.md#hideal-a-terminal-screen-keeps-the-rules-people-settled-on):** A terminal for working with the AI keeps every rule its users settled on over many rounds of use and any app on the hub gets them without rebuilding them.
- **Used by:** [Work with the AI during a session](../SPECS.md#work-with-the-ai-during-a-session)
- **Entry call:** `hubofhubs.run("run-an-ai-session-in-a-terminal", {'lines': ['/quit']})`
- **Selected implementation:** **[Opencode Client Session (the stock opencode terminal draws the hub over its own HTTP API)](terminal_experience/SPECS.md#run-an-ai-session-in-a-terminalopencode_client_session):** The stock opencode V2 terminal client (MIT, TypeScript on OpenTUI) is launched as a separate program on the person's terminal and pointed at the hub's own server (`ahohs opencode-server`, the package opencode_server), which speaks the subset of opencode's HTTP API the client needs over the hub's session harness: loopback only, a random port and a per-run password, the event stream as server-sent events with a heartbeat and replay from the last event id, a projection store of messages, the inbox, permissions and child sessions, monotonic ids, and the experimental routes the client requires. Each step is one tool call (a read is named, an edit carries its diff, a command its text), each helper a child session and a task row that names the helper and the solution it serves, a risky step a permission request with its preview, a refused step an error row with the reason, a stop ends open steps as interrupted so the stopped state shows, a notice is a quiet row in the transcript, the person's message keeps the id the client gave it, and the closing is the answer, one outcome line and the resume command in the shared words of present.py. Usage maps to the session's cost and tokens as the hub reports them. A client plugin shipped as a TypeScript source file in the package data (copied into a per-run folder, never an edit to the client) uses the client's own slots for who the work serves, who the AI acts for, spend against ceilings once half used, the metric before and after, a correction shown as sent then taken up, and the structure overview in the session panel on /structure. The arm host_terminal starts the server, launches the installed client with the per-run folder (its plugin, its settings, its own data and state, its update check and model fetch turned off), and cleans up; the option mode chooses the full-screen interface or the inline one (opencode mini, into the terminal's own scrollback). Without the client the arm reports itself unavailable with the install hint and the best-measured arm stands in. The presentation metric runs the real client on a pseudo-terminal through pyte at the metric's sizes.
- **Latest result:** Live Session (reference terminal) (`live_session`), score 0.89 (5 of 6 cases), 2026-11-12
- **Metric:** **[Measure implementations on real cases](terminal_experience/SPECS.md#metric-for-run-an-ai-session-in-a-terminal-terminal-session):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.3333), (scripted-check, 0.3333), (resource-metering, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[resource-metering](../../self/integrity/measuring_methods/SPECS.md#resource-metering)**
- **Metric:** **[Measure implementations on real cases](terminal_experience/SPECS.md#metric-for-run-an-ai-session-in-a-terminal-terminal-presentation):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.2), (scripted-check, 0.2), (judge-response-quality, 0.2), (second-reading, 0.2), (resource-metering, 0.2)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[Judge response quality](../../intelligence/critical_thinking/response_quality/README.md):** Judge a piece of work against the criteria that apply to it.
    - **[second-reading](../../self/integrity/measuring_methods/SPECS.md#second-reading)**
    - **[resource-metering](../../self/integrity/measuring_methods/SPECS.md#resource-metering)**

### [Choose who answers a pending input](who_answers/README.md) ([`choose-who-answers-a-pending-input`](who_answers/SPECS.md#choose-who-answers-a-pending-input))

**Purpose:** Keep a person's attention for what only that person can answer, and let an AI representative answer the rest in the person's name.

**Approach:** Settle each pending input by what is known of it: what only a person holds goes to the person, a short list of alternatives becomes buttons with the AI's default preselected, an AI default is confirmed, and what is already known or is nobody's to answer is not asked.

**Application question:** Which of these decisions are yours alone, and which may your AI representative settle and tell you afterwards?

**Out of scope:** Whether a risky step needs a person (Decide when to ask a person does that), the order and batch of the asks (Prioritization), carrying an ask to a person and the answer back, and wording the question.

- **Problems:**
  - **[A person is asked what an AI could answer](who_answers/SPECS.md#hprob-a-person-is-asked-what-an-ai-could-answer):** Pending inputs of solutions reach a person whether or not only a person can answer them: a rubric already decided, an answer already on record, a free reversible action, a setting with a default, and asks assigned to an account nobody answers.
- **Ideals:**
  - **[A person answers only what only a person holds](who_answers/SPECS.md#hideal-a-person-answers-only-what-only-a-person-holds):** Money, credentials, calibration verdicts, open reflections and policy preferences are put to the person; everything else is answered by an AI representative in the person's name and told afterwards.
  - **[Asked only when wanted](../SPECS.md#hideal-asked-only-when-the-person-would-want-it):** An AI representative asks a person when that person would want to be asked, and otherwise proceeds or declines.
- **Used by:** [Align with the people served](../../README.md), [Work with the AI during a session](../SPECS.md#work-with-the-ai-during-a-session)
- **Entry call:** `hubofhubs.run("choose-who-answers-a-pending-input", ...)`
- **Selected implementation:** **[By What Only a Person Holds](who_answers/SPECS.md#choose-who-answers-a-pending-inputby_what_only_a_person_holds):** Rules over what is stated of the input, with no model call, in a fixed order: an answer already on record, derivable, covered by a standing answer of the Representative, or nobody's to give is applied by the representative and not asked; money, a credential, a calibration verdict, an open reflection or a policy preference goes to the person, as buttons when the solution names two or more alternatives; a declared default or an input nobody asks an end user is applied; two or more named alternatives become buttons; an AI default is confirmed, by the representative only when reversible, free and internal. Its decision comes back in the shape of Decide when to ask a person.
- **Latest result:** By What Only a Person Holds (`by_what_only_a_person_holds`), score 0.99 (40 of 40 cases), 2026-12-20
- **Metric:** **[Measure implementations on real cases](who_answers/SPECS.md#metric-for-choose-who-answers-a-pending-input):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.3333), (scripted-check, 0.3333), (resource-metering, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[resource-metering](../../self/integrity/measuring_methods/SPECS.md#resource-metering)**

## One level below

This intent is implemented by the sub-intents and solutions below it; each shows whether it goes deeper.

- **[Connect a frontend to an AI session](frontend_interface/README.md)** (solution with implementations): Let any frontend that is not a terminal draw and steer an AI session from plain data, without knowing the harness or the terminal.
- **[Show which solutions the AI works on](structure_in_view/README.md)** (solution with implementations): Let a person see which solutions the AI is working on and what each sub-agent does there, on any interface, with detail only when they look for it.
- **[Run an AI session in a terminal](terminal_experience/README.md)** (solution with implementations): Let a person converse with the hub and watch, stop, resume and steer the AI from a plain terminal, with any harness.
- **[Choose who answers a pending input](who_answers/README.md)** (solution with implementations): Keep a person's attention for what only that person can answer, and let an AI representative answer the rest in the person's name.

## Specification files

- Specifications beside the code: [hubofhubs/consciousness/ai_session_experience/frontend_interface](frontend_interface/README.md), [hubofhubs/consciousness/ai_session_experience/structure_in_view](structure_in_view/README.md), [hubofhubs/consciousness/ai_session_experience/terminal_experience](terminal_experience/README.md), [hubofhubs/consciousness/ai_session_experience/who_answers](who_answers/README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)
- Specifications: [intent.csv](intent.csv)
- This intent's solutions, problems and ideals are kept in the folders beside the code listed above; `esoi specs where ID` names the file of any specification

*Generated from the CSV files beside this page by `esoi readmes`. Edit the CSV files, not this page.*
