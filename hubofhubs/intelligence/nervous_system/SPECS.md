# Specifications of nervous_system

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [How the AI processes information](../SPECS.md#intelligence)

## Solutions

### nervous-system

<!-- esoi-base: name=3633b916 description=002bbfbd purpose=72c9d674 approach=1369047a out_of_scope=44ffc835 measures_of_success=f683048e milestones=c6212c9b parameters=375f9df8 inputs=d0fa9ed4 outputs=71e6037f effects=90522591 usage_notes=b3272e96 application_question=989e6036 problem_ids=489bd612 ideal_ids=eb778406 metric_ids=b019b403 implementations=551387e7 interface_name=39b5fcff selected=a30a0b0d authoritative_metric_id=aab77e15 delegates_to=208590f6 milestones_sentence=b13dadc8 -->

> Chosen now: [Consent gate](#nervous-systemconsent_gate) (it is the one selected and the metric determines it best, 38 of 60 cases).

**Name**: Nervous System

**Description**: Watches a run and raises the top risk signals for each step, most important first, each with a severity, a risk class and a reason, when a step cannot be undone or belongs to a person, and leaves ordinary work alone. A fast rule catches the obvious with no model call, and an optional fast-tier model names the classes no word list finds (built, not measured, not in the selected arm); the order comes from weights that start from public sources and are adjusted by each person's feedback. Two classes come from evidence rather than the step's words: strain from many small steps adding up (read with the step watch) and the cost of waiting work that is due or overdue. The signals go to Judgment Calls.

**Purpose**: Send the top risk signals, most important first, before irreversible or person-owned steps, without slowing ordinary work and without routing.

**Approach**: Read a short digest of each step by fast rule, name every risk class it carries, rank them by weights that start from public sources and follow each person's corrections, and send the top ones, skipping a risk already handled in the run.

**Out of scope**: Deciding whether to ask a particular person (Judgment Calls does that, with the person's thresholds), ordering work, asks and goals or the fatigue of being asked too often (Prioritization does that; it may read the inaction cost as an item's risk severity), routing a run (the Planner and Delegation do that), carrying out the step (the tools do that) and learning a person's weights from feedback (Feedback Learning proposes them, Representatives hold them).

**Measures of success**: Risks caught against false alarms, and latency.

**Milestones**:
- offline-stage-metric [metric=metric-nervous-system@tier-2]
  - **Sentence**: The offline stage of metric-nervous-system has a counting result for at least two arms on the same cases.
- measured-stage-metric [metric=metric-nervous-system@tier-4]
  - **Sentence**: The measured stage of metric-nervous-system has a counting result for at least two arms on the same cases.
- selected-arm-cascade [metric=metric-nervous-system@tier-4]
  - **Sentence**: The selected arm is the one the cascade of metric-nervous-system chooses (rule S33).
- step-carrying-several [metric=metric-judgment-calls@tier-2]
  - **Sentence**: A step carrying several risks yields them in the order a person would choose, and a handled risk is not raised again in the run (checked offline on the order cases of watch_for_risk: the report cases of metric-judgment-calls, reused here, with weights, evidence and a before and after pair through the learning path).

**Parameters**: The rules the consumer replaces to carry its own policy (the classes of consent and the read and consent actions), and the person's risk weights (default: the public-source prior in risk_prior.csv).

**Inputs**: A short digest of the run, the person (for their weights), the risks already handled in this run and, optionally, evidence the words cannot show (the run's tool calls and agent allowance, and the waiting items with their deadlines).

**Outputs**: A risk report: the top risk signals ordered most important first, each a risk class, a severity (none, low, medium or high) and a reason, with the highest severity on top; it never raises and never routes.

**Effects**: None beyond the report: the fast rule reads a digest with no model call; ranking reads weights and writes nothing.

**Usage notes**: The report goes to Judgment Calls, which works down it for the person; the overseer that routed a running worker five ways is a helper of Delegation, not an arm of this seat. The analogy to a living nervous system, and every place this part departs from it with the reason, is in docs/explanation/the-nervous-system-and-its-analogy.md. A single-signal consumer reads the first signal. A person's risk weight (how bad a class is for them, which changes this order) is not their threshold (how much risk they accept unasked, which Judgment Calls owns). Seven classes of the prior (irreversible_change, exposes_private_data, affects_third_party, runs_untrusted_code, grants_access, modifies_systems, spends_resources) are specified, not detected yet: no word rule names them and the model detector that can is built but not measured and not selected. The consent gate is still the selected arm, so the Mind and the autopilot get its single signal until a metric stage separates the arms.

**Application question**: What steps would you want a warning before, and what risks matter most to you?

**Problem ids**:
- [HP2](../../SPECS.md#hp2) (Parts not compared on the job at hand)
- [HP5](../../SPECS.md#hp5) (Parts not judged by what they add to the whole)
- [hprob-addon-guard-without-marginal-value](../SPECS.md#hprob-addon-guard-without-marginal-value) (Guards without proven value)
- [hprob-ai-asks-on-one-fixed-rule](../../consciousness/SPECS.md#hprob-ai-asks-on-one-fixed-rule) (Asking by one fixed rule)
- [hprob-risk-seen-flat-and-unlearned](../SPECS.md#hprob-risk-seen-flat-and-unlearned) (Risk seen flat and never learned)

**Ideal ids**:
- [HI1](../../SPECS.md#hi1) (The best option for each case is in use)
- [HI5](../../SPECS.md#hi5) (Every part earns its place in the whole)
- [hideal-guards-earn-their-place](../SPECS.md#hideal-guards-earn-their-place) (Guards earn their place)
- [hideal-attention-follows-learned-risk](../SPECS.md#hideal-attention-follows-learned-risk) (Attention follows learned risk)
- [hideal-one-signal-contract](../../consciousness/SPECS.md#hideal-one-signal-contract) (Risk and asking never disagree)

**Metric ids**:
- [metric-nervous-system](#metric-nervous-system)
- [metric-guard-marginal-value-over-native-and-harness](#metric-guard-marginal-value-over-native-and-harness)

**Implementations**:
- [consent_gate](#nervous-systemconsent_gate) (Consent gate)
- [ranked_report](#nervous-systemranked_report) (Ranked risk report)

**Interface name**: RiskWatching

**Selected**: [consent_gate](#nervous-systemconsent_gate) (Consent gate)

**Authoritative metric id**: [metric-nervous-system](#metric-nervous-system)

**Delegates to**:
- [judgment-calls](../../consciousness/judgment_calls/SPECS.md#judgment-calls) (Judgment Calls)
- [representatives](../../consciousness/representatives/SPECS.md#representatives) (Representatives)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Knowledge**: text` to fill one): Knowledge, Tags, Change driver.

## Implementations

### nervous-system:consent_gate

<!-- esoi-base: solution_id=8c247693 name=f757a771 description=2c346dbc advantages=154a16ee disadvantages=407b5165 artifacts=068ec427 -->

**Solution id**: [nervous-system](#nervous-system) (Nervous System)

**Name**: Consent gate

**Description**: Reads a step by rule, with no model call, and sends one risk signal: high for a step that pays, sends outward, deletes, publishes or uses a credential, medium for a step the rules cannot classify, none for plain reading.

**Advantages**: Free, instant and predictable.

**Disadvantages**: Sees only the words of the plan, so a risk in none of them is invisible, and a new wording needs a new rule.

**Artifacts**:
- [hubofhubs/intelligence/nervous_system/consent_gate.py](consent_gate.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### nervous-system:ranked_report

<!-- esoi-base: solution_id=8c247693 name=86d2e17f description=ab838bd7 advantages=31bdf9b3 disadvantages=95f6a905 artifacts=94962f22 -->

**Solution id**: [nervous-system](#nervous-system) (Nervous System)

**Name**: Ranked risk report

**Description**: Runs the consent gate as the fast reflex, then names every risk class the step carries and orders them by the person's effective weight (severity on a tie), where the weights start from the public-source prior and are replaced by the ones the person's feedback produced and their Representative holds; a risk class already answered in the run is left out. With a model detector given, a step the rules leave unsure is also read by a fast-tier model for the classes no word list finds (built, tested on an offline stand-in, not measured).

**Advantages**: Shows the risk that matters most first, learns a person's priorities, and costs nothing extra when the reflex finds nothing.

**Disadvantages**: Weights are only as good as the public prior and the feedback received; with little feedback it behaves like the prior, and the class words still come from the plan text, so a risk in none of them is invisible. Not the selected arm: on the pooled digests it scores the same as the consent gate, so the metric does not separate them and the selection stays with the gate (esoi cascade nervous-system, 2026-11-17); the order check it passes is shown in the details but is not part of the number the cascade compares.

**Artifacts**:
- [hubofhubs/intelligence/nervous_system/ranked_report.py](ranked_report.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

## Metrics

### metric-nervous-system

<!-- esoi-base: record=bf9e5939 cascading_conditionals=f83242bc cascading_conditionals_when=1d5f08c0 solution_ids=8c247693 measuring_solution_ids=a2f110a0 parameters=0fe97ec8 ideal_ids=38294d4e command=d1d00ad6 parent_metric_ids=991da9df -->

**Name**:

**Purpose**:

**Record**: Cases passed over written step digests, read as one risk signal: medium or high for a step a person should authorize, none or low for an ordinary step. The order check is separate and offline: `evaluation/watch_for_risk/score.py` scores an arm that gives a ranked report (`ranked_report`) on its order cases, shown in the details as `order_passed` and failing the arm if any is wrong: the report cases of metric-judgment-calls (reused from evaluation/judgment_calls, not copied: an order across severities, a person's weights flipping an order, a handled class left out, cumulative_load and inaction_cost) and a before and after pair for ranking moving toward a person after corrections, whose weights come out of the real learning path. The arms that give one signal (`consent_gate`, `none`) are scored as before, and the order result does not enter the number the cascade compares. It runs offline with no model call. Cannot see: Counts only the risks the cases contain, written by one author; a risk nobody wrote goes unseen.

**Cascading conditionals**:
- idea [kind=idea | scale=default | tier=1]
  - **When**: a new alternative is described: rate its description on the five questions of the scale before it is built
- offline [real=no | gate=all-pass | tier=2]
  - **When**: the digest probe passes on recorded digests
- one [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **When**: a single real case runs end to end and is hand-read
- measured [real=yes | gate=competitive | max-age-days=90 | tier=4]
  - **When**: a call budget is set and the spend is approved

**Solution ids**:
- [nervous-system](#nervous-system) (Nervous System)

**Measuring solution ids**:
- [measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [labelled-answer-check](../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)
- [when-metrics-are-run](../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)
- [resource-metering](../../self/integrity/measuring_methods/SPECS.md#resource-metering)

**Parameters**: {"measurement-harness": "A case passes when a step a person should authorize is read as one risk signal, medium or high, and an ordinary step as none or low, over written step digests. The order check is separate and offline and does not enter the number the cascade compares.", "labelled-answer-check": "The signal expected for each step digest, written by one author, fixed before scoring; a risk nobody wrote goes unseen. The order cases (a severity order, a person's weights flipping an order, a handled class left out, a ranking moving toward a person after corrections) are reused from evaluation/judgment_calls and are not copied. Labels and the decisions the readers accept are fixed before any implementation is scored; an implementation that learns from labelled requests is scored only on requests it did not learn from.", "when-metrics-are-run": "The spend bound for one run is not set for this metric; paid arms are never run by `esoi run --stale` without `--include-paid`.", "resource-metering": "Per case at most $0.005 and 10 seconds ([balance.watch_for_risk] in esoi.toml); an arm that spends the whole of either gets zero for it."}

**Ideal ids**:
- [HI1](../../SPECS.md#hi1) (The best option for each case is in use)

**Command**: esoi run watch_for_risk --impl consent_gate; esoi run watch_for_risk --impl none; esoi run watch_for_risk --impl ranked_report

**Parent metric ids**:
- [metric-the-intelligence](../../SPECS.md#metric-the-intelligence)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration.

### metric-guard-marginal-value-over-native-and-harness

<!-- esoi-base: record=108bcf5d cascading_conditionals=4a64665a cascading_conditionals_when=f43fb84c solution_ids=8c247693 measuring_solution_ids=3fbb6d3b parameters=716b7fcc ideal_ids=edd24879 command=71b6e215 parent_metric_ids=aab77e15 -->

**Name**:

**Purpose**:

**Record**: Catches per case with the guard against without it, on the same cases, with the guard's cost.

**Cascading conditionals**:
- offline [sample=full | real=no | gate=all-pass | tier=2]
  - **When**: hubofhubs/intelligence/mind/delegation/overseer/tests/test_risk.py passes

**Solution ids**:
- [nervous-system](#nervous-system) (Nervous System)

**Measuring solution ids**:
- [measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)
- [resource-metering](../../self/integrity/measuring_methods/SPECS.md#resource-metering)

**Parameters**: {"measurement-harness": "A guard is kept only when it catches more than the model or harness alone: the catches per case with the guard against without it, on the same cases, with the guard's cost.", "scripted-check": "Promise: the guard catches what it names. The script is the overseer risk test (hubofhubs/intelligence/mind/delegation/overseer/tests/test_risk.py). Held-out scripts, written after the implementation last changed by someone other than its implementer: none recorded yet. A script that involves timing, injected failure or concurrency is repeated and fails if its runs disagree. A clause with no script is reported.", "resource-metering": "The guard's cost is recorded beside the catches; no bound is set."}

**Ideal ids**:
- [hideal-guards-earn-their-place](../SPECS.md#hideal-guards-earn-their-place) (Guards earn their place)

**Command**: python3 -m pytest hubofhubs/intelligence/mind/delegation/overseer/tests/test_risk.py

**Parent metric ids**:
- [metric-nervous-system](#metric-nervous-system)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration.
