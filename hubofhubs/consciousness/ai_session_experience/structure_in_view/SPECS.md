# Specifications of structure_in_view

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [AI Session Experience](../SPECS.md#ai_session_experience)

## Problems

### hprob-the-person-cannot-see-how-structure-is-in-the-work

<!-- esoi-base: name=8a136ac2 description=e25543c1 who_has_it=fa3e1a38 significance=067d68a0 impediment=f7caaf95 workarounds=16d0d655 solution_ids=74c42073 ideal_ids=c77b5227 parent_problem_ids=b361af03 -->

**Name:** The person cannot see how structure is in the work

**Description:** When sub-agents work on specific solutions, the person cannot tell which solutions are being worked on, which sub-agent is on which, what each does, or what a solution is for and how it connects, so the structure that guides the work is invisible while it runs.

**Who has it:** People who delegate deep work that follows a hierarchy of solutions and want to see and check it.

**Significance:** A person who cannot see the structure cannot tell whether the work follows the intent, and a flat list of agents hides the hierarchy that explains why each does what it does.

**Impediment:** The overview must stay small yet reach into each solution's fields and connections on request, for any interface, and an agent may name a solution the records do not hold.

**Workarounds:** Agent trees in terminals list helpers and tasks without the solutions they serve; documentation sites show the records but not what is being worked on now.

**Solution ids:**
- [show-which-solutions-the-ai-works-on](#show-which-solutions-the-ai-works-on) (Show which solutions the AI works on)

**Ideal ids:**
- [hideal-structure-is-in-view-and-detail-is-one-action-away](#hideal-structure-is-in-view-and-detail-is-one-action-away) (Structure in view, detail one action away)

**Parent problem ids:**
- [hprob-a-person-cannot-work-with-the-ai-while-it-works](../../SPECS.md#hprob-a-person-cannot-work-with-the-ai-while-it-works) (A person cannot work with the AI while it works)

> Not filled in (add a line such as `**Constraints:** text` to fill one): Constraints.

## Ideals

### hideal-structure-is-in-view-and-detail-is-one-action-away

<!-- esoi-base: name=ae468ae8 principle=a7579722 state_description=1ff6c0cd hints_of_measurement=c8d2126f problem_ids=a94b9d60 solution_ids=74c42073 parent_ideal_ids=3e08650e -->

**Name:** Structure in view, detail one action away

**Principle:** A person sees at a glance which solutions the AI is working on and what each sub-agent does there, and reaches a solution's fields and connections only by asking.

**State description:** A short tree shows the hierarchy, each sub-agent on its solution with its state and latest activity; opening a solution shows its purpose, approach, metric and latest value, selected implementation and milestones, and its problems, ideals and delegates with their fields; closing it returns to the short tree.

**Hints of measurement:** The hierarchy and the solution of each sub-agent are right; the collapsed view carries no field detail; the opened view carries the named fields and connections.

**Problem ids:**
- [hprob-the-person-cannot-see-how-structure-is-in-the-work](#hprob-the-person-cannot-see-how-structure-is-in-the-work) (The person cannot see how structure is in the work)

**Solution ids:**
- [show-which-solutions-the-ai-works-on](#show-which-solutions-the-ai-works-on) (Show which solutions the AI works on)

**Parent ideal ids:**
- [hideal-a-person-can-work-with-the-ai-while-it-works](../../SPECS.md#hideal-a-person-can-work-with-the-ai-while-it-works) (Work with the AI while it works)

## Solutions

### show-which-solutions-the-ai-works-on

<!-- esoi-base: name=1dcf7b90 approach=7a78d632 purpose=79b3cdd8 description=1e853f0a out_of_scope=e093a1a2 measures_of_success=f260ce34 milestones=78c501b3 knowledge=e42b4f96 tags=d4ed8f16 parameters=f6458542 inputs=2e36938e outputs=da775d55 effects=c8011486 usage_notes=ce15103c application_question=81fc31e9 problem_ids=a94b9d60 ideal_ids=c77b5227 metric_ids=0d620426 implementations=d8c829d7 interface_name=b9b8e878 selected=b134af8e authoritative_metric_id=0d620426 milestones_sentence=eae64cbb -->

> Chosen now: [Agents Arranged by Solution, Records Read on Request](#show-which-solutions-the-ai-works-onevent_tree) (it is the one selected and it leads the metric, 20 of 20 cases).

**Name:** Show which solutions the AI works on

**Approach:** Arrange the session's agents by the solution each works on and read the records only for the solutions a person opens, so the overview stays small and the depth is one action away.

**Purpose:** Let a person see which solutions the AI is working on and what each sub-agent does there, on any interface, with detail only when they look for it.

**Description:** Shows how ESOI is involved in what the AI is doing: the hierarchy of the solutions being worked on, which sub-agent runs on which solution, and its state and latest activity, collapsed by default; when a person opens a solution it shows the solution's fields (purpose, approach, metric and its latest value, selected implementation, milestones) and its connections (problems, ideals, delegates) with their fields.

**Out of scope:** Drawing the tree on a surface (Terminal Experience, Frontend Interface), choosing which solution a sub-agent works on (Delegation and the solution workers), editing records, and running metrics.

**Measures of success:** Share of scripted cases right: hierarchy, the solution of each sub-agent, collapsed carries no detail, expanded carries the named fields and connections, an unknown solution id is handled.

**Milestones:**
- tree-has-right [metric=metric-structure-in-view@tier-4]
  - **Sentence:** The tree has the right hierarchy and the right solution per sub-agent, the collapsed view carries no field detail, and the expanded view carries the named fields and connections (authoritative metric metric-structure-in-view).

**Knowledge:** Placement against siblings: Delegation hands work to workers and Solution Relevance names the solutions a request concerns, but neither shows a person the structure while the work runs; Terminal Experience and Frontend Interface draw whatever they are given, so what to show and how it nests is decided once here for every interface. Extend before adding: it could have been a step of Terminal Experience, but a frontend needs the same tree and the terminal must not own it. Source of the solution per agent: agent-started carries it (hubofhubs/intelligence/mind/delegation/solution_workers.py, work_solution), records come from esoi.read_tree.

**Tags:** [{"tag": "detail-on-request", "risk_ids": ["R4"]}, {"tag": "reads-esoi-records", "risk_ids": ["R2", "R3"]}]

**Parameters:** open_solution_ids (the solution ids to open in detail, none when none is given)

**Inputs:**
- session_events (session events)
- records_root (optionally, the ESOI records root or its tables)

**Outputs:**
- solution_tree (plain data: a tree of solution nodes with state, agents and latest activity)
- unassigned_agents (the agents with no solution)
- unknown_ids (the ids that are unknown)
- expanded_ids (the ids expanded)

**Effects:** read_only (reads the records; writes nothing)

**Usage notes:** `hubofhubs.run("show-which-solutions-the-ai-works-on", {"events": [...], "records": "<records root>", "expanded": ["plan-and-respond-to-a-request"]})` returns the tree; pass "*" to open every solution.

**Application question:** Where are your structure records, and what solutions do you want opened in detail?

**Problem ids:**
- [hprob-the-person-cannot-see-how-structure-is-in-the-work](#hprob-the-person-cannot-see-how-structure-is-in-the-work) (The person cannot see how structure is in the work)

**Ideal ids:**
- [hideal-structure-is-in-view-and-detail-is-one-action-away](#hideal-structure-is-in-view-and-detail-is-one-action-away) (Structure in view, detail one action away)

**Metric ids:**
- [metric-structure-in-view](#metric-for-show-which-solutions-the-ai-works-on)

**Implementations:**
- [event_tree](#show-which-solutions-the-ai-works-onevent_tree) (Agents Arranged by Solution, Records Read on Request)
- [records_overlay](#show-which-solutions-the-ai-works-onrecords_overlay) (Whole Delegation Tree from the Records (not built))

**Interface name:** StructureViewing

**Selected:** [event_tree](#show-which-solutions-the-ai-works-onevent_tree) (Agents Arranged by Solution, Records Read on Request)

**Authoritative metric id:** [metric-structure-in-view](#metric-for-show-which-solutions-the-ai-works-on)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

## Implementations

### show-which-solutions-the-ai-works-on:event_tree

<!-- esoi-base: name=fe4c9955 description=a6cf4c06 advantages=4b4f1ee1 disadvantages=8d158e8c artifacts=88e607e9 solution_id=74c42073 -->

**Name:** Agents Arranged by Solution, Records Read on Request

**Description:** Folds the events into agents, places each solution under the solution of its nearest ancestor agent, and for an opened solution reads its fields and connections from the records tables (esoi.read_tree) with the latest recorded result of its authoritative metric.

**Advantages:** Free and pure; the same data serves a terminal and a frontend; records are read only for what is opened; an unknown solution never breaks the view.

**Disadvantages:** The hierarchy is the agents' own, so a solution worked on with no agent is not shown; a record changed during the session shows its latest state, not the state the agent saw; the latest result is the newest recorded row, not a fresh run.

**Artifacts:**
- [hubofhubs/consciousness/ai_session_experience/structure_in_view/tree.py](tree.py)

**Solution id:** [show-which-solutions-the-ai-works-on](#show-which-solutions-the-ai-works-on) (Show which solutions the AI works on)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### show-which-solutions-the-ai-works-on:records_overlay

<!-- esoi-base: name=f51c9194 description=daa83c17 advantages=7c1b8b21 disadvantages=57a468e4 solution_id=74c42073 -->

**Name:** Whole Delegation Tree from the Records (not built)

**Description:** Would draw the full hierarchy of the solution being worked on from the solutions each implementation uses, and mark the solutions an agent is on, so a person sees the part not started yet.

**Advantages:** Shows the whole structure the work could reach, not only the part reached so far.

**Disadvantages:** Not built. Large for a container solution, and it shows structure that the work never touches, so the overview is less focused.

**Solution id:** [show-which-solutions-the-ai-works-on](#show-which-solutions-the-ai-works-on) (Show which solutions the AI works on)

> Not filled in (add a line such as `**Artifacts:** text` to fill one): Artifacts, Uses solution ids, Sub intent.

## Metrics

### Metric for Show which solutions the AI works on

<!-- esoi-base: purpose=48bc0a5b limitations=13fd8892 cascading_conditionals=d4756a61 formula=1f00d1f7 cascading_conditionals_when=93c6e56d solution_ids=74c42073 measuring_solution_ids=3fbb6d3b ideal_ids=c77b5227 command=653a3957 parent_metric_ids=f9f40583 -->

**Metric id:** metric-structure-in-view · **Measures:** [show-which-solutions-the-ai-works-on](#show-which-solutions-the-ai-works-on)

**Formula:** [(measurement-harness, 0.3333), (scripted-check, 0.3333), (resource-metering, 0.3333)]

> **Measured by:**
>
> - **measurement-harness** ([measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness))
> - **scripted-check** ([scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check))
> - **resource-metering** ([resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering))

**Purpose:** One number: the share of scripted cases right, balanced with time by [balance.structure_in_view]; weights and budgets fixed in esoi.toml before any arm was scored. Kinds of case (evaluation/structure_in_view/build_cases.py): hierarchy (the nesting of solutions, including a sub-agent with no solution and two agents on one solution), agent (the solution each sub-agent is on, its state and latest activity), collapsed (no detail and none of the records' field text in the data), expanded (purpose, approach, metric and latest value, selected implementation and milestones; problems, ideals and delegates with their fields; only the opened node) and unknown (a solution id the records lack, with and without records). All free: events and a small invented set of records are written by hand. Cannot see: The records are a few invented rows, so it shows the rules hold, not that a real session's tree is clear; whether a person finds the right level of detail is the later stage. It cannot see a solution the AI works on with no agent reporting it.

**Limitations:** Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:**
- idea [kind=idea | scale=default | tier=1]
  - **When:** a new alternative is described: rate its description on the five questions of the scale before it is built
- offline [real=no | gate=all-pass | tier=2]
  - **When:** the free scripted cases pass
- one [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **When:** a real solution-worker session is viewed against the hub's own records and a person reads it
- free [sample=full | real=no | gate=all-pass | tier=4]
  - **When:** the arm was recorded on the same cases

**Solution ids:**
- [show-which-solutions-the-ai-works-on](#show-which-solutions-the-ai-works-on) (Show which solutions the AI works on)

**Measuring solution ids:**
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)
- [resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)

**Ideal ids:**
- [hideal-structure-is-in-view-and-detail-is-one-action-away](#hideal-structure-is-in-view-and-detail-is-one-action-away) (Structure in view, detail one action away)

**Command:** esoi run structure_in_view --impl event_tree

**Parent metric ids:**
- [metric-ai-session-experience](../../SPECS.md#metric-for-work-with-the-ai-during-a-session)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters.
