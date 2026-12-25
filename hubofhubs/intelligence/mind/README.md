# The Mind

**Vision statement:** For one request the Mind works from one view of the information, breaks the request into pieces, hands a piece on only when a worker is needed, and writes the plan, request or communication its reader needs.

Breadcrumb: [Top](../../../esoi/README.md) > [Intelligence](../README.md) > The Mind

This sub-intent is an implementation of the solution `plan-and-respond-to-a-request` of its parent intent [`intelligence`](../README.md).

**Opportunities:** What the Mind is shown, how it breaks a request into pieces and how it writes can each be improved on its own measure, and every handoff carries the person's authority and the done-standard of its sub-goal.

**Description:** What the Mind sees and does for one request. Runs Context Intake, the Planner, Delegation and the Response Writer in order, gates each piece through the Nervous System and Judgment Calls before it is handed on, replans only what failed, and reports every step, including the ones that have no arm yet.

**Advantages:** The flow is real code and reports what has no arm.

**Disadvantages:** Every part but the flow has no arm yet, so no response is written by it.

**Artifacts:** [hubofhubs/intelligence/mind/flow.py](flow.py)

## How the solutions fit together

Context Intake takes in what was prepared for a request and what the workers brought back, as one view. Resolve a Reference ties each phrase the prepared context lists (a person's name, a goal's title) to the one candidate it names, and abstains when it does not clearly name exactly one, so nothing acts on a guess. Planner breaks the request into pieces, each with the sub-goal it must meet. Route a Request reads what the plan asks of the system (to tell something, to change something, to write a text, or not yet understood), and a request that needs clarifying passes nothing on. For each piece, Gate a Piece before it is handed on applies the Nervous System's risk signal for the kind of step the piece's own solution declares, and then Judgment Calls' decision for the person whether to proceed or ask; a piece it does not let through is not passed on. After an attempt that fell short, Replan the Pieces that Did Not Deliver reads from the last results which pieces failed and gives the Planner those, so Plan a Request into Pieces plans only them again. Delegation passes each allowed piece to the worker its category names, only when a worker is needed, with the Representative's authority and the done-standard of the sub-goal. A piece that changes a project's code can be handed on through Change a Project's Code, which takes the done-standard from that project's own records, tells the worker before it writes and sends the work back while something is missing. Response Writer writes the plan, request or communication from the results, to the quality profile. Continue a path from kept outputs uses Limit confirmations along a path when work made of several steps stops for a person, and goes on with their answers without running again what did not change.

## Diagram

Each arrow points to a solution that uses the outputs of the one it comes from, and its label names those outputs.

```mermaid
flowchart LR
    accTitle: How the solutions of The Mind connect
    accDescr: 3 solutions and 2 arrows. Each arrow runs from a solution to one that uses what it gives. The list below the diagram says the same in words.
    s0["Plan a request into pieces<br/>(plan-a-request-into-pieces)"]
    s1["Replan the pieces that did not deliver<br/>(replan-the-pieces-that-did-not-deliver)"]
    s2["Route a request<br/>(route-a-request)"]
    s0 -->|"pieces"| s1
    s0 -->|"pieces"| s2
```

The same in words:

- Plan a request into pieces gives pieces to Replan the pieces that did not deliver
- Plan a request into pieces gives pieces to Route a request

## Code view

Each solution as a function call: inputs by position, parameters by name, outputs on the left.

```python
context_view, sources, instructions_used, instruction_tokens = merge_context_into_one_view(request, prepared_context, world_context)
piece_result = delegate_work_with_its_authority(piece, authority, done_standard, spend_limit=spend_limit)
decision, refused, decided, taken = gate_a_piece_before_it_is_handed_on(piece, request, person, weights, handled, evidence)
brief, verdict, sent_back = change_a_projects_code(goal, root, files, work, deciding=deciding, measures=measures, rounds=rounds)
status, outputs, asks, later, stuck, check_again, ran, reused = continue_a_path_from_kept_outputs(path, steps, answers, person, store=store, limiter=limiter, lease=lease)
pieces = plan_a_request_into_pieces(request, context, target, guidance)
pieces = replan_the_pieces_that_did_not_deliver(request, results, short, reason, context, target, guidance)
outcome, candidate_id, reason = resolve_a_reference(phrase, candidates, model_call)
path, coarse_route, reason = route_a_request(request, mind_view)
written_output = write_the_response(piece_results, reader, quality_profile)
```

## Problems and ideals

**Problems**

- **[One prompt carries every instruction](SPECS.md#hprob-one-prompt-carries-every-instruction):** As standing instructions and corrections pile up, they are often all added to every task's prompt, so cost grows and quality can fall.
- **[Two intakes wired by hand](SPECS.md#hprob-mind-has-two-intakes-wired-by-hand):** What the Mind sees for a request comes from two sources, the system's internal context and the outside, and each product wires both to the Mind its own way.
- **[The Mind judges risk in its own flow](SPECS.md#hprob-the-mind-judges-risk-in-its-own-flow):** Which step a piece is, how risky it is and whether to ask were worked out by code inside the Mind's flow, with a table of tools and their actions kept there, so the order that keeps a person's consent had no solution of its own and a new tool had to be added to the Mind.
- **[A retry forgets what already worked](SPECS.md#hprob-a-retry-forgets-what-already-worked):** After an attempt that fell short, a plan is made again for the whole request, so work that succeeded is done twice or the failure is not told to the Planner.
- **[Handoff loses authority and done standard](delegation/SPECS.md#hprob-handoff-loses-authority-and-done-standard):** A worker given one piece of a request is often not told the authority it carries or what done means for that piece.
- **[Coder not told the rules](delegation/SPECS.md#hprob-coder-not-told-the-projects-rules):** Whoever changes a project's code is not told whose solution it is or which of the project's rules apply, and reports the work done before anyone has judged it by them.
- **[A reference is settled by shared words](reference_resolver/SPECS.md#hprob-reference-settled-by-shared-words):** A phrase that refers to a person, a goal or a post is matched to a candidate by the words they share, in several parts that each do it their own way, and none of them can say that no candidate is meant.
- **[The route of a request is decided in many places](request_router/SPECS.md#hprob-request-route-decided-in-many-places):** What a request asks of the system (to be told something, something done, text written, or not yet understood) is decided by several parts that each read the request their own way: an analyser, the plan itself, a cue check, a draft flag and guards after the plan.

**Ideals**

- **[Only the instructions a task needs](SPECS.md#hideal-only-the-instructions-a-task-needs):** Each task is given the instructions that bear on it and no others, so quality holds and cost stays low as the system learns more.
- **[The Mind only applies solutions](SPECS.md#hideal-the-mind-only-applies-solutions):** Every action of the Mind is the application of a solution, and what the Mind itself does is choose which one.
- **[A retry does only what is left](SPECS.md#hideal-a-retry-does-only-what-is-left):** A second attempt plans only the pieces the first did not deliver, and says why.
- **[Every handoff carries authority and a standard](delegation/SPECS.md#hideal-every-handoff-carries-authority-and-done-standard):** Each handoff names the authority it carries and the done-standard of its sub-goal.
- **[No match without the thing itself](reference_resolver/SPECS.md#hideal-no-reference-without-the-thing-itself):** A phrase is tied to a candidate only when it is that candidate; otherwise the system says it does not know and goes on without guessing.
- **[A request goes where it asks](request_router/SPECS.md#hideal-a-request-goes-where-it-asks):** Each request is understood once, as what it asks for, and every later part works from that one reading.

## Solutions

### [Merge context into one view](context_intake/README.md) ([`merge-context-into-one-view`](context_intake/SPECS.md#merge-context-into-one-view))

**Purpose:** Give the Planner one view of what is known for a request, whatever its source.

**Approach:** Merge what was prepared, what the world brought and the instructions chosen for the request within a token budget into one labelled view, each line naming where it came from; picking information stays with the Subconscious.

**Application question:** What are you asking, and where should its background be gathered from?

**Out of scope:** Finding or preparing the information, which is the Subconscious and the World.

- **Problems:**
  - **[Two intakes wired by hand](SPECS.md#hprob-mind-has-two-intakes-wired-by-hand):** What the Mind sees for a request comes from two sources, the system's internal context and the outside, and each product wires both to the Mind its own way.
- **Ideals:**
  - **[Answers draw on inside and outside together](../SPECS.md#hideal-one-intake-two-sources):** Every request is answered from the best of what the system knows and what the outside offers, weighed together.
  - **[The Mind sees what the request needs](../SPECS.md#hideal-the-mind-sees-what-the-request-needs):** What the Mind sees for a request is fitted to that request, within a budget, and draws on the long view, the system's own data and the outside.
- **Used by:** [Plan and respond to a request](../SPECS.md#plan-and-respond-to-a-request)
- **Entry call:** `hubofhubs.run("merge-context-into-one-view", {'request': 'what is the latest Rust version?'})`
- **Selected implementation:** **[Merge into One Labelled View](context_intake/SPECS.md#merge-context-into-one-viewone_view):** Merges the cards, picked file pieces and offered items the Subconscious prepared with the answer and sources the World brought into one view, each line naming where it came from.
- **Latest result:** not measured yet
- **Metric:** **[Measure implementations on real cases](context_intake/SPECS.md#metric-for-merge-context-into-one-view):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.5), (scripted-check, 0.5)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)**

### [Delegate work with its authority](delegation/README.md) ([`delegate-work-with-its-authority`](delegation/SPECS.md#delegate-work-with-its-authority))

**Purpose:** Hand work on without losing the authority it was given or the standard that says it is done, enforce the authority, the goal record's budget and cancellation (down to a running agent session), and refuse a piece it may not run with the reason.

**Approach:** Hand each piece to the worker its category names only when a worker is needed, carrying the Representative's authority and the sub-goal's done-standard, enforce authority, budget and cancellation, and answer a piece that needs no worker from the view.

**Application question:** What work should be handed on, what may it be trusted to do, and how much may it spend?

**Out of scope:** Deciding the pieces (the Planner does that), checking the done-standard (Goal Completion does that), and carrying out the work (the tools do that).

- **Problems:**
  - **[Handoff loses authority and done standard](delegation/SPECS.md#hprob-handoff-loses-authority-and-done-standard):** A worker given one piece of a request is often not told the authority it carries or what done means for that piece.
- **Ideals:**
  - **[Every handoff carries authority and a standard](delegation/SPECS.md#hideal-every-handoff-carries-authority-and-done-standard):** Each handoff names the authority it carries and the done-standard of its sub-goal.
- **Uses:** [Send model calls through one path](../../world/SPECS.md#send-model-calls-through-one-path), [Define each part's role](../../self/role_understanding/README.md), [Bring in public science](../../world/SPECS.md#bring-in-public-science), [Use the best tool of each category](../../world/SPECS.md#use-the-best-tool-of-each-category)
- **Used by:** [Plan and respond to a request](../SPECS.md#plan-and-respond-to-a-request)
- **Entry call:** `hubofhubs.run("delegate-work-with-its-authority", {'pieces': [], 'authority': {}})`
- **Selected implementation:** **[Route to Tools and Science](delegation/SPECS.md#delegate-work-with-its-authorityto_tools):** Hands each piece to the worker its tool names (web search, file reading or editing, connected systems, agent sessions, Science), refusing a category the authority does not allow, a piece past the budget or after a cancel, and handing a stop hook to the worker.
- **Latest result:** not measured yet
- **Metric:** **[Measure implementations on real cases](delegation/SPECS.md#metric-for-delegate-work-with-its-authority):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.5), (scripted-check, 0.5)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)**

### [Gate a piece before it is handed on](delegation/README.md) ([`gate-a-piece-before-it-is-handed-on`](delegation/SPECS.md#gate-a-piece-before-it-is-handed-on))

**Purpose:** Hand a piece of work to a worker only when the person it is done for would want it done without asking.

**Approach:** Read what kind of step a piece is from the solution that does it, have the Nervous System rank its risk for the person, and have Judgment Calls decide on the whole report; a piece nobody decided on is not handed on.

**Application question:** Which kinds of step may the AI take for you without asking, and which must it ask about first?

**Out of scope:** Raising the risk signal (the Nervous System does that), the decision itself and what the person's thresholds are (Judgment Calls and Feedback Learning), handing the piece on (Delegation does that) and waiting for the person's answer.

- **Problems:**
  - **[The Mind judges risk in its own flow](SPECS.md#hprob-the-mind-judges-risk-in-its-own-flow):** Which step a piece is, how risky it is and whether to ask were worked out by code inside the Mind's flow, with a table of tools and their actions kept there, so the order that keeps a person's consent had no solution of its own and a new tool had to be added to the Mind.
- **Ideals:**
  - **[The Mind only applies solutions](SPECS.md#hideal-the-mind-only-applies-solutions):** Every action of the Mind is the application of a solution, and what the Mind itself does is choose which one.
  - **[Asked only when wanted](../../consciousness/SPECS.md#hideal-asked-only-when-the-person-would-want-it):** An AI representative asks a person when that person would want to be asked, and otherwise proceeds or declines.
- **Uses:** [Decide when to ask a person](../../consciousness/judgment_calls/README.md), [Signal risks before risky steps](../nervous_system/README.md)
- **Used by:** [Plan and respond to a request](../SPECS.md#plan-and-respond-to-a-request)
- **Entry call:** `hubofhubs.run("gate-a-piece-before-it-is-handed-on", ...)`
- **Selected implementation:** **[Risk Report Then Judgment](delegation/SPECS.md#gate-a-piece-before-it-is-handed-onrisk_then_judgment):** Reads the kind of step from the solution the piece names (its declared action; an answer when the piece names none), asks the Nervous System for one digest and the ranked risk report of that step for the person (their weights, the classes already answered, the evidence the caller has), then asks Judgment Calls to decide on the whole report with the answered classes in its context. It returns the decision, why the piece was refused when it was, and the steps it took.
- **Latest result:** not measured yet
- **Metric:** **[Measure implementations on real cases](delegation/SPECS.md#metric-for-gate-a-piece-before-it-is-handed-on):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.5), (scripted-check, 0.5)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)**

### [Change a project's code](delegation/README.md) ([`change-a-projects-code`](delegation/SPECS.md#change-a-projects-code))

**Purpose:** Let any worker change a project's code as someone who knows the project would.

**Approach:** Find from the files whose solution is being changed and what applies to it, tell the worker before it writes, judge the work by the same finding, and send it back with what is missing.

**Application question:** Which project is changed, and who does the work?

**Out of scope:** Using a project's solution (that goes through its own interface), deciding what to change (the Planner does that), carrying out the change (Delegated Agent Sessions does that) and checking that the goal was met (Goal Completion does that).

**Inherited:** knowledge from delegate-work-with-its-authority

- **Problems:**
  - **[Coder not told the rules](delegation/SPECS.md#hprob-coder-not-told-the-projects-rules):** Whoever changes a project's code is not told whose solution it is or which of the project's rules apply, and reports the work done before anyone has judged it by them.
- **Ideals:**
  - **[Every handoff carries authority and a standard](delegation/SPECS.md#hideal-every-handoff-carries-authority-and-done-standard):** Each handoff names the authority it carries and the done-standard of its sub-goal.
- **Uses:** [Send model calls through one path](../../world/SPECS.md#send-model-calls-through-one-path)
- **Used by:** [Plan and respond to a request](../SPECS.md#plan-and-respond-to-a-request)
- **Entry call:** `hubofhubs.run("change-a-projects-code", {'root': '.', 'goal': 'add a line to README.md'})`
- **Selected implementation:** **[Rules, Then Rating](delegation/SPECS.md#change-a-projects-coderules_then_rating):** Selects from the files the goal names, or from the standards its words point to when it names none. After the work it selects again from what was written, makes the measures the project's tags call for, and asks the worker again with the reasons. Structure fit and the reading of each rule are advice on request.
- **Latest result:** not measured yet
- **Metric:** **[Check promises with scripts](delegation/SPECS.md#metric-for-change-a-projects-code):** Give builders and reviewers trustworthy evidence on whether each written promise (a contract, or the proof a task requires) holds in the situations where people rely on it.
  - **Formula:** [(scripted-check, 1)]
  - **Measured by:**
    - **[scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)**

### [Continue a path from kept outputs](kept_path/README.md) ([`continue-a-path-from-kept-outputs`](kept_path/SPECS.md#continue-a-path-from-kept-outputs))

**Purpose:** Let a person take their time, change their mind or lose the connection without the AI paying twice, or doing twice, what it already did.

**Approach:** Keep each step's output under everything that fed it and each write under a claim made before it, so a path that stops goes on from there and a changed answer runs only what rests on it.

**Application question:** Which steps change something outside, and for each: can it look whether it already happened, be changed, or be taken back?

**Out of scope:** What the steps are and what they do, which answers to confirm, and showing the questions.

- **Problems:**
  - **[A retry forgets what already worked](SPECS.md#hprob-a-retry-forgets-what-already-worked):** After an attempt that fell short, a plan is made again for the whole request, so work that succeeded is done twice or the failure is not told to the Planner.
- **Ideals:**
  - **[A retry does only what is left](SPECS.md#hideal-a-retry-does-only-what-is-left):** A second attempt plans only the pieces the first did not deliver, and says why.
- **Uses:** [Limit confirmations along a path](../../consciousness/judgment_calls/path_confirmations/README.md)
- **Used by:** [Plan and respond to a request](../SPECS.md#plan-and-respond-to-a-request)
- **Entry call:** `hubofhubs.run("continue-a-path-from-kept-outputs", {'path': 'demo', 'steps': []})`
- **Selected implementation:** **[Outputs Kept by What Fed Them](kept_path/SPECS.md#continue-a-path-from-kept-outputskept_by_digest):** Keeps each output under a digest of what fed it and each write under a claim, sweeps the path until only what waits is left, asks once and goes on with the answers. Digests and versions are ESOI's Reuse unchanged outputs; what it adds is the graph, the person's answers, the claims and a store that can be a database.
- **Latest result:** Outputs Kept by What Fed Them (`kept_by_digest`), score 1.00 (30 of 30 cases), 2026-12-22
- **Metric:** **[Measure implementations on real cases](kept_path/SPECS.md#metric-for-continue-a-path-from-kept-outputs):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.3333), (scripted-check, 0.3333), (resource-metering, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[resource-metering](../../self/integrity/measuring_methods/SPECS.md#resource-metering)**

### [Plan a request into pieces](planner/README.md) ([`plan-a-request-into-pieces`](planner/SPECS.md#plan-a-request-into-pieces))

**Purpose:** Turn a request into pieces that can be done and checked, each with the worker category that fits it, and replan from what failed.

**Approach:** Break the request into pieces, each with the sub-goal it must meet and one worker category, and plan again only the pieces that failed when the goal was unmet; the arms differ in how they read the request (by its words, or by a model), not in what they return.

**Application question:** What do you want done, and what must the plan achieve?

**Out of scope:** Doing a piece (Delegation hands it on), and setting the target of the request (Metric Translation).

- **Problems:**
  - **[One prompt carries every instruction](SPECS.md#hprob-one-prompt-carries-every-instruction):** As standing instructions and corrections pile up, they are often all added to every task's prompt, so cost grows and quality can fall.
- **Ideals:**
  - **[Only the instructions a task needs](SPECS.md#hideal-only-the-instructions-a-task-needs):** Each task is given the instructions that bear on it and no others, so quality holds and cost stays low as the system learns more.
- **Uses:** [Send model calls through one path](../../world/SPECS.md#send-model-calls-through-one-path)
- **Used by:** [Replan the pieces that did not deliver](planner/README.md), [Route a request](request_router/README.md), [Plan and respond to a request](../SPECS.md#plan-and-respond-to-a-request)
- **Entry call:** `hubofhubs.run("plan-a-request-into-pieces", {'request': 'what is the latest Rust version?'})`
- **Selected implementation:** **[Split and Route by Cues](planner/SPECS.md#plan-a-request-into-piecescue_router):** Splits a request at numbered or bulleted steps and at "then", and routes each piece to a worker category by the words it uses (an edit verb, a literature word, a question or freshness word); on a replan it plans only the pieces that failed.
- **Latest result:** Split and Route by Cues (`cue_router`), 64% (67 of 105 cases), 2026-11-04
- **Metric:** **[Measure implementations on real cases](planner/SPECS.md#metric-for-plan-a-request-into-pieces):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.5), (labelled-answer-check, 0.5)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[labelled-answer-check](../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)**

### [Replan the pieces that did not deliver](planner/README.md) ([`replan-the-pieces-that-did-not-deliver`](planner/SPECS.md#replan-the-pieces-that-did-not-deliver))

**Purpose:** Turn an attempt that fell short into a new plan for what is left, without redoing what worked.

**Approach:** Read from the last attempt's results which pieces were refused, failed or fell short of their sub-goal, tell the Planner those and why, and plan only them again.

**Application question:** When a first try falls short, should the AI plan again only what failed, or start the whole request over?

**Out of scope:** Deciding whether another attempt is worth making, setting the target of the request, and doing a piece.

**Inherited:** knowledge from plan-a-request-into-pieces

- **Problems:**
  - **[A retry forgets what already worked](SPECS.md#hprob-a-retry-forgets-what-already-worked):** After an attempt that fell short, a plan is made again for the whole request, so work that succeeded is done twice or the failure is not told to the Planner.
- **Ideals:**
  - **[A retry does only what is left](SPECS.md#hideal-a-retry-does-only-what-is-left):** A second attempt plans only the pieces the first did not deliver, and says why.
  - **[The Mind only applies solutions](SPECS.md#hideal-the-mind-only-applies-solutions):** Every action of the Mind is the application of a solution, and what the Mind itself does is choose which one.
- **Uses:** [Plan a request into pieces](planner/README.md)
- **Used by:** [Plan and respond to a request](../SPECS.md#plan-and-respond-to-a-request)
- **Entry call:** `hubofhubs.run("replan-the-pieces-that-did-not-deliver", ...)`
- **Selected implementation:** **[Plan Again What Failed](planner/SPECS.md#replan-the-pieces-that-did-not-deliverplan_again_what_failed):** Collects the pieces of the last attempt that were refused, failed or said they did not meet their sub-goal, adds the pieces that fell short of their own solution's target, and calls the Planner with that list and the reason as what is unmet, so a piece that met its sub-goal is not planned again.
- **Latest result:** not measured yet
- **Metric:** **[Measure implementations on real cases](planner/SPECS.md#metric-for-replan-the-pieces-that-did-not-deliver):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.5), (scripted-check, 0.5)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)**

### [Resolve a reference](reference_resolver/README.md) ([`resolve-a-reference`](reference_resolver/SPECS.md#resolve-a-reference))

**Purpose:** Tie a phrase to the thing it names only when it is that thing.

**Approach:** Offer the phrase and the candidates to an arm that returns match with the one candidate's id, or abstain; a match is always a candidate offered, and the caller does nothing on an abstain except say it did not find the thing.

**Application question:** What are you referring to, and what are the things it could mean?

**Out of scope:** Deciding whether the matched thing may be changed (the caller's own safety rule decides that) and finding the candidates (the caller supplies them).

- **Problems:**
  - **[A reference is settled by shared words](reference_resolver/SPECS.md#hprob-reference-settled-by-shared-words):** A phrase that refers to a person, a goal or a post is matched to a candidate by the words they share, in several parts that each do it their own way, and none of them can say that no candidate is meant.
- **Ideals:**
  - **[No match without the thing itself](reference_resolver/SPECS.md#hideal-no-reference-without-the-thing-itself):** A phrase is tied to a candidate only when it is that candidate; otherwise the system says it does not know and goes on without guessing.
- **Uses:** [Send model calls through one path](../../world/SPECS.md#send-model-calls-through-one-path)
- **Used by:** [Plan and respond to a request](../SPECS.md#plan-and-respond-to-a-request)
- **Entry call:** `hubofhubs.run("resolve-a-reference", ...)`
- **Selected implementation:** **[ID and Exact Match](reference_resolver/SPECS.md#resolve-a-referenceexact_match):** Matches by id, by the whole name or an alias, or by every word of the phrase being a whole word of one candidate's name (a caller can ask for the whole name only); two candidates that fit, or none, is an abstain.
- **Latest result:** ID and Exact Match (`exact_match`), 88% (28 of 32 cases), 2026-11-07
- **Metric:** **[Measure implementations on real cases](reference_resolver/SPECS.md#metric-for-resolve-a-reference):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.25), (labelled-answer-check, 0.25), (parent-confirmation, 0.25), (when-metrics-are-run, 0.25)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[labelled-answer-check](../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)**
    - **[parent-confirmation](../../self/integrity/measuring_methods/SPECS.md#parent-confirmation)**
    - **[when-metrics-are-run](../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)**

### [Route a request](request_router/README.md) ([`route-a-request`](request_router/SPECS.md#route-a-request))

**Purpose:** Understand what a request asks for before the system answers, acts or writes, in one place.

**Approach:** Decide the path once, from the request, what the Mind can see and labelled requests of the same kind; never let several judges decide it in turn, and never guess when no arm can decide.

**Application question:** What are you asking the system for, in your own words?

**Out of scope:** Choosing the worker for each piece (the Planner does that), whether an action is allowed (Judgment Calls) and writing the reply (the Response Writer).

- **Problems:**
  - **[The route of a request is decided in many places](request_router/SPECS.md#hprob-request-route-decided-in-many-places):** What a request asks of the system (to be told something, something done, text written, or not yet understood) is decided by several parts that each read the request their own way: an analyser, the plan itself, a cue check, a draft flag and guards after the plan.
- **Ideals:**
  - **[A request goes where it asks](request_router/SPECS.md#hideal-a-request-goes-where-it-asks):** Each request is understood once, as what it asks for, and every later part works from that one reading.
- **Uses:** [Send model calls through one path](../../world/SPECS.md#send-model-calls-through-one-path), [Plan a request into pieces](planner/README.md)
- **Used by:** [Plan and respond to a request](../SPECS.md#plan-and-respond-to-a-request)
- **Entry call:** `hubofhubs.run("route-a-request", ...)`
- **Selected implementation:** **[One Cheap Classifier Call](request_router/SPECS.md#route-a-requestsingle_classifier):** One model call through Model Plumbing, at the cheap tier, is asked which of information, act, draft or clarify the request is, reading the request and what the Mind can already see; a reply outside the list raises.
- **Latest result:** Always Information (`majority_floor`), 28% (16 of 57 cases), 2026-11-25
- **Metric:** **[Measure implementations on real cases](request_router/SPECS.md#metric-for-route-a-request):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.25), (labelled-answer-check, 0.25), (parent-confirmation, 0.25), (when-metrics-are-run, 0.25)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[labelled-answer-check](../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)**
    - **[parent-confirmation](../../self/integrity/measuring_methods/SPECS.md#parent-confirmation)**
    - **[when-metrics-are-run](../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)**

### [Write the response](response_writer/README.md) ([`write-the-response`](response_writer/SPECS.md#write-the-response))

**Purpose:** Write what the Mind outputs for its reader.

**Approach:** Write the reply from the results of the delegated pieces to the profile's criteria, saying plainly what a step could not do, and nothing a result did not hold.

**Application question:** Who will read the answer, and how should it sound to them?

**Out of scope:** Judging the response against the quality profile (Response Quality does that) and deciding what to say (the Planner and workers do that).

- **Problems:**
  - **[One prompt carries every instruction](SPECS.md#hprob-one-prompt-carries-every-instruction):** As standing instructions and corrections pile up, they are often all added to every task's prompt, so cost grows and quality can fall.
- **Ideals:**
  - **[Only the instructions a task needs](SPECS.md#hideal-only-the-instructions-a-task-needs):** Each task is given the instructions that bear on it and no others, so quality holds and cost stays low as the system learns more.
- **Uses:** [Send model calls through one path](../../world/SPECS.md#send-model-calls-through-one-path)
- **Used by:** [Plan and respond to a request](../SPECS.md#plan-and-respond-to-a-request)
- **Entry call:** `hubofhubs.run("write-the-response", {'results': [], 'profile': None})`
- **Selected implementation:** **[Cited Results](response_writer/SPECS.md#write-the-responsecited_results):** Writes the results in order, one paragraph each, then the sources by title and link, and says plainly when a piece was refused or failed.
- **Latest result:** Cited Results (`cited_results`), 100% (44 of 44 cases), 2026-11-04
- **Metric:** **[Measure implementations on real cases](response_writer/SPECS.md#metric-for-write-the-response):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.5), (scripted-check, 0.5)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)**

## One level below

This intent is implemented by the sub-intents and solutions below it; each shows whether it goes deeper.

- **[Merge context into one view](context_intake/README.md)** (solution with implementations): Give the Planner one view of what is known for a request, whatever its source.
- **[Delegate work with its authority](delegation/README.md)** (solution with implementations): Hand work on without losing the authority it was given or the standard that says it is done, enforce the authority, the goal record's budget and cancellation (down to a running agent session), and refuse a piece it may not run with the reason.
- **[Gate a piece before it is handed on](delegation/README.md)** (solution with implementations): Hand a piece of work to a worker only when the person it is done for would want it done without asking.
- **[Change a project's code](delegation/README.md)** (solution with implementations): Let any worker change a project's code as someone who knows the project would.
- **[Continue a path from kept outputs](kept_path/README.md)** (solution with implementations): Let a person take their time, change their mind or lose the connection without the AI paying twice, or doing twice, what it already did.
- **[Plan a request into pieces](planner/README.md)** (solution with implementations): Turn a request into pieces that can be done and checked, each with the worker category that fits it, and replan from what failed.
- **[Replan the pieces that did not deliver](planner/README.md)** (solution with implementations): Turn an attempt that fell short into a new plan for what is left, without redoing what worked.
- **[Resolve a reference](reference_resolver/README.md)** (solution with implementations): Tie a phrase to the thing it names only when it is that thing.
- **[Route a request](request_router/README.md)** (solution with implementations): Understand what a request asks for before the system answers, acts or writes, in one place.
- **[Write the response](response_writer/README.md)** (solution with implementations): Write what the Mind outputs for its reader.

## Specification files

- Specifications beside the code: [hubofhubs/intelligence/mind/context_intake](context_intake/README.md), [hubofhubs/intelligence/mind/delegation](delegation/README.md), [hubofhubs/intelligence/mind/kept_path](kept_path/README.md), [hubofhubs/intelligence/mind/planner](planner/README.md), [hubofhubs/intelligence/mind/reference_resolver](reference_resolver/README.md), [hubofhubs/intelligence/mind/request_router](request_router/README.md), [hubofhubs/intelligence/mind/response_writer](response_writer/README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)
- Specifications: [intent.csv](intent.csv), [problems.csv](problems.csv), [ideals.csv](ideals.csv)
- This intent's solutions, problems and ideals are kept in the folders beside the code listed above; `esoi specs where ID` names the file of any specification
- Diagram page: [diagram.md](diagram.md)

*Generated from the CSV files beside this page by `esoi readmes`. Edit the CSV files, not this page.*
