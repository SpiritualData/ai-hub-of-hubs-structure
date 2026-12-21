# Specifications of goal_completion

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Critical Thinking](../SPECS.md#critical_thinking)

## Solutions

### check-goal-completion

<!-- esoi-base: name=ff86d367 approach=50504a6c purpose=83327949 description=8fb14c32 out_of_scope=a69d901d measures_of_success=84b58157 milestones=9ba89e2f knowledge=600b6d28 parameters=903ea500 inputs=fd29d657 outputs=59d8b1d8 effects=a05c2e34 usage_notes=fd98e071 application_question=5c8f5416 problem_ids=e761637b ideal_ids=bd0f7f38 metric_ids=a996467e implementations=1013e8ce interface_name=618eb8c8 selected=67b4c467 authoritative_metric_id=a996467e milestones_sentence=fc800579 -->

> Chosen now: [Independent Review, Then the Stop Rule](#check-goal-completionindependent_review) (it is the one selected and the metric determines it best, 92 of 92 cases).

**Name:** Check goal completion

**Approach:** Compare the outcome of a goal with its done-standard, reading the outcome's own structured facts (its coverage, its errors, its refusals) before any prose, and say met or not with a reason; given the history of the iterations so far, say continue, stop (met), stop (good enough, with what is left), stop (not worth it) or ask, so that the hub iterates only while the expected gain toward the next milestone is worth its cost and always within what the person stated and the policy that bounds it.

**Purpose:** Check that the goal was met, and that unasked iteration stops when it should.

**Description:** Says whether the goal condition of a request or sub-goal was met, against the done-standard its metric names, and whether iteration the person did not ask for should go on. It is a machine learning task, and it is not the judgment of how good the response is.

**Out of scope:** Judging how good the response is (Response Quality does that) and making the change (the tools do that).

**Measures of success:** The verdict on whether a goal was met matches the verdict of a reviewer, and the stop decision on an iteration history matches the right one.

**Milestones:**
- verdict-whether-goal [metric=metric-goal-completion@tier-2]
  - **Sentence:** The verdict on whether a goal was met matches the verdict of a reviewer (authoritative metric metric-goal-completion).
- decision-whether-iterate [metric=metric-goal-completion@tier-2]
  - **Sentence:** The decision on whether to iterate again matches the right decision of scripted histories, with over-iteration, premature stopping and wrong asks each scored (authoritative metric metric-goal-completion).

**Knowledge:**
- Giving up on a goal is not completing it. *(lesson; person:the author, 2026-11-20 (said once))* <!-- k-goal-completion-1 -->

**Parameters:** None.

**Inputs:**
- goal (a goal)
- done_standard (its done-standard)
- outcome (the outcome)
- iteration_history (for a stop decision, an iteration history: the verdict, changes, metric value, spend and time of each iteration, the ceilings, the next milestone, what the person stated, the policy and authority that bound it, and whether what is missing needs a person)

**Outputs:**
- goal_met (whether the goal was met, with the reason)
- stop_decision (for an iteration history, the decision: continue, stop_met, stop_good_enough, stop_not_worth_it or ask, with its reason)
- facts_used (the facts used)
- what_is_left (what is left)

**Effects:** delegated_calls (reads and writes nothing itself: it calls the entry points of the parts it uses)

**Usage notes:** `hubofhubs.run("check-goal-completion", {"goal": ..., "done_standard": ..., "outcome": ...})` returns met and the reason; a worker that failed or was refused is never met. `decide_stop` takes the history and is reached through the Critical Thinking composition (`decide_stop`) or, by the delegation code, through the selected arm resolved by name; the person's stated limits, the policy and the authority are plain inputs resolved from Consciousness (`resolve_stop_limits`), and a person can always stop. Only hub-initiated iteration is judged: a person's own session runs until a ceiling they can raise.

**Application question:** What goal are you working toward, and what must the outcome show for it to count as met?

**Problem ids:**
- [hprob-goal-not-turned-into-a-metric](../SPECS.md#hprob-goal-not-turned-into-a-metric) (Goal not turned into a metric)

**Ideal ids:**
- [hideal-every-request-has-a-target](../SPECS.md#hideal-every-request-has-a-target) (Every request has a target)

**Metric ids:**
- [metric-goal-completion](#metric-for-check-goal-completion)

**Implementations:**
- [evidence_standard](#check-goal-completionevidence_standard) (Evidence Standard)
- [nonempty](#check-goal-completionnonempty) (Outcome is Not Empty)
- [pragmatic_stop](#check-goal-completionpragmatic_stop) (Pragmatic Stop Rule)
- [independent_review](#check-goal-completionindependent_review) (Independent Review, Then the Stop Rule)
- [fast_tier_stop](#check-goal-completionfast_tier_stop) (Fast-Tier Model Judgment of the Stop)

**Interface name:** GoalCompleting

**Selected:** [independent_review](#check-goal-completionindependent_review) (Independent Review, Then the Stop Rule)

**Authoritative metric id:** [metric-goal-completion](#metric-for-check-goal-completion)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Tags:** text` to fill one): Tags.

## Implementations

### check-goal-completion:evidence_standard

<!-- esoi-base: name=2b78ddbf description=4ea32897 advantages=05fb9334 disadvantages=252bcb8b artifacts=33dcdfa9 solution_id=d15fdf23 -->

**Name:** Evidence Standard

**Description:** Says a goal is met when the outcome is present, declares no coverage gap, was not refused and holds every requirement of the done-standard, by pure functions over the done-evidence code. On the stop question it is the stop-only-when-met alternative: iterate while the last verdict is not met, whatever the cost.

**Advantages:** Free and structural: a set that was not fully processed is never called done by its prose.

**Disadvantages:** It checks structure and named requirements, not whether prose claims are true. As a stop rule it never stops a plateau, an oscillation or a regress, never asks, and ignores what the person stated, policy and the ceilings.

**Artifacts:**
- [hubofhubs/intelligence/critical_thinking/goal_completion/goal_completion.py](goal_completion.py)

**Solution id:** [check-goal-completion](#check-goal-completion) (Check goal completion)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### check-goal-completion:nonempty

<!-- esoi-base: name=51515547 description=fd8d7034 advantages=c49e8b91 disadvantages=88d84a0b artifacts=33dcdfa9 solution_id=d15fdf23 -->

**Name:** Outcome is Not Empty

**Description:** Says a goal is met when the outcome is not empty: what a flow with no completion check implies. On the stop question it is the fixed-iteration-cap baseline: two iterations, whatever the evidence says.

**Advantages:** Free and instant.

**Disadvantages:** Calls any text done, including a refusal or a half-processed set; it is the bound the evidence standard has to beat. As a stop rule it stops converging work at the cap and keeps iterating on a plateau up to it, and never asks.

**Artifacts:**
- [hubofhubs/intelligence/critical_thinking/goal_completion/goal_completion.py](goal_completion.py)

**Solution id:** [check-goal-completion](#check-goal-completion) (Check goal completion)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### check-goal-completion:pragmatic_stop

<!-- esoi-base: name=c7353169 description=ea2908e7 advantages=2529f4d0 disadvantages=d023e73a artifacts=33dcdfa9 solution_id=d15fdf23 -->

**Name:** Pragmatic Stop Rule

**Description:** The evidence standard's verdict, and a stop decision by deterministic code: stop when the check says met or the next milestone is reached; obey what the person stated (one pass, keep going until, stop) and the policy and authority that bound the work; ask when only a person can supply what is missing; stop at a ceiling; otherwise continue only while the last iteration closed a worthwhile share of the remaining gap for its share of the remaining budget, and stop on a plateau, an oscillation or a regress.

**Advantages:** Free and instant; every decision carries its reason and the facts it used; a person's stated limit always outranks the default; the cost of the next step is justified by the cheaper evidence of the last one (the cascading-conditional idea).

**Disadvantages:** Trusts the verdict it is handed: a shallow check that says met on an outcome with a declared gap ends the iteration early. The thresholds (a 5 percent share of the gap, five unasked iterations) are fixed by hand and not fitted to real runs.

**Artifacts:**
- [hubofhubs/intelligence/critical_thinking/goal_completion/goal_completion.py](goal_completion.py)

**Solution id:** [check-goal-completion](#check-goal-completion) (Check goal completion)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### check-goal-completion:independent_review

<!-- esoi-base: name=26dcd61e description=7d08f84a advantages=ad710d7c disadvantages=289bc316 artifacts=33dcdfa9 solution_id=d15fdf23 -->

**Name:** Independent Review, Then the Stop Rule

**Description:** A second pass that reads only the last outcome, never the worker's claim nor the verdict it was handed, re-derives whether the goal is met, and then applies the pragmatic stop rule on that reading. It is an arm and not a stage so that the metric can rank it against the rule that trusts the check.

**Advantages:** A worker's claim of success, or a shallow check, cannot end the iteration early; free and instant; same reasons and facts as the rule.

**Disadvantages:** Its second reading shares the code of the evidence standard, so it is independent of the worker and of the verdict, not of the standard: a requirement the standard cannot see is invisible to both. It needs the outcome in the history, and falls back to the verdict when none is given.

**Artifacts:**
- [hubofhubs/intelligence/critical_thinking/goal_completion/goal_completion.py](goal_completion.py)

**Solution id:** [check-goal-completion](#check-goal-completion) (Check goal completion)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### check-goal-completion:fast_tier_stop

<!-- esoi-base: name=31da27be description=09355cea advantages=8e8e7021 disadvantages=cef17632 artifacts=33dcdfa9 solution_id=d15fdf23 uses_solution_ids=b6c95c58 -->

**Name:** Fast-Tier Model Judgment of the Stop

**Description:** Asks the fast tier, through Model Plumbing, for one of the five decisions on the history, with the rules stated in the prompt, and falls back to the pragmatic rule when the reply is not one of them. Built and marked paid; not measured, because the stop stage has no free way to run a model and a metric run for it is not worth its spend beside two free arms at or near the top.

**Advantages:** Can weigh a history the rule's fields do not capture (the words of what is missing).

**Disadvantages:** Costs a call at each decision, and a model's judgment can drift between calls; not measured, so it cannot be selected.

**Artifacts:**
- [hubofhubs/intelligence/critical_thinking/goal_completion/goal_completion.py](goal_completion.py)

**Solution id:** [check-goal-completion](#check-goal-completion) (Check goal completion)

**Uses solution ids:**
- [send-model-calls-through-one-path](../../../world/SPECS.md#send-model-calls-through-one-path) (Send model calls through one path)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

## Metrics

### Metric for Check goal completion

<!-- esoi-base: purpose=e46a0fbe limitations=13fd8892 cascading_conditionals=d0d53fab formula=1e1f1857 cascading_conditionals_when=2b7ff49e solution_ids=d15fdf23 measuring_solution_ids=bed8ef7b ideal_ids=bd0f7f38 command=c8f4f8fb parent_metric_ids=22b78ed3 -->

**Metric id:** metric-goal-completion · **Measures:** [check-goal-completion](#check-goal-completion)

**Formula:** [(measurement-harness, 0.2), (scripted-check, 0.2), (labelled-answer-check, 0.2), (when-metrics-are-run, 0.2), (resource-metering, 0.2)]

> **Measured by:**
>
> - **measurement-harness** ([measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness))
> - **scripted-check** ([scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check))
> - **labelled-answer-check** ([labelled-answer-check](../../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check))
> - **when-metrics-are-run** ([when-metrics-are-run](../../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run))
> - **resource-metering** ([resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering))

**Purpose:** Two stages in one score (evaluation/goal_completion/build_cases.py). Stage outcome: the coverage cases the done-evidence tests assert, an empty outcome, a refused one, two done-standards with requirements and seven cases of names the request holds (a name no source placed makes a guess, or a question about what it stands for, not met; a placed name, no names, a malformed field and a worker's own unresolved list). Stage stop: neutral scripted iteration histories, each with the right decision (continue, stop_met, stop_good_enough, stop_not_worth_it, ask): met early, real progress each round, plateau, oscillation, regress, near the ceiling, the person asked for one pass or to keep going, a human-only blocker, a policy bound, a milestone already reached, a tiny gain at high cost, a large gain at small cost, a misleading self-claim of success, a shallow check. Critical data: an outcome whose declared dependency (a source the answer depends on) was not consulted is not met whatever its prose says, an outcome the check found not to address the request is not met, and an unread source makes the stop decision continue by naming it (an unreadable one asks); a request that declares nothing is unchanged. Each case's credit is one minus a penalty fixed before any arm was scored: over-iteration (continue where a stop or an ask was right), premature stop (stop where continue was right) and wrong ask each cost a full credit, and the right action with the wrong kind of stop costs half. The headline is the balanced score (mean credit, with the cost and time of [balance.goal_completion]); details give each error as a rate of the cases where it can happen. Cannot see: Structural checks only: whether prose claims are true is Response Quality's job; a model judge for open goals has no arm yet. The stop cases are scripted by the hand that wrote the rule, so they show the rule does what it says and not that its thresholds are right for real work; only a few cases hold a misleading claim or a shallow check, so the reviewer's edge is measured on few cases. No real iteration histories yet. The fast-tier arm is not measured.

**Limitations:** Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:**
- free [sample=full | real=no | gate=competitive | tier=2]
  - **When:** the arm and its rivals were recorded on the same cases

**Solution ids:**
- [check-goal-completion](#check-goal-completion) (Check goal completion)

**Measuring solution ids:**
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)
- [labelled-answer-check](../../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)
- [when-metrics-are-run](../../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)
- [resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)

**Ideal ids:**
- [hideal-every-request-has-a-target](../SPECS.md#hideal-every-request-has-a-target) (Every request has a target)

**Command:** esoi run goal_completion --impl evidence_standard; esoi run goal_completion --impl nonempty; esoi run goal_completion --impl pragmatic_stop; esoi run goal_completion --impl independent_review

**Parent metric ids:**
- [metric-critical-thinking](../../SPECS.md#metric-for-think-critically-about-a-request)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters.
