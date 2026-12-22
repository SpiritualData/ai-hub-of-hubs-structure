# Check goal completion

**Purpose:** Check that the goal was met, and that unasked iteration stops when it should.

Breadcrumb: [Top](../../../../esoi/README.md) > [Intelligence](../../README.md) > [Critical Thinking](../README.md) > Check goal completion

Part of [Critical Thinking](../README.md)

## [Check goal completion](README.md) ([`check-goal-completion`](SPECS.md#check-goal-completion))

**Approach:** Compare the outcome of a goal with its done-standard, reading the outcome's own structured facts (its coverage, its errors, its refusals) before any prose, and say met or not with a reason; given the history of the iterations so far, say continue, stop (met), stop (good enough, with what is left), stop (not worth it) or ask, so that the hub iterates only while the expected gain toward the next milestone is worth its cost and always within what the person stated and the policy that bounds it.

**Application question:** What goal are you working toward, and what must the outcome show for it to count as met?

**Out of scope:** Judging how good the response is (Response Quality does that) and making the change (the tools do that).

- **Problems:**
  - **[Goal not turned into a metric](../SPECS.md#hprob-goal-not-turned-into-a-metric):** Most requests are answered without a stated target, so it is hard to say whether the goal was met or whether a second try was better.
- **Ideals:**
  - **[Every request has a target](../SPECS.md#hideal-every-request-has-a-target):** For every request and sub-goal, the AI and the person can tell whether the goal was met and how close it came, in terms that roll up to the objective it serves.
- **Uses:** [Send model calls through one path](../../../world/SPECS.md#send-model-calls-through-one-path)
- **Used by:** [Think critically about a request](../../SPECS.md#think-critically-about-a-request)
- **Entry call:** `hubofhubs.run("check-goal-completion", ...)`
- **Selected implementation:** **[Independent Review, Then the Stop Rule](SPECS.md#check-goal-completionindependent_review):** A second pass that reads only the last outcome, never the worker's claim nor the verdict it was handed, re-derives whether the goal is met, and then applies the pragmatic stop rule on that reading. It is an arm and not a stage so that the metric can rank it against the rule that trusts the check.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-check-goal-completion):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.2), (scripted-check, 0.2), (labelled-answer-check, 0.2), (when-metrics-are-run, 0.2), (resource-metering, 0.2)]
  - **Measured by:**
    - **[measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[labelled-answer-check](../../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)**
    - **[when-metrics-are-run](../../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)**
    - **[resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)**
- Implemented by: [`hubofhubs/intelligence/__init__.py`](../../__init__.py), [`hubofhubs/intelligence/critical_thinking/__init__.py`](../__init__.py), [`hubofhubs/intelligence/critical_thinking/approach_choice/__init__.py`](../approach_choice/__init__.py), [`hubofhubs/intelligence/critical_thinking/approach_choice/design_choice_scale.csv`](../approach_choice/design_choice_scale.csv), [`hubofhubs/intelligence/critical_thinking/approach_choice/forecast_choice.py`](../approach_choice/forecast_choice.py), [`hubofhubs/intelligence/critical_thinking/approach_choice/interface.py`](../approach_choice/interface.py), [`hubofhubs/intelligence/critical_thinking/approach_choice/tests/test_forecast_choice.py`](../approach_choice/tests/test_forecast_choice.py), [`hubofhubs/intelligence/critical_thinking/context_sufficiency/__init__.py`](../context_sufficiency/__init__.py) and 370 more

### Top implementations of Check goal completion

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Independent Review, Then the Stop Rule (`independent_review`) | score 1.00 (92 of 92 cases) | free | selected |
| 2 | Pragmatic Stop Rule (`pragmatic_stop`) | score 0.98 (90 of 92 cases) | free |  |
| 3 | Evidence Standard (`evidence_standard`) | score 0.71 (54 of 92 cases) | free |  |

1 more compared; the full list is in the results log.

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-check-goal-completion)**. Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Evidence Standard](SPECS.md#check-goal-completionevidence_standard)** | `check-goal-completion:evidence_standard` | Says a goal is met when the outcome is present, declares no coverage gap, was not refused and holds every requirement of the done-standard, by pure functions over the done-evidence code. On the stop question it is the stop-only-when-met alternative: iterate while the last verdict is not met, whatever the cost. | [`goal_completion.py`](goal_completion.py) |  | none |
| **[Outcome is Not Empty](SPECS.md#check-goal-completionnonempty)** | `check-goal-completion:nonempty` | Says a goal is met when the outcome is not empty: what a flow with no completion check implies. On the stop question it is the fixed-iteration-cap baseline: two iterations, whatever the evidence says. | [`goal_completion.py`](goal_completion.py) |  | none |
| **[Pragmatic Stop Rule](SPECS.md#check-goal-completionpragmatic_stop)** | `check-goal-completion:pragmatic_stop` | The evidence standard's verdict, and a stop decision by deterministic code: stop when the check says met or the next milestone is reached; obey what the person stated (one pass, keep going until, stop) and the policy and authority that bound the work; ask when only a person can supply what is missing; stop at a ceiling; otherwise continue only while the last iteration closed a worthwhile share of the remaining gap for its share of the remaining budget, and stop on a plateau, an oscillation or a regress. | [`goal_completion.py`](goal_completion.py) |  | none |
| **[Independent Review, Then the Stop Rule](SPECS.md#check-goal-completionindependent_review)** | `check-goal-completion:independent_review` | A second pass that reads only the last outcome, never the worker's claim nor the verdict it was handed, re-derives whether the goal is met, and then applies the pragmatic stop rule on that reading. It is an arm and not a stage so that the metric can rank it against the rule that trusts the check. | [`goal_completion.py`](goal_completion.py) | selected | none |
| **[Fast-Tier Model Judgment of the Stop](SPECS.md#check-goal-completionfast_tier_stop)** | `check-goal-completion:fast_tier_stop` | Asks the fast tier, through Model Plumbing, for one of the five decisions on the history, with the rules stated in the prompt, and falls back to the pragmatic rule when the reply is not one of them. Built and marked paid; not measured, because the stop stage has no free way to run a model and a metric run for it is not worth its spend beside two free arms at or near the top. | [`goal_completion.py`](goal_completion.py) |  | [Send model calls through one path](../../../world/SPECS.md#send-model-calls-through-one-path) |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-check-goal-completion):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use. (leader `independent_review`, 92 of 92 cases)

## Where to go next

- Up: [hubofhubs](../../../README.md)
- Intent: [Critical Thinking](../README.md)
- Repository: [top README](../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
