# Specifications of terminal_experience

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [AI Session Experience](../SPECS.md#ai_session_experience)

## Problems

### hprob-the-hub-runs-one-input-at-a-time-from-a-command-line

<!-- esoi-base: name=ff84f819 description=d0323276 who_has_it=422ff528 significance=e8e80c6b impediment=6d1dff27 workarounds=17433b18 solution_ids=dbacb1fc ideal_ids=3912b917 parent_problem_ids=649253c0 -->

**Name:** The hub runs one input per command

**Description:** The hub can be run from a command line one input at a time, and each run starts without the earlier ones, so a person cannot try it or steer it by talking with it, answer a question it asks, or see what it is doing between one line and the next.

**Who has it:** People trying the hub or working with it from a terminal.

**Significance:** A person who cannot converse with the hub tries fewer inputs, answers its questions late or not at all, and judges it on one reply.

**Impediment:** A conversation needs the work, the questions and the commands drawn as they happen, and the same front door a script uses, so the session cannot reach into the hub's parts.

**Workarounds:** A one-shot command per input, and scripts that call the front door in a loop; neither draws the work or a question for a person to answer.

**Solution ids:**
- [run-an-ai-session-in-a-terminal](#run-an-ai-session-in-a-terminal) (Run an AI session in a terminal)

**Ideal ids:**
- [hideal-a-person-can-converse-with-the-hub-in-a-terminal](#hideal-a-person-can-converse-with-the-hub-in-a-terminal) (Converse with the hub in a plain terminal)

**Parent problem ids:**
- [hprob-ai-treats-every-person-alike](../../../SPECS.md#hprob-ai-treats-every-person-alike) (Every person treated alike)

> Not filled in (add a line such as `**Constraints:** text` to fill one): Constraints.

### hprob-the-same-update-is-shown-twice-while-the-ai-works

<!-- esoi-base: name=2129540d description=02a33d1d who_has_it=62bb63fe significance=3323c5ab impediment=9f14c841 workarounds=d71ab8f6 solution_ids=dbacb1fc ideal_ids=3912b917 parent_problem_ids=649253c0 -->

**Name:** The same update is shown twice while the AI works

**Description:** While a run is in progress the same update appears at the bottom and at the top of the terminal: in the full-screen arm each finished step, helper and queued message was written to the transcript and kept in the live panel, and in the reference terminal a row wider than the screen wrapped, so the in-place redraw erased too few rows and left the previous frame above the new one.

**Who has it:** People watching an AI run from a terminal.

**Significance:** A person reads the same line twice, cannot tell whether it happened twice, and loses the one place to look for what is happening now.

**Impediment:** Two regions share one stream of events, and the screen's real width and height are known only to the terminal, so a frame that fits on paper can still wrap or overflow and break the redraw.

**Workarounds:** Hiding one of the two regions, which loses either the live view or the record.

**Solution ids:**
- [run-an-ai-session-in-a-terminal](#run-an-ai-session-in-a-terminal) (Run an AI session in a terminal)

**Ideal ids:**
- [hideal-a-person-can-converse-with-the-hub-in-a-terminal](#hideal-a-person-can-converse-with-the-hub-in-a-terminal) (Converse with the hub in a plain terminal)

**Parent problem ids:**
- [hprob-ai-treats-every-person-alike](../../../SPECS.md#hprob-ai-treats-every-person-alike) (Every person treated alike)

> Not filled in (add a line such as `**Constraints:** text` to fill one): Constraints.

### hprob-every-app-rebuilds-the-terminal-rules-people-settled-on

<!-- esoi-base: name=5265ada4 description=38308b8a who_has_it=5da3b8e3 significance=cc9c9e64 impediment=2f582499 workarounds=2640751e solution_ids=dbacb1fc ideal_ids=75467efd parent_problem_ids=649253c0 -->

**Name:** Every app rebuilds the terminal rules people settled on

**Description:** An app that polishes its terminal over many rounds of use ends with rules the hub's thin screen does not have: a note typed while the AI works is queued, counted and sent as one next message, a stopped run flushes it and a failed one does not, one closing line comes from structured fields, warnings fold to one line with the rest in a file, a clock shows at every wait over three seconds, the prompt stays at the bottom and everything fits 80 columns. The next app, and the hub's own screen, start again from none of it.

**Who has it:** People who work with an AI in a terminal built on the hub, and the teams that build those terminals.

**Significance:** Each rule was a complaint once. A screen without them loses a typed note, shows two clocks, hides a stop, or buries the work under warnings, and a person stops trusting what it says.

**Impediment:** The rules are small, many and interact (the queue, the question, the stop and the error each change what happens to a note), so they are found by use and lost when a screen is rewritten; the generic ones are tangled in one app's own objects.

**Workarounds:** Rewriting the rules in each app; a thin hub screen that leaves them out.

**Solution ids:**
- [run-an-ai-session-in-a-terminal](#run-an-ai-session-in-a-terminal) (Run an AI session in a terminal)

**Ideal ids:**
- [hideal-a-terminal-screen-keeps-the-rules-people-settled-on](#hideal-a-terminal-screen-keeps-the-rules-people-settled-on) (A terminal screen keeps the rules people settled on)

**Parent problem ids:**
- [hprob-ai-treats-every-person-alike](../../../SPECS.md#hprob-ai-treats-every-person-alike) (Every person treated alike)

> Not filled in (add a line such as `**Constraints:** text` to fill one): Constraints.

## Ideals

### hideal-a-person-can-converse-with-the-hub-in-a-terminal

<!-- esoi-base: name=d5643989 principle=018b015d state_description=814bd88a hints_of_measurement=6c273adf problem_ids=b9bb57f1 solution_ids=dbacb1fc parent_ideal_ids=1293bc8f -->

**Name:** Converse with the hub in a plain terminal

**Principle:** A person can converse with the hub in a plain terminal and always see what it is doing and what it asks.

**State description:** Each line a person types is answered, the work behind each answer can be seen on request, every question the hub asks is shown where the person will see it and answered by the next line, and the session ends when the person leaves. While the AI works, each piece of information has one home: the live area shows what is happening now (running steps, helpers, elapsed time, cost, a message not yet taken up) and the scrolling transcript keeps what is finished and worth keeping, so nothing is shown in both at once and no old frame stays above the new one.

**Hints of measurement:** Scripted sessions: every turn is answered, every question is answered, the session ends cleanly.

**Problem ids:**
- [hprob-the-hub-runs-one-input-at-a-time-from-a-command-line](#hprob-the-hub-runs-one-input-at-a-time-from-a-command-line) (The hub runs one input per command)
- [hprob-the-same-update-is-shown-twice-while-the-ai-works](#hprob-the-same-update-is-shown-twice-while-the-ai-works) (The same update is shown twice while the AI works)

**Solution ids:**
- [run-an-ai-session-in-a-terminal](#run-an-ai-session-in-a-terminal) (Run an AI session in a terminal)

**Parent ideal ids:**
- [HI5](../../../SPECS.md#hi5) (Every part earns its place in the whole)

### hideal-a-terminal-screen-keeps-the-rules-people-settled-on

<!-- esoi-base: name=6dea1ed7 principle=68d0638f state_description=1fb771c9 hints_of_measurement=7a26fbed problem_ids=97e749f5 solution_ids=dbacb1fc parent_ideal_ids=1293bc8f -->

**Name:** A terminal screen keeps the rules people settled on

**Principle:** A terminal for working with the AI keeps every rule its users settled on over many rounds of use and any app on the hub gets them without rebuilding them.

**State description:** A note typed while the AI works is the person's own line, counted until taken up, combined with the others into one next message, flushed by a stop, held back after an error and never sent as the answer to a question not yet read. A run ends in one closing line from structured fields only, with the metric before and after shown once above it. Warnings are one short line each with the rest in a log file. One clock and one elapsed format are used everywhere, with a clock at every wait over three seconds. The prompt is docked at the bottom, the transcript follows the newest output until the person scrolls away and selects by dragging, the keys that do something are listed whole, Ctrl+C copies or stops or asks twice to quit, text that carries information reaches 4.5 to 1 contrast, and everything fits 80 columns with no sideways scrollbar.

**Hints of measurement:** Scripted sessions on a fake worker that emits contract events: each rule has a test, and the arm passes the same scripted sessions as the other arms.

**Problem ids:**
- [hprob-every-app-rebuilds-the-terminal-rules-people-settled-on](#hprob-every-app-rebuilds-the-terminal-rules-people-settled-on) (Every app rebuilds the terminal rules people settled on)

**Solution ids:**
- [run-an-ai-session-in-a-terminal](#run-an-ai-session-in-a-terminal) (Run an AI session in a terminal)

**Parent ideal ids:**
- [HI5](../../../SPECS.md#hi5) (Every part earns its place in the whole)

## Solutions

### run-an-ai-session-in-a-terminal

<!-- esoi-base: name=b08f30ab approach=52cfa1c4 purpose=663aad09 description=295d049f out_of_scope=d35ae674 measures_of_success=34a2f4be milestones=51a05417 knowledge=9ff9e30c tags=abf43603 parameters=a8f93df7 inputs=f291e573 outputs=6b4d79e6 effects=d1110731 usage_notes=acbec03f application_question=f1c29872 problem_ids=7273fa69 ideal_ids=5c801805 metric_ids=c60011b9 implementations=86a7edb6 interface_name=f4b46bd9 selected=44870eed authoritative_metric_id=23f51ec3 milestones_sentence=6002d784 -->

> Chosen now: [Opencode Client Session (the stock opencode terminal draws the hub over its o...](#run-an-ai-session-in-a-terminalopencode_client_session) (it is the one selected). [Textual Session (full-screen terminal)](#run-an-ai-session-in-a-terminaltextual_session) is a challenger at free.

**Name:** Run an AI session in a terminal

**Approach:** Draw the session's events and read keys and lines back as the session's controls, through one shared driver: in place with the standard library (live_session), as a full-screen Textual screen with a scrolling transcript, input history, command completion and a rendered answer (textual_session), or as plain lines (line_repl). Built on the strongest open-source parts, and the decision for every reviewed terminal (arm, part or not adopted with its reason) is recorded in the registry.

**Purpose:** Let a person converse with the hub and watch, stop, resume and steer the AI from a plain terminal, with any harness.

**Description:** Lets a person work with the AI from a plain terminal: converse with the hub line by line, or watch any harness live, with each step and helper in place, Escape to stop and keep the session, resume, a correction shown as sent and taken up, a risky step waiting for y or n, the structure of the work as lines, and the closing report. As a command (`ahohs`, `ahohs work`) it runs a goal on a real harness, or asks for one, and a follow-up continues the session; it shows the structure tree only on request, the ceilings against spend and time, the hub's own stop decision in one line, and who the AI acts for.

**Out of scope:** The contract of events and controls and the harness adapters (AI Session Experience), plain data for a separate frontend (Frontend Interface), choosing which structure to show and what is inside it (Structure In View), how a run is answered (the front door), and a consumer's own commands, data and words, which stay in its binding (`commands`, `segments`, `panels`, `front_door`, `represent`, `records`).

**Measures of success:** Share of scripted sessions right: every typed line reaches the front door, stop then resume loses nothing, a steer is taken up in the next call and shown, helpers show with their parent, a risky step waits, the same script passes on two harnesses.

**Milestones:**
- requirements-docs-explanation [metric=metric-terminal-session@tier-2]
  - **Sentence:** The requirements of docs/explanation/working-with-the-ai-while-it-works.md that a scripted session can show are met on the hub's loop and on a stream session (authoritative metric metric-terminal-session).

**Knowledge:** Placement against siblings: the other two children draw the same events for something that is not a terminal (Frontend Interface) or decide what structure is worth showing (Structure In View); the terminal is the reference surface, so it keeps the existing code and the existing scripted metric, and its arms compete on keys, redraw and the line REPL baseline. Compared with Claude Code, Codex CLI, opencode, Aider and others on 2026-11-10 (registry area terminal_agent_experience). Adoption decisions per finding: registry area terminal_agent_experience, columns adoption, adopted_as and adoption_reason (licences read at the source on 2026-11-10); the Textual arm is built on the Textual and Rich libraries (MIT), with the consumer's own Textual screen as its starting point. Selection: live_session and textual_session tie on every scripted and real-terminal case, so the incumbent stays (esoi select --promote finds no clear winner). Selection, 2026-11-12: the selected terminal is opencode_client_session because the cascade of metric-terminal-presentation chooses it, not because of anyone's preference: on the cases every arm can be driven through (the stage common) it scores highest, with the capability probes of the screen (a command palette, many commands, sessions, tabs, going into helpers, a marker per kind of update) run on every arm including the stock clients, and the owner's trial verdicts enter as the human trial stage (the component terminal_trial), which the stage requires: an arm with a recorded limit is not selectable until a later verdict replaces it. `esoi cascade run-an-ai-session-in-a-terminal` shows the numbers. A consumer may keep its own line terminal as a fallback through its own switch.

**Tags:** [{"tag": "ansi-terminal-assumed", "risk_ids": ["R4"]}, {"tag": "shared-session-contract", "risk_ids": ["R1", "R2", "R3"]}]

**Parameters:**
- prompt_text (the prompt text shown to the person, '> ' when none is given)
- line_width (the width lines are wrapped to, 100 when none is given)

**Inputs:**
- harness (a harness, with start and control)
- goal (a goal)
- text_stream (a text stream)
- key_source (an optional key source)
- earlier_session (an earlier session to resume)
- lines (for converse, lines)
- front_door (for converse, a front door)

**Outputs:**
- written_text (the text written)
- session_report (a SessionReport: last Finished, every run, all events, the controls and whether each was taken)
- structure_lines (for the structure, plain lines)

**Effects:**
- harness_thread (runs the harness in a thread)
- key_reading (reads keys: Escape, Ctrl-C, lines)
- stream_writes (writes to the stream it is given)
- redraw (redraws in place only on a terminal)

**Usage notes:** Contract: hubofhubs/consciousness/ai_session_experience/session_events.py. The command: hubofhubs/consciousness/ai_session_experience/terminal_experience/work.py (`ahohs work`, bare `ahohs`). Demo with no model: python -m hubofhubs.consciousness.ai_session_experience.terminal_experience.live --demo loop. Requirements and research: docs/explanation/working-with-the-ai-while-it-works.md.

**Application question:** What do you want the AI to work on, and what earlier session, if any, should it pick back up?

**Problem ids:**
- [hprob-the-hub-runs-one-input-at-a-time-from-a-command-line](#hprob-the-hub-runs-one-input-at-a-time-from-a-command-line) (The hub runs one input per command)
- [hprob-the-same-update-is-shown-twice-while-the-ai-works](#hprob-the-same-update-is-shown-twice-while-the-ai-works) (The same update is shown twice while the AI works)
- [hprob-a-person-cannot-work-with-the-ai-while-it-works](../../SPECS.md#hprob-a-person-cannot-work-with-the-ai-while-it-works) (A person cannot work with the AI while it works)
- [hprob-every-app-rebuilds-the-terminal-rules-people-settled-on](#hprob-every-app-rebuilds-the-terminal-rules-people-settled-on) (Every app rebuilds the terminal rules people settled on)

**Ideal ids:**
- [hideal-a-person-can-converse-with-the-hub-in-a-terminal](#hideal-a-person-can-converse-with-the-hub-in-a-terminal) (Converse with the hub in a plain terminal)
- [hideal-a-person-can-work-with-the-ai-while-it-works](../../SPECS.md#hideal-a-person-can-work-with-the-ai-while-it-works) (Work with the AI while it works)
- [hideal-a-terminal-screen-keeps-the-rules-people-settled-on](#hideal-a-terminal-screen-keeps-the-rules-people-settled-on) (A terminal screen keeps the rules people settled on)

**Metric ids:**
- [metric-terminal-presentation](#metric-for-run-an-ai-session-in-a-terminal-terminal-presentation)
- [metric-terminal-session](#metric-for-run-an-ai-session-in-a-terminal-terminal-session)

**Implementations:**
- [live_session](#run-an-ai-session-in-a-terminallive_session) (Live Session (reference terminal))
- [line_repl](#run-an-ai-session-in-a-terminalline_repl) (Line REPL (ahohs chat))
- [textual_session](#run-an-ai-session-in-a-terminaltextual_session) (Textual Session (full-screen terminal))
- [polished_session](#run-an-ai-session-in-a-terminalpolished_session) (Polished Session (full-screen terminal with the settled screen rules))
- [acp_client_session](#run-an-ai-session-in-a-terminalacp_client_session) (ACP Client Session (an existing agent terminal draws the hub))
- [adopted_session](#run-an-ai-session-in-a-terminaladopted_session) (Adopted Session (the interface of an existing terminal agent))
- [opencode_client_session](#run-an-ai-session-in-a-terminalopencode_client_session) (Opencode Client Session (the stock opencode terminal draws the hub over its o...)

**Interface name:** Conversing

**Selected:** [opencode_client_session](#run-an-ai-session-in-a-terminalopencode_client_session) (Opencode Client Session (the stock opencode terminal draws the hub over its o...)

**Authoritative metric id:** [metric-terminal-presentation](#metric-for-run-an-ai-session-in-a-terminal-terminal-presentation)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

## Implementations

### run-an-ai-session-in-a-terminal:line_repl

<!-- esoi-base: name=e69dc33d description=3a86b06c advantages=1122c82e disadvantages=fcf6cce3 artifacts=66eb1bc7 solution_id=dbacb1fc -->

**Name:** Line REPL (ahohs chat)

**Description:** Prompts, reads a line, runs it through the front door and draws the interim updates, the answer, the summary of the work and any question as plain text. Commands: /help, /trail, /later, /quit.

**Advantages:** Standard library only and works over any pipe, so a script can drive it.

**Disadvantages:** Each line is its own run because the front door takes no history, and the screen cannot replace a line in place.

**Artifacts:**
- [hubofhubs/consciousness/ai_session_experience/terminal_experience/repl.py](repl.py)

**Solution id:** [run-an-ai-session-in-a-terminal](#run-an-ai-session-in-a-terminal) (Run an AI session in a terminal)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### run-an-ai-session-in-a-terminal:live_session

<!-- esoi-base: name=1340ec37 description=84bbc299 advantages=27f4728e disadvantages=19353e9b artifacts=1a6aee1a solution_id=dbacb1fc -->

**Name:** Live Session (reference terminal)

**Description:** Runs any harness in a thread and draws its events in place on a terminal (plain lines elsewhere): current steps, a sub-agent tree, messages sent and taken up, a risky step waiting for y or n, elapsed time and cost; Escape or Ctrl-C stops and keeps the session, resume continues it, and the closing report lists what changed, what is left and the command that resumes. The structure tree (Tab, arrows) and the authority in force open only on request; the header shows spend and time against the ceilings; the soft limit and the hub's stop decision are one line each; a typed line after a run continues the session and `/harness` switches harness between runs (`WorkTerminal`, `ahohs work`). Going into the agents of a run is the shared agent_focus.py (the agent tree as a person walks it: Up and Down pick a helper, Right goes into it, Left goes up one level, a breadcrumb always says where, a typed line and Escape in a helper are aimed at that helper, and a finished helper stays enterable with its result shown once), drawn the same at every depth.

**Advantages:** Stdlib only; one driver for the hub loop, a stream session or any Harness; every control is shown as taken or not available; the same events replay to the same screen.

**Disadvantages:** Redraw assumes an ANSI terminal (every row is cut to the terminal's current width and the block to its height, so the erase counts rows right); a line editor is minimal (no history, no multi-line); stopping the hub loop waits for the model call in flight.

**Artifacts:**
- [hubofhubs/consciousness/ai_session_experience/terminal_experience/live.py](live.py)

**Solution id:** [run-an-ai-session-in-a-terminal](#run-an-ai-session-in-a-terminal) (Run an AI session in a terminal)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### run-an-ai-session-in-a-terminal:textual_session

<!-- esoi-base: name=383f3c96 description=7d44311e advantages=4b6d90cd disadvantages=f52e8080 artifacts=74b78c08 solution_id=dbacb1fc -->

**Name:** Textual Session (full-screen terminal)

**Description:** The shared session driver drawn as a full-screen Textual application (MIT licence): a header, a scrolling transcript of the run, a live panel with the current steps, helpers and structure, an input line with history and slash-command completion, a question answered by one key, Escape to stop and keep the session, a steer shown as queued then taken up (the transcript keeps what finished, the panel only what is running now), and the final answer rendered as markdown with the rich library. One application stays open across follow-ups and harness switches (`ahohs work`); headless it writes the transcript to the stream it is given. Going into the agents of a run is the shared agent_focus.py (the agent tree as a person walks it: Up and Down pick a helper, Right goes into it, Left goes up one level, a breadcrumb always says where, a typed line and Escape in a helper are aimed at that helper, and a finished helper stays enterable with its result shown once), drawn the same at every depth.

**Advantages:** Scrollback of the whole run inside the screen, mouse and Page keys, input history, command completion and a rendered answer; the same controls as the reference terminal because the driver is shared; falls back to the standard-library arm where Textual is not installed.

**Disadvantages:** Needs the textual library (extra textual); a full-screen application replaces the terminal's own scrollback until it closes (the transcript is printed again on exit); stopping the hub loop still waits for the model call in flight.

**Artifacts:**
- [hubofhubs/consciousness/ai_session_experience/terminal_experience/textual_session.py](textual_session.py)

**Solution id:** [run-an-ai-session-in-a-terminal](#run-an-ai-session-in-a-terminal) (Run an AI session in a terminal)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### run-an-ai-session-in-a-terminal:polished_session

<!-- esoi-base: name=b7dbea95 description=8fc0e0bd advantages=4cc3d0d0 disadvantages=dd0a7064 artifacts=1b9dea49 solution_id=dbacb1fc -->

**Name:** Polished Session (full-screen terminal with the settled screen rules)

**Description:** The shared session driver drawn on a polished full-screen Textual application, brought down from a consumer's long-polished terminal and driven only by the hub's own contract (session events in, typed controls out): the prompt docked at the bottom, a transcript that follows the newest output until the person scrolls away and selects text by dragging, one activity row with a clock once a wait passes three seconds, a calm per-run work panel (about three rows a run, tighter with more runs) and a run detail with the full history and a follow toggle, a note typed while the AI works shown as the person's own line and counted until taken up (several notes combine into one next message, a stopped run flushes them, a failed run starts no new message, and a note is never sent as the answer to a question not yet read), one closing line from structured fields only with the metric before and after shown once above it, warnings folded to one short line each with the rest in a log file, a key line of whole hints (Esc only while the AI works), a command menu with slash completion, and Ctrl+C that copies, stops, or asks twice to quit. A consumer binds its own commands, header segments, panel rows, metric lines, saving and menu choices through the options of `WorkTerminal` and the arm's constructor. Going into the agents of a run is the shared agent_focus.py (the agent tree as a person walks it: Up and Down pick a helper, Right goes into it, Left goes up one level, a breadcrumb always says where, a typed line and Escape in a helper are aimed at that helper, and a finished helper stays enterable with its result shown once), drawn the same at every depth.

**Advantages:** The rules a person asked for over many rounds of use are kept in one place and each is tested headless; the transcript keeps what finished and the panel what is happening now; the one clock and one closing shape are the same on every harness; a consumer reuses the screen with bindings instead of rebuilding it.

**Disadvantages:** Needs the textual library (extra textual); not yet selected, because the choice of the arm bare `ahohs` opens is the owner's, decided by a presentation metric; a larger surface (about 2,400 lines) than the thin Textual arm; the clock counts from the start of each run, so a follow-up run starts it again; stopping the hub loop still waits for the model call in flight.

**Artifacts:**
- [hubofhubs/consciousness/ai_session_experience/terminal_experience/polished/session.py](polished/session.py)

**Solution id:** [run-an-ai-session-in-a-terminal](#run-an-ai-session-in-a-terminal) (Run an AI session in a terminal)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### run-an-ai-session-in-a-terminal:acp_client_session

<!-- esoi-base: name=61f6a55c description=db11c390 advantages=6a9816c0 disadvantages=560960b0 artifacts=8588b977 solution_id=dbacb1fc -->

**Name:** ACP Client Session (an existing agent terminal draws the hub)

**Description:** An installed open-source ACP terminal client, by default Toad, is launched as a separate program on the person's terminal and pointed at `ahohs acp`, which serves the hub's session harness over the Agent Client Protocol (JSON-RPC 2.0 on stdio): each step is a tool call updated in place by its step id (read, edit and run kinds mapped), each helper a tool call titled with the helper and its solution, the solution, milestone, who the AI acts for, the ceilings and the metric before are the first message and plan, a risky step is a permission request showing its preview (approve or refuse), session/cancel is Stop, session/load is Resume, the hub's `_session/steering` extension is Steer (shown as taken up in a message line), and the closing report with the changed files and the metric after is the last message and the stop reason. The client command is set by the option client or the environment variable AHOHS_ACP_CLIENT; without Toad on the path or the SDK installed the arm is reported unavailable and the best-measured arm stands in, with the reason.

**Advantages:** One mature screen (Toad, by the author of Textual) and its keys, scrolling and rendering instead of ours, which keeps improving without hub work; the same client draws any agent, so a person keeps one terminal for the hub and other agents; the hub's loop, stream and native harnesses all reach it through the one agent module; the protocol is open (agentclientprotocol.com) and the SDK is Apache-2.0.

**Disadvantages:** Toad is AGPL-3.0, so it is only launched as a separate program, never imported, vendored or made a dependency, and the person installs it themselves; the screen is the client's, so the hub cannot change how it looks; the protocol ceiling: the structure tree on request, a live spend-against-ceiling gauge and stopping one helper cannot be shown or sent (a client cancels only the whole turn, and a correction is a message line, not a state on the sent message); needs the optional extra acp and a recent Python for the client; the presentation checks that read the client's own screen (rows, contrast, repaints, hints) need the client in a pseudo-terminal and are marked not run unless it is installed.

**Artifacts:**
- [hubofhubs/consciousness/ai_session_experience/terminal_experience/acp_client_session.py](acp_client_session.py)

**Solution id:** [run-an-ai-session-in-a-terminal](#run-an-ai-session-in-a-terminal) (Run an AI session in a terminal)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### run-an-ai-session-in-a-terminal:adopted_session

<!-- esoi-base: name=c825ead4 description=3f6d4061 advantages=d53c231b disadvantages=446454af artifacts=6518b678 solution_id=dbacb1fc -->

**Name:** Adopted Session (the interface of an existing terminal agent)

**Description:** The shared session driver drawn on a full-screen interface adopted from an existing open-source terminal agent: the Textual interface of Mistral Vibe at release v2.26.1 (Apache-2.0), vendored and trimmed in `vendored_vibe_ui/` with its licence text and an entry in the NOTICE file, and driven only by the hub's contract through an adapter (session events in, the typed entries that interface already draws, typed controls out). It brings that interface's finish: streamed markdown and reasoning, one tool-call row per step updated in place by its step id, the diff renderer, approval and question screens, the helper list and each helper's transcript, the loading line, the input with history and slash-command completion, and a note typed while the AI works shown once as sent (queued) and then as taken up. The hub adds what the base lacks: who the AI acts for in the header, the structure of the solutions the work serves one key away (Tab), time and spend in the header (a ceiling named once half used), the metric before and after and the command that resumes in the closing, each once. Escape or Ctrl+C stops and keeps the session, resume continues it, y and n answer a question; headless it writes the plain transcript to the stream it is given. The screen libraries load only when the arm runs (extra adopted_ui: textual and pydantic). Going into the agents of a run is the shared agent_focus.py (the agent tree as a person walks it: Up and Down pick a helper, Right goes into it, Left goes up one level, a breadcrumb always says where, a typed line and Escape in a helper are aimed at that helper, and a finished helper stays enterable with its result shown once), drawn the same at every depth. The list of helpers under the input shows the agents one level below the one in view and its transcript view keeps the input, so what is typed there goes to that helper.

**Advantages:** The finish of a screen its upstream polished over many releases (markdown and reasoning streaming, tool rows, diffs, approval and question screens, helper views, input editing) arrives without being written here, and the hub's own events and controls drive it unchanged; the widgets stay as upstream wrote them, with the hub's strings and behaviour in a thin binding layer, so the comparison with the project's own screens is a comparison of finish, not of effort; Apache-2.0 allows the copy with its licence and notice.

**Disadvantages:** A frozen snapshot: upstream later replaced this interface with a Rust one, so there are no fixes to merge and every change is made here; it carries about 10,700 lines of vendored Python in 60 files and a stylesheet of about 1,400 lines (the interface it was cut from is 98 files and about 26,000 lines), beside about 1,100 lines of the hub's own adapter and binding layer, in a folder named vendor that the structure rules treat as third-party code; needs textual and pydantic (extra adopted_ui) and Python 3.12 or later (upstream syntax), so the stand-in falls back without them; upstream draws with the terminal's own palette, whose contrast cannot be known, so the arm sets its own colours; a step carries a label and not its change, so the diff renderer has nothing to draw for a hub step until a harness reports what changed; not selected, because the presentation metric decides which arm bare ahohs opens.

**Artifacts:**
- [hubofhubs/consciousness/ai_session_experience/terminal_experience/adopted_session/session.py](adopted_session/session.py)

**Solution id:** [run-an-ai-session-in-a-terminal](#run-an-ai-session-in-a-terminal) (Run an AI session in a terminal)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### run-an-ai-session-in-a-terminal:opencode_client_session

<!-- esoi-base: name=f6b14e37 description=0431947c advantages=067129d1 disadvantages=61130f8c artifacts=2d3aa466 solution_id=dbacb1fc -->

**Name:** Opencode Client Session (the stock opencode terminal draws the hub over its own HTTP API)

**Description:** The stock opencode V2 terminal client (MIT, TypeScript on OpenTUI) is launched as a separate program on the person's terminal and pointed at the hub's own server (`ahohs opencode-server`, the package opencode_server), which speaks the subset of opencode's HTTP API the client needs over the hub's session harness: loopback only, a random port and a per-run password, the event stream as server-sent events with a heartbeat and replay from the last event id, a projection store of messages, the inbox, permissions and child sessions, monotonic ids, and the experimental routes the client requires. Each step is one tool call (a read is named, an edit carries its diff, a command its text), each helper a child session and a task row that names the helper and the solution it serves, a risky step a permission request with its preview, a refused step an error row with the reason, a stop ends open steps as interrupted so the stopped state shows, a notice is a quiet row in the transcript, the person's message keeps the id the client gave it, and the closing is the answer, one outcome line and the resume command in the shared words of present.py. Usage maps to the session's cost and tokens as the hub reports them. A client plugin shipped as a TypeScript source file in the package data (copied into a per-run folder, never an edit to the client) uses the client's own slots for who the work serves, who the AI acts for, spend against ceilings once half used, the metric before and after, a correction shown as sent then taken up, and the structure overview in the session panel on /structure. The arm host_terminal starts the server, launches the installed client with the per-run folder (its plugin, its settings, its own data and state, its update check and model fetch turned off), and cleans up; the option mode chooses the full-screen interface or the inline one (opencode mini, into the terminal's own scrollback). Without the client the arm reports itself unavailable with the install hint and the best-measured arm stands in. The presentation metric runs the real client on a pseudo-terminal through pyte at the metric's sizes.

**Advantages:** The screen, its keys, scrolling, markdown and diff rendering are a maintained product's, improving without hub work; the person's usual agent terminal draws the hub too, with the full-screen and the inline interfaces on offer; a permission prompt, a diff view, sub-agent navigation and a transcript of every step come from the client; the server is standard library only (no extra install); the client is MIT, so it can be named and launched freely, and it is never bundled.

**Disadvantages:** The server API is unversioned and marked experimental, and the client calls experimental routes at every start, so a client release can break the arm without a hub change (the tested client version is named in the availability message and another major version is warned about); the client is a separate 258 MB program the person installs (the npm package carries a compiled binary for each platform); the hub copies about 15 request shapes and 24 event shapes from the client with no contract to check them against; what the client cannot show is the protocol ceiling: the hub's own key hints (it says esc interrupt, not stop), a permission row that names approve and refuse, a spend gauge or the structure tree without the plugin, the sidebar below 121 columns, plugin slots and settings in the inline interface, and stopping one helper (no control names one); the client's own footer shows the session cost at cent precision and its own tokens figure; its look is its own: the goal is drawn behind a left bar and not the hub's prompt glyph, and its spinner and border colours fall below the metric's contrast bounds; the first screen takes a moment while the client starts; obtainability and pinning (stated on 2026-11-12, not a weight in the metric): the client is a separate program the hub cannot ship, its server API is unversioned and moves between releases (only 2.2.7 is tested, and a newer release found on the path is a different product line with another command line), so the person installs and pins it themselves and the arm stands down for the best measured arm when it is missing; whether it is selected is decided by the presentation metric.

**Artifacts:**
- [hubofhubs/consciousness/ai_session_experience/terminal_experience/opencode_client_session.py](opencode_client_session.py)

**Solution id:** [run-an-ai-session-in-a-terminal](#run-an-ai-session-in-a-terminal) (Run an AI session in a terminal)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

## Metrics

### Metric for Run an AI session in a terminal (terminal-session)

<!-- esoi-base: purpose=d6583c13 limitations=13fd8892 cascading_conditionals=84d76773 formula=1f00d1f7 cascading_conditionals_when=ec4bcc2b solution_ids=dbacb1fc measuring_solution_ids=3fbb6d3b ideal_ids=3912b917 command=dbd8838d parent_metric_ids=23f51ec3 -->

**Metric id:** metric-terminal-session · **Measures:** [run-an-ai-session-in-a-terminal](#run-an-ai-session-in-a-terminal)

**Formula:** [(measurement-harness, 0.3333), (scripted-check, 0.3333), (resource-metering, 0.3333)]

> **Measured by:**
>
> - **measurement-harness** ([measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness))
> - **scripted-check** ([scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check))
> - **resource-metering** ([resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering))

**Purpose:** One number: the share of scripted-stdin sessions that come out right (every turn reaches the front door in order, nothing a person typed is lost, a question is answered by the next line, the wanted text is shown, the session ends cleanly), balanced with time by [balance.terminal_session]; weights and budgets fixed in esoi.toml before any arm was scored. Kinds of case, as case sources of one component: turn, command, ask, exit (evaluation/terminal_session/build_cases.py). First stage, model-free: a stub front door answers each line from the case, so the check costs nothing. Later stages (a real offline run of the whole hub, a person's trial) rise in fidelity and keep this number. Added case kind attend (live helper reported by the loop itself, a stop during a slow model call, a tree of solution workers, the structure toggled and opened, ceilings, the soft-limit and stop-decision lines, the end of a run, a follow-up that continues the session, a harness switch, the no-goal prompt and the Representative, beside the earlier scenarios) (evaluation/terminal_session/sessions.py): scripted sessions on the hub's own loop (a scripted completion behind the loop runner) and on a fake that keeps the stream runner's contract, each scored by named checks against requirement ids X1 to X23 of docs/explanation/working-with-the-ai-while-it-works.md; the share of cases right is the number, and per-requirement shares are reported. Added case kinds on 2026-11-10: documented (nine scenarios taken from what the reviewed terminals document and from the consumer's requirement tests, driven with raw stream-json lines and typed events that know no arm: a refused command shows its reason, a helper's file counts as changed, a run is not met while a helper works, the first seconds show a start, a message is queued until read, a helper's question names the helper, the answer's markdown is rendered, a stopped run keeps its work and names the resume command, a run that changed nothing says so) and pty (the real entry point: `ahohs work` on a pseudo-terminal, python pty, with a real fast-tier session on the Claude CLI login, nine scenarios: complete run, Escape then resume, steer, structure open, follow-up, harness switch, a refused command, a long markdown answer, input history; a key is sent when a file appears, a run is over when its worker process is gone, what the person saw is the text the terminal printed; evaluation/terminal_session/pty_stage.py). Run the real stage with `--max-calls`. The real stage runs with --max-calls (esoi run terminal_session --impl <arm> --record --max-calls 40). Cannot see: Few invented sessions against a stub front door: it shows the loop holds, not that a person finds the screen clear. The pseudo-terminal stage has no terminal emulator, so what stays on a full-screen screen (scrollback, a menu, the mouse) is not judged, only the text the terminal printed and the files; a person's trial is still the later stage. Scripted harnesses prove the contract, not that a real model's run feels right; a person's trial on a real terminal is the later stage.

**Limitations:** Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:**
- free [sample=full | real=no | gate=all-pass | tier=2]
  - **When:** the arm was recorded on the same cases

**Solution ids:**
- [run-an-ai-session-in-a-terminal](#run-an-ai-session-in-a-terminal) (Run an AI session in a terminal)

**Measuring solution ids:**
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)
- [resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)

**Ideal ids:**
- [hideal-a-person-can-converse-with-the-hub-in-a-terminal](#hideal-a-person-can-converse-with-the-hub-in-a-terminal) (Converse with the hub in a plain terminal)

**Command:** esoi run terminal_session --impl line_repl

**Parent metric ids:**
- [metric-terminal-presentation](#metric-for-run-an-ai-session-in-a-terminal-terminal-presentation)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters.

### Metric for Run an AI session in a terminal (terminal-presentation)

<!-- esoi-base: purpose=1f189152 limitations=13fd8892 cascading_conditionals=3cf9aec6 formula=bbc071f7 cascading_conditionals_when=fa454cab solution_ids=dbacb1fc measuring_solution_ids=c8142ce4 ideal_ids=27e0d4fa command=b97d70ac parent_metric_ids=f9f40583 -->

**Metric id:** metric-terminal-presentation · **Measures:** [run-an-ai-session-in-a-terminal](#run-an-ai-session-in-a-terminal)

**Formula:** [(measurement-harness, 0.2), (scripted-check, 0.2), (judge-response-quality, 0.2), (second-reading, 0.2), (resource-metering, 0.2)]

> **Measured by:**
>
> - **measurement-harness** ([measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness))
> - **scripted-check** ([scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check))
> - **Judge response quality** ([judge-response-quality](../../../intelligence/critical_thinking/response_quality/SPECS.md#judge-response-quality)): Judge a piece of work against the criteria that apply to it.
> - **second-reading** ([second-reading](../../../self/integrity/measuring_methods/SPECS.md#second-reading))
> - **resource-metering** ([resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering))

**Purpose:** Layer 1, the number: the weighted share of the named checks passed, over the same scripted sessions on a scripted fake harness (no model), each drawn at 80x24 and 120x40 and read back from the emulated screen: the terminal emulator pyte (LGPL-3.0, an evaluation-only dependency) for an arm that writes to a stream, Textual's run_test for a Textual arm (drawn by the arm's own application and transcript where it has one: a capture hook in presentation_of, added on 2026-11-11 when polished_session was first scored, with no check or weight changed), and an external client in a pseudo-terminal through the same emulator. Checks (evaluation/terminal_presentation/checks.py, each tied to requirements X1 to X33): each update shown once (no duplicate row, nothing in both the live region and the scrollback), current step visible, stop then resume keeps work, correction sent then taken up, risky step waits with its preview, closing report complete, no row wider than the terminal and no sideways scroll, repaints at most 10 a second with at most 4 cursor jumps each, contrast 4.5:1 (3:1 for decoration), plain when not a terminal, key hints present and whole, first output within one second, and the control round trips (stop, resume, steer, approve, refuse reach the harness and show an acknowledgement; a control the surface cannot do is shown as not available). Revision 2, 2026-11-11: the owner used the terminal at a narrow width and said it still looked handwritten, which revision 1 had scored as right, so nine checks were added from what he saw and a third size, a narrow one of 56 columns, joined the other two: no raw markdown marker on screen, no internal event vocabulary (read from the renderers' own event and step kind names, plus the lifecycle labels the shared rules hide), the answer's words once, no figure line with an empty segment, the resume command whole on one logical line, the header carrying the product's full name and fitting the width, no stray leading padding, cost at cent precision, and the goal drawn as the person's message; the run he pasted is a scenario (pasted_run) that the old look, kept as a deliberately broken arm, fails on every one of the new checks and the renderers now pass. The weights of the new checks were fixed in esoi.toml before any arm was scored on them, every arm is re-scored on revision 2, and rows recorded under revision 1 describe the earlier set of checks. Two scenario changes ride with it and are stated, not hidden: the stop scenario now waits in the stopped state as a person's would (the stop was acknowledged on a screen that resumed in the same instant), and its acknowledgement also accepts the line that says how to resume, because the header now shows state as a glyph; and a command that must stay whole is not counted as a row wider than the screen. A case scores the weighted share of the checks that applied; weights and their reasons are fixed in esoi.toml [balance.terminal_presentation.check_weights] before any arm was scored; the balanced score is [balance.terminal_presentation]. The protocol ceiling column is reported beside it and is not scored: hub information a surface cannot show at all (the structure tree on request, spend against ceilings, who the AI acts for, a correction shown as taken up, stopping one helper) is a miss there and not a rendering fault. Layer 2, advisory and never the gate: a model judges six fixed frames (start, mid run, waiting, stopped, finished, narrow) as text grids against a frozen checklist of 15 yes or no items drawn from Nielsen's ten heuristics, the Guidelines for Human-AI Interaction (CHI 2019) and clig.dev, quoting the frame for every yes, three runs and a majority, arms blinded and shuffled, tier by the role deliverable_judge, read with its miss rate on a calibration set of 12 frames with injected defects (evaluation/terminal_presentation/judged). The harness and the calibration set are built. The tie-break rule, written on 2026-11-11 before the judge was run on anything: layer 1 ties when two arms fail the same checks (none, or the same ones) and show the same protocol-ceiling column, and a balanced-score difference that comes only from the cost and time terms is not a layer 1 win. Only a layer 1 tie may be broken by layer 2, and only after the judge proves reliable on the calibration set: at most 2 of the 12 injected defects called fine (at most 2 misses) and at most 1 of the 12 clean frames called a failure (at most 1 false alarm), judged by majority of three runs. The thresholds are a judgement, set from the set's size: one pair is 8.3 points, two misses is a sixth of the defects, and a false alarm is stricter than a miss because it blames an arm for a fault it does not have; 12 pairs cannot prove reliability (the interval around two misses in twelve is wide), so passing only allows the judge to speak, and the next rule keeps it from deciding on noise. A layer 2 difference breaks a tie only when one arm's share of checklist items judged yes (majority of three runs, per item) exceeds the other's by more than the larger of the two arms' run-to-run spreads (the range of the share over the three runs); otherwise the incumbent, the arm selected in the records, stays. If the judge misses the thresholds, layer 2 is not run on any arm and the rates are reported. Calibration run on 2026-11-11 (the balanced tier of the role deliverable_judge, three runs, majority, spend about a dollar as the CLI reports it on the subscription login; the calls and the figures are in judged/layer2_results.json): three defects called fine and two clean frames called a failure (rates in judged/layer2_results.json), so the thresholds were not met, layer 2 was not run on any arm, and every layer 1 tie stays with the incumbent. The misses were no-key-hints, no-preview and no-outcome; both false alarms were on the item that an update is shown only once, which the judge read as failed on the clean mid-run and finished frames (the same helper appears as a row and in the agents list), so that item or those frames may be ambiguous; the thresholds were not changed after seeing this. The correctness gate is metric-terminal-session (its scripted sessions on two harnesses): an arm that fails any of its cases is not ranked on presentation. Revision 3, 2026-11-11: three checks (risky step waits with its preview, key hints present and whole, goal as the person's message) judge the fact on screen through labels the arm declares (`screen_labels`: allow, refuse, stop, the person's marker), so a third-party screen is not failed for its wording; the declared label must be on the screen at the right moment (an empty or absent one fails, which the baseline `false_labels` proves), the control round trips prove each label does what it says, and an arm that declares nothing is held to the hub's shared words as before. No weight changed, contrast is unchanged, and every arm was re-scored. A scenario from a real run (real_run, from the recorded events of a real native session, anonymised) joins pasted_run: the real harness sends its interim note as the answer cut with three dots and three figure updates before the finish, which the scripted run did not, so answer-once now sees the answer shown twice that the owner saw on the Textual arm; the shared rule now holds interim notes until a row that draws something and drops what is part of the answer by comparing normalized text. Revision 4, 2026-11-12: the owner asked that a person can go in and out of sub-agents and message or stop them while they work, to any depth and without the screen getting worse, so ten checks (X34 to X38, weights fixed in esoi.toml before any arm was scored) read the screen of a scripted run with helpers nested to depth 1, 2 and 4 (agents_scenarios.py: each helper listed with its state, entering and leaving it, a message and a stop aimed at one agent and asserted on the harness side by agent id, a breadcrumb and one key up a level at every depth, a finished helper enterable with its result shown once, and the screen at depth 4 within one tolerance stated once of the screen at depth 1: content starting at most 2 columns further right, header and footer rows within 1, every key label shown at depth 1 still shown, entering at most 0.25 seconds slower and at most 1.5 times as slow) plus one recorded real fast-tier run over made-up notes (real_agents), with each arm declaring the keys and words it uses (agent_keys and agent_labels, like screen_labels) and two deliberately broken arms (indents_per_depth and message_to_parent) that must fail. Revision 5 (2026-11-12) added five checks from the owner's real run (no bookkeeping tool lines, a failed command as one muted plain line, a ceiling stop said once, no clipped or doubled words in the footer at 56, 80 and 120 columns, and labels capitalised on every scenario screen of every arm, the exemptions being file names and paths, commands a person types, key names, the agent's own text and wrapped continuation lines) in the feed_noise and ceiling_stop scenarios; the external clients are not run on them. Revision 6 (2026-11-12): the owner tried every terminal arm and said the metric missed the richness of the screen (the stock opencode client the richest, with a command palette, many commands, tabs, going into and out of agents and a different presentation per kind of update; the Mistral Vibe based arm the cleanest; the polished arm the best design and colour; Toad full but needing a large screen; the reference terminal none of the richness), which revisions 1 to 5 had scored as level. Six capability checks were added (X44 to X48, weights fixed in esoi.toml before any arm was scored, thresholds in evaluation/terminal_presentation/capabilities_scenarios.py) in the scenario capabilities and run for every arm, the stock clients included, as a probe of the arm's own screen: the arm's discovery action is pressed (the help line of a hub terminal, the palette of the stock opencode client filtered by a word, the footer, palette and sessions screen of Toad in a pseudo-terminal) and what the screen then shows is read back: a list of at least 5 rows that were not there before, at least 12 rows in all, sessions listed with a way to resume, tabs or a session switcher, going into a helper and back (a hub terminal is driven through its own keys, a client is read through its surface), and at least 4 different markers among the rows for a read, an edit, a command, a command that did not work and a helper. The diff body and the plan are not in the hub's event vocabulary yet, so they are not scored; the marker is read from the screen's text, so colour is not seen. The owner's verdicts are a separate stage of the cascade, human trial evidence: the component terminal_trial reads an append-only ledger (evaluation/terminal_trial/human_verdicts.csv: who, when, arm, aspect, strength or limit, the reason in the person's words, the source), one case per aspect, and the stage requires it (requires=terminal_trial:1:1): an arm with a recorded limit is not selectable until a later verdict replaces it. A later verdict is a new row (the latest per arm and aspect is read), a new aspect is a new case, and nothing is edited. The selected arm is whatever the decision function gives; no one's preference sets it. Cannot see: Layer 1 reads the screen of a scripted session, not a person: it cannot say whether the screen is clear, only whether named, checkable faults are absent, so two arms can tie on it and the person's trial stays the later stage. The checks are the owner's requirements restated, so an arm built to them is not tested against a fault nobody listed. Contrast assumes a dark default terminal background (a cell with no colour of its own is judged against black) and reads SGR faint (SGR 2) as half intensity, which cannot be known: the ECMA-48 definition is only decreased intensity, and published reports differ (some terminals halve the intensity, others show no change at all; https://gitlab.freedesktop.org/terminal-wg/specifications/-/issues/27, https://gitlab.gnome.org/GNOME/vte/-/issues/2462, https://github.com/zellij-org/zellij/pull/1803, https://bugs.kde.org/show_bug.cgi?id=480843; secondhand reports, not read in any terminal's source), so the check judges the worst case and an arm that avoids faint for informative text cannot fail it; the Textual capture reads Textual's compositor, an internal of Textual, so a Textual release can change it; the flicker bound is on the repaints a stream arm writes and does not apply to Textual's differential renderer (not applicable, left out of the share); one scripted harness cannot show how a real model's run feels. The weights are judgement fixed in advance with reasons, not fitted. Layer 2 is advisory because published studies find model-judged usability evaluation unreliable (Guerino et al. 2025, arXiv 2506.16345: it found only a small share of the issues experts found, with false positives; Zhong et al. 2025, arXiv 2507.02306: more issues than experts on app screenshots, but weak on conventions and across screens, and on screenshots of graphical apps, not terminal grids), so it can only order arms layer 1 ties on, after its miss rate is known, and never overrides layer 1. Revision 6 disadvantages, stated and not weighted: the capability probes read the screen's text, so a stock client's richness is shown only through what its palette and rows say, not through its colour or its feel; a capability that a client has but this metric did not drive (Toad's own keys for going into a helper) is read as absent; the thresholds (5, 12, 4) are judgement, set before scoring; the marker check cannot tell two different colours on one glyph. The human trial stage is one person's verdicts on one day, a count of aspects that person named, so an arm he did not comment on has earned nothing there and an arm he commented on negatively is blocked until a later verdict replaces it; a verdict stays evidence of that arm as it was when he tried it, so an arm's code change does not expire it. Obtainability is a disadvantage of the stock opencode client that this metric does not weigh: it is a separate program that is not bundled (the hub cannot ship it), its terminal interface is of a major version whose server API is unversioned and moves between releases (only version 2.2.7 is tested, and a newer release on the path is a different product line with another command line), and the person must install and pin it on their own; the arm reports itself unavailable and the best measured arm that can run stands in when the client is missing.

**Limitations:** Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:**
- layer1 [sample=full | real=no | gate=competitive | requires=terminal_trial:1:1 | tier=1]
  - **When:** the arm passed every case of metric-terminal-session (esoi run terminal_session --impl the arm) so it is ranked on its screen only once it does what the requirements say; free, no model; run on the arm and its rivals on the same cases; arms tied here are ordered by the protocol ceiling column, then by layer 2 only after its calibration miss rate is recorded; human trial evidence (kind: human feedback, who and when and why on every row) enters as the component terminal_trial (evaluation/terminal_trial: an append-only ledger of verdicts a person gave after using each arm on a real terminal, one case per aspect, a strength earning the case and a limit failing it) and is required here: an arm with a recorded limit is not selectable until a later verdict replaces it, and the decision function reads the strengths on record beside the screen probes that measure the same things; nobody's preference sets selected; no arm is run live just to fill a row
- common [real=no | requires=terminal_trial:1:1 | tier=2]
  - **When:** every arm on the cases that every arm can be driven through, the third-party clients included (esoi run terminal_presentation --impl the arm --only presentation-watch,presentation-steer,presentation-stop_resume,presentation-approve,presentation-refuse,presentation-capabilities --record; an arm already run on the whole set reuses its rows): a stock client cannot be driven through the hub-word scenarios (helper hierarchy, feed noise, ceiling stop, the stop of one helper) and a case with nothing to check scores zero in layer1, so layer1 cannot compare it with the hub terminals; this stage compares all arms on the same cases and takes the human trial requirement above, so a recorded limit blocks an arm here too; record the common set last for each arm, since the newest row of the arm decides the case set it is compared on

**Solution ids:**
- [run-an-ai-session-in-a-terminal](#run-an-ai-session-in-a-terminal) (Run an AI session in a terminal)

**Measuring solution ids:**
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)
- [judge-response-quality](../../../intelligence/critical_thinking/response_quality/SPECS.md#judge-response-quality) (Judge response quality)
- [second-reading](../../../self/integrity/measuring_methods/SPECS.md#second-reading)
- [resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)

**Ideal ids:**
- [hideal-a-person-can-converse-with-the-hub-in-a-terminal](#hideal-a-person-can-converse-with-the-hub-in-a-terminal) (Converse with the hub in a plain terminal)
- [hideal-a-person-can-work-with-the-ai-while-it-works](../../SPECS.md#hideal-a-person-can-work-with-the-ai-while-it-works) (Work with the AI while it works)

**Command:** esoi run terminal_presentation --impl live_session; esoi run terminal_presentation --impl textual_session; esoi run terminal_trial --impl live_session; esoi run terminal_session --impl live_session

**Parent metric ids:**
- [metric-ai-session-experience](../../SPECS.md#metric-for-work-with-the-ai-during-a-session)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters.
