# Specifications of critical_thinking

**Critical Thinking**
*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Parent intent: [Intelligence](../SPECS.md#intelligence)

## Intent

### critical_thinking

<!-- esoi-base: name=d0b1fa4e vision_statement=641779e0 opportunities=762b3b73 solution_coherence=9b677147 implements=86cc1503 artifacts=816ec755 disadvantages=72ca94eb advantages=e0eab558 description=4c489b36 -->

**Name:** Critical Thinking

**Vision statement:** Every request is held to a measure until its goal is met, by judgements reasoned to hold.

**Opportunities:** Translating a request into a metric, creating and editing the specs and metrics, judging goal completion, replanning an unmet goal and judging response quality and checking a draft decision with independent views are six ML tasks, each improvable on its own accuracy. Judging a request separately for each solution it concerns is a seventh task, improvable on whether the record that decides a case reaches the right pass. Weighing a judgement before acting on it, and calibrating that weighing against recorded outcomes, is an eighth task, improvable on calibration.

**Solution coherence:** Critical Thinking is ESOI applied to a request as the work runs: it holds the request to a measure, and it weighs each judgement made for it by how likely it is to hold, on the two parts of ESOI's think-critically-about-a-request scale: the evidence for judgements of its kind (the records Solution Passes reads), read in this request's context (the target Metric Translation sets), and the perspectives considered (the independent checks of Decision Check); the outcomes Goal Completion records later test that weighing, level by level. Approach Choice, adopted from ESOI, forecasts each approach a reply proposes or a task tries before it runs, from its effectiveness, the perspectives considered and the skill of what carries it, so alternatives are compared by a stated likelihood rather than by impression. Metric Translation turns the request into a metric with a target value or improvement and a budget, adjustable while the work runs. ESOI Application records that metric as a spec and applies the principles, creating and editing specs and metrics. Before a problem is worked on, Gather context for problems looks in what a person's sources already hold for the signals that show it, names the problem that leftover signals show, and leaves both for the person to keep; ESOI Application writes what they keep. Judge whether context is sufficient says whether what a person gave or the system holds for an item of an interface is enough to act on, by the consumer's score for that item read at a line fixed from labelled cases; ESOI Application's Elicit takes it as its sufficiency check, so a value that is present but too thin is asked again and one that is enough is not. Specify what work settles stands at both ends of the work: before it, what is already specified and bears on the request is put before whoever does it, and after it, what the person settled or the work found out is written, through ESOI Application, for the sessions to come. Goal Completion says whether the goal's condition was met against its done-standard, and whether iteration the person did not ask for should go on (continue, stop when met, stop when good enough or not worth its cost, or ask the person), within what the person stated and the policy that bounds it. When it was not, the composition's pursue step uses the untried read-only means within a budget before the response is sent, says once that the rest is still being worked on when the work is long, and otherwise reports what was tried and what is missing. Response Quality judges the response against the quality profile resolved for the request. Decision Check tests a draft decision (a pick among options, or a reply) with small independent checks that each see only their own evidence and run in parallel: where they agree the draft stands, where they disagree one call decides from quoted evidence or the check abstains, and only a failing part of a reply is repaired; the mistakes it finds become known-mistake lines that the checks carry only while their metric says they pay. Metric Upkeep keeps a milestone's metrics able to show progress: it decides each metric's state from its fields and reads what it can. When the milestone's own metric moves only through a person, Metric Upkeep first has an intermediate metric the AI can move proposed, then relies on Decision Check to agree that this metric tracks the done test, and on ESOI Application to write it. The composition's progress step runs Metric Upkeep, picks the first rung of the increment ladder that applies, measures it before, does it, has pursue refuse a result that is bookkeeping alone, and measures it after with a check that is not the writer. Solution Passes gives each solution the request concerns its own cheap pass on the prompt its records form, then a narrower pass for each scope above until one finds no effect on how its children combine, and a narrow pass for each solution relying on it. The targets those passes read from each solution's own metric are what the goal is held to, piece by piece, and what the passes and the checks taught is recorded for the next request. Structure in Conversation decides what structure a reply to a person carries: from the move the turn calls for it shows the problem, ideal, solution, alternatives, metric and milestone the records already hold, proposes only what is missing, and makes at most one offer that ESOI Application later applies as ensure-one additions, so a plain turn stays plain and what a reply proposes is built on in the next conversation.

**Implements:** [think-critically-about-a-request](../SPECS.md#think-critically-about-a-request) (Think critically about a request)

**Artifacts:**
- [hubofhubs/intelligence/critical_thinking/flow.py](flow.py)

**Disadvantages:** Only the evidence check has an arm. No step weighs a judgement on the think-critically-about-a-request scale yet, and Approach Choice is adopted but not yet called.

**Advantages:** The flow is real code and reports what has no arm.

**Description:** Holding a request to a measure by reasoned judgement. Translates the request into a target, weighs each judgement made for it before acting on it, checks the goal, keeps working while it is unmet, judges the response against the resolved quality profile, and reports every step.

> Not filled in (add a line such as `**Solution diagram:** text` to fill one): Solution diagram.

## Problems

### hprob-goal-not-turned-into-a-metric

<!-- esoi-base: name=d56dd76d description=b16f8f39 who_has_it=0a301efc significance=30d43c28 impediment=9ce53e01 workarounds=a85a6644 solution_ids=9fc0e4a3 ideal_ids=bd0f7f38 parent_problem_ids=65c534e6 -->

**Name:** Goal not turned into a metric

**Description:** Most requests are answered without a stated target, so it is hard to say whether the goal was met or whether a second try was better.

**Who has it:** Anyone who asks an AI for a result.

**Significance:** Without a target, the AI stops when its own answer looks finished to it.

**Impediment:** Requests state intent in words, and success depends on the person and the goal above it.

**Workarounds:** A final check by the same model that did the work.

**Solution ids:**
- [translate-success-into-metrics](metric_translation/SPECS.md#translate-success-into-metrics) (Translate success into metrics)
- [check-goal-completion](goal_completion/SPECS.md#check-goal-completion) (Check goal completion)
- [apply-changes-to-esoi-specifications](esoi_application/SPECS.md#apply-changes-to-esoi-specifications) (Apply changes to ESOI specifications)
- [keep-milestones-measurable](metric_upkeep/SPECS.md#keep-milestones-measurable) (Keep milestones measurable)

**Ideal ids:**
- [hideal-every-request-has-a-target](#hideal-every-request-has-a-target) (Every request has a target)

**Parent problem ids:**
- [HP5](../../SPECS.md#hp5) (Parts not judged by what they add to the whole)

> Not filled in (add a line such as `**Context:** text` to fill one): Context, Constraints.

### hprob-answer-sent-while-goal-unmet

<!-- esoi-base: name=686398fe description=15085fca who_has_it=0a301efc significance=52cf3d78 impediment=3d5a7da3 workarounds=635f802a solution_ids=86cc1503 ideal_ids=071a7a63 parent_problem_ids=65c534e6 -->

**Name:** Answer sent while the goal is unmet

**Description:** A draft that does not meet the goal condition is sent as final after one pass, or gives the work back to the person, although means that could meet it were never tried.

**Who has it:** Anyone who asks an AI for a result.

**Significance:** The person must do work the AI could have done, or concludes it cannot, and asks again.

**Impediment:** Whether means remain, whether the remaining work is short enough to wait for, and whether a try is safe are different facts, and a write must never be repeated.

**Workarounds:** A single regenerate pass with the same material, and a question to the person.

**Solution ids:**
- [think-critically-about-a-request](../SPECS.md#think-critically-about-a-request) (Think critically about a request)

**Ideal ids:**
- [hideal-a-goal-is-pursued-until-met-or-honestly-reported](#hideal-a-goal-is-pursued-until-met-or-honestly-reported) (A goal is pursued until met or honestly reported)

**Parent problem ids:**
- [HP5](../../SPECS.md#hp5) (Parts not judged by what they add to the whole)

> Not filled in (add a line such as `**Context:** text` to fill one): Context, Constraints.

### hprob-solution-skipped-or-judged-broadly

<!-- esoi-base: name=476f91d5 description=5e053656 who_has_it=ab90ba32 significance=b5b9f6f2 impediment=ebd6ee27 workarounds=191fa4b2 solution_ids=73c5d383 ideal_ids=46e4c6e7 -->

**Name:** Solution skipped or judged broadly

**Description:** Work that touches several solutions is judged in one broad pass from general knowledge, or a relevant solution, a scope above it or a solution relying on it is never considered at all.

**Who has it:** Anyone whose AI acts on a system described by ESOI records.

**Significance:** What a solution's own records hold (a measured loss, a milestone, a lesson) is missed, so the AI repeats a known mistake or breaks how parts combine.

**Impediment:** Which solutions a request concerns is a classification of its own, and giving each one its own pass costs more calls.

**Workarounds:** One prompt with the whole records tree, or retrieval of records by similarity with no pass per solution.

**Solution ids:**
- [pass-requests-through-every-relevant-solution](solution_passes/SPECS.md#pass-requests-through-every-relevant-solution) (Pass requests through every relevant solution)
- [find-relevant-solutions](../subconscious/relevant_solutions/SPECS.md#find-relevant-solutions) (Find relevant solutions)

**Ideal ids:**
- [hideal-each-solution-considered-on-its-own-records](#hideal-each-solution-considered-on-its-own-records) (Each solution considered on its own records)

> Not filled in (add a line such as `**Context:** text` to fill one): Context, Constraints, Parent problem ids.

### hprob-reply-ignores-the-structure-held

<!-- esoi-base: name=1c5c1d5c description=1f970fb8 who_has_it=93a8032d significance=8e2c752f impediment=4b34d9b5 workarounds=a8d3c835 solution_ids=b37f4c60 ideal_ids=ae8b2816 -->

**Name:** Reply ignores the structure held

**Description:** A reply to a person's question lists general options and ignores the structure the system already holds for what they are working toward: what stands in the way, what good looks like, which alternatives are being compared, how they would tell which works and the next milestone. The person gets no grounded clarity, the alternatives are never compared on a measure, and nothing said is kept for the next conversation.

**Who has it:** Anyone who asks an AI for help with something that matters to them.

**Significance:** Without it every conversation starts over, an option is never tested against a measure, and the person stays uncertain or overwhelmed where a small amount of structure would give confidence.

**Impediment:** Many turns need no structure at all (small talk, a quick fact, a readback), the person may not know the framework, and an offer that is too eager, repeats a declined one or duplicates a record already held is worse than none.

**Workarounds:** A longer general instruction to the writer to mention goals and measures, which lengthens every reply, and a question back asking the person to write the structure themselves.

**Solution ids:**
- [ground-conversations-in-structure](structure_in_conversation/SPECS.md#ground-conversations-in-structure) (Ground conversations in structure)

**Ideal ids:**
- [hideal-a-reply-builds-on-the-structure-held](#hideal-a-reply-builds-on-the-structure-held) (A reply builds on the structure held)

> Not filled in (add a line such as `**Context:** text` to fill one): Context, Constraints, Parent problem ids.

### hprob-judgements-by-impression

<!-- esoi-base: name=65b9debf description=73ea47b6 who_has_it=7824b696 significance=7058a3ad impediment=359dc510 solution_ids=86cc1503 ideal_ids=66508d9f -->

**Name:** Judgements made by impression

**Description:** The AI takes an approach, proposes alternatives, keeps a decision or calls a goal met because it seems right, with no stated likelihood, so a confident mistake looks the same as a well-founded call and outcomes teach nothing about which reasoning holds.

**Who has it:** A person who acts on the AI's calls, and the system, which cannot learn which of its reasoning holds.

**Significance:** Every later step builds on these calls; a wrong one stated as certain is acted on and repeated.

**Impediment:** A stated likelihood needs reasons in defined parts and recorded outcomes to test it, and neither existed.

**Solution ids:**
- [think-critically-about-a-request](../SPECS.md#think-critically-about-a-request) (Think critically about a request)

**Ideal ids:**
- [hideal-reasoned-calibrated-judgement](#hideal-reasoned-calibrated-judgement) (Reasoned, calibrated judgement)

> Not filled in (add a line such as `**Context:** text` to fill one): Context, Constraints, Workarounds, Parent problem ids.

### hprob-thin-context-taken-as-enough

<!-- esoi-base: name=7b0002a1 description=2071b558 who_has_it=d95236af significance=50e4050a impediment=fb11e003 workarounds=5ce3f48e solution_ids=9b56499b ideal_ids=bdf35c56 -->

**Name:** Thin context taken as enough

**Description:** A value is accepted because something was given, though it is too thin to act on ("get fit" for a vision), so the work that follows rests on a guess, or the person is asked about what they already answered well.

**Who has it:** Anyone whose AI fills the items of an interface from what they said.

**Significance:** Work built on a thin value goes the wrong way and costs a redo; asking again about a good value costs the person's patience.

**Impediment:** Presence is easy to check and sufficiency is not: it needs rules for the item and a score against them, and a line that separates enough from not enough.

**Workarounds:** Ask a fixed set of follow-up questions whatever was given, or accept whatever was given.

**Solution ids:**
- [judge-whether-context-is-sufficient](context_sufficiency/SPECS.md#judge-whether-context-is-sufficient) (Judge whether context is sufficient)

**Ideal ids:**
- [hideal-ask-only-what-is-still-thin](#hideal-ask-only-what-is-still-thin) (Ask only what is still thin)

> Not filled in (add a line such as `**Context:** text` to fill one): Context, Constraints, Parent problem ids.

### hprob-sureness-lost-in-an-answer

<!-- esoi-base: name=a512cfc9 description=b80b4597 who_has_it=ff51154f significance=617130ec impediment=97c5afc0 constraints=cf69e97a workarounds=e842be95 solution_ids=23368899 ideal_ids=0f6f1645 -->

**Name:** Sureness lost in an answer

**Description:** A person words an answer with how sure they are ('probably', 'no idea'), and what is stored is the value alone, so a guess is acted on like a decision.

**Who has it:** People whose answers choose what the system does next.

**Significance:** A guess treated as a decision is acted on and measured as if settled, and a settled answer is asked again.

**Impediment:** Sureness is in the manner of the words, not in a field the person fills.

**Constraints:** A person is never asked how sure they are when their words already say.

**Workarounds:** Asking for a number.

**Solution ids:**
- [read-how-sure-a-person-is-from-their-words](esoi_application/SPECS.md#read-how-sure-a-person-is-from-their-words) (Read how sure a person is from their words)

**Ideal ids:**
- [hideal-sureness-kept-with-the-answer](#hideal-sureness-kept-with-the-answer) (Sureness kept with the answer)

> Not filled in (add a line such as `**Context:** text` to fill one): Context, Parent problem ids.

### hprob-problems-named-without-looking

<!-- esoi-base: name=d453b09b description=b1164bab who_has_it=320b0d05 significance=de84054d context=a1fd68f5 impediment=486556ec constraints=9cd7ad53 workarounds=75f4f388 solution_ids=5b25eda8 ideal_ids=6ade79c5 -->

**Name:** Problems named without looking

**Description:** When an AI helps define what an intent has to solve, it usually writes plausible problems from the goal alone, although the person's own notes, logs and feedback already show what goes wrong.

**Who has it:** People who define an intent with an AI's help, and the AI systems that build on those problems.

**Significance:** The plan then answers a general person's problems. The person corrects it later at their own cost, or follows a plan that misses what stops them.

**Context:** 2026-12-20 (a consumer's specifications): Its first problems described its design. Rewritten from failed conversations, team reports and corrections, they became twelve problems in terms of what people met.

**Impediment:** The signs are spread over many sources, most entries show no trouble, and many are private. A model asked to find problems finds some whether or not they are there.

**Constraints:** Read a ranked share and never everything. Never read one person's private items for another. Claim no signal that is not in a source.

**Workarounds:** Asking the person to list their problems, or adding an example to a problem already written.

**Solution ids:**
- [gather-context-for-problems](problem_context/SPECS.md#gather-context-for-problems) (Gather context for problems)

**Ideal ids:**
- [hideal-problems-known-from-what-happened](#hideal-problems-known-from-what-happened) (Problems known from what happened)

> Not filled in (add a line such as `**Parent problem ids:** text` to fill one): Parent problem ids.

### hprob-settled-things-are-said-again

<!-- esoi-base: name=bf8fe204 description=2b314285 who_has_it=1e569c0e significance=c65c73ac context=78c09be1 impediment=eb7c2b40 constraints=4411ebbb workarounds=89c22fd7 solution_ids=63b8f37f ideal_ids=b78dedff -->

**Name:** Settled things are said again

**Description:** A person tells an AI how they want something, why they do it or what they ruled out, and the next session knows none of it, so they say it again or get the old mistake back.

**Who has it:** Anyone who works with an AI in more than one session, and the AI that takes over the work.

**Significance:** The person becomes the memory of the work: each new session costs them the same explanations, and one rule that was forgotten can undo work they had already approved.

**Context:** 2026-12-26: a person asked for two newsletter edits and gave a standing rule for every subject line in the same sentence. Both edits were made well, in a session and at the front door, and nothing of the rule was left for the next one.

**Impediment:** Writing it down was a separate act that somebody had to ask for, and a request that settles something seldom looks different from one that does not.

**Constraints:** Nothing is kept that was meant for once, that is still being weighed, or that the person wants left out; what is kept stays few enough to be read again each time.

**Workarounds:** Telling the AI to remember it, keeping a file of instructions by hand, or saying it again.

**Solution ids:**
- [specify-what-work-settles](what_work_settles/SPECS.md#specify-what-work-settles) (Specify what work settles)

**Ideal ids:**
- [hideal-said-once-and-held](#hideal-said-once-and-held) (Settled understanding that lasts)

> Not filled in (add a line such as `**Parent problem ids:** text` to fill one): Parent problem ids.

### hprob-work-starts-without-its-priorities

<!-- esoi-base: name=da032650 description=d74eabb8 who_has_it=ad19c21c significance=b03a5551 context=ecaa5990 impediment=a2e351bc constraints=d2169a84 workarounds=2bf94903 solution_ids=63b8f37f ideal_ids=b78dedff -->

**Name:** Work starts without its priorities

**Description:** The next session can't tell what success is, what comes first or what was already found out, so it does the task as it is worded and misses what matters.

**Who has it:** Whoever takes up work that somebody else, or an earlier session, began.

**Significance:** Work that is done well in the wrong order, or towards the wrong end, has to be done again, and nobody sees it until the result is there.

**Context:** 2026-12-26: asked what to work on next, in a folder whose first open milestone was the safety check of a kiln, the hub's answer did not mention the kiln.

**Impediment:** What success is and what comes first is said once, at the start, and a task seldom repeats it.

**Constraints:** What is shown stays short enough to be read before every request.

**Workarounds:** Pasting the plan into each new session.

**Solution ids:**
- [specify-what-work-settles](what_work_settles/SPECS.md#specify-what-work-settles) (Specify what work settles)

**Ideal ids:**
- [hideal-said-once-and-held](#hideal-said-once-and-held) (Settled understanding that lasts)

> Not filled in (add a line such as `**Parent problem ids:** text` to fill one): Parent problem ids.

## Ideals

### hideal-every-request-has-a-target

<!-- esoi-base: name=f19e343f principle=ce09cb99 state_description=84b45d5a hints_of_measurement=1c57e93c problem_ids=e761637b solution_ids=776b8c73 parent_ideal_ids=1293bc8f -->

**Name:** Every request has a target

**Principle:** For every request and sub-goal, the AI and the person can tell whether the goal was met and how close it came, in terms that roll up to the objective it serves.

**State description:** The AI knows when a goal is met and how far it is.

**Hints of measurement:** Requests with a named metric and target.

**Problem ids:**
- [hprob-goal-not-turned-into-a-metric](#hprob-goal-not-turned-into-a-metric) (Goal not turned into a metric)

**Solution ids:**
- [apply-changes-to-esoi-specifications](esoi_application/SPECS.md#apply-changes-to-esoi-specifications) (Apply changes to ESOI specifications)
- [check-goal-completion](goal_completion/SPECS.md#check-goal-completion) (Check goal completion)
- [translate-success-into-metrics](metric_translation/SPECS.md#translate-success-into-metrics) (Translate success into metrics)
- [keep-milestones-measurable](metric_upkeep/SPECS.md#keep-milestones-measurable) (Keep milestones measurable)

**Parent ideal ids:**
- [HI5](../../SPECS.md#hi5) (Every part earns its place in the whole)

### hideal-a-goal-is-pursued-until-met-or-honestly-reported

<!-- esoi-base: name=30185bcb principle=9899a0c6 state_description=a4bcb577 hints_of_measurement=b4f2fe32 problem_ids=8de9032d solution_ids=86cc1503 parent_ideal_ids=1293bc8f -->

**Name:** A goal is pursued until met or honestly reported

**Principle:** A request is worked on until its goal is met, and when it cannot be, the person is told exactly what was tried and what is missing.

**State description:** No draft is sent as final while untried means could meet its goal, long work is announced as still going, and an unmet goal comes with its account.

**Hints of measurement:** Scripted unmet goals: met after a replan, announced once, or reported with what was tried.

**Problem ids:**
- [hprob-answer-sent-while-goal-unmet](#hprob-answer-sent-while-goal-unmet) (Answer sent while the goal is unmet)

**Solution ids:**
- [think-critically-about-a-request](../SPECS.md#think-critically-about-a-request) (Think critically about a request)

**Parent ideal ids:**
- [HI5](../../SPECS.md#hi5) (Every part earns its place in the whole)

### hideal-each-solution-considered-on-its-own-records

<!-- esoi-base: name=d3c7a30c principle=41c3a418 state_description=f34ce147 hints_of_measurement=f09d7eb5 problem_ids=79f5c2f6 solution_ids=73c5d383 -->

**Name:** Each solution considered on its own records

**Principle:** Every relevant solution, every scope above it that the change affects and every solution relying on it gets its own consideration, reading its own records first.

**State description:** No answer contradicts what a relevant solution's records already hold, and no level of the hierarchy is skipped.

**Hints of measurement:** On cases whose answer depends on a record, the record reaches the right pass and the verdict follows it.

**Problem ids:**
- [hprob-solution-skipped-or-judged-broadly](#hprob-solution-skipped-or-judged-broadly) (Solution skipped or judged broadly)

**Solution ids:**
- [pass-requests-through-every-relevant-solution](solution_passes/SPECS.md#pass-requests-through-every-relevant-solution) (Pass requests through every relevant solution)
- [find-relevant-solutions](../subconscious/relevant_solutions/SPECS.md#find-relevant-solutions) (Find relevant solutions)

> Not filled in (add a line such as `**Parent ideal ids:** text` to fill one): Parent ideal ids.

### hideal-a-reply-builds-on-the-structure-held

<!-- esoi-base: name=9f1dd5ef principle=7e8f457a state_description=9b6f0b0b hints_of_measurement=8e5652e0 problem_ids=f9ad9988 solution_ids=b37f4c60 -->

**Name:** A reply builds on the structure held

**Principle:** A reply that serves a person's intent uses the problem, ideal, solution, alternatives, metric and milestone the system already holds, in sentences that stand on their own, proposes only what is missing, offers at most one way to keep it, and stays plain where structure would only get in the way.

**State description:** The person finishes a reply knowing what it serves, what good looks like, how the options compare, how they would tell which works and the next small step, and is offered at most one way to keep it.

**Hints of measurement:** Turns labelled with the move they call for: the move made, the parts shown, existing records reused, no duplicate added, one offer at most (metric-structure-in-conversation).

**Problem ids:**
- [hprob-reply-ignores-the-structure-held](#hprob-reply-ignores-the-structure-held) (Reply ignores the structure held)

**Solution ids:**
- [ground-conversations-in-structure](structure_in_conversation/SPECS.md#ground-conversations-in-structure) (Ground conversations in structure)

> Not filled in (add a line such as `**Parent ideal ids:** text` to fill one): Parent ideal ids.

### hideal-reasoned-calibrated-judgement

<!-- esoi-base: name=940f7ef1 principle=cf10ac32 state_description=9fdc79c3 hints_of_measurement=7cabeea5 problem_ids=3793a9a6 solution_ids=86cc1503 -->

**Name:** Reasoned, calibrated judgement

**Principle:** A judgement is worth what its reasoning is worth, and its reasoning is worth what its outcomes have shown.

**State description:** Each call the AI makes for a request carries how likely it is to hold and why: the evidence, read for this person's context, and the views weighed; once outcomes arrive, the calls stated as probable held about as often as they said.

**Hints of measurement:** For each stated level, the share of judgements that held lies within that level's interval; a second reader gives the same reasons.

**Problem ids:**
- [hprob-judgements-by-impression](#hprob-judgements-by-impression) (Judgements made by impression)

**Solution ids:**
- [think-critically-about-a-request](../SPECS.md#think-critically-about-a-request) (Think critically about a request)

> Not filled in (add a line such as `**Parent ideal ids:** text` to fill one): Parent ideal ids.

### hideal-ask-only-what-is-still-thin

<!-- esoi-base: name=9ded9763 principle=f8fb45b9 state_description=589708f0 hints_of_measurement=1a0f6682 problem_ids=c2af4f5d solution_ids=edf77f98 parent_ideal_ids=1293bc8f -->

**Name:** Ask only what is still thin

**Principle:** A person is asked about an item only when what is held for it is missing or too thin to act on, and never about what is already enough.

**State description:** Nobody answers a question twice, and nothing thin is acted on.

**Hints of measurement:** Verdicts that equal the labels on labelled values; questions asked per application.

**Problem ids:**
- [hprob-thin-context-taken-as-enough](#hprob-thin-context-taken-as-enough) (Thin context taken as enough)

**Solution ids:**
- [judge-whether-context-is-sufficient](context_sufficiency/SPECS.md#judge-whether-context-is-sufficient) (Judge whether context is sufficient)
- [apply-changes-to-esoi-specifications](esoi_application/SPECS.md#apply-changes-to-esoi-specifications) (Apply changes to ESOI specifications)

**Parent ideal ids:**
- [HI5](../../SPECS.md#hi5) (Every part earns its place in the whole)

### hideal-sureness-kept-with-the-answer

<!-- esoi-base: name=a442d9f0 principle=a42f5a00 state_description=d6dd4991 hints_of_measurement=1d34a626 problem_ids=f5c54143 solution_ids=23368899 -->

**Name:** Sureness kept with the answer

**Principle:** An answer is kept with how sure the person is of it, on the one scale ESOI defines.

**State description:** You say 'probably Lisbon' and the system treats Lisbon as a leaning, safe to act on and still worth comparing, without asking you for a level.

**Hints of measurement:** Words that express a level are read as that level, and words that express none are read as none.

**Problem ids:**
- [hprob-sureness-lost-in-an-answer](#hprob-sureness-lost-in-an-answer) (Sureness lost in an answer)

**Solution ids:**
- [read-how-sure-a-person-is-from-their-words](esoi_application/SPECS.md#read-how-sure-a-person-is-from-their-words) (Read how sure a person is from their words)

> Not filled in (add a line such as `**Parent ideal ids:** text` to fill one): Parent ideal ids.

### hideal-problems-known-from-what-happened

<!-- esoi-base: name=815416fb principle=f5028639 state_description=001f2f55 hints_of_measurement=7675c7e8 problem_ids=3a947d5e solution_ids=5b25eda8 -->

**Name:** Problems known from what happened

**Principle:** What stands in the way is known from what happened, and it is the person's to share.

**State description:** I open the plan and see the evening I skipped, in my own words, beside the problem it showed. One problem is new to me, and three entries I had forgotten say it is real. I remove one that was only a bad day. Nobody else sees any of it until I say so.

**Hints of measurement:** The person keeps most of what is shown and says of at least one problem that they had not seen it that way. No one finds their private words in front of another person.

**Problem ids:**
- [hprob-problems-named-without-looking](#hprob-problems-named-without-looking) (Problems named without looking)

**Solution ids:**
- [gather-context-for-problems](problem_context/SPECS.md#gather-context-for-problems) (Gather context for problems)

> Not filled in (add a line such as `**Parent ideal ids:** text` to fill one): Parent ideal ids.

### hideal-said-once-and-held

<!-- esoi-base: name=7ba974b7 principle=0c02c008 state_description=1221aae5 hints_of_measurement=6cfa3cb4 problem_ids=9e75eef2 solution_ids=63b8f37f -->

**Name:** Settled understanding that lasts

**Principle:** What a person has settled once is part of the work from then on, whoever works on it.

**State description:** I mention in passing how I like it done, and go on with my day. Weeks later a new session hands me the work, already that way. It names the one thing I had ruled out and why, and starts on what I said matters first. I never asked it to remember.

**Hints of measurement:** A later session that is told nothing acts on what was settled; nothing said for once is found among the specifications.

**Problem ids:**
- [hprob-settled-things-are-said-again](#hprob-settled-things-are-said-again) (Settled things are said again)
- [hprob-work-starts-without-its-priorities](#hprob-work-starts-without-its-priorities) (Work starts without its priorities)

**Solution ids:**
- [specify-what-work-settles](what_work_settles/SPECS.md#specify-what-work-settles) (Specify what work settles)

> Not filled in (add a line such as `**Parent ideal ids:** text` to fill one): Parent ideal ids.
