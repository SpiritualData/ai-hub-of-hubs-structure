# Specifications of prioritization

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Consciousness](../SPECS.md#consciousness)

## Problems

### hprob-priorities-are-implied-not-stated

<!-- esoi-base: name=1bcac5f3 description=fa94d6a7 who_has_it=1636fc86 significance=e7a9bce4 impediment=1262b4b6 workarounds=637f3492 solution_ids=42d140ba ideal_ids=6634f7db parent_problem_ids=649253c0 -->

**Name:** Priorities implied, not stated

**Description:** People often imply their priorities instead of stating them, so an AI weighs everything the same or guesses.

**Who has it:** People who delegate to AI Representatives.

**Significance:** Wrong weights spend effort on what matters less.

**Impediment:** The priorities are subtle, change over time and sit in how a person acts.

**Workarounds:** Asking the person to rank everything.

**Solution ids:**
- [prioritize-what-competes-for-attention](#prioritize-what-competes-for-attention) (Prioritize what competes for attention)

**Ideal ids:**
- [hideal-implied-priorities-reach-esoi](#hideal-implied-priorities-reach-esoi) (Effort follows what the person cares about)

**Parent problem ids:**
- [hprob-ai-treats-every-person-alike](../../SPECS.md#hprob-ai-treats-every-person-alike) (Every person treated alike)

> Not filled in (add a line such as `**Constraints:** text` to fill one): Constraints.

### hprob-asks-arrive-in-arrival-order

<!-- esoi-base: name=9eefc3b7 description=855b272d who_has_it=b3cd9b53 significance=7bab56b1 impediment=637211b1 workarounds=c4d80327 solution_ids=42d140ba ideal_ids=8afa8d07 parent_problem_ids=649253c0 -->

**Name:** Asks reach a person in arrival order

**Description:** The questions, decisions and approvals an AI puts to a person reach them in the order they arrived, whatever each one unblocks, so the answer that would free five waiting tasks sits behind a question nothing waits on, and a person with many open asks is shown all of them at once.

**Who has it:** People whose AI Representatives need answers from them.

**Significance:** A person's attention is the scarcest input the system has: work stays blocked while a question that matters waits behind ones that do not, and a flood of asks teaches the person to stop answering.

**Impediment:** What an ask unblocks is spread over other items (the work waiting for it), its effort and deadline are only sometimes recorded, and how many asks a person welcomes at once differs by person.

**Workarounds:** Putting asks in a queue by age and asking Judgment Calls only whether to ask.

**Solution ids:**
- [prioritize-what-competes-for-attention](#prioritize-what-competes-for-attention) (Prioritize what competes for attention)

**Ideal ids:**
- [hideal-scarce-attention-goes-to-what-unblocks-most](#hideal-scarce-attention-goes-to-what-unblocks-most) (A person's attention goes to what frees the most work)

**Parent problem ids:**
- [hprob-ai-treats-every-person-alike](../../SPECS.md#hprob-ai-treats-every-person-alike) (Every person treated alike)

> Not filled in (add a line such as `**Constraints:** text` to fill one): Constraints.

### hprob-goals-are-a-flat-list

<!-- esoi-base: name=fe1b2449 description=87890ebc who_has_it=59f84ecf significance=03613a9f impediment=d55ffedc workarounds=d0b006b6 solution_ids=42d140ba ideal_ids=a208d3fe parent_problem_ids=649253c0 -->

**Name:** A person's milestones are a flat list

**Description:** The milestones of the solutions of a person's intents (what each solution is to reach next, with its target time and what it depends on) are held as a flat list, so the AI cannot tell which matters most to the person: a milestone others depend on, one with a near target time and one the person said they care most about look alike, and the AI orders its own work and its questions without knowing.

**Who has it:** People who delegate to AI Representatives and hold many goals at once.

**Significance:** The AI spends its effort and its questions on whatever it was last shown, and the goal the person would pick first waits.

**Impediment:** The order is in what the person says, in how they react to what the AI does, in target times, in which milestone depends on which and in what reaching one unblocks, and none of it is one field, and a milestone may have no metric value to compare.

**Workarounds:** Asking the person to rank every milestone, and listing them by when they were created.

**Solution ids:**
- [prioritize-what-competes-for-attention](#prioritize-what-competes-for-attention) (Prioritize what competes for attention)

**Ideal ids:**
- [hideal-the-ai-knows-which-goals-matter-most](#hideal-the-ai-knows-which-goals-matter-most) (The AI knows which goals matter most)

**Parent problem ids:**
- [hprob-ai-treats-every-person-alike](../../SPECS.md#hprob-ai-treats-every-person-alike) (Every person treated alike)

> Not filled in (add a line such as `**Constraints:** text` to fill one): Constraints.

### hprob-unasked-work-starts-in-due-order

<!-- esoi-base: name=b0ec1e44 description=ce0c6df6 who_has_it=4cdb7a88 significance=06b7a20e impediment=ac7799c1 workarounds=e679c601 solution_ids=42d140ba ideal_ids=6634f7db parent_problem_ids=649253c0 -->

**Name:** Unasked work starts in the order it became due

**Description:** The work the AI is about to start unasked is started in the order it became due, so a daily chore can run before the report the person is waiting for.

**Who has it:** People whose AI Representatives work without being asked.

**Significance:** The first unasked work spends the budget and the person's trust, so starting the wrong thing first costs more than starting it late.

**Impediment:** Due work arrives from schedules, requests and events with no common measure of what matters, and the person's own wishes sit elsewhere.

**Workarounds:** Running every due schedule in the order the clock made it due.

**Solution ids:**
- [prioritize-what-competes-for-attention](#prioritize-what-competes-for-attention) (Prioritize what competes for attention)

**Ideal ids:**
- [hideal-implied-priorities-reach-esoi](#hideal-implied-priorities-reach-esoi) (Effort follows what the person cares about)

**Parent problem ids:**
- [hprob-ai-treats-every-person-alike](../../SPECS.md#hprob-ai-treats-every-person-alike) (Every person treated alike)

> Not filled in (add a line such as `**Constraints:** text` to fill one): Constraints.

## Ideals

### hideal-implied-priorities-reach-esoi

<!-- esoi-base: name=6cea30c1 principle=316ed967 state_description=1e6aa7b4 hints_of_measurement=127c028f problem_ids=0bd3ce81 solution_ids=42d140ba parent_ideal_ids=1293bc8f -->

**Name:** Effort follows what the person cares about

**Principle:** The system's effort follows what the person cares about most, including what they only imply.

**State description:** The AI spends effort where the person would.

**Hints of measurement:** Weights match the priorities the person confirms.

**Problem ids:**
- [hprob-priorities-are-implied-not-stated](#hprob-priorities-are-implied-not-stated) (Priorities implied, not stated)
- [hprob-unasked-work-starts-in-due-order](#hprob-unasked-work-starts-in-due-order) (Unasked work starts in the order it became due)

**Solution ids:**
- [prioritize-what-competes-for-attention](#prioritize-what-competes-for-attention) (Prioritize what competes for attention)

**Parent ideal ids:**
- [HI5](../../SPECS.md#hi5) (Every part earns its place in the whole)

### hideal-scarce-attention-goes-to-what-unblocks-most

<!-- esoi-base: name=21fde505 principle=91cc71e2 state_description=98596b62 hints_of_measurement=9a0cb9fa problem_ids=d6f9e510 solution_ids=42d140ba parent_ideal_ids=1293bc8f -->

**Name:** A person's attention goes to what frees the most work

**Principle:** A person's attention is scarce, so the AI puts first in front of them the question whose answer frees the most work, and no more at once than they welcome.

**State description:** The few asks a person sees come ordered by what they unblock, when they are due and what the person said matters, the rest wait for a later batch, and nobody is flooded.

**Hints of measurement:** The asks put in front of the person come in the order a reviewer gives from what each unblocks, its deadline and what the person stated, and the held remainder says why it waits.

**Problem ids:**
- [hprob-asks-arrive-in-arrival-order](#hprob-asks-arrive-in-arrival-order) (Asks reach a person in arrival order)

**Solution ids:**
- [prioritize-what-competes-for-attention](#prioritize-what-competes-for-attention) (Prioritize what competes for attention)

**Parent ideal ids:**
- [HI5](../../SPECS.md#hi5) (Every part earns its place in the whole)

### hideal-the-ai-knows-which-goals-matter-most

<!-- esoi-base: name=97d3169f principle=735b3b2f state_description=06bc7861 hints_of_measurement=4f263028 problem_ids=33c8d04a solution_ids=42d140ba parent_ideal_ids=1293bc8f -->

**Name:** The AI knows which goals matter most

**Principle:** The AI knows which of a person's goals matters most to them, and why, from what they stated, how they reacted, deadlines and what depends on what.

**State description:** Asked, the AI can put the milestones of a person's intents in the order they would, with a reason for each place, and orders its own work and its questions by it.

**Hints of measurement:** The milestones come in the order a reviewer gives from the person's statements, feedback, target times, dependencies and what each unblocks.

**Problem ids:**
- [hprob-goals-are-a-flat-list](#hprob-goals-are-a-flat-list) (A person's milestones are a flat list)

**Solution ids:**
- [prioritize-what-competes-for-attention](#prioritize-what-competes-for-attention) (Prioritize what competes for attention)

**Parent ideal ids:**
- [HI5](../../SPECS.md#hi5) (Every part earns its place in the whole)

## Solutions

### prioritize-what-competes-for-attention

<!-- esoi-base: name=fdef35d0 approach=095910e8 purpose=08802dad description=ac2a0ec9 out_of_scope=dec73157 measures_of_success=0a13d65e milestones=b6308a4e parameters=cc547fd4 inputs=e3c5ba3f outputs=9a05ee10 effects=aff3980e usage_notes=0f46bdc9 application_question=dbcc144e problem_ids=2f80ab07 ideal_ids=7c326a51 metric_ids=1000a60d implementations=492f5a67 interface_name=09a9179e selected=47133491 authoritative_metric_id=1000a60d milestones_sentence=9c69d91b -->

> Chosen now: [Stated and Carried Fields](#prioritize-what-competes-for-attentionstated_fields) (it is the one selected and it leads the metric, 34 of 34 cases).

**Name:** Prioritize what competes for attention

**Approach:** Read the items' own fields and what the person stated or implied, and order by the rules they state and the fields carry. Three subjects share one rule set with the subject's own signals added. Work (what is due unasked): the person's rank, deadline, who is waiting, what blocks it and the time since a nudge. Asks (what is waiting for the person): what each unblocks first, then deadline, the effort to answer and when the person was last asked, with a batch limit so only that many are put in front of them at once and the held remainder says why it waits. Goals (what the person cares about) are solution milestones as the ESOI specification defines them, each a priority of one solution of an intent with a target time, dependencies on other milestones and, when the person gave one, a metric value (a milestone with none is ordered by the same fields): a met milestone or one whose end condition passed is held back, what the person said about a milestone's solution or intent counts for it, and the order follows the person's own rank, what reaching the milestone unblocks and the earlier target time. Proactivity asks it to order due work, Judgment Calls to order and batch the asks it decided to make, and Objectives which goals matter most.

**Purpose:** Put what competes for a person's attention in the order they would: their work, the asks to them and their goals.

**Description:** The one solution that orders, for a person, the three things that compete for their attention: the work the AI is about to start unasked (tasks, standing-work triggers), the asks the AI puts to the person (questions, decisions and approvals waiting for them), and the person's own goals, which in the hub are the milestones of the solutions of their intents. It reads what the person stated or implied and the fields the items carry, gives each place a reason and the priority in the form Metric Translation and the Planner use, and turns the person's priorities into ESOI weights. ESOI is the structure in which prioritization is carried out. It works with Proactivity, Judgment Calls, Objectives, Critical Thinking, Representatives and Guidance.

**Out of scope:** Whether an ask is made at all (Judgment Calls decides that), holding the goals and their progress (Objectives does that), carrying the person's preferences (Representatives do that), turning a request into a metric (Metric Translation does that), long-term nudges (Guidance does that), deciding what is due (Proactivity does that) and whether work may be done unasked (Judgment Calls does that).

**Measures of success:** Work, asks and goals each come back in the order the person would give; the weights the system derives match the priorities the person confirms (authoritative metric metric-human-prioritization).

**Milestones:**
- weights-system-derives [metric=metric-human-prioritization@tier-2]
  - **Sentence:** The weights the system derives match the priorities the person confirms (authoritative metric metric-human-prioritization).

**Parameters:**
- item_kind (what is being ordered: work, asks or goals, work when none is given)
- ask_batch_size (how many asks are put in front of the person at once, no limit when none is given)
- time (the time, now when none is given)

**Inputs:**
- person (a person)
- request (a request)
- items (the items to order, with the fields their data carries)
- stated_preferences (what the person stated or implied)

**Outputs:**
- ordered_items (the items in order, each with its place, the reason in words and a metric-ready priority: milestone, weight, due, criterion)
- held_back_items (the items held back, by the person's constraints or beyond the batch, with why)
- quality_profile_weights (the quality profile weights)

**Effects:** pure_functions (reads and writes nothing itself: the arms are pure functions of what they are given)

**Usage notes:** `hubofhubs.run("prioritize-what-competes-for-attention", {"person": "...", "candidates": [...], "stated": {...}, "now": "2026-07-12T09:00:00Z"})` returns the ordered work; add `"subject": "asks"` and `"batch_limit": 3` for the asks, or `"subject": "goals"` with milestone candidates (`kind` `milestone`, `solution`, `intent`, `metric`, `deadline`, `blocked_by`, `unblocks`, `met`) for the goals. Any item may carry `risk_severity` (none, low, medium or high, such as the Nervous System's inaction cost), which puts the higher one first after the person's own rank. In a person's words it is asked for as: what should I do first, what matters most today, put my tasks, asks and goals in order, what can wait.

**Application question:** What is competing for your attention, what matters most among it, and how many asks do you want in front of you at once?

**Problem ids:**
- [hprob-priorities-are-implied-not-stated](#hprob-priorities-are-implied-not-stated) (Priorities implied, not stated)
- [hprob-unasked-work-starts-in-due-order](#hprob-unasked-work-starts-in-due-order) (Unasked work starts in the order it became due)
- [hprob-asks-arrive-in-arrival-order](#hprob-asks-arrive-in-arrival-order) (Asks reach a person in arrival order)
- [hprob-goals-are-a-flat-list](#hprob-goals-are-a-flat-list) (A person's milestones are a flat list)

**Ideal ids:**
- [hideal-implied-priorities-reach-esoi](#hideal-implied-priorities-reach-esoi) (Effort follows what the person cares about)
- [hideal-scarce-attention-goes-to-what-unblocks-most](#hideal-scarce-attention-goes-to-what-unblocks-most) (A person's attention goes to what frees the most work)
- [hideal-the-ai-knows-which-goals-matter-most](#hideal-the-ai-knows-which-goals-matter-most) (The AI knows which goals matter most)

**Metric ids:**
- [metric-human-prioritization](#metric-for-prioritize-what-competes-for-attention)

**Implementations:**
- [stated_fields](#prioritize-what-competes-for-attentionstated_fields) (Stated and Carried Fields)
- [as_given](#prioritize-what-competes-for-attentionas_given) (As Given)

**Interface name:** Prioritizing

**Selected:** [stated_fields](#prioritize-what-competes-for-attentionstated_fields) (Stated and Carried Fields)

**Authoritative metric id:** [metric-human-prioritization](#metric-for-prioritize-what-competes-for-attention)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Knowledge:** text` to fill one): Knowledge, Tags.

## Implementations

### prioritize-what-competes-for-attention:stated_fields

<!-- esoi-base: name=21a63c11 description=e8762c77 advantages=0060c17a disadvantages=fe9cc0ac artifacts=a1db8f37 solution_id=42d140ba -->

**Name:** Stated and Carried Fields

**Description:** Orders the candidates by what the person stated and the fields the data carries: what the person pinned first and deferred last, what their feedback implies, the kind in the order the person gave, a blocked item after the unblocked, the person's own rank (ranked first, unranked after), the earlier deadline, the older ask, the more people waiting and the longer since a nudge. Each place has a reason in words and a weighted milestone.

**Advantages:** No model call, no cost, repeatable, and every place can be explained from a field the person or the data holds.

**Disadvantages:** Reads only the fields it is given and the constraints the person declared; a priority nobody wrote down or implied through feedback is not found, and a kind the person did not list comes after the listed ones.

**Artifacts:**
- [hubofhubs/consciousness/prioritization/ordering.py](ordering.py)

**Solution id:** [prioritize-what-competes-for-attention](#prioritize-what-competes-for-attention) (Prioritize what competes for attention)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent, Baseline.

## Baselines

### prioritize-what-competes-for-attention:as_given

<!-- esoi-base: name=839b6978 description=f203920e advantages=c49e8b91 disadvantages=5c90d6db artifacts=a1db8f37 solution_id=42d140ba baseline=4ac5034a -->

**Name:** As Given

**Description:** Keeps the order the candidates arrive in and reads nothing from them.

**Advantages:** Free and instant.

**Disadvantages:** Puts a year-long goal ahead of a today goal and an idea ahead of an ask whenever the data arrives that way: the bound the field-reading arm has to beat.

**Artifacts:**
- [hubofhubs/consciousness/prioritization/ordering.py](ordering.py)

**Solution id:** [prioritize-what-competes-for-attention](#prioritize-what-competes-for-attention) (Prioritize what competes for attention)

**Baseline:** 2026-12-14: A comparison that does not carry out the approach of its solution, kept to measure against.

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

## Metrics

### Metric for Prioritize what competes for attention

<!-- esoi-base: purpose=1af62900 limitations=13fd8892 cascading_conditionals=d0d53fab formula=b802b04e cascading_conditionals_when=2b7ff49e solution_ids=42d140ba measuring_solution_ids=df7138e5 ideal_ids=6634f7db command=4c926ec2 parent_metric_ids=d1dab7d3 -->

**Metric id:** metric-human-prioritization · **Measures:** [prioritize-what-competes-for-attention](#prioritize-what-competes-for-attention)

**Formula:** [(measurement-harness, 0.3333), (labelled-answer-check, 0.3333), (resource-metering, 0.3333)]

> **Measured by:**
>
> - **measurement-harness** ([measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness))
> - **labelled-answer-check** ([labelled-answer-check](../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check))
> - **resource-metering** ([resource-metering](../../self/integrity/measuring_methods/SPECS.md#resource-metering))

**Purpose:** Invented, neutral cases that each exercise one generic rule (the person's own rank, nearest deadline, oldest ask, people waiting, time since a nudge, blocked items, and what the person stated: kind order, explicit order, deferral, feedback, not-before, only some kinds); two more families, each source-tagged as an invented rule: asks (what answering unblocks, deadline, effort, time since the person was last asked, the person's order first, a batch limit) and goals, which are solution milestones (what a milestone unblocks, target time, met or ended held back, no metric value ordered the same, what the person said about a solution or intent); a consumer's own ordering rules are scored by the consumer's own arm over cases built on this metric; one number: the share of cases whose whole order equals the reviewed order, balanced with cost and time by [balance.prioritization], weights and budgets fixed before any arm was scored. Mean pairwise agreement is in the details. First stage (free, before building more): the arm as it was before the asks and milestone signals failed about half of the new cases, and an arm that orders only by what an item unblocks failed most of the new cases and every earlier one, so no separate unblock-only arm was built and the field-reading arm was extended. Cannot see: Few cases, all invented to exercise one rule each, so a rule that only a real system's data shows is not measured here; weights derived from implied priorities are not yet compared with what a person confirms. The asks and milestone cases were written after the arm that reads their fields, so a pass shows the rules hold, not that the rules are the right ones for a person; they are checked against what a person confirms only when a consumer's cases are added.

**Limitations:** Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:**
- free [sample=full | real=no | gate=competitive | tier=2]
  - **When:** the arm and its rivals were recorded on the same cases

**Solution ids:**
- [prioritize-what-competes-for-attention](#prioritize-what-competes-for-attention) (Prioritize what competes for attention)

**Measuring solution ids:**
- [measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [labelled-answer-check](../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)
- [resource-metering](../../self/integrity/measuring_methods/SPECS.md#resource-metering)

**Ideal ids:**
- [hideal-implied-priorities-reach-esoi](#hideal-implied-priorities-reach-esoi) (Effort follows what the person cares about)

**Command:** esoi run prioritization --impl stated_fields; esoi run prioritization --impl as_given

**Parent metric ids:**
- [metric-the-consciousness](../../SPECS.md#metric-for-align-with-the-people-served)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters.
