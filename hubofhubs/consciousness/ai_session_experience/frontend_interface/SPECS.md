# Specifications of frontend_interface

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [AI Session Experience](../SPECS.md#ai_session_experience)

## Problems

### hprob-a-separate-frontend-cannot-draw-the-ai-session

<!-- esoi-base: name=dd0ebb62 description=a82ee470 who_has_it=93783226 significance=0ed7373b impediment=6edf2cb3 workarounds=dcd75b30 solution_ids=edfa4a7a ideal_ids=dcc6becf parent_problem_ids=b361af03 -->

**Name:** A separate frontend cannot draw the AI session

**Description:** A web or mobile frontend that is not the terminal cannot show a session: the harness events and controls are Python objects, and each consumer's backend invents its own wire, so each screen drops cost, helpers, changed files, the acknowledgement of a steer or the pending question, or carries terminal wording it cannot draw.

**Who has it:** Teams who put an AI's work on a page or in an app, and the people who watch it there.

**Significance:** A person on a page has the same need to see, stop and steer as one in a terminal; a frontend that loses the steer acknowledgement or the open question makes them act blind.

**Impediment:** The data must be complete and plain at once, carry nothing that only makes sense in a terminal, survive a reconnect, and tolerate event kinds a newer harness adds.

**Workarounds:** Each consumer's own backend maps its stream to its own page; protocols such as the Agent Client Protocol carry a session between an agent and an editor but not the run facts a page draws.

**Solution ids:**
- [connect-a-frontend-to-an-ai-session](#connect-a-frontend-to-an-ai-session) (Connect a frontend to an AI session)

**Ideal ids:**
- [hideal-any-frontend-draws-the-session-from-plain-data](#hideal-any-frontend-draws-the-session-from-plain-data) (Any frontend draws the session from plain data)

**Parent problem ids:**
- [hprob-a-person-cannot-work-with-the-ai-while-it-works](../../SPECS.md#hprob-a-person-cannot-work-with-the-ai-while-it-works) (A person cannot work with the AI while it works)

> Not filled in (add a line such as `**Constraints:** text` to fill one): Constraints.

## Ideals

### hideal-any-frontend-draws-the-session-from-plain-data

<!-- esoi-base: name=efd92041 principle=d9c3fba0 state_description=ec6addc0 hints_of_measurement=1c5700e7 problem_ids=717bc759 solution_ids=edfa4a7a parent_ideal_ids=3e08650e -->

**Name:** Any frontend draws the session from plain data

**Principle:** Any frontend can draw, steer and approve an AI session from plain data that names no harness and no terminal.

**State description:** A page or app receives the run as JSON: every step, helper with its solution, the cost so far, the files changed, each message sent and whether it was taken up, the question that waits, and how it ended; a new kind of event shows as one generic row instead of breaking the page.

**Hints of measurement:** Every event and control kind round-trips; each run fact is present; no terminal marker appears; an unknown event is kept apart.

**Problem ids:**
- [hprob-a-separate-frontend-cannot-draw-the-ai-session](#hprob-a-separate-frontend-cannot-draw-the-ai-session) (A separate frontend cannot draw the AI session)

**Solution ids:**
- [connect-a-frontend-to-an-ai-session](#connect-a-frontend-to-an-ai-session) (Connect a frontend to an AI session)

**Parent ideal ids:**
- [hideal-a-person-can-work-with-the-ai-while-it-works](../../SPECS.md#hideal-a-person-can-work-with-the-ai-while-it-works) (Work with the AI while it works)

## Solutions

### connect-a-frontend-to-an-ai-session

<!-- esoi-base: name=2d682ef3 approach=40ca4b27 purpose=aac9f07e description=2d318acc out_of_scope=16c55b1f measures_of_success=2017c7a5 milestones=7968c149 knowledge=38925102 tags=d584bf79 parameters=903ea500 inputs=79a6186f outputs=982f4d05 effects=75801f78 usage_notes=0d09daf5 application_question=58bc23f8 problem_ids=717bc759 ideal_ids=dcc6becf metric_ids=8c590f1a implementations=02c0650b interface_name=d90b29a6 selected=94a44fe8 authoritative_metric_id=8c590f1a milestones_sentence=b5b072af -->

> Chosen now: [Plain JSON Picture of the Session](#connect-a-frontend-to-an-ai-sessionjson_wire) (it is the one selected and it leads the metric, 28 of 28 cases).

**Name:** Connect a frontend to an AI session

**Approach:** Carry each event and control as the data form the contract defines, fold them into one picture of the run, and keep everything specific to a terminal out of it.

**Purpose:** Let any frontend that is not a terminal draw and steer an AI session from plain data, without knowing the harness or the terminal.

**Description:** Gives a separate frontend, such as a web or mobile app, everything the terminal has about a session as plain data: the events and controls as JSON, and one picture of the run with its steps, helpers and their solutions, cost, files changed, messages sent and whether each was taken up, the open question and how it ended.

**Out of scope:** How a screen looks, the transport (a socket, a stream, polling), a consumer's data model and settings, drawing as text (Terminal Experience), and choosing which structure to show (Structure In View, whose result it carries).

**Measures of success:** Share of scripted cases right: each event and control kind round-trips to a plain JSON form, each run fact is present, and no terminal-specific text appears.

**Milestones:**
- event-control-kind [metric=metric-frontend-interface@tier-4]
  - **Sentence:** Every event and control kind crosses to plain data and back, the run facts a frontend needs are in the picture, and nothing specific to a terminal leaks (authoritative metric metric-frontend-interface).

**Knowledge:** Placement against siblings: the contract and its adapters stay in AI Session Experience; this child is what a remote UI consumes, so it owns the plain-data form of the run (cost, helpers, changed files, steer acknowledgement, pending input), which the terminal child holds only as text. Extend before adding: it could have been a metric stage of Terminal Experience, but a frontend has different alternatives (a snapshot, a delta stream) and fails differently (a leaked escape code, a lost steer acknowledgement), so it has its own metric and arms.

**Tags:** [{"tag": "shared-session-contract", "risk_ids": ["R1", "R2"]}, {"tag": "wire-shape-versioning", "risk_ids": ["R3"]}]

**Parameters:** None.

**Inputs:**
- events (events as objects or dicts)
- controls (controls)
- structure_in_view (optionally, a Structure In View result)

**Outputs:**
- run_picture (a JSON-ready picture of the run)
- wire_dict (the dict of one event or control)
- wire_object (the object back from a dict)

**Effects:** None: pure functions over what they are given.

**Usage notes:** `hubofhubs.run("connect-a-frontend-to-an-ai-session", {"events": [...], "controls": []})` returns the picture. A backend maps its own stream to the contract's events and sends the picture, or each event, to the page.

**Application question:** What is happening in the AI session you want to show, and what controls should a person have over it?

**Problem ids:**
- [hprob-a-separate-frontend-cannot-draw-the-ai-session](#hprob-a-separate-frontend-cannot-draw-the-ai-session) (A separate frontend cannot draw the AI session)

**Ideal ids:**
- [hideal-any-frontend-draws-the-session-from-plain-data](#hideal-any-frontend-draws-the-session-from-plain-data) (Any frontend draws the session from plain data)

**Metric ids:**
- [metric-frontend-interface](#metric-for-connect-a-frontend-to-an-ai-session)

**Implementations:**
- [json_wire](#connect-a-frontend-to-an-ai-sessionjson_wire) (Plain JSON Picture of the Session)
- [event_deltas](#connect-a-frontend-to-an-ai-sessionevent_deltas) (Event Deltas for a Live Stream (not built))

**Interface name:** FrontendInterfacing

**Selected:** [json_wire](#connect-a-frontend-to-an-ai-sessionjson_wire) (Plain JSON Picture of the Session)

**Authoritative metric id:** [metric-frontend-interface](#metric-for-connect-a-frontend-to-an-ai-session)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

## Implementations

### connect-a-frontend-to-an-ai-session:json_wire

<!-- esoi-base: name=740a7b1a description=070bd3c7 advantages=7634106f disadvantages=a7c3e9e5 artifacts=f357f58a solution_id=edfa4a7a -->

**Name:** Plain JSON Picture of the Session

**Description:** The contract's own dict forms for each event and control, and one snapshot folded from the events and controls: status, goal, what the work serves, latest of each step, helpers with parent and solution, cost, files changed, messages with taken-up marks, the open question, the outcome. An unknown event type is kept apart and never stops the picture.

**Advantages:** Free and standard library only; built on the contract's to_dict and from_dict, so it cannot drift from the events; a replayed or reconnecting frontend gets the same picture from the same events.

**Disadvantages:** A whole snapshot per call, not a delta, so a long session sends more than it must; a frontend that needs live updates calls it on each event or adds a transport; the shape is not versioned yet.

**Artifacts:**
- [hubofhubs/consciousness/ai_session_experience/frontend_interface/wire.py](wire.py)

**Solution id:** [connect-a-frontend-to-an-ai-session](#connect-a-frontend-to-an-ai-session) (Connect a frontend to an AI session)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### connect-a-frontend-to-an-ai-session:event_deltas

<!-- esoi-base: name=64324483 description=bbbec2aa advantages=b859f87e disadvantages=08aad432 solution_id=edfa4a7a -->

**Name:** Event Deltas for a Live Stream (not built)

**Description:** Would send each event once as it happens with the change it makes to the picture, so a live page redraws only what changed.

**Advantages:** Small messages on a long session; a live frontend needs no recomputation.

**Disadvantages:** Not built. A frontend that connects late needs a snapshot first, and a missed delta corrupts the picture until the next snapshot.

**Solution id:** [connect-a-frontend-to-an-ai-session](#connect-a-frontend-to-an-ai-session) (Connect a frontend to an AI session)

> Not filled in (add a line such as `**Artifacts:** text` to fill one): Artifacts, Uses solution ids, Sub intent.

## Metrics

### Metric for Connect a frontend to an AI session

<!-- esoi-base: purpose=d6e53869 limitations=13fd8892 cascading_conditionals=d4756a61 formula=1f00d1f7 cascading_conditionals_when=d47318c4 solution_ids=edfa4a7a measuring_solution_ids=3fbb6d3b ideal_ids=dcc6becf command=c5895169 parent_metric_ids=f9f40583 -->

**Metric id:** metric-frontend-interface · **Measures:** [connect-a-frontend-to-an-ai-session](#connect-a-frontend-to-an-ai-session)

**Formula:** [(measurement-harness, 0.3333), (scripted-check, 0.3333), (resource-metering, 0.3333)]

> **Measured by:**
>
> - **measurement-harness** ([measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness))
> - **scripted-check** ([scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check))
> - **resource-metering** ([resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering))

**Purpose:** One number: the share of scripted cases right, balanced with time by [balance.frontend_interface]; weights and budgets fixed in esoi.toml before any arm was scored. Kinds of case (evaluation/frontend_interface/build_cases.py): event (each of the eight event kinds round-trips through JSON to an equal event), control (each of the five control kinds does), facts (cost, helpers with parent and solution, changed files, steer sent then taken up, pending question, outcome with blocked and unseen), leak (no escape code, key hint or terminal wording in the data) and unknown (an event of a type nobody knows is kept apart). All free: events and expected values are written by hand from the contract. Cannot see: Scripted cases prove the data is complete and plain, not that a real frontend draws it well; a real web page on a real harness is the later stage. The leak check looks for a fixed list of terminal markers.

**Limitations:** Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:**
- idea [kind=idea | scale=default | tier=1]
  - **When:** a new way to carry the session is described: rate it on the five questions of the scale before it is built
- offline [real=no | gate=all-pass | tier=2]
  - **When:** the free contract-coverage cases pass
- one [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **When:** a real frontend draws a real session from this data and a person reads it
- free [sample=full | real=no | gate=all-pass | tier=4]
  - **When:** the arm was recorded on the same cases

**Solution ids:**
- [connect-a-frontend-to-an-ai-session](#connect-a-frontend-to-an-ai-session) (Connect a frontend to an AI session)

**Measuring solution ids:**
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)
- [resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)

**Ideal ids:**
- [hideal-any-frontend-draws-the-session-from-plain-data](#hideal-any-frontend-draws-the-session-from-plain-data) (Any frontend draws the session from plain data)

**Command:** esoi run frontend_interface --impl json_wire

**Parent metric ids:**
- [metric-ai-session-experience](../../SPECS.md#metric-for-work-with-the-ai-during-a-session)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters.
