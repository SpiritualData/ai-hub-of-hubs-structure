# Specifications of delegation

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [What the Mind sees and does for one request](../SPECS.md#mind)

## Problems

### hprob-handoff-loses-authority-and-done-standard

<!-- esoi-base: name=4258758c description=265fba73 who_has_it=5f1579d2 significance=73329baa impediment=1753e5a6 workarounds=38afecf5 solution_ids=5214bf63 ideal_ids=b6c47b21 parent_problem_ids=65c534e6 -->

**Name**: Handoff loses authority and done standard

**Description**: A worker given one piece of a request is often not told the authority it carries or what done means for that piece.

**Who has it**: People who delegate to an AI that delegates further.

**Significance**: A worker may do too much, too little or the wrong thing, and it is hard to tell afterwards which.

**Impediment**: Authority and done-standards are rarely written down for sub-goals.

**Workarounds**: A prompt that restates the request.

**Solution ids**:
- [delegation](#delegation) (Delegation)

**Ideal ids**:
- [hideal-every-handoff-carries-authority-and-done-standard](#hideal-every-handoff-carries-authority-and-done-standard) (Every handoff carries authority and a standard)

**Parent problem ids**:
- [HP5](../../../SPECS.md#hp5) (Parts not judged by what they add to the whole)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints.

## Ideals

### hideal-every-handoff-carries-authority-and-done-standard

<!-- esoi-base: name=898b9178 principle=3fb2b35f state_description=609fb342 hints_of_measurement=7b69174a problem_ids=044b17a0 solution_ids=5214bf63 parent_ideal_ids=1293bc8f -->

**Name**: Every handoff carries authority and a standard

**Principle**: Each handoff names the authority it carries and the done-standard of its sub-goal.

**State description**: A worker does what it was allowed to, and everyone can tell when it is done.

**Hints of measurement**: A handoff without either is found.

**Problem ids**:
- [hprob-handoff-loses-authority-and-done-standard](#hprob-handoff-loses-authority-and-done-standard) (Handoff loses authority and done standard)

**Solution ids**:
- [delegation](#delegation) (Delegation)

**Parent ideal ids**:
- [HI5](../../../SPECS.md#hi5) (Every part earns its place in the whole)

## Solutions

### delegation

<!-- esoi-base: name=a6d910ba description=4e580e22 purpose=af7139aa approach=38e9d9e6 out_of_scope=281dda81 measures_of_success=8bf96043 milestones=08b65230 parameters=b665a22f inputs=ed29ddc7 outputs=b11005e6 effects=f798d6d9 usage_notes=87f08ee3 application_question=ab889f40 problem_ids=044b17a0 ideal_ids=b6c47b21 metric_ids=7b07c75c implementations=df3aeff8 interface_name=c5dfb7c2 selected=df3aeff8 authoritative_metric_id=7b07c75c delegates_to=7cf75720 milestones_sentence=d964d35d -->

> Chosen now: [Route to Tools and Science](#delegationto_tools) (it is the one selected).

**Name**: Delegation

**Description**: Hands each piece of work to the right worker, only when that is necessary. Every handoff carries the Representative's authority and a sub-goal with its own done-standard.

**Purpose**: Hand work on without losing the authority it was given or the standard that says it is done, enforce the authority, the goal record's budget and cancellation (down to a running agent session), and refuse a piece it may not run with the reason.

**Approach**: Hand each piece to the worker its category names only when a worker is needed, carrying the Representative's authority and the sub-goal's done-standard, enforce authority, budget and cancellation, and answer a piece that needs no worker from the view.

**Out of scope**: Deciding the pieces (the Planner does that), checking the done-standard (Goal Completion does that), and carrying out the work (the tools do that).

**Measures of success**: Each handoff names the authority it carries and a done-standard, and work is handed on only when necessary.

**Milestones**:
- handoff-names-authority [metric=metric-work-delegation@tier-2]
  - **Sentence**: Each handoff names the authority it carries and a done-standard, and work is handed on only when necessary (authoritative metric metric-work-delegation).

**Parameters**: How much the work may spend (the goal record's budget when none is given).

**Inputs**: A piece, the Representative's authority and the sub-goal done-standard.

**Outputs**: The result of a piece, from the worker that did it.

**Effects**: Reads and writes nothing itself: it calls the entry points of the parts it uses.

**Usage notes**: `hubofhubs.run("delegation", {"pieces": [], "authority": {}})` returns one result per piece. `hubofhubs.intelligence.mind.delegation.solution_workers.work_solution(solution_id, frame=, children=, work=, check=)` works a task through the hierarchy of solutions instead of ad hoc sub-agents: one injected worker per solution, briefed only with that solution's frame and the line its parent hands down, children first (in parallel, within a shared depth, width, calls and rounds budget), their compact reports then going to the parent, each solution's next unmet milestone checked by something other than the worker; it returns a SolutionReport tree.

**Application question**: What work should be handed on, what may it be trusted to do, and how much may it spend?

**Problem ids**:
- [hprob-handoff-loses-authority-and-done-standard](#hprob-handoff-loses-authority-and-done-standard) (Handoff loses authority and done standard)

**Ideal ids**:
- [hideal-every-handoff-carries-authority-and-done-standard](#hideal-every-handoff-carries-authority-and-done-standard) (Every handoff carries authority and a standard)

**Metric ids**:
- [metric-work-delegation](#metric-work-delegation)

**Implementations**:
- [to_tools](#delegationto_tools) (Route to Tools and Science)

**Interface name**: Delegating

**Selected**: [to_tools](#delegationto_tools) (Route to Tools and Science)

**Authoritative metric id**: [metric-work-delegation](#metric-work-delegation)

**Delegates to**:
- [planner](../planner/SPECS.md#planner) (Planner)
- [goal-completion](../../critical_thinking/goal_completion/SPECS.md#goal-completion) (Goal Completion)
- [the-tools](../../../world/SPECS.md#the-tools) (Tools)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Knowledge**: text` to fill one): Knowledge, Tags, Change driver.

## Implementations

### delegation:to_tools

<!-- esoi-base: solution_id=5214bf63 name=0e75be6f description=0399b517 advantages=b04cdf4f disadvantages=0eb03e09 artifacts=74dde8cc uses_solution_ids=3cf41b0e -->

**Solution id**: [delegation](#delegation) (Delegation)

**Name**: Route to Tools and Science

**Description**: Hands each piece to the worker its tool names (web search, file reading or editing, connected systems, agent sessions, Science), refusing a category the authority does not allow, a piece past the budget or after a cancel, and handing a stop hook to the worker.

**Advantages**: Authority, budget and cancellation are enforced where the work is handed on.

**Disadvantages**: Dollar limits need a worker that reports its cost.

**Artifacts**:
- [hubofhubs/intelligence/mind/delegation/delegation.py](delegation.py)

**Uses solution ids**:
- [model-plumbing](../../../world/SPECS.md#model-plumbing) (Model Plumbing)
- [role-understanding](../../../self/role_understanding/SPECS.md#role-understanding) (Role Understanding)
- [the-science](../../../world/SPECS.md#the-science) (Science)
- [the-tools](../../../world/SPECS.md#the-tools) (Tools)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent.

## Metrics

### metric-work-delegation

<!-- esoi-base: record=62bd1e40 cascading_conditionals=4a64665a cascading_conditionals_when=bd11cc73 solution_ids=5214bf63 measuring_solution_ids=ef3edf3e parameters=87f5bbae ideal_ids=b6c47b21 command=4be077bd parent_metric_ids=1660c6b4 -->

**Name**:

**Purpose**:

**Record**: Conformance cases written here (tests/test_orchestrate_parts.py) over recording workers: allowed, refused for authority, refused for the pieces budget, cancelled before a piece and a stop hook handed through Tools. Cannot see: Recording workers, not a live agent session; the dollar part of the budget needs a worker that reports its cost.

**Cascading conditionals**:
- offline [sample=full | real=no | gate=all-pass | tier=2]
  - **When**: tests/test_orchestrate_parts.py passes

**Solution ids**:
- [delegation](#delegation) (Delegation)

**Measuring solution ids**:
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)

**Parameters**: {"measurement-harness": "A case passes when a piece goes to its worker only with the authority, within the budget and while the request is not cancelled; otherwise it is refused with the reason, and a stop reaches the worker's own hook.", "scripted-check": "Promises: handoffs keep authority, budget and cancellation. The scripts are the conformance cases in tests/test_orchestrate_parts.py over recording workers: allowed, refused for authority, refused for the pieces budget, cancelled before a piece, a stop hook handed through Tools. Held-out scripts, written after the implementation last changed by someone other than its implementer: none recorded yet. A script that involves timing, injected failure or concurrency is repeated and fails if its runs disagree. A clause with no script is reported."}

**Ideal ids**:
- [hideal-every-handoff-carries-authority-and-done-standard](#hideal-every-handoff-carries-authority-and-done-standard) (Every handoff carries authority and a standard)

**Command**: python3 -m pytest tests/test_orchestrate_parts.py

**Parent metric ids**:
- [metric-the-mind](../../SPECS.md#metric-the-mind)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration.
