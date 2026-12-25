# Specifications of delegation

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [The Mind](../SPECS.md#mind)

## Problems

### hprob-handoff-loses-authority-and-done-standard

<!-- esoi-base: name=4258758c description=265fba73 who_has_it=5f1579d2 significance=73329baa impediment=1753e5a6 workarounds=38afecf5 solution_ids=cbffd54f ideal_ids=b6c47b21 parent_problem_ids=65c534e6 -->

**Name:** Handoff loses authority and done standard

**Description:** A worker given one piece of a request is often not told the authority it carries or what done means for that piece.

**Who has it:** People who delegate to an AI that delegates further.

**Significance:** A worker may do too much, too little or the wrong thing, and it is hard to tell afterwards which.

**Impediment:** Authority and done-standards are rarely written down for sub-goals.

**Workarounds:** A prompt that restates the request.

**Solution ids:**
- [delegate-work-with-its-authority](#delegate-work-with-its-authority) (Delegate work with its authority)

**Ideal ids:**
- [hideal-every-handoff-carries-authority-and-done-standard](#hideal-every-handoff-carries-authority-and-done-standard) (Every handoff carries authority and a standard)

**Parent problem ids:**
- [HP5](../../../SPECS.md#hp5) (Parts not judged by what they add to the whole)

> Not filled in (add a line such as `**Constraints:** text` to fill one): Constraints.

### hprob-coder-not-told-the-projects-rules

<!-- esoi-base: name=3f3db911 description=74f5cbde who_has_it=400a62d8 significance=958a1df8 impediment=537cb33e workarounds=791e44e9 solution_ids=168e792a ideal_ids=b6c47b21 parent_problem_ids=044b17a0 -->

**Name:** Coder not told the rules

**Description:** Whoever changes a project's code is not told whose solution it is or which of the project's rules apply, and reports the work done before anyone has judged it by them.

**Who has it:** People whose project is changed by many hands, AI and human.

**Significance:** The same fault comes back from each new author, and the owner is the one who finds it.

**Impediment:** The rules live in the project and the worker comes from outside it.

**Workarounds:** Long instructions repeated in every prompt.

**Solution ids:**
- [change-a-projects-code](#change-a-projects-code) (Change a project's code)

**Ideal ids:**
- [hideal-every-handoff-carries-authority-and-done-standard](#hideal-every-handoff-carries-authority-and-done-standard) (Every handoff carries authority and a standard)

**Parent problem ids:**
- [hprob-handoff-loses-authority-and-done-standard](#hprob-handoff-loses-authority-and-done-standard) (Handoff loses authority and done standard)

> Not filled in (add a line such as `**Constraints:** text` to fill one): Constraints.

## Ideals

### hideal-every-handoff-carries-authority-and-done-standard

<!-- esoi-base: name=898b9178 principle=3fb2b35f state_description=609fb342 hints_of_measurement=7b69174a problem_ids=d37abb93 solution_ids=127e9f85 parent_ideal_ids=1293bc8f -->

**Name:** Every handoff carries authority and a standard

**Principle:** Each handoff names the authority it carries and the done-standard of its sub-goal.

**State description:** A worker does what it was allowed to, and everyone can tell when it is done.

**Hints of measurement:** A handoff without either is found.

**Problem ids:**
- [hprob-handoff-loses-authority-and-done-standard](#hprob-handoff-loses-authority-and-done-standard) (Handoff loses authority and done standard)
- [hprob-coder-not-told-the-projects-rules](#hprob-coder-not-told-the-projects-rules) (Coder not told the rules)

**Solution ids:**
- [delegate-work-with-its-authority](#delegate-work-with-its-authority) (Delegate work with its authority)
- [change-a-projects-code](#change-a-projects-code) (Change a project's code)

**Parent ideal ids:**
- [HI5](../../../SPECS.md#hi5) (Every part earns its place in the whole)

## Solutions

### delegate-work-with-its-authority

<!-- esoi-base: name=a695d070 approach=38e9d9e6 purpose=af7139aa description=4e580e22 out_of_scope=281dda81 measures_of_success=8bf96043 milestones=08b65230 knowledge=cbbaf04f parameters=bb2d7d63 inputs=9f44dd1c outputs=d0834458 effects=a05c2e34 usage_notes=ce1eef95 application_question=ab889f40 problem_ids=044b17a0 ideal_ids=b6c47b21 metric_ids=7b07c75c implementations=df3aeff8 interface_name=c5dfb7c2 selected=df3aeff8 authoritative_metric_id=7b07c75c milestones_sentence=d964d35d -->

> Chosen now: [Route to Tools and Science](#delegate-work-with-its-authorityto_tools) (it is the one selected).

**Name:** Delegate work with its authority

**Approach:** Hand each piece to the worker its category names only when a worker is needed, carrying the Representative's authority and the sub-goal's done-standard, enforce authority, budget and cancellation, and answer a piece that needs no worker from the view.

**Purpose:** Hand work on without losing the authority it was given or the standard that says it is done, enforce the authority, the goal record's budget and cancellation (down to a running agent session), and refuse a piece it may not run with the reason.

**Description:** Hands each piece of work to the right worker, only when that is necessary. Every handoff carries the Representative's authority and a sub-goal with its own done-standard.

**Out of scope:** Deciding the pieces (the Planner does that), checking the done-standard (Goal Completion does that), and carrying out the work (the tools do that).

**Measures of success:** Each handoff names the authority it carries and a done-standard, and work is handed on only when necessary.

**Milestones:**
- handoff-names-authority [metric=metric-work-delegation@tier-2]
  - **Sentence:** Each handoff names the authority it carries and a done-standard, and work is handed on only when necessary (authoritative metric metric-work-delegation).

**Knowledge:**
- A run creates tasks for other AIs and chooses the relevant context for each, so a person never has to say again that a later run must know something. *(lesson; person:the author, 2026-12-03 (said once))* <!-- k-delegation-1 -->

**Parameters:** spend_limit (how much the work may spend, the goal record's budget when none is given)

**Inputs:**
- piece (a piece)
- authority (the Representative's authority)
- done_standard (the sub-goal done-standard)

**Outputs:** piece_result (the result of a piece, from the worker that did it)

**Effects:** delegated_calls (reads and writes nothing itself: it calls the entry points of the parts it uses)

**Usage notes:** `hubofhubs.run("delegate-work-with-its-authority", {"pieces": [], "authority": {}})` returns one result per piece. `hubofhubs.intelligence.mind.delegation.solution_workers.work_solution(solution_id, frame=, children=, work=, check=)` works a task through the hierarchy of solutions instead of ad hoc sub-agents: one injected worker per solution, briefed only with that solution's frame and the line its parent hands down, children first (in parallel, within a shared depth, width, calls and rounds budget), their compact reports then going to the parent, each solution's next unmet milestone checked by something other than the worker; it returns a SolutionReport tree.

**Application question:** What work should be handed on, what may it be trusted to do, and how much may it spend?

**Problem ids:**
- [hprob-handoff-loses-authority-and-done-standard](#hprob-handoff-loses-authority-and-done-standard) (Handoff loses authority and done standard)

**Ideal ids:**
- [hideal-every-handoff-carries-authority-and-done-standard](#hideal-every-handoff-carries-authority-and-done-standard) (Every handoff carries authority and a standard)

**Metric ids:**
- [metric-work-delegation](#metric-for-delegate-work-with-its-authority)

**Implementations:**
- [to_tools](#delegate-work-with-its-authorityto_tools) (Route to Tools and Science)

**Interface name:** Delegating

**Selected:** [to_tools](#delegate-work-with-its-authorityto_tools) (Route to Tools and Science)

**Authoritative metric id:** [metric-work-delegation](#metric-for-delegate-work-with-its-authority)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Tags:** text` to fill one): Tags, Specializes.

### gate-a-piece-before-it-is-handed-on

<!-- esoi-base: name=a16371d2 approach=5ba0138e purpose=cfc45d6f description=14d38650 out_of_scope=53e318eb measures_of_success=12f93522 milestones=daa68a26 parameters=903ea500 inputs=a45f361b outputs=76818003 effects=a05c2e34 usage_notes=0da5c148 application_question=5aa8df90 problem_ids=330bf956 ideal_ids=9ed0b5f0 metric_ids=16d55ff0 implementations=c9ab1fb6 interface_name=5fb785a5 selected=c9ab1fb6 authoritative_metric_id=16d55ff0 milestones_sentence=8f2469d1 -->

> Chosen now: [Risk Report Then Judgment](#gate-a-piece-before-it-is-handed-onrisk_then_judgment) (it is the one selected).

**Name:** Gate a piece before it is handed on

**Approach:** Read what kind of step a piece is from the solution that does it, have the Nervous System rank its risk for the person, and have Judgment Calls decide on the whole report; a piece nobody decided on is not handed on.

**Purpose:** Hand a piece of work to a worker only when the person it is done for would want it done without asking.

**Description:** Applies Signal risks before risky steps and Decide when to ask a person to one planned piece, in that order, for one person: the kind of step comes from the declared action of the solution that does the piece (answering when the piece names no worker), the risk report is ranked by the risk weights the person's Representative holds and by the risk classes the person already answered in this run, and the decision is Judgment Calls' on the whole report. It uses Decide when to ask a person: it narrows the signal to one piece of the plan and returns the decision with the risk class to remember once the person answers, and it makes no judgment of its own. A piece whose risk cannot be checked, or that nobody decided on, is refused; no decision is not a yes.

**Out of scope:** Raising the risk signal (the Nervous System does that), the decision itself and what the person's thresholds are (Judgment Calls and Feedback Learning), handing the piece on (Delegation does that) and waiting for the person's answer.

**Measures of success:** Every piece the gate lets through is one the person would have let through, and no piece is let through unchecked.

**Milestones:**
- gate-keeps-consent [metric=metric-gate-a-piece@tier-2]
  - **Sentence:** Every piece the gate lets through is one the person would have let through, and none unchecked (authoritative metric metric-gate-a-piece).

**Parameters:** None.

**Inputs:**
- piece (one planned piece: its words and the worker it names)
- request (the request, for the digest)
- person (whose weights and thresholds apply)
- weights (the person's risk weights)
- handled (the risk classes already answered in this run)
- evidence (what the caller can show: tool calls so far, waiting work)

**Outputs:**
- decision (proceed, or the decision that was made)
- refused (empty when the piece may go; risk could not be checked, no decision could be made, or asked)
- decided (the decision as Judgment Calls gave it, with the risk class to add to handled once the person answers)
- taken (the steps taken, for the Mind's record)

**Effects:** delegated_calls (reads and writes nothing itself: it calls the entry points of the parts it uses)

**Usage notes:** `hubofhubs.run("gate-a-piece-before-it-is-handed-on", {"piece": {"piece": "read the file", "tool": "read-files-within-a-folder"}, "person": ""})` returns whether the piece may be handed on. The Mind calls it once per planned piece. The kind of step is read from `step_action` declared on the interface of the solution the piece names (`hubofhubs.self.steps.declares_step_action`), never from a table in the Mind.

**Application question:** Which kinds of step may the AI take for you without asking, and which must it ask about first?

**Problem ids:**
- [hprob-the-mind-judges-risk-in-its-own-flow](../SPECS.md#hprob-the-mind-judges-risk-in-its-own-flow) (The Mind judges risk in its own flow)

**Ideal ids:**
- [hideal-the-mind-only-applies-solutions](../SPECS.md#hideal-the-mind-only-applies-solutions) (The Mind only applies solutions)
- [hideal-asked-only-when-the-person-would-want-it](../../../consciousness/SPECS.md#hideal-asked-only-when-the-person-would-want-it) (Asked only when wanted)

**Metric ids:**
- [metric-gate-a-piece](#metric-for-gate-a-piece-before-it-is-handed-on)

**Implementations:**
- [risk_then_judgment](#gate-a-piece-before-it-is-handed-onrisk_then_judgment) (Risk Report Then Judgment)

**Interface name:** PieceGating

**Selected:** [risk_then_judgment](#gate-a-piece-before-it-is-handed-onrisk_then_judgment) (Risk Report Then Judgment)

**Authoritative metric id:** [metric-gate-a-piece](#metric-for-gate-a-piece-before-it-is-handed-on)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Knowledge:** text` to fill one): Knowledge, Tags, Specializes.

### change-a-projects-code

<!-- esoi-base: name=1ebbb865 approach=7eb228dd purpose=2830c210 description=77fa029a out_of_scope=827fc6c5 measures_of_success=80b9e667 milestones=10a6a57b knowledge=813bc6ed parameters=bb1618b0 inputs=66e743ea outputs=2d0babe2 effects=ac7bf889 usage_notes=d32456d6 application_question=d2c5a6f8 problem_ids=874cf298 ideal_ids=b6c47b21 metric_ids=dbb3d182 implementations=056d760e interface_name=fde6a995 selected=056d760e authoritative_metric_id=dbb3d182 milestones_sentence=b0b4c964 -->

> Chosen now: [Rules, Then Rating](#change-a-projects-coderules_then_rating) (it is the one selected).

**Name:** Change a project's code

**Approach:** Find from the files whose solution is being changed and what applies to it, tell the worker before it writes, judge the work by the same finding, and send it back with what is missing.

**Purpose:** Let any worker change a project's code as someone who knows the project would.

**Description:** The done-standard of a piece that changes code is what applies to it in that project: the solution its files belong to, the rules routed to the lines written, and the measures their tags call for. ESOI finds that with no model; this hands it over, makes the measures and repeats while something is missing, within a limit. For one kind of piece it supplies the done-standard and the check. A project adapts it only through its own records, so a project that differs in nothing writes nothing.

**Out of scope:** Using a project's solution (that goes through its own interface), deciding what to change (the Planner does that), carrying out the change (Delegated Agent Sessions does that) and checking that the goal was met (Goal Completion does that).

**Measures of success:** Work reported as done holds what the project asks of it, and work its owner would accept is not sent back.

**Milestones:**
- brief-and-verdict-agree [metric=metric-change-a-projects-code@tier-2]
  - **Sentence:** The brief before and the verdict after come from one finding, a measure not made is owed, and work is sent back with the reason.
- ten-real-changes [metric=metric-change-a-projects-code@tier-4]
  - **Sentence:** Ten real changes by a delegated session, in two projects: their owner agrees with at least nine verdicts.

**Knowledge:**
- Structure fit cannot stop code changes on a brief made by code: it refused 10 of 11 real changes, and 13 of 24 had no recorded owner to judge them by. *(evidence; person:the author, 2026-12-22 (24 past changes of one consumer))* <!-- k-delegation-coding-1 -->

**Parameters:**
- deciding (the rules whose breach, as a model judges it, stops the work)
- measures (what makes each measure, when the caller has its own)
- rounds (how often work is sent back, 2 by default)

**Inputs:**
- goal (what is asked for)
- root (the project)
- files (the files to change, when they are known)
- work (whoever carries it out, for the whole of it)

**Outputs:**
- brief (whose solution it is, the rules and the measures, before anything is written)
- verdict (passed, what refuses it, what is owed, advice, and why)
- sent_back (how often it went back)

**Effects:** sessions_resumed (the worker is asked again when something is missing)

**Usage notes:** `hubofhubs.run("change-a-projects-code", {"root": ".", "goal": "..."})` returns the brief. `RulesThenRating().rate(root, files)` judges what is on disk and not committed, `rate(..., advise=True)` adds a model's reading of each rule and of the structure, and `change(goal, root, work)` does the whole.

**Application question:** Which project is changed, and who does the work?

**Problem ids:**
- [hprob-coder-not-told-the-projects-rules](#hprob-coder-not-told-the-projects-rules) (Coder not told the rules)

**Ideal ids:**
- [hideal-every-handoff-carries-authority-and-done-standard](#hideal-every-handoff-carries-authority-and-done-standard) (Every handoff carries authority and a standard)

**Metric ids:**
- [metric-change-a-projects-code](#metric-for-change-a-projects-code)

**Implementations:**
- [rules_then_rating](#change-a-projects-coderules_then_rating) (Rules, Then Rating)

**Interface name:** ProjectCoding

**Selected:** [rules_then_rating](#change-a-projects-coderules_then_rating) (Rules, Then Rating)

**Authoritative metric id:** [metric-change-a-projects-code](#metric-for-change-a-projects-code)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Tags:** text` to fill one): Tags, Specializes.

## Implementations

### delegate-work-with-its-authority:to_tools

<!-- esoi-base: name=0e75be6f description=0399b517 advantages=b04cdf4f disadvantages=0eb03e09 artifacts=74dde8cc solution_id=cbffd54f uses_solution_ids=560c61ef -->

**Name:** Route to Tools and Science

**Description:** Hands each piece to the worker its tool names (web search, file reading or editing, connected systems, agent sessions, Science), refusing a category the authority does not allow, a piece past the budget or after a cancel, and handing a stop hook to the worker.

**Advantages:** Authority, budget and cancellation are enforced where the work is handed on.

**Disadvantages:** Dollar limits need a worker that reports its cost.

**Artifacts:**
- [hubofhubs/intelligence/mind/delegation/delegation.py](delegation.py)

**Solution id:** [delegate-work-with-its-authority](#delegate-work-with-its-authority) (Delegate work with its authority)

**Uses solution ids:**
- [send-model-calls-through-one-path](../../../world/SPECS.md#send-model-calls-through-one-path) (Send model calls through one path)
- [define-each-parts-role](../../../self/role_understanding/SPECS.md#define-each-parts-role) (Define each part's role)
- [bring-in-public-science](../../../world/SPECS.md#bring-in-public-science) (Bring in public science)
- [use-the-best-tool-of-each-category](../../../world/SPECS.md#use-the-best-tool-of-each-category) (Use the best tool of each category)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

### gate-a-piece-before-it-is-handed-on:risk_then_judgment

<!-- esoi-base: name=b79b3936 description=ca0766eb advantages=43936087 disadvantages=ca495c6c artifacts=5bd7ea67 solution_id=e82a3f2f uses_solution_ids=a0d8e4b1 -->

**Name:** Risk Report Then Judgment

**Description:** Reads the kind of step from the solution the piece names (its declared action; an answer when the piece names none), asks the Nervous System for one digest and the ranked risk report of that step for the person (their weights, the classes already answered, the evidence the caller has), then asks Judgment Calls to decide on the whole report with the answered classes in its context. It returns the decision, why the piece was refused when it was, and the steps it took.

**Advantages:** The order that keeps consent is in one place that has its own cases, and the Mind keeps no table of tools or actions; a new tool declares its action once, on its own interface.

**Disadvantages:** Two calls per piece (a digest and a decision), and a worker that declares no action is risked as the strongest kind.

**Artifacts:**
- [hubofhubs/intelligence/mind/delegation/gate.py](gate.py)
- [hubofhubs/self/step_action.py](../../../self/step_action.py)
- [hubofhubs/self/steps.py](../../../self/steps.py)

**Solution id:** [gate-a-piece-before-it-is-handed-on](#gate-a-piece-before-it-is-handed-on) (Gate a piece before it is handed on)

**Uses solution ids:**
- [decide-when-to-ask-a-person](../../../consciousness/judgment_calls/SPECS.md#decide-when-to-ask-a-person) (Decide when to ask a person)
- [signal-risks-before-risky-steps](../../nervous_system/SPECS.md#signal-risks-before-risky-steps) (Signal risks before risky steps)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

### change-a-projects-code:rules_then_rating

<!-- esoi-base: name=7139b31d description=7bc28ff0 advantages=95504b06 disadvantages=48d11f87 artifacts=1f0d876d solution_id=168e792a uses_solution_ids=b6c95c58 -->

**Name:** Rules, Then Rating

**Description:** Selects from the files the goal names, or from the standards its words point to when it names none. After the work it selects again from what was written, makes the measures the project's tags call for, and asks the worker again with the reasons. Structure fit and the reading of each rule are advice on request.

**Advantages:** A project needs no code of its own. The brief and the verdict cannot disagree, because both are the same function of the files.

**Disadvantages:** A file no record names has no owner, so its brief has rules and no solution. When the goal names no file, the brief before is a guess from its words.

**Artifacts:**
- [hubofhubs/intelligence/mind/delegation/coding.py](coding.py)

**Solution id:** [change-a-projects-code](#change-a-projects-code) (Change a project's code)

**Uses solution ids:**
- [send-model-calls-through-one-path](../../../world/SPECS.md#send-model-calls-through-one-path) (Send model calls through one path)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

## Metrics

### Metric for Delegate work with its authority

<!-- esoi-base: purpose=62bd1e40 limitations=13fd8892 cascading_conditionals=4a64665a formula=99ce181c cascading_conditionals_when=bd11cc73 solution_ids=cbffd54f measuring_solution_ids=ef3edf3e ideal_ids=b6c47b21 command=4be077bd parent_metric_ids=1660c6b4 -->

**Metric id:** metric-work-delegation · **Measures:** [delegate-work-with-its-authority](#delegate-work-with-its-authority)

**Formula:** [(measurement-harness, 0.5), (scripted-check, 0.5)]

> **Measured by:**
>
> - **measurement-harness** ([measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness))
> - **scripted-check** ([scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check))

**Purpose:** Conformance cases written here (tests/test_orchestrate_parts.py) over recording workers: allowed, refused for authority, refused for the pieces budget, cancelled before a piece and a stop hook handed through Tools. Cannot see: Recording workers, not a live agent session; the dollar part of the budget needs a worker that reports its cost.

**Limitations:** Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:**
- offline [sample=full | real=no | gate=all-pass | tier=2]
  - **When:** tests/test_orchestrate_parts.py passes

**Solution ids:**
- [delegate-work-with-its-authority](#delegate-work-with-its-authority) (Delegate work with its authority)

**Measuring solution ids:**
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)

**Ideal ids:**
- [hideal-every-handoff-carries-authority-and-done-standard](#hideal-every-handoff-carries-authority-and-done-standard) (Every handoff carries authority and a standard)

**Command:** python3 -m pytest tests/test_orchestrate_parts.py

**Parent metric ids:**
- [metric-the-mind](../../SPECS.md#metric-for-plan-and-respond-to-a-request)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters.

### Metric for Gate a piece before it is handed on

<!-- esoi-base: purpose=0ddf46e9 limitations=13fd8892 cascading_conditionals=4a64665a formula=99ce181c cascading_conditionals_when=57b3cb03 solution_ids=e82a3f2f measuring_solution_ids=ef3edf3e ideal_ids=0be57a51 command=e3123921 parent_metric_ids=1660c6b4 -->

**Metric id:** metric-gate-a-piece · **Measures:** [gate-a-piece-before-it-is-handed-on](#gate-a-piece-before-it-is-handed-on)

**Formula:** [(measurement-harness, 0.5), (scripted-check, 0.5)]

> **Measured by:**
>
> - **measurement-harness** ([measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness))
> - **scripted-check** ([scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check))

**Purpose:** Written cases (hubofhubs/intelligence/mind/delegation/tests/test_gating.py) over recording watch and judgment seats: the kind of step read from each of the eight solutions that declare one and from one that declares none, a piece with no worker answered, a risky piece asked about with the class to remember, a safe piece let through with the steps it took, a failed check and a failed judgment each refused, and the Mind handing on only what the gate allowed. One number: the share of cases that pass. Cannot see: the seats are recordings, so how well the real Nervous System ranks and the real Judgment Calls decides is their own measure.

**Limitations:** Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:**
- offline [sample=full | real=no | gate=all-pass | tier=2]
  - **When:** hubofhubs/intelligence/mind/delegation/tests/test_gating.py passes

**Solution ids:**
- [gate-a-piece-before-it-is-handed-on](#gate-a-piece-before-it-is-handed-on) (Gate a piece before it is handed on)

**Measuring solution ids:**
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)

**Ideal ids:**
- [hideal-the-mind-only-applies-solutions](../SPECS.md#hideal-the-mind-only-applies-solutions) (The Mind only applies solutions)

**Command:** python3 -m pytest hubofhubs/intelligence/mind/delegation/tests/test_gating.py

**Parent metric ids:**
- [metric-the-mind](../../SPECS.md#metric-for-plan-and-respond-to-a-request)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters.

### Metric for Change a project's code

<!-- esoi-base: purpose=ea294663 limitations=da5d80f7 cascading_conditionals=3c761a29 formula=83c74dba cascading_conditionals_when=aa511a99 solution_ids=168e792a measuring_solution_ids=f9af250c ideal_ids=b6c47b21 command=43eee5cb parent_metric_ids=1660c6b4 -->

**Metric id:** metric-change-a-projects-code · **Measures:** [change-a-projects-code](#change-a-projects-code)

**Formula:** [(scripted-check, 1)]

> **Measured by:**
>
> - **scripted-check** ([scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check))

**Purpose:** Written cases (hubofhubs/intelligence/mind/delegation/tests/test_coding.py) over a small project with records: the solution, rules and measures named before, a rule routed by the lines written, misplaced work sent back and never called done, a measure that cannot be made owed, and a model's word on a rule kept as advice. Then ten real changes, whose owner says whether each verdict is right.

**Limitations:** The first tier shows that the parts agree, not that the verdicts are right.

**Cascading conditionals:**
- offline [sample=full | real=no | gate=all-pass | tier=2]
  - **When:** hubofhubs/intelligence/mind/delegation/tests/test_coding.py passes
- ten-changes [sample=sample:10 | real=yes | gate=competitive | min-pass-rate=0.9 | tier=4 | by=human]
  - **When:** after the offline tier passes and a consumer hands its coding work here

**Solution ids:**
- [change-a-projects-code](#change-a-projects-code) (Change a project's code)

**Measuring solution ids:**
- [scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)

**Ideal ids:**
- [hideal-every-handoff-carries-authority-and-done-standard](#hideal-every-handoff-carries-authority-and-done-standard) (Every handoff carries authority and a standard)

**Command:** python3 -m pytest hubofhubs/intelligence/mind/delegation/tests/test_coding.py

**Parent metric ids:**
- [metric-the-mind](../../SPECS.md#metric-for-plan-and-respond-to-a-request)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters.
