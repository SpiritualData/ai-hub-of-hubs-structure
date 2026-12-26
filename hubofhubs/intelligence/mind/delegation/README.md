# delegation

Breadcrumb: [Top](../../../../esoi/README.md) > [Intelligence](../../README.md) > [The Mind](../README.md) > delegation

Part of [The Mind](../README.md)

## [Delegate work with its authority](README.md) ([`delegate-work-with-its-authority`](SPECS.md#delegate-work-with-its-authority))

**Purpose:** Hand work on without losing the authority it was given or the standard that says it is done, enforce the authority, the goal record's budget and cancellation (down to a running agent session), and refuse a piece it may not run with the reason.

**Approach:** Hand each piece to the worker its category names only when a worker is needed, carrying the Representative's authority and the sub-goal's done-standard, enforce authority, budget and cancellation, and answer a piece that needs no worker from the view.

**Application question:** How much may the work you hand on cost?

**Out of scope:** Deciding the pieces (the Planner does that), checking the done-standard (Goal Completion does that), and carrying out the work (the tools do that).

- **Problems:**
  - **[Handoff loses authority and done standard](SPECS.md#hprob-handoff-loses-authority-and-done-standard):** A worker given one piece of a request is often not told the authority it carries or what done means for that piece.
- **Ideals:**
  - **[Every handoff carries authority and a standard](SPECS.md#hideal-every-handoff-carries-authority-and-done-standard):** Each handoff names the authority it carries and the done-standard of its sub-goal.
- **Uses:** [Send model calls through one path](../../../world/SPECS.md#send-model-calls-through-one-path), [Define each part's role](../../../self/role_understanding/README.md), [Bring in public science](../../../world/SPECS.md#bring-in-public-science), [Use the best tool of each category](../../../world/SPECS.md#use-the-best-tool-of-each-category)
- **Used by:** [Plan and respond to a request](../../SPECS.md#plan-and-respond-to-a-request)
- **Entry call:** `hubofhubs.run("delegate-work-with-its-authority", {'pieces': [], 'authority': {}})`
- **Selected implementation:** **[Route to Tools and Science](SPECS.md#delegate-work-with-its-authorityto_tools):** Hands each piece to the worker its tool names (web search, file reading or editing, connected systems, agent sessions, Science), refusing a category the authority does not allow, a piece past the budget or after a cancel, and handing a stop hook to the worker.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-delegate-work-with-its-authority):** Conformance cases written here (tests/test_orchestrate_parts.py) over recording workers: allowed, refused for authority, refused for the pieces budget, cancelled before a piece and a stop hook handed through Tools. Cannot see: Recording workers, not a live agent session; the dollar part of the budget needs a worker that reports its cost.
  - **Formula:** [(measurement-harness, 0.5), (scripted-check, 0.5)]
  - **Measured by:**
    - **[measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
- Implemented by: [`hubofhubs/intelligence/mind/delegation/__init__.py`](__init__.py), [`hubofhubs/intelligence/mind/delegation/coding.py`](coding.py), [`hubofhubs/intelligence/mind/delegation/delegation.py`](delegation.py), [`hubofhubs/intelligence/mind/delegation/gate.py`](gate.py), [`hubofhubs/intelligence/mind/delegation/interface.py`](interface.py), [`hubofhubs/intelligence/mind/delegation/limits.py`](limits.py), [`hubofhubs/intelligence/mind/delegation/overseer/__init__.py`](overseer/__init__.py), [`hubofhubs/intelligence/mind/delegation/overseer/oversee.py`](overseer/oversee.py) and 418 more

### Top implementations of Delegate work with its authority

| Implementation | Result | In use |
|---|---|---|
| Route to Tools and Science (`to_tools`) | not measured | selected |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-delegate-work-with-its-authority)**. Conformance cases written here (tests/test_orchestrate_parts.py) over recording workers: allowed, refused for authority, refused for the pieces budget, cancelled before a piece and a stop hook handed through Tools.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## [Gate a piece before it is handed on](README.md) ([`gate-a-piece-before-it-is-handed-on`](SPECS.md#gate-a-piece-before-it-is-handed-on))

**Purpose:** Hand a piece of work to a worker only when the person it is done for would want it done without asking.

**Approach:** Read what kind of step a piece is from the solution that does it, have the Nervous System rank its risk for the person, and have Judgment Calls decide on the whole report; a piece nobody decided on is not handed on.

**Out of scope:** Raising the risk signal (the Nervous System does that), the decision itself and what the person's thresholds are (Judgment Calls and Feedback Learning), handing the piece on (Delegation does that) and waiting for the person's answer.

- **Problems:**
  - **[The Mind judges risk in its own flow](../SPECS.md#hprob-the-mind-judges-risk-in-its-own-flow):** Which step a piece is, how risky it is and whether to ask were worked out by code inside the Mind's flow, with a table of tools and their actions kept there, so the order that keeps a person's consent had no solution of its own and a new tool had to be added to the Mind.
- **Ideals:**
  - **[The Mind only applies solutions](../SPECS.md#hideal-the-mind-only-applies-solutions):** Every action of the Mind is the application of a solution, and what the Mind itself does is choose which one.
  - **[Asked only when wanted](../../../consciousness/SPECS.md#hideal-asked-only-when-the-person-would-want-it):** An AI representative asks a person when that person would want to be asked, and otherwise proceeds or declines.
- **Uses:** [Decide when to ask a person](../../../consciousness/judgment_calls/README.md), [Signal risks before risky steps](../../nervous_system/README.md)
- **Used by:** [Plan and respond to a request](../../SPECS.md#plan-and-respond-to-a-request)
- **Entry call:** `hubofhubs.run("gate-a-piece-before-it-is-handed-on", ...)`
- **Selected implementation:** **[Risk Report Then Judgment](SPECS.md#gate-a-piece-before-it-is-handed-onrisk_then_judgment):** Reads the kind of step from the solution the piece names (its declared action; an answer when the piece names none), asks the Nervous System for one digest and the ranked risk report of that step for the person (their weights, the classes already answered, the evidence the caller has), then asks Judgment Calls to decide on the whole report with the answered classes in its context. It returns the decision, why the piece was refused when it was, and the steps it took.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-gate-a-piece-before-it-is-handed-on):** Written cases (hubofhubs/intelligence/mind/delegation/tests/test_gating.py) over recording watch and judgment seats: the kind of step read from each of the eight solutions that declare one and from one that declares none, a piece with no worker answered, a risky piece asked about with the class to remember, a safe piece let through with the steps it took, a failed check and a failed judgment each refused, and the Mind handing on only what the gate allowed. One number: the share of cases that pass. Cannot see: the seats are recordings, so how well the real Nervous System ranks and the real Judgment Calls decides is their own measure.
  - **Formula:** [(measurement-harness, 0.5), (scripted-check, 0.5)]
  - **Measured by:**
    - **[measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
- Implemented by: [`hubofhubs/intelligence/mind/delegation/__init__.py`](__init__.py), [`hubofhubs/intelligence/mind/delegation/coding.py`](coding.py), [`hubofhubs/intelligence/mind/delegation/delegation.py`](delegation.py), [`hubofhubs/intelligence/mind/delegation/gate.py`](gate.py), [`hubofhubs/intelligence/mind/delegation/interface.py`](interface.py), [`hubofhubs/intelligence/mind/delegation/limits.py`](limits.py), [`hubofhubs/intelligence/mind/delegation/overseer/__init__.py`](overseer/__init__.py), [`hubofhubs/intelligence/mind/delegation/overseer/oversee.py`](overseer/oversee.py) and 420 more

### Top implementations of Gate a piece before it is handed on

| Implementation | Result | In use |
|---|---|---|
| Risk Report Then Judgment (`risk_then_judgment`) | not measured | selected |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-gate-a-piece-before-it-is-handed-on)**. Written cases (hubofhubs/intelligence/mind/delegation/tests/test_gating.py) over recording watch and judgment seats: the kind of step read from each of the eight solutions that declare one and from one that declares none, a piece with no worker answered, a risky piece asked about with the class to remember, a safe piece let through with the steps it took, a failed check and a failed judgment each refused, and the Mind handing on only what the gate allowed.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## [Change a project's code](README.md) ([`change-a-projects-code`](SPECS.md#change-a-projects-code))

**Purpose:** Let any worker change a project's code as someone who knows the project would.

**Approach:** Find from the files whose solution is being changed and what applies to it, tell the worker before it writes, judge the work by the same finding, and send it back with what is missing.

**Application question:** What must stop a change to your project, and how do you check one?

**Out of scope:** Using a project's solution (that goes through its own interface), deciding what to change (the Planner does that), carrying out the change (Delegated Agent Sessions does that) and checking that the goal was met (Goal Completion does that).

- **Problems:**
  - **[Coder not told the rules](SPECS.md#hprob-coder-not-told-the-projects-rules):** Whoever changes a project's code is not told whose solution it is or which of the project's rules apply, and reports the work done before anyone has judged it by them.
- **Ideals:**
  - **[Every handoff carries authority and a standard](SPECS.md#hideal-every-handoff-carries-authority-and-done-standard):** Each handoff names the authority it carries and the done-standard of its sub-goal.
- **Uses:** [Send model calls through one path](../../../world/SPECS.md#send-model-calls-through-one-path)
- **Used by:** [Plan and respond to a request](../../SPECS.md#plan-and-respond-to-a-request)
- **Entry call:** `hubofhubs.run("change-a-projects-code", {'root': '.', 'goal': 'add a line to README.md'})`
- **Selected implementation:** **[Rules, Then Rating](SPECS.md#change-a-projects-coderules_then_rating):** Selects from the files the goal names, or from the standards its words point to when it names none. After the work it selects again from what was written, makes the measures the project's tags call for, and asks the worker again with the reasons. Structure fit and the reading of each rule are advice on request.
- **Metric:** **[Check promises with scripts](SPECS.md#metric-for-change-a-projects-code):** Written cases (hubofhubs/intelligence/mind/delegation/tests/test_coding.py) over a small project with records: the solution, rules and measures named before, a rule routed by the lines written, misplaced work sent back and never called done, a measure that cannot be made owed, and a model's word on a rule kept as advice. Then ten real changes, whose owner says whether each verdict is right.
  - **Formula:** [(scripted-check, 1)]
  - **Measured by:**
    - **[scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
- Implemented by: [`hubofhubs/intelligence/mind/delegation/__init__.py`](__init__.py), [`hubofhubs/intelligence/mind/delegation/coding.py`](coding.py), [`hubofhubs/intelligence/mind/delegation/delegation.py`](delegation.py), [`hubofhubs/intelligence/mind/delegation/gate.py`](gate.py), [`hubofhubs/intelligence/mind/delegation/interface.py`](interface.py), [`hubofhubs/intelligence/mind/delegation/limits.py`](limits.py), [`hubofhubs/intelligence/mind/delegation/overseer/__init__.py`](overseer/__init__.py), [`hubofhubs/intelligence/mind/delegation/overseer/oversee.py`](overseer/oversee.py) and 418 more

### Top implementations of Change a project's code

| Implementation | Result | In use |
|---|---|---|
| Rules, Then Rating (`rules_then_rating`) | not measured | selected |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Check promises with scripts](SPECS.md#metric-for-change-a-projects-code)**. Written cases (hubofhubs/intelligence/mind/delegation/tests/test_coding.py) over a small project with records: the solution, rules and measures named before, a rule routed by the lines written, misplaced work sent back and never called done, a measure that cannot be made owed, and a model's word on a rule kept as advice.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Route to Tools and Science](SPECS.md#delegate-work-with-its-authorityto_tools)** | `delegate-work-with-its-authority:to_tools` | Hands each piece to the worker its tool names (web search, file reading or editing, connected systems, agent sessions, Science), refusing a category the authority does not allow, a piece past the budget or after a cancel, and handing a stop hook to the worker. | [`delegation.py`](delegation.py) | selected | [Send model calls through one path](../../../world/SPECS.md#send-model-calls-through-one-path), [Define each part's role](../../../self/role_understanding/README.md), [Bring in public science](../../../world/SPECS.md#bring-in-public-science), [Use the best tool of each category](../../../world/SPECS.md#use-the-best-tool-of-each-category) |
| **[Risk Report Then Judgment](SPECS.md#gate-a-piece-before-it-is-handed-onrisk_then_judgment)** | `gate-a-piece-before-it-is-handed-on:risk_then_judgment` | Reads the kind of step from the solution the piece names (its declared action; an answer when the piece names none), asks the Nervous System for one digest and the ranked risk report of that step for the person (their weights, the classes already answered, the evidence the caller has), then asks Judgment Calls to decide on the whole report with the answered classes in its context. It returns the decision, why the piece was refused when it was, and the steps it took. | [`gate.py`](gate.py) | selected | [Decide when to ask a person](../../../consciousness/judgment_calls/README.md), [Signal risks before risky steps](../../nervous_system/README.md) |
| **[Rules, Then Rating](SPECS.md#change-a-projects-coderules_then_rating)** | `change-a-projects-code:rules_then_rating` | Selects from the files the goal names, or from the standards its words point to when it names none. After the work it selects again from what was written, makes the measures the project's tags call for, and asks the worker again with the reasons. Structure fit and the reading of each rule are advice on request. | [`coding.py`](coding.py) | selected | [Send model calls through one path](../../../world/SPECS.md#send-model-calls-through-one-path) |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-delegate-work-with-its-authority):** Conformance cases written here (tests/test_orchestrate_parts.py) over recording workers: allowed, refused for authority, refused for the pieces budget, cancelled before a piece and a stop hook handed through Tools. Cannot see: Recording workers, not a live agent session; the dollar part of the budget needs a worker that reports its cost.
- **[Measure implementations on real cases](SPECS.md#metric-for-gate-a-piece-before-it-is-handed-on):** Written cases (hubofhubs/intelligence/mind/delegation/tests/test_gating.py) over recording watch and judgment seats: the kind of step read from each of the eight solutions that declare one and from one that declares none, a piece with no worker answered, a risky piece asked about with the class to remember, a safe piece let through with the steps it took, a failed check and a failed judgment each refused, and the Mind handing on only what the gate allowed. One number: the share of cases that pass. Cannot see: the seats are recordings, so how well the real Nervous System ranks and the real Judgment Calls decides is their own measure.
- **[Check promises with scripts](SPECS.md#metric-for-change-a-projects-code):** Written cases (hubofhubs/intelligence/mind/delegation/tests/test_coding.py) over a small project with records: the solution, rules and measures named before, a rule routed by the lines written, misplaced work sent back and never called done, a measure that cannot be made owed, and a model's word on a rule kept as advice. Then ten real changes, whose owner says whether each verdict is right.

## Problems

- **[Handoff loses authority and done standard](SPECS.md#hprob-handoff-loses-authority-and-done-standard):** A worker given one piece of a request is often not told the authority it carries or what done means for that piece.
- **[Coder not told the rules](SPECS.md#hprob-coder-not-told-the-projects-rules):** Whoever changes a project's code is not told whose solution it is or which of the project's rules apply, and reports the work done before anyone has judged it by them.

## Ideals

- **[Every handoff carries authority and a standard](SPECS.md#hideal-every-handoff-carries-authority-and-done-standard):** Each handoff names the authority it carries and the done-standard of its sub-goal.

## Where to go next

- Up: [hubofhubs](../../../README.md)
- Intent: [The Mind](../README.md)
- Repository: [top README](../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
