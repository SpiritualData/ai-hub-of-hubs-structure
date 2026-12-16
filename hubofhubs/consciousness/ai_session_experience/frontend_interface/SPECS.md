# Specifications of frontend_interface

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Working with the AI while it works](../SPECS.md#ai_session_experience)

## Problems

### hprob-a-separate-frontend-cannot-draw-the-ai-session

<!-- esoi-base: name=dd0ebb62 description=a82ee470 who_has_it=93783226 significance=0ed7373b impediment=6edf2cb3 workarounds=dcd75b30 solution_ids=6c00bc9b ideal_ids=dcc6becf parent_problem_ids=b361af03 -->

**Name**: A separate frontend cannot draw the AI session

**Description**: A web or mobile frontend that is not the terminal cannot show a session: the harness events and controls are Python objects, and each consumer's backend invents its own wire, so each screen drops cost, helpers, changed files, the acknowledgement of a steer or the pending question, or carries terminal wording it cannot draw.

**Who has it**: Teams who put an AI's work on a page or in an app, and the people who watch it there.

**Significance**: A person on a page has the same need to see, stop and steer as one in a terminal; a frontend that loses the steer acknowledgement or the open question makes them act blind.

**Impediment**: The data must be complete and plain at once, carry nothing that only makes sense in a terminal, survive a reconnect, and tolerate event kinds a newer harness adds.

**Workarounds**: Each consumer's own backend maps its stream to its own page; protocols such as the Agent Client Protocol carry a session between an agent and an editor but not the run facts a page draws.

**Solution ids**:
- [frontend-interface](#frontend-interface) (Frontend Interface)

**Ideal ids**:
- [hideal-any-frontend-draws-the-session-from-plain-data](#hideal-any-frontend-draws-the-session-from-plain-data) (Any frontend draws the session from plain data)

**Parent problem ids**:
- [hprob-a-person-cannot-work-with-the-ai-while-it-works](../../SPECS.md#hprob-a-person-cannot-work-with-the-ai-while-it-works) (A person cannot work with the AI while it works)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints.

## Ideals

### hideal-any-frontend-draws-the-session-from-plain-data

<!-- esoi-base: name=efd92041 principle=d9c3fba0 state_description=ec6addc0 hints_of_measurement=1c5700e7 problem_ids=717bc759 solution_ids=6c00bc9b parent_ideal_ids=3e08650e -->

**Name**: Any frontend draws the session from plain data

**Principle**: Any frontend can draw, steer and approve an AI session from plain data that names no harness and no terminal.

**State description**: A page or app receives the run as JSON: every step, helper with its solution, the cost so far, the files changed, each message sent and whether it was taken up, the question that waits, and how it ended; a new kind of event shows as one generic row instead of breaking the page.

**Hints of measurement**: Every event and control kind round-trips; each run fact is present; no terminal marker appears; an unknown event is kept apart.

**Problem ids**:
- [hprob-a-separate-frontend-cannot-draw-the-ai-session](#hprob-a-separate-frontend-cannot-draw-the-ai-session) (A separate frontend cannot draw the AI session)

**Solution ids**:
- [frontend-interface](#frontend-interface) (Frontend Interface)

**Parent ideal ids**:
- [hideal-a-person-can-work-with-the-ai-while-it-works](../../SPECS.md#hideal-a-person-can-work-with-the-ai-while-it-works) (Work with the AI while it works)

## Solutions

### frontend-interface

<!-- esoi-base: name=a4a1555a description=2d318acc purpose=aac9f07e approach=40ca4b27 out_of_scope=16c55b1f measures_of_success=2017c7a5 milestones=7968c149 knowledge=38925102 tags=d584bf79 parameters=903ea500 inputs=9a4856e4 outputs=687c41a5 effects=75801f78 usage_notes=7e49ccb0 application_question=58bc23f8 problem_ids=717bc759 ideal_ids=dcc6becf metric_ids=8c590f1a implementations=02c0650b interface_name=d90b29a6 selected=94a44fe8 authoritative_metric_id=8c590f1a delegates_to=140bedbf milestones_sentence=b5b072af -->

> Chosen now: [Plain JSON picture of the session](#frontend-interfacejson_wire) (it is the one selected and the metric determines it best, 28 of 28 cases).

**Name**: Frontend Interface

**Description**: Gives a separate frontend, such as a web or mobile app, everything the terminal has about a session as plain data: the events and controls as JSON, and one picture of the run with its steps, helpers and their solutions, cost, files changed, messages sent and whether each was taken up, the open question and how it ended.

**Purpose**: Let any frontend that is not a terminal draw and steer an AI session from plain data, without knowing the harness or the terminal.

**Approach**: Carry each event and control as the data form the contract defines, fold them into one picture of the run, and keep everything specific to a terminal out of it.

**Out of scope**: How a screen looks, the transport (a socket, a stream, polling), a consumer's data model and settings, drawing as text (Terminal Experience), and choosing which structure to show (Structure In View, whose result it carries).

**Measures of success**: Share of scripted cases right: each event and control kind round-trips to a plain JSON form, each run fact is present, and no terminal-specific text appears.

**Milestones**:
- event-control-kind [metric=metric-frontend-interface@tier-4]
  - **Sentence**: Every event and control kind crosses to plain data and back, the run facts a frontend needs are in the picture, and nothing specific to a terminal leaks (authoritative metric metric-frontend-interface).

**Knowledge**: Placement against siblings: the contract and its adapters stay in AI Session Experience; this child is what a remote UI consumes, so it owns the plain-data form of the run (cost, helpers, changed files, steer acknowledgement, pending input), which the terminal child holds only as text. Extend before adding: it could have been a metric stage of Terminal Experience, but a frontend has different alternatives (a snapshot, a delta stream) and fails differently (a leaked escape code, a lost steer acknowledgement), so it has its own metric and arms.

**Tags**: [{"tag": "shared-session-contract", "risk_ids": ["R1", "R2"]}, {"tag": "wire-shape-versioning", "risk_ids": ["R3"]}]

**Parameters**: None.

**Inputs**: Events (objects or dicts), controls, optionally a Structure In View result.

**Outputs**: A JSON-ready picture of the run; the dict of one event or control and the object back.

**Effects**: None: pure functions over what they are given.

**Usage notes**: `hubofhubs.run("frontend-interface", {"events": [...], "controls": []})` returns the picture. A backend maps its own stream to the contract's events and sends the picture, or each event, to the page.

**Application question**: What is happening in the AI session you want to show, and what controls should a person have over it?

**Problem ids**:
- [hprob-a-separate-frontend-cannot-draw-the-ai-session](#hprob-a-separate-frontend-cannot-draw-the-ai-session) (A separate frontend cannot draw the AI session)

**Ideal ids**:
- [hideal-any-frontend-draws-the-session-from-plain-data](#hideal-any-frontend-draws-the-session-from-plain-data) (Any frontend draws the session from plain data)

**Metric ids**:
- [metric-frontend-interface](#metric-frontend-interface)

**Implementations**:
- [json_wire](#frontend-interfacejson_wire) (Plain JSON picture of the session)
- [event_deltas](#frontend-interfaceevent_deltas) (Event deltas for a live stream (not built))

**Interface name**: FrontendInterfacing

**Selected**: [json_wire](#frontend-interfacejson_wire) (Plain JSON picture of the session)

**Authoritative metric id**: [metric-frontend-interface](#metric-frontend-interface)

**Delegates to**:
- none

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Change driver**: text` to fill one): Change driver.

## Implementations

### frontend-interface:json_wire

<!-- esoi-base: solution_id=6c00bc9b name=ad2e26c8 description=070bd3c7 advantages=7634106f disadvantages=a7c3e9e5 artifacts=f357f58a -->

**Solution id**: [frontend-interface](#frontend-interface) (Frontend Interface)

**Name**: Plain JSON picture of the session

**Description**: The contract's own dict forms for each event and control, and one snapshot folded from the events and controls: status, goal, what the work serves, latest of each step, helpers with parent and solution, cost, files changed, messages with taken-up marks, the open question, the outcome. An unknown event type is kept apart and never stops the picture.

**Advantages**: Free and standard library only; built on the contract's to_dict and from_dict, so it cannot drift from the events; a replayed or reconnecting frontend gets the same picture from the same events.

**Disadvantages**: A whole snapshot per call, not a delta, so a long session sends more than it must; a frontend that needs live updates calls it on each event or adds a transport; the shape is not versioned yet.

**Artifacts**:
- [hubofhubs/consciousness/ai_session_experience/frontend_interface/wire.py](wire.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### frontend-interface:event_deltas

<!-- esoi-base: solution_id=6c00bc9b name=08bcf7ff description=bbbec2aa advantages=b859f87e disadvantages=08aad432 -->

**Solution id**: [frontend-interface](#frontend-interface) (Frontend Interface)

**Name**: Event deltas for a live stream (not built)

**Description**: Would send each event once as it happens with the change it makes to the picture, so a live page redraws only what changed.

**Advantages**: Small messages on a long session; a live frontend needs no recomputation.

**Disadvantages**: Not built. A frontend that connects late needs a snapshot first, and a missed delta corrupts the picture until the next snapshot.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Uses solution ids, Sub intent.

## Metrics

### metric-frontend-interface

<!-- esoi-base: record=d6e53869 cascading_conditionals=d4756a61 cascading_conditionals_when=d47318c4 solution_ids=6c00bc9b measuring_solution_ids=3fbb6d3b parameters=3c0083a7 ideal_ids=dcc6becf command=c5895169 parent_metric_ids=f9f40583 -->

**Name**:

**Purpose**:

**Record**: One number: the share of scripted cases right, balanced with time by [balance.frontend_interface]; weights and budgets fixed in esoi.toml before any arm was scored. Kinds of case (evaluation/frontend_interface/build_cases.py): event (each of the eight event kinds round-trips through JSON to an equal event), control (each of the five control kinds does), facts (cost, helpers with parent and solution, changed files, steer sent then taken up, pending question, outcome with blocked and unseen), leak (no escape code, key hint or terminal wording in the data) and unknown (an event of a type nobody knows is kept apart). All free: events and expected values are written by hand from the contract. Cannot see: Scripted cases prove the data is complete and plain, not that a real frontend draws it well; a real web page on a real harness is the later stage. The leak check looks for a fixed list of terminal markers.

**Cascading conditionals**:
- idea [kind=idea | scale=default | tier=1]
  - **When**: a new way to carry the session is described: rate it on the five questions of the scale before it is built
- offline [real=no | gate=all-pass | tier=2]
  - **When**: the free contract-coverage cases pass
- one [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **When**: a real frontend draws a real session from this data and a person reads it
- free [sample=full | real=no | gate=all-pass | tier=4]
  - **When**: the arm was recorded on the same cases

**Solution ids**:
- [frontend-interface](#frontend-interface) (Frontend Interface)

**Measuring solution ids**:
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)
- [resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)

**Parameters**: {"measurement-harness": "A case passes when its data is complete and plain: every one of the eight event kinds and five control kinds round-trips through JSON to an equal value; the run facts (cost, helpers with parent and solution, changed files, steer sent then taken up, pending question, outcome with blocked and unseen) are present; no escape code, key hint or terminal wording leaks; an event of an unknown type is kept apart.", "scripted-check": "Promise: the contract of the frontend wire. One script per kind of case (event, control, facts, leak, unknown), all free, with events and expected values written by hand from the contract. The leak check looks for a fixed list of terminal markers. Held-out scripts, written after the implementation last changed by someone other than its implementer: none recorded yet. A script that involves timing, injected failure or concurrency is repeated and fails if its runs disagree. A clause with no script is reported.", "resource-metering": "Per case at most $0.001 and 1 seconds ([balance.frontend_interface] in esoi.toml); an arm that spends the whole of either gets zero for it."}

**Ideal ids**:
- [hideal-any-frontend-draws-the-session-from-plain-data](#hideal-any-frontend-draws-the-session-from-plain-data) (Any frontend draws the session from plain data)

**Command**: esoi run frontend_interface --impl json_wire

**Parent metric ids**:
- [metric-ai-session-experience](../../SPECS.md#metric-ai-session-experience)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration.
