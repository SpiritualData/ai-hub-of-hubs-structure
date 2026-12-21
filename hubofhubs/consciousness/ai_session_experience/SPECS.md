# Specifications of ai_session_experience

**AI Session Experience**
*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Parent intent: [Consciousness](../SPECS.md#consciousness)

## Intent

### ai_session_experience

<!-- esoi-base: name=fb68ff55 vision_statement=5767cd59 opportunities=f6d5109e solution_coherence=50eac9c0 implements=ccbfae85 artifacts=2f99cf46 disadvantages=ccf48a85 advantages=88bf3b0f description=6cf0a983 -->

**Name:** AI Session Experience

**Vision statement:** A person works with the AI while it works: they see what it does and which structure it serves, and can stop, steer and approve, on any surface and with any harness.

**Opportunities:** The terminal, a separate frontend and the view of how ESOI is involved each improve on their own measure without changing the contract between a harness and a surface, so a new surface or a better way to show sub-agents on solutions never needs a new harness adapter.

**Solution coherence:** AI Session Experience keeps one contract: typed events going out of a run and typed controls going back, with the adapters that make any harness satisfy it. Structure In View reads the events and the ESOI records and shows which solutions the AI is working on, which sub-agent is on which, and, only when a person opens a solution, its fields and connections. Frontend Interface carries the events, the controls, the run facts and that structure as plain data for a separate web or mobile frontend. Terminal Experience is the reference surface: it draws the run and the structure as lines, reads keys and is the interactive entry. Choose Who Answers a Pending Input tells the session, for an input the work is waiting on, whether to put it to the person (as an open question, as buttons or as one confirmation) or to leave it to the person's AI representative, so the terminal asks only what only the person can answer.

**Implements:** [work-with-the-ai-during-a-session](../SPECS.md#work-with-the-ai-during-a-session) (Work with the AI during a session)

**Artifacts:**
- [hubofhubs/consciousness/ai_session_experience/flow.py](flow.py)

**Disadvantages:** A level between the caller and the parts; the structure is computed once per call, so a live surface calls it again on each event.

**Advantages:** Each surface improves on its own measure without changing the contract; a new surface is one more child.

**Description:** Working with the AI while it works. Takes the session's events once and gives Structure In View first, then Frontend Interface (the run and that structure as plain data) and Terminal Experience (the structure as lines), and hands the interactive terminal entry through.

> Not filled in (add a line such as `**Solution diagram:** text` to fill one): Solution diagram.

## Problems

None yet.

## Ideals

None yet.

## Solutions

None yet.

> **Solutions of this intent at a glance** (generated)
>
> - [connect-a-frontend-to-an-ai-session](frontend_interface/SPECS.md#connect-a-frontend-to-an-ai-session): Carry each event and control as the data form the contract defines, fold them into one picture of the run, and keep everything specific to a terminal out of it. Chosen now: [Plain JSON Picture of the Session](frontend_interface/SPECS.md#connect-a-frontend-to-an-ai-sessionjson_wire) (it is the one selected and it leads the metric, 28 of 28 cases).
> - [show-which-solutions-the-ai-works-on](structure_in_view/SPECS.md#show-which-solutions-the-ai-works-on): Arrange the session's agents by the solution each works on and read the records only for the solutions a person opens, so the overview stays small and the depth is one action away. Chosen now: [Agents Arranged by Solution, Records Read on Request](structure_in_view/SPECS.md#show-which-solutions-the-ai-works-onevent_tree) (it is the one selected and it leads the metric, 20 of 20 cases).
> - [run-an-ai-session-in-a-terminal](terminal_experience/SPECS.md#run-an-ai-session-in-a-terminal): Draw the session's events and read keys and lines back as the session's controls, through one shared driver: in place with the standard library (live_session), as a full-screen Textual screen with a scrolling transcript, input history, command completion and a rendered answer (textual_session), or as plain lines (line_repl). Built on the strongest open-source parts, and the decision for every reviewed terminal (arm, part or not adopted with its reason) is recorded in the registry. Chosen now: [Opencode Client Session (the stock opencode terminal draws the hub over its o...](terminal_experience/SPECS.md#run-an-ai-session-in-a-terminalopencode_client_session) (it is the one selected). [Textual Session (full-screen terminal)](terminal_experience/SPECS.md#run-an-ai-session-in-a-terminaltextual_session) is a challenger at free.
> - [choose-who-answers-a-pending-input](who_answers/SPECS.md#choose-who-answers-a-pending-input): Settle each pending input by what is known of it: what only a person holds goes to the person, a short list of alternatives becomes buttons with the AI's default preselected, an AI default is confirmed, and what is already known or is nobody's to answer is not asked. Chosen now: [By What Only a Person Holds](who_answers/SPECS.md#choose-who-answers-a-pending-inputby_what_only_a_person_holds) (it is the one selected and the metric determines it best, 40 of 40 cases).
