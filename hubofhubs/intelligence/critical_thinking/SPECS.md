# Specifications of critical_thinking

**Holding a request to a measure**
*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Parent intent: [How the AI processes information](../SPECS.md#intelligence)

## Intent

### critical_thinking

<!-- esoi-base: name=eefddd13 vision_statement=0968ee8e implements=4a87aa2f opportunities=deedcdad artifacts=816ec755 disadvantages=ea4d318d advantages=e0eab558 description=69d29b94 solution_coherence=3d3d2f7f -->

**Name**: Holding a request to a measure

**Vision statement**: Every request is held to a measure until its goal is met.

**Implements**: [critical-thinking](../SPECS.md#critical-thinking) (Critical Thinking)

**Opportunities**: Translating a request into a metric, creating and editing the specs and metrics, judging goal completion, replanning an unmet goal and judging response quality and checking a draft decision with independent views are six ML tasks, each improvable on its own accuracy. Judging a request separately for each solution it concerns is a seventh task, improvable on whether the record that decides a case reaches the right pass.

**Artifacts**:
- [hubofhubs/intelligence/critical_thinking/flow.py](flow.py)

**Disadvantages**: Only the evidence check has an arm.

**Advantages**: The flow is real code and reports what has no arm.

**Description**: Translates the request into a target, checks the goal, keeps working while it is unmet, and judges the response against the resolved quality profile, and reports every step.

**Solution coherence**: Critical Thinking holds a request to a measure. Metric Translation turns the request into a metric with a target value or improvement and a budget, adjustable while the work runs. ESOI Application records that metric as a spec and applies the principles, creating and editing specs and metrics. Goal Completion says whether the goal's condition was met against its done-standard, and whether iteration the person did not ask for should go on (continue, stop when met, stop when good enough or not worth its cost, or ask the person), within what the person stated and the policy that bounds it. When it was not, the composition's pursue step uses the untried read-only means within a budget before the response is sent, says once that the rest is still being worked on when the work is long, and otherwise reports what was tried and what is missing. Response Quality judges the response against the quality profile resolved for the request. Decision Check tests a draft decision (a pick among options, or a reply) with small independent checks that each see only their own evidence and run in parallel: where they agree the draft stands, where they disagree one call decides from quoted evidence or the check abstains, and only a failing part of a reply is repaired; the mistakes it finds become known-mistake lines that the checks carry only while their metric says they pay. Metric Upkeep keeps a milestone's metrics able to show progress: it decides each metric's state from its fields and reads what it can. When the milestone's own metric moves only through a person, Metric Upkeep first has an intermediate metric the AI can move proposed, then relies on Decision Check to agree that this metric tracks the done test, and on ESOI Application to write it. The composition's progress step runs Metric Upkeep, picks the first rung of the increment ladder that applies, measures it before, does it, has pursue refuse a result that is bookkeeping alone, and measures it after with a check that is not the writer. Solution Passes gives each solution the request concerns its own cheap pass on the prompt its records form, then a narrower pass for each scope above until one finds no effect on how its children combine, and a narrow pass for each solution relying on it. The targets those passes read from each solution's own metric are what the goal is held to, piece by piece, and what the passes and the checks taught is recorded for the next request. Structure in Conversation decides what structure a reply to a person carries: from the move the turn calls for it shows the problem, ideal, solution, alternatives, metric and milestone the records already hold, proposes only what is missing, and makes at most one offer that ESOI Application later applies as ensure-one additions, so a plain turn stays plain and what a reply proposes is built on in the next conversation.

> Not filled in (add a line such as `**Solution diagram**: text` to fill one): Solution diagram.

## Problems

### hprob-goal-not-turned-into-a-metric

<!-- esoi-base: name=d56dd76d description=b16f8f39 who_has_it=0a301efc significance=30d43c28 impediment=9ce53e01 workarounds=a85a6644 solution_ids=6cc646e3 ideal_ids=bd0f7f38 parent_problem_ids=65c534e6 -->

**Name**: Goal not turned into a metric

**Description**: Most requests are answered without a stated target, so it is hard to say whether the goal was met or whether a second try was better.

**Who has it**: Anyone who asks an AI for a result.

**Significance**: Without a target, the AI stops when its own answer looks finished to it.

**Impediment**: Requests state intent in words, and success depends on the person and the goal above it.

**Workarounds**: A final check by the same model that did the work.

**Solution ids**:
- [metric-translation](metric_translation/SPECS.md#metric-translation) (Metric Translation)
- [goal-completion](goal_completion/SPECS.md#goal-completion) (Goal Completion)
- [esoi-application](esoi_application/SPECS.md#esoi-application) (ESOI Application)
- [metric-upkeep](metric_upkeep/SPECS.md#metric-upkeep) (Metric Upkeep)

**Ideal ids**:
- [hideal-every-request-has-a-target](#hideal-every-request-has-a-target) (Every request has a target)

**Parent problem ids**:
- [HP5](../../SPECS.md#hp5) (Parts not judged by what they add to the whole)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints.

### hprob-answer-sent-while-goal-unmet

<!-- esoi-base: name=686398fe description=15085fca who_has_it=0a301efc significance=52cf3d78 impediment=3d5a7da3 workarounds=635f802a solution_ids=4a87aa2f ideal_ids=071a7a63 parent_problem_ids=65c534e6 -->

**Name**: Answer sent while the goal is unmet

**Description**: A draft that does not meet the goal condition is sent as final after one pass, or gives the work back to the person, although means that could meet it were never tried.

**Who has it**: Anyone who asks an AI for a result.

**Significance**: The person must do work the AI could have done, or concludes it cannot, and asks again.

**Impediment**: Whether means remain, whether the remaining work is short enough to wait for, and whether a try is safe are different facts, and a write must never be repeated.

**Workarounds**: A single regenerate pass with the same material, and a question to the person.

**Solution ids**:
- [critical-thinking](../SPECS.md#critical-thinking) (Critical Thinking)

**Ideal ids**:
- [hideal-a-goal-is-pursued-until-met-or-honestly-reported](#hideal-a-goal-is-pursued-until-met-or-honestly-reported) (A goal is pursued until met or honestly reported)

**Parent problem ids**:
- [HP5](../../SPECS.md#hp5) (Parts not judged by what they add to the whole)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints.

### hprob-solution-skipped-or-judged-broadly

<!-- esoi-base: name=476f91d5 description=5e053656 who_has_it=ab90ba32 significance=b5b9f6f2 impediment=ebd6ee27 workarounds=191fa4b2 solution_ids=9336567f ideal_ids=46e4c6e7 -->

**Name**: Solution skipped or judged broadly

**Description**: Work that touches several solutions is judged in one broad pass from general knowledge, or a relevant solution, a scope above it or a solution relying on it is never considered at all.

**Who has it**: Anyone whose AI acts on a system described by ESOI records.

**Significance**: What a solution's own records hold (a measured loss, a milestone, a lesson) is missed, so the AI repeats a known mistake or breaks how parts combine.

**Impediment**: Which solutions a request concerns is a classification of its own, and giving each one its own pass costs more calls.

**Workarounds**: One prompt with the whole records tree, or retrieval of records by similarity with no pass per solution.

**Solution ids**:
- [solution-passes](solution_passes/SPECS.md#solution-passes) (Solution Passes)
- [relevant-solutions](../subconscious/relevant_solutions/SPECS.md#relevant-solutions) (Relevant Solutions)

**Ideal ids**:
- [hideal-each-solution-considered-on-its-own-records](#hideal-each-solution-considered-on-its-own-records) (Each solution considered on its own records)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints, Parent problem ids.

### hprob-reply-ignores-the-structure-held

<!-- esoi-base: name=1c5c1d5c description=1f970fb8 who_has_it=93a8032d significance=8e2c752f impediment=4b34d9b5 workarounds=a8d3c835 solution_ids=af0ddf07 ideal_ids=ae8b2816 -->

**Name**: Reply ignores the structure held

**Description**: A reply to a person's question lists general options and ignores the structure the system already holds for what they are working toward: what stands in the way, what good looks like, which alternatives are being compared, how they would tell which works and the next milestone. The person gets no grounded clarity, the alternatives are never compared on a measure, and nothing said is kept for the next conversation.

**Who has it**: Anyone who asks an AI for help with something that matters to them.

**Significance**: Without it every conversation starts over, an option is never tested against a measure, and the person stays uncertain or overwhelmed where a small amount of structure would give confidence.

**Impediment**: Many turns need no structure at all (small talk, a quick fact, a readback), the person may not know the framework, and an offer that is too eager, repeats a declined one or duplicates a record already held is worse than none.

**Workarounds**: A longer general instruction to the writer to mention goals and measures, which lengthens every reply, and a question back asking the person to write the structure themselves.

**Solution ids**:
- [structure-in-conversation](structure_in_conversation/SPECS.md#structure-in-conversation) (Structure in conversation)

**Ideal ids**:
- [hideal-a-reply-builds-on-the-structure-held](#hideal-a-reply-builds-on-the-structure-held) (A reply builds on the structure held)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints, Parent problem ids.

## Ideals

### hideal-every-request-has-a-target

<!-- esoi-base: name=f19e343f principle=ce09cb99 state_description=84b45d5a hints_of_measurement=1c57e93c problem_ids=e761637b solution_ids=85f0a6cf parent_ideal_ids=1293bc8f -->

**Name**: Every request has a target

**Principle**: For every request and sub-goal, the AI and the person can tell whether the goal was met and how close it came, in terms that roll up to the objective it serves.

**State description**: The AI knows when a goal is met and how far it is.

**Hints of measurement**: Requests with a named metric and target.

**Problem ids**:
- [hprob-goal-not-turned-into-a-metric](#hprob-goal-not-turned-into-a-metric) (Goal not turned into a metric)

**Solution ids**:
- [esoi-application](esoi_application/SPECS.md#esoi-application) (ESOI Application)
- [goal-completion](goal_completion/SPECS.md#goal-completion) (Goal Completion)
- [metric-translation](metric_translation/SPECS.md#metric-translation) (Metric Translation)
- [metric-upkeep](metric_upkeep/SPECS.md#metric-upkeep) (Metric Upkeep)

**Parent ideal ids**:
- [HI5](../../SPECS.md#hi5) (Every part earns its place in the whole)

### hideal-a-goal-is-pursued-until-met-or-honestly-reported

<!-- esoi-base: name=30185bcb principle=9899a0c6 state_description=a4bcb577 hints_of_measurement=b4f2fe32 problem_ids=8de9032d solution_ids=4a87aa2f parent_ideal_ids=1293bc8f -->

**Name**: A goal is pursued until met or honestly reported

**Principle**: A request is worked on until its goal is met, and when it cannot be, the person is told exactly what was tried and what is missing.

**State description**: No draft is sent as final while untried means could meet its goal, long work is announced as still going, and an unmet goal comes with its account.

**Hints of measurement**: Scripted unmet goals: met after a replan, announced once, or reported with what was tried.

**Problem ids**:
- [hprob-answer-sent-while-goal-unmet](#hprob-answer-sent-while-goal-unmet) (Answer sent while the goal is unmet)

**Solution ids**:
- [critical-thinking](../SPECS.md#critical-thinking) (Critical Thinking)

**Parent ideal ids**:
- [HI5](../../SPECS.md#hi5) (Every part earns its place in the whole)

### hideal-each-solution-considered-on-its-own-records

<!-- esoi-base: name=d3c7a30c principle=41c3a418 state_description=f34ce147 hints_of_measurement=f09d7eb5 problem_ids=79f5c2f6 solution_ids=9336567f -->

**Name**: Each solution considered on its own records

**Principle**: Every relevant solution, every scope above it that the change affects and every solution relying on it gets its own consideration, reading its own records first.

**State description**: No answer contradicts what a relevant solution's records already hold, and no level of the hierarchy is skipped.

**Hints of measurement**: On cases whose answer depends on a record, the record reaches the right pass and the verdict follows it.

**Problem ids**:
- [hprob-solution-skipped-or-judged-broadly](#hprob-solution-skipped-or-judged-broadly) (Solution skipped or judged broadly)

**Solution ids**:
- [solution-passes](solution_passes/SPECS.md#solution-passes) (Solution Passes)
- [relevant-solutions](../subconscious/relevant_solutions/SPECS.md#relevant-solutions) (Relevant Solutions)

> Not filled in (add a line such as `**Parent ideal ids**: text` to fill one): Parent ideal ids.

### hideal-a-reply-builds-on-the-structure-held

<!-- esoi-base: name=9f1dd5ef principle=7e8f457a state_description=9b6f0b0b hints_of_measurement=8e5652e0 problem_ids=f9ad9988 solution_ids=af0ddf07 -->

**Name**: A reply builds on the structure held

**Principle**: A reply that serves a person's intent uses the problem, ideal, solution, alternatives, metric and milestone the system already holds, in sentences that stand on their own, proposes only what is missing, offers at most one way to keep it, and stays plain where structure would only get in the way.

**State description**: The person finishes a reply knowing what it serves, what good looks like, how the options compare, how they would tell which works and the next small step, and is offered at most one way to keep it.

**Hints of measurement**: Turns labelled with the move they call for: the move made, the parts shown, existing records reused, no duplicate added, one offer at most (metric-structure-in-conversation).

**Problem ids**:
- [hprob-reply-ignores-the-structure-held](#hprob-reply-ignores-the-structure-held) (Reply ignores the structure held)

**Solution ids**:
- [structure-in-conversation](structure_in_conversation/SPECS.md#structure-in-conversation) (Structure in conversation)

> Not filled in (add a line such as `**Parent ideal ids**: text` to fill one): Parent ideal ids.
