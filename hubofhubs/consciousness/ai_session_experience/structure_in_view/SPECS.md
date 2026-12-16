# Specifications of structure_in_view

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Working with the AI while it works](../SPECS.md#ai_session_experience)

## Problems

### hprob-the-person-cannot-see-how-structure-is-in-the-work

<!-- esoi-base: name=8a136ac2 description=e25543c1 who_has_it=fa3e1a38 significance=067d68a0 impediment=f7caaf95 workarounds=16d0d655 solution_ids=ab0d1faf ideal_ids=c77b5227 parent_problem_ids=b361af03 -->

**Name**: The person cannot see how structure is in the work

**Description**: When sub-agents work on specific solutions, the person cannot tell which solutions are being worked on, which sub-agent is on which, what each does, or what a solution is for and how it connects, so the structure that guides the work is invisible while it runs.

**Who has it**: People who delegate deep work that follows a hierarchy of solutions and want to see and check it.

**Significance**: A person who cannot see the structure cannot tell whether the work follows the intent, and a flat list of agents hides the hierarchy that explains why each does what it does.

**Impediment**: The overview must stay small yet reach into each solution's fields and connections on request, for any interface, and an agent may name a solution the records do not hold.

**Workarounds**: Agent trees in terminals list helpers and tasks without the solutions they serve; documentation sites show the records but not what is being worked on now.

**Solution ids**:
- [structure-in-view](#structure-in-view) (Structure In View)

**Ideal ids**:
- [hideal-structure-is-in-view-and-detail-is-one-action-away](#hideal-structure-is-in-view-and-detail-is-one-action-away) (Structure in view, detail one action away)

**Parent problem ids**:
- [hprob-a-person-cannot-work-with-the-ai-while-it-works](../../SPECS.md#hprob-a-person-cannot-work-with-the-ai-while-it-works) (A person cannot work with the AI while it works)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints.

## Ideals

### hideal-structure-is-in-view-and-detail-is-one-action-away

<!-- esoi-base: name=ae468ae8 principle=a7579722 state_description=1ff6c0cd hints_of_measurement=c8d2126f problem_ids=a94b9d60 solution_ids=ab0d1faf parent_ideal_ids=3e08650e -->

**Name**: Structure in view, detail one action away

**Principle**: A person sees at a glance which solutions the AI is working on and what each sub-agent does there, and reaches a solution's fields and connections only by asking.

**State description**: A short tree shows the hierarchy, each sub-agent on its solution with its state and latest activity; opening a solution shows its purpose, approach, metric and latest value, selected implementation and milestones, and its problems, ideals and delegates with their fields; closing it returns to the short tree.

**Hints of measurement**: The hierarchy and the solution of each sub-agent are right; the collapsed view carries no field detail; the opened view carries the named fields and connections.

**Problem ids**:
- [hprob-the-person-cannot-see-how-structure-is-in-the-work](#hprob-the-person-cannot-see-how-structure-is-in-the-work) (The person cannot see how structure is in the work)

**Solution ids**:
- [structure-in-view](#structure-in-view) (Structure In View)

**Parent ideal ids**:
- [hideal-a-person-can-work-with-the-ai-while-it-works](../../SPECS.md#hideal-a-person-can-work-with-the-ai-while-it-works) (Work with the AI while it works)

## Solutions

### structure-in-view

<!-- esoi-base: name=6ca12e4c description=1e853f0a purpose=79b3cdd8 approach=7a78d632 out_of_scope=e093a1a2 measures_of_success=f260ce34 milestones=78c501b3 knowledge=e42b4f96 tags=d4ed8f16 parameters=3cb18088 inputs=f892e9a3 outputs=14eb403b effects=a9aca829 usage_notes=d9c6a3ef application_question=81fc31e9 problem_ids=a94b9d60 ideal_ids=c77b5227 metric_ids=0d620426 implementations=d8c829d7 interface_name=b9b8e878 selected=b134af8e authoritative_metric_id=0d620426 delegates_to=140bedbf milestones_sentence=eae64cbb -->

> Chosen now: [Agents arranged by solution, records read on request](#structure-in-viewevent_tree) (it is the one selected and it leads the metric, 20 of 20 cases).

**Name**: Structure In View

**Description**: Shows how ESOI is involved in what the AI is doing: the hierarchy of the solutions being worked on, which sub-agent runs on which solution, and its state and latest activity, collapsed by default; when a person opens a solution it shows the solution's fields (purpose, approach, metric and its latest value, selected implementation, milestones) and its connections (problems, ideals, delegates) with their fields.

**Purpose**: Let a person see which solutions the AI is working on and what each sub-agent does there, on any interface, with detail only when they look for it.

**Approach**: Arrange the session's agents by the solution each works on and read the records only for the solutions a person opens, so the overview stays small and the depth is one action away.

**Out of scope**: Drawing the tree on a surface (Terminal Experience, Frontend Interface), choosing which solution a sub-agent works on (Delegation and the solution workers), editing records, and running metrics.

**Measures of success**: Share of scripted cases right: hierarchy, the solution of each sub-agent, collapsed carries no detail, expanded carries the named fields and connections, an unknown solution id is handled.

**Milestones**:
- tree-has-right [metric=metric-structure-in-view@tier-4]
  - **Sentence**: The tree has the right hierarchy and the right solution per sub-agent, the collapsed view carries no field detail, and the expanded view carries the named fields and connections (authoritative metric metric-structure-in-view).

**Knowledge**: Placement against siblings: Delegation hands work to workers and Solution Relevance names the solutions a request concerns, but neither shows a person the structure while the work runs; Terminal Experience and Frontend Interface draw whatever they are given, so what to show and how it nests is decided once here for every interface. Extend before adding: it could have been a step of Terminal Experience, but a frontend needs the same tree and the terminal must not own it. Source of the solution per agent: agent-started carries it (hubofhubs/intelligence/mind/delegation/solution_workers.py, work_solution), records come from esoi.read_tree.

**Tags**: [{"tag": "detail-on-request", "risk_ids": ["R4"]}, {"tag": "reads-esoi-records", "risk_ids": ["R2", "R3"]}]

**Parameters**: The solution ids to open in detail (none when none is given).

**Inputs**: Session events, and optionally the ESOI records root (or its tables).

**Outputs**: Plain data: a tree of solution nodes with state, agents and latest activity, the agents with no solution, the unknown ids and the ids expanded.

**Effects**: Reads the records; writes nothing.

**Usage notes**: `hubofhubs.run("structure-in-view", {"events": [...], "records": "<records root>", "expanded": ["the-mind"]})` returns the tree; pass "*" to open every solution.

**Application question**: Where are your structure records, and what solutions do you want opened in detail?

**Problem ids**:
- [hprob-the-person-cannot-see-how-structure-is-in-the-work](#hprob-the-person-cannot-see-how-structure-is-in-the-work) (The person cannot see how structure is in the work)

**Ideal ids**:
- [hideal-structure-is-in-view-and-detail-is-one-action-away](#hideal-structure-is-in-view-and-detail-is-one-action-away) (Structure in view, detail one action away)

**Metric ids**:
- [metric-structure-in-view](#metric-structure-in-view)

**Implementations**:
- [event_tree](#structure-in-viewevent_tree) (Agents arranged by solution, records read on request)
- [records_overlay](#structure-in-viewrecords_overlay) (Whole delegation tree from the records (not built))

**Interface name**: StructureViewing

**Selected**: [event_tree](#structure-in-viewevent_tree) (Agents arranged by solution, records read on request)

**Authoritative metric id**: [metric-structure-in-view](#metric-structure-in-view)

**Delegates to**:
- none

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Change driver**: text` to fill one): Change driver.

## Implementations

### structure-in-view:event_tree

<!-- esoi-base: solution_id=ab0d1faf name=0c7763ab description=a6cf4c06 advantages=4b4f1ee1 disadvantages=8d158e8c artifacts=88e607e9 -->

**Solution id**: [structure-in-view](#structure-in-view) (Structure In View)

**Name**: Agents arranged by solution, records read on request

**Description**: Folds the events into agents, places each solution under the solution of its nearest ancestor agent, and for an opened solution reads its fields and connections from the records tables (esoi.read_tree) with the latest recorded result of its authoritative metric.

**Advantages**: Free and pure; the same data serves a terminal and a frontend; records are read only for what is opened; an unknown solution never breaks the view.

**Disadvantages**: The hierarchy is the agents' own, so a solution worked on with no agent is not shown; a record changed during the session shows its latest state, not the state the agent saw; the latest result is the newest recorded row, not a fresh run.

**Artifacts**:
- [hubofhubs/consciousness/ai_session_experience/structure_in_view/tree.py](tree.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### structure-in-view:records_overlay

<!-- esoi-base: solution_id=ab0d1faf name=4da8c9c0 description=edaf81a0 advantages=7c1b8b21 disadvantages=57a468e4 -->

**Solution id**: [structure-in-view](#structure-in-view) (Structure In View)

**Name**: Whole delegation tree from the records (not built)

**Description**: Would draw the full hierarchy of the solution being worked on from delegates_to, and mark the solutions an agent is on, so a person sees the part not started yet.

**Advantages**: Shows the whole structure the work could reach, not only the part reached so far.

**Disadvantages**: Not built. Large for a container solution, and it shows structure that the work never touches, so the overview is less focused.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Uses solution ids, Sub intent.

## Metrics

### metric-structure-in-view

<!-- esoi-base: record=48bc0a5b cascading_conditionals=d4756a61 cascading_conditionals_when=93c6e56d solution_ids=ab0d1faf measuring_solution_ids=3fbb6d3b parameters=7eab541b ideal_ids=c77b5227 command=653a3957 parent_metric_ids=f9f40583 -->

**Name**:

**Purpose**:

**Record**: One number: the share of scripted cases right, balanced with time by [balance.structure_in_view]; weights and budgets fixed in esoi.toml before any arm was scored. Kinds of case (evaluation/structure_in_view/build_cases.py): hierarchy (the nesting of solutions, including a sub-agent with no solution and two agents on one solution), agent (the solution each sub-agent is on, its state and latest activity), collapsed (no detail and none of the records' field text in the data), expanded (purpose, approach, metric and latest value, selected implementation and milestones; problems, ideals and delegates with their fields; only the opened node) and unknown (a solution id the records lack, with and without records). All free: events and a small invented set of records are written by hand. Cannot see: The records are a few invented rows, so it shows the rules hold, not that a real session's tree is clear; whether a person finds the right level of detail is the later stage. It cannot see a solution the AI works on with no agent reporting it.

**Cascading conditionals**:
- idea [kind=idea | scale=default | tier=1]
  - **When**: a new alternative is described: rate its description on the five questions of the scale before it is built
- offline [real=no | gate=all-pass | tier=2]
  - **When**: the free scripted cases pass
- one [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **When**: a real solution-worker session is viewed against the hub's own records and a person reads it
- free [sample=full | real=no | gate=all-pass | tier=4]
  - **When**: the arm was recorded on the same cases

**Solution ids**:
- [structure-in-view](#structure-in-view) (Structure In View)

**Measuring solution ids**:
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)
- [resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)

**Parameters**: {"measurement-harness": "A case passes when the tree shows each sub-agent on the solution it works on in the right hierarchy, carries no field detail until a solution is opened, carries that solution's named fields and connections only for the opened node, and handles an unknown solution.", "scripted-check": "Promise: the structure view contract. One script per kind of case (hierarchy, agent, collapsed, expanded, unknown), over a small invented set of records written by hand. Held-out scripts, written after the implementation last changed by someone other than its implementer: none recorded yet. A script that involves timing, injected failure or concurrency is repeated and fails if its runs disagree. A clause with no script is reported.", "resource-metering": "Per case at most $0.001 and 1 seconds ([balance.structure_in_view] in esoi.toml); an arm that spends the whole of either gets zero for it."}

**Ideal ids**:
- [hideal-structure-is-in-view-and-detail-is-one-action-away](#hideal-structure-is-in-view-and-detail-is-one-action-away) (Structure in view, detail one action away)

**Command**: esoi run structure_in_view --impl event_tree

**Parent metric ids**:
- [metric-ai-session-experience](../../SPECS.md#metric-ai-session-experience)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration.
