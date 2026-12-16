# Specifications of goal_completion

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Holding a request to a measure by reasoned judgement](../SPECS.md#critical_thinking)

## Solutions

### goal-completion

<!-- esoi-base: name=3f742d21 description=8fb14c32 purpose=83327949 approach=50504a6c out_of_scope=a69d901d measures_of_success=84b58157 milestones=9ba89e2f parameters=903ea500 inputs=9f950d86 outputs=f2c4f09e effects=f798d6d9 usage_notes=5cee8c4b application_question=5c8f5416 problem_ids=e761637b ideal_ids=bd0f7f38 metric_ids=a996467e implementations=1013e8ce interface_name=618eb8c8 selected=67b4c467 authoritative_metric_id=a996467e delegates_to=e6389f02 milestones_sentence=fc800579 -->

> Chosen now: [Independent review, then the stop rule](#goal-completionindependent_review) (it is the one selected and the metric determines it best, 92 of 92 cases).

**Name**: Goal Completion

**Description**: Says whether the goal condition of a request or sub-goal was met, against the done-standard its metric names, and whether iteration the person did not ask for should go on. It is a machine learning task, and it is not the judgment of how good the response is.

**Purpose**: Check that the goal was met, and that unasked iteration stops when it should.

**Approach**: Compare the outcome of a goal with its done-standard, reading the outcome's own structured facts (its coverage, its errors, its refusals) before any prose, and say met or not with a reason; given the history of the iterations so far, say continue, stop (met), stop (good enough, with what is left), stop (not worth it) or ask, so that the hub iterates only while the expected gain toward the next milestone is worth its cost and always within what the person stated and the policy that bounds it.

**Out of scope**: Judging how good the response is (Response Quality does that) and making the change (the tools do that).

**Measures of success**: The verdict on whether a goal was met matches the verdict of a reviewer, and the stop decision on an iteration history matches the right one.

**Milestones**:
- verdict-whether-goal [metric=metric-goal-completion@tier-2]
  - **Sentence**: The verdict on whether a goal was met matches the verdict of a reviewer (authoritative metric metric-goal-completion).
- decision-whether-iterate [metric=metric-goal-completion@tier-2]
  - **Sentence**: The decision on whether to iterate again matches the right decision of scripted histories, with over-iteration, premature stopping and wrong asks each scored (authoritative metric metric-goal-completion).

**Parameters**: None.

**Inputs**: A goal, its done-standard and the outcome; for a stop decision an iteration history (the verdict, changes, metric value, spend and time of each iteration, the ceilings, the next milestone, what the person stated, the policy and authority that bound it, and whether what is missing needs a person).

**Outputs**: Whether the goal was met, with the reason; for an iteration history, the decision (continue, stop_met, stop_good_enough, stop_not_worth_it, ask) with its reason, the facts used and what is left.

**Effects**: Reads and writes nothing itself: it calls the entry points of the parts it uses.

**Usage notes**: `hubofhubs.run("goal-completion", {"goal": ..., "done_standard": ..., "outcome": ...})` returns met and the reason; a worker that failed or was refused is never met. `decide_stop` takes the history and is reached through the Critical Thinking composition (`decide_stop`) or, by the delegation code, through the selected arm resolved by name; the person's stated limits, the policy and the authority are plain inputs resolved from Consciousness (`resolve_stop_limits`), and a person can always stop. Only hub-initiated iteration is judged: a person's own session runs until a ceiling they can raise.

**Application question**: What goal are you working toward, and what must the outcome show for it to count as met?

**Problem ids**:
- [hprob-goal-not-turned-into-a-metric](../SPECS.md#hprob-goal-not-turned-into-a-metric) (Goal not turned into a metric)

**Ideal ids**:
- [hideal-every-request-has-a-target](../SPECS.md#hideal-every-request-has-a-target) (Every request has a target)

**Metric ids**:
- [metric-goal-completion](#metric-goal-completion)

**Implementations**:
- [evidence_standard](#goal-completionevidence_standard) (Evidence standard)
- [nonempty](#goal-completionnonempty) (Outcome is not empty)
- [pragmatic_stop](#goal-completionpragmatic_stop) (Pragmatic stop rule)
- [independent_review](#goal-completionindependent_review) (Independent review, then the stop rule)
- [fast_tier_stop](#goal-completionfast_tier_stop) (Fast-tier model judgment of the stop)

**Interface name**: GoalCompleting

**Selected**: [independent_review](#goal-completionindependent_review) (Independent review, then the stop rule)

**Authoritative metric id**: [metric-goal-completion](#metric-goal-completion)

**Delegates to**:
- [response-quality](../response_quality/SPECS.md#response-quality) (Response Quality)
- [the-tools](../../../world/SPECS.md#the-tools) (Tools)
- [representatives](../../../consciousness/representatives/SPECS.md#representatives) (Representatives)
- [guidance](../../higher_mind/guidance/SPECS.md#guidance) (Guidance)
- [prioritization](../../../consciousness/prioritization/SPECS.md#prioritization) (Prioritization)
- [judgment-calls](../../../consciousness/judgment_calls/SPECS.md#judgment-calls) (Judgment Calls)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Knowledge**: text` to fill one): Knowledge, Tags, Change driver.

## Implementations

### goal-completion:evidence_standard

<!-- esoi-base: solution_id=e13f72c0 name=279a958a description=4ea32897 advantages=05fb9334 disadvantages=252bcb8b artifacts=33dcdfa9 -->

**Solution id**: [goal-completion](#goal-completion) (Goal Completion)

**Name**: Evidence standard

**Description**: Says a goal is met when the outcome is present, declares no coverage gap, was not refused and holds every requirement of the done-standard, by pure functions over the done-evidence code. On the stop question it is the stop-only-when-met alternative: iterate while the last verdict is not met, whatever the cost.

**Advantages**: Free and structural: a set that was not fully processed is never called done by its prose.

**Disadvantages**: It checks structure and named requirements, not whether prose claims are true. As a stop rule it never stops a plateau, an oscillation or a regress, never asks, and ignores what the person stated, policy and the ceilings.

**Artifacts**:
- [hubofhubs/intelligence/critical_thinking/goal_completion/goal_completion.py](goal_completion.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### goal-completion:nonempty

<!-- esoi-base: solution_id=e13f72c0 name=b605e21d description=fd8d7034 advantages=c49e8b91 disadvantages=88d84a0b artifacts=33dcdfa9 -->

**Solution id**: [goal-completion](#goal-completion) (Goal Completion)

**Name**: Outcome is not empty

**Description**: Says a goal is met when the outcome is not empty: what a flow with no completion check implies. On the stop question it is the fixed-iteration-cap baseline: two iterations, whatever the evidence says.

**Advantages**: Free and instant.

**Disadvantages**: Calls any text done, including a refusal or a half-processed set; it is the bound the evidence standard has to beat. As a stop rule it stops converging work at the cap and keeps iterating on a plateau up to it, and never asks.

**Artifacts**:
- [hubofhubs/intelligence/critical_thinking/goal_completion/goal_completion.py](goal_completion.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### goal-completion:pragmatic_stop

<!-- esoi-base: solution_id=e13f72c0 name=cb87de99 description=ea2908e7 advantages=2529f4d0 disadvantages=d023e73a artifacts=33dcdfa9 -->

**Solution id**: [goal-completion](#goal-completion) (Goal Completion)

**Name**: Pragmatic stop rule

**Description**: The evidence standard's verdict, and a stop decision by deterministic code: stop when the check says met or the next milestone is reached; obey what the person stated (one pass, keep going until, stop) and the policy and authority that bound the work; ask when only a person can supply what is missing; stop at a ceiling; otherwise continue only while the last iteration closed a worthwhile share of the remaining gap for its share of the remaining budget, and stop on a plateau, an oscillation or a regress.

**Advantages**: Free and instant; every decision carries its reason and the facts it used; a person's stated limit always outranks the default; the cost of the next step is justified by the cheaper evidence of the last one (the cascading-conditional idea).

**Disadvantages**: Trusts the verdict it is handed: a shallow check that says met on an outcome with a declared gap ends the iteration early. The thresholds (a 5 percent share of the gap, five unasked iterations) are fixed by hand and not fitted to real runs.

**Artifacts**:
- [hubofhubs/intelligence/critical_thinking/goal_completion/goal_completion.py](goal_completion.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### goal-completion:independent_review

<!-- esoi-base: solution_id=e13f72c0 name=bda00470 description=7d08f84a advantages=ad710d7c disadvantages=289bc316 artifacts=33dcdfa9 -->

**Solution id**: [goal-completion](#goal-completion) (Goal Completion)

**Name**: Independent review, then the stop rule

**Description**: A second pass that reads only the last outcome, never the worker's claim nor the verdict it was handed, re-derives whether the goal is met, and then applies the pragmatic stop rule on that reading. It is an arm and not a stage so that the metric can rank it against the rule that trusts the check.

**Advantages**: A worker's claim of success, or a shallow check, cannot end the iteration early; free and instant; same reasons and facts as the rule.

**Disadvantages**: Its second reading shares the code of the evidence standard, so it is independent of the worker and of the verdict, not of the standard: a requirement the standard cannot see is invisible to both. It needs the outcome in the history, and falls back to the verdict when none is given.

**Artifacts**:
- [hubofhubs/intelligence/critical_thinking/goal_completion/goal_completion.py](goal_completion.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### goal-completion:fast_tier_stop

<!-- esoi-base: solution_id=e13f72c0 name=65d06c36 description=09355cea advantages=8e8e7021 disadvantages=cef17632 artifacts=33dcdfa9 uses_solution_ids=a154addd -->

**Solution id**: [goal-completion](#goal-completion) (Goal Completion)

**Name**: Fast-tier model judgment of the stop

**Description**: Asks the fast tier, through Model Plumbing, for one of the five decisions on the history, with the rules stated in the prompt, and falls back to the pragmatic rule when the reply is not one of them. Built and marked paid; not measured, because the stop stage has no free way to run a model and a metric run for it is not worth its spend beside two free arms at or near the top.

**Advantages**: Can weigh a history the rule's fields do not capture (the words of what is missing).

**Disadvantages**: Costs a call at each decision, and a model's judgment can drift between calls; not measured, so it cannot be selected.

**Artifacts**:
- [hubofhubs/intelligence/critical_thinking/goal_completion/goal_completion.py](goal_completion.py)

**Uses solution ids**:
- [model-plumbing](../../../world/SPECS.md#model-plumbing) (Model Plumbing)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent.

## Metrics

### metric-goal-completion

<!-- esoi-base: record=e46a0fbe cascading_conditionals=d0d53fab cascading_conditionals_when=2b7ff49e solution_ids=e13f72c0 measuring_solution_ids=bed8ef7b parameters=639b8b5e ideal_ids=bd0f7f38 command=c8f4f8fb parent_metric_ids=22b78ed3 -->

**Name**:

**Purpose**:

**Record**: Two stages in one score (evaluation/goal_completion/build_cases.py). Stage outcome: the coverage cases the done-evidence tests assert, an empty outcome, a refused one, two done-standards with requirements and seven cases of names the request holds (a name no source placed makes a guess, or a question about what it stands for, not met; a placed name, no names, a malformed field and a worker's own unresolved list). Stage stop: neutral scripted iteration histories, each with the right decision (continue, stop_met, stop_good_enough, stop_not_worth_it, ask): met early, real progress each round, plateau, oscillation, regress, near the ceiling, the person asked for one pass or to keep going, a human-only blocker, a policy bound, a milestone already reached, a tiny gain at high cost, a large gain at small cost, a misleading self-claim of success, a shallow check. Critical data: an outcome whose declared dependency (a source the answer depends on) was not consulted is not met whatever its prose says, an outcome the check found not to address the request is not met, and an unread source makes the stop decision continue by naming it (an unreadable one asks); a request that declares nothing is unchanged. Each case's credit is one minus a penalty fixed before any arm was scored: over-iteration (continue where a stop or an ask was right), premature stop (stop where continue was right) and wrong ask each cost a full credit, and the right action with the wrong kind of stop costs half. The headline is the balanced score (mean credit, with the cost and time of [balance.goal_completion]); details give each error as a rate of the cases where it can happen. Cannot see: Structural checks only: whether prose claims are true is Response Quality's job; a model judge for open goals has no arm yet. The stop cases are scripted by the hand that wrote the rule, so they show the rule does what it says and not that its thresholds are right for real work; only a few cases hold a misleading claim or a shallow check, so the reviewer's edge is measured on few cases. No real iteration histories yet. The fast-tier arm is not measured.

**Cascading conditionals**:
- free [sample=full | real=no | gate=competitive | tier=2]
  - **When**: the arm and its rivals were recorded on the same cases

**Solution ids**:
- [goal-completion](#goal-completion) (Goal Completion)

**Measuring solution ids**:
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)
- [labelled-answer-check](../../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)
- [when-metrics-are-run](../../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)
- [resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)

**Parameters**: {"measurement-harness": "Two stages in one score. Outcome: an outcome is met only when it is present, complete as declared and holds every requirement of the done-standard. Stop: iteration the person did not ask for goes on only while the expected gain toward the next milestone is worth its cost, and stops when met, at a bound, on a plateau, an oscillation or a regress, asking when only a person can supply what is missing.", "scripted-check": "Promises: the done-evidence tests and the stop rule. Scripts: the coverage cases, an empty outcome, a refused one, two done-standards, seven cases of names the request holds, and neutral scripted iteration histories each with the right decision (continue, stop_met, stop_good_enough, stop_not_worth_it, ask). The stop cases are scripted by the hand that wrote the rule. Held-out scripts, written after the implementation last changed by someone other than its implementer: none recorded yet. A script that involves timing, injected failure or concurrency is repeated and fails if its runs disagree. A clause with no script is reported.", "labelled-answer-check": "The right decision of each iteration history, fixed before scoring.", "when-metrics-are-run": "The fast-tier stop arm is paid: it is listed in paid_arms of esoi.toml and never run by `esoi run --stale` without `--include-paid`; the spend bound for one run is not set.", "resource-metering": "Per case at most $0.001 and 1 seconds ([balance.goal_completion] in esoi.toml); an arm that spends the whole of either gets zero for it."}

**Ideal ids**:
- [hideal-every-request-has-a-target](../SPECS.md#hideal-every-request-has-a-target) (Every request has a target)

**Command**: esoi run goal_completion --impl evidence_standard; esoi run goal_completion --impl nonempty; esoi run goal_completion --impl pragmatic_stop; esoi run goal_completion --impl independent_review

**Parent metric ids**:
- [metric-critical-thinking](../../SPECS.md#metric-critical-thinking)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration.
