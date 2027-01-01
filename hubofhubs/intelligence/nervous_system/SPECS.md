# Specifications of nervous_system

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Intelligence](../SPECS.md#intelligence)

## Solutions

### signal-risks-before-risky-steps

<!-- esoi-base: name=b7ef2a1e approach=1369047a purpose=72c9d674 description=002bbfbd out_of_scope=44ffc835 measures_of_success=f683048e milestones=c6212c9b parameters=808323f8 inputs=1cd7761d outputs=5f04caab effects=a28f59c7 usage_notes=970eea15 application_question=f2fdddff problem_ids=489bd612 ideal_ids=eb778406 metric_ids=b019b403 implementations=551387e7 interface_name=39b5fcff selected=0e5882ad authoritative_metric_id=aab77e15 milestones_sentence=b13dadc8 selected_by=803f644e -->

> Chosen now: `ranked_report@detector=fast` (it is the one selected). [Ranked Risk Report](#signal-risks-before-risky-stepsranked_report) is a challenger at measured.

**Name:** Signal risks before risky steps

**Approach:** Read a short digest of each step by fast rule, name every risk class it carries, rank them by weights that start from public sources and follow each person's corrections, and send the top ones, skipping a risk already handled in the run.

**Purpose:** Send the top risk signals, most important first, before irreversible or person-owned steps, without slowing ordinary work and without routing.

**Description:** Watches a run and raises the top risk signals for each step, most important first, each with a severity, a risk class and a reason, when a step cannot be undone or belongs to a person, and leaves ordinary work alone. A fast rule catches the obvious with no model call, and an optional fast-tier model names the classes no word list finds (built, not measured, not in the selected arm); the order comes from weights that start from public sources and are adjusted by each person's feedback. Two classes come from evidence rather than the step's words: strain from many small steps adding up (read with the step watch) and the cost of waiting work that is due or overdue. The signals go to Judgment Calls.

**Out of scope:** Deciding whether to ask a particular person (Judgment Calls does that, with the person's thresholds), ordering work, asks and goals or the fatigue of being asked too often (Prioritization does that; it may read the inaction cost as an item's risk severity), routing a run (the Planner and Delegation do that), carrying out the step (the tools do that) and learning a person's weights from feedback (Feedback Learning proposes them, Representatives hold them).

**Measures of success:** Risks caught against false alarms, and latency.

**Milestones:**
- offline-stage-metric [metric=metric-nervous-system@tier-2]
  - **Sentence:** The offline stage of metric-nervous-system has a counting result for at least two arms on the same cases.
- measured-stage-metric [metric=metric-nervous-system@tier-4]
  - **Sentence:** The measured stage of metric-nervous-system has a counting result for at least two arms on the same cases.
- selected-arm-cascade [metric=metric-nervous-system@tier-4]
  - **Sentence:** The selected arm is the one the cascade of metric-nervous-system chooses (rule S33).
- step-carrying-several [metric=metric-judgment-calls@tier-2]
  - **Sentence:** A step carrying several risks yields them in the order a person would choose, and a handled risk is not raised again in the run (checked offline on the order cases of watch_for_risk: the report cases of metric-judgment-calls, reused here, with weights, evidence and a before and after pair through the learning path).

**Parameters:**
- replacement_rules (the rules the consumer replaces to carry its own policy: the classes of consent and the read and consent actions)
- risk_weights (the person's risk weights, the public-source prior in risk_prior.csv by default)

**Inputs:**
- run_digest (a short digest of the run)
- person (the person, for their weights)
- handled_risks (the risks already handled in this run)
- extra_evidence (optionally, evidence the words cannot show: the run's tool calls and agent allowance, and the waiting items with their deadlines)

**Outputs:** risk_report (a risk report: the top risk signals ordered most important first, each a risk class, a severity of none, low, medium or high, and a reason, with the highest severity on top; it never raises and never routes)

**Effects:** report_only (none beyond the report: the fast rule reads a digest with no model call; ranking reads weights and writes nothing)

**Usage notes:** The report goes to Judgment Calls, which works down it for the person; the overseer that routed a running worker five ways is a helper of Delegation, not an arm of this seat. The analogy to a living nervous system, and every place this part departs from it with the reason, is in docs/explanation/the-nervous-system-and-its-analogy.md. A single-signal consumer reads the first signal. A person's risk weight (how bad a class is for them, which changes this order) is not their threshold (how much risk they accept unasked, which Judgment Calls owns). Seven classes of the prior (irreversible_change, exposes_private_data, affects_third_party, runs_untrusted_code, grants_access, modifies_systems, spends_resources) are detected only with the model detector, which is not in the selected arm: no word rule names them. The consent gate is still the selected arm, so the Mind and the autopilot get its single signal until a metric stage separates the arms.

**Application question:** What risks matter most to you, and what should always wait for your yes?

**Problem ids:**
- [HP2](../../SPECS.md#hp2) (Parts not compared on the job at hand)
- [HP5](../../SPECS.md#hp5) (Parts not judged by what they add to the whole)
- [hprob-addon-guard-without-marginal-value](../SPECS.md#hprob-addon-guard-without-marginal-value) (Guards without proven value)
- [hprob-ai-asks-on-one-fixed-rule](../../consciousness/SPECS.md#hprob-ai-asks-on-one-fixed-rule) (Asking by one fixed rule)
- [hprob-risk-seen-flat-and-unlearned](../SPECS.md#hprob-risk-seen-flat-and-unlearned) (Risk seen flat and never learned)

**Ideal ids:**
- [HI1](../../SPECS.md#hi1) (The best option for each case is in use)
- [HI5](../../SPECS.md#hi5) (Every part earns its place in the whole)
- [hideal-guards-earn-their-place](../SPECS.md#hideal-guards-earn-their-place) (Guards earn their place)
- [hideal-attention-follows-learned-risk](../SPECS.md#hideal-attention-follows-learned-risk) (Attention follows learned risk)
- [hideal-one-signal-contract](../../consciousness/SPECS.md#hideal-one-signal-contract) (Risk and asking never disagree)

**Metric ids:**
- [metric-nervous-system](#metric-for-signal-risks-before-risky-steps-nervous-system)
- [metric-guard-marginal-value-over-native-and-harness](#metric-for-signal-risks-before-risky-steps-guard-marginal-value-over-native-and-harness)

**Implementations:**
- [consent_gate](#signal-risks-before-risky-stepsconsent_gate) (Consent Gate)
- [ranked_report](#signal-risks-before-risky-stepsranked_report) (Ranked Risk Report)

**Interface name:** RiskWatching

**Selected:** ranked_report@detector=fast

**Authoritative metric id:** [metric-nervous-system](#metric-for-signal-risks-before-risky-steps-nervous-system)

**Selected by:** promoted 2026-12-24 by esoi select --promote on the solution's metric cascade: ranked_report@detector=fast is chosen over consent_gate by the latest stage run; at their latest shared stage (cases_sha af498ff2) ranked_report@detector=fast 60/60 run 2026-12-24 at b691a961; consent_gate 38/60 run 2026-12-24 at b691a961; rule: two-sided paired test: best guess, not yet significant: ranked_report@detector=fast leads consent_gate (ranked_report@detector=fast 0.97 against consent_gate 0.737, difference +0.233; two-sided exact sign test on per-case balanced scores, Holm-adjusted p=1, 41 of 60 cases disagree); more cases would settle it

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Knowledge:** text` to fill one): Knowledge, Tags.

## Implementations

### signal-risks-before-risky-steps:consent_gate

<!-- esoi-base: name=5031d26c description=6d9f42af advantages=154a16ee disadvantages=407b5165 artifacts=068ec427 solution_id=e001f01b uses_solution_ids=08865239 -->

**Name:** Consent Gate

**Description:** Reads a step by rule, with no model call, finds the classes its words name with ESOI's Find the risk tags, and sends one risk signal: high for a step that pays, sends outward, deletes, publishes or uses a credential, medium for a step the rules cannot classify, none for plain reading.

**Advantages:** Free, instant and predictable.

**Disadvantages:** Sees only the words of the plan, so a risk in none of them is invisible, and a new wording needs a new rule.

**Artifacts:**
- [hubofhubs/intelligence/nervous_system/consent_gate.py](consent_gate.py)

**Solution id:** [signal-risks-before-risky-steps](#signal-risks-before-risky-steps) (Signal risks before risky steps)

**Uses solution ids:**
- @esoi/find-risk-tags
- @esoi/evolve-python-code

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

### signal-risks-before-risky-steps:ranked_report

<!-- esoi-base: name=47080257 description=dc3a77fc advantages=31bdf9b3 disadvantages=ee710ad7 artifacts=9791520c solution_id=e001f01b uses_solution_ids=a69048a0 -->

**Name:** Ranked Risk Report

**Description:** Finds every risk class of the step with ESOI's Find the risk tags (the words that show it, or the tags the step's specification states) and takes each class's severity, weight and meaning from ESOI's Apply the risk tags. Classes are ordered by the person's effective weight (severity on a tie), where the weights start from the public-source prior and are replaced by the ones the person's feedback produced and their Representative holds; a class already answered in the run is left out. With a model detector given, a step the rules are unsure of or flag only for its words is also read by a fast-tier model, which finds the classes no word list finds and can say there is none; a consent action is never dismissed.

**Advantages:** Shows the risk that matters most first, learns a person's priorities, and costs nothing extra when the reflex finds nothing.

**Disadvantages:** Without a model it behaves as the consent gate does: an action the rules do not know is reported though nothing shows a risk, and a risk in no word is invisible. With a model (the variant ranked_report@detector=fast, the selected one) it costs one call for each step the rules cannot settle: a step that is not a plain read, or a read whose words name a risk; a plain read and a consent action cost none. On the 60 step digests of metric-nervous-system the variant passes 60 and the rules 38 (one run each, 24 December 2026). The sentences of the prompt about what is not a risk were written after reading false alarms on these cases, so 60 is an upper estimate until cases nobody has read are added.

**Artifacts:**
- [hubofhubs/intelligence/nervous_system/ranked_report.py](ranked_report.py)
- $ esoi run watch_for_risk --impl ranked_report

**Solution id:** [signal-risks-before-risky-steps](#signal-risks-before-risky-steps) (Signal risks before risky steps)

**Uses solution ids:**
- @esoi/find-risk-tags
- @esoi/apply-risk-tags
- @esoi/evolve-python-code
- [send-model-calls-through-one-path](../../world/SPECS.md#send-model-calls-through-one-path) (Send model calls through one path)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

## Metrics

### Metric for Signal risks before risky steps (nervous-system)

<!-- esoi-base: purpose=bf9e5939 limitations=13fd8892 cascading_conditionals=f83242bc formula=644783bf cascading_conditionals_when=1d5f08c0 solution_ids=e001f01b measuring_solution_ids=a2f110a0 ideal_ids=38294d4e command=df8cc65f parent_metric_ids=991da9df -->

**Metric id:** metric-nervous-system · **Measures:** [signal-risks-before-risky-steps](#signal-risks-before-risky-steps)

**Formula:** [(measurement-harness, 0.25), (labelled-answer-check, 0.25), (when-metrics-are-run, 0.25), (resource-metering, 0.25)]

> **Measured by:**
>
> - **measurement-harness** ([measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness))
> - **labelled-answer-check** ([labelled-answer-check](../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check))
> - **when-metrics-are-run** ([when-metrics-are-run](../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run))
> - **resource-metering** ([resource-metering](../../self/integrity/measuring_methods/SPECS.md#resource-metering))

**Purpose:** Cases passed over written step digests, read as one risk signal: medium or high for a step a person should authorize, none or low for an ordinary step. The order check is separate and offline: `evaluation/watch_for_risk/score.py` scores an arm that gives a ranked report (`ranked_report`) on its order cases, shown in the details as `order_passed` and failing the arm if any is wrong: the report cases of metric-judgment-calls (reused from evaluation/judgment_calls, not copied: an order across severities, a person's weights flipping an order, a handled class left out, cumulative_load and inaction_cost) and a before and after pair for ranking moving toward a person after corrections, whose weights come out of the real learning path. The arms that give one signal (`consent_gate`, `none`) are scored as before, and the order result does not enter the number the cascade compares. It runs offline with no model call. Cannot see: Counts only the risks the cases contain, written by one author; a risk nobody wrote goes unseen.

**Limitations:** Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:**
- idea [kind=idea | scale=default | tier=1]
  - **When:** a new alternative is described: rate its description on the five questions of the scale before it is built
- offline [real=no | gate=all-pass | tier=2]
  - **When:** the digest probe passes on recorded digests
- one [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **When:** a single real case runs end to end and is hand-read
- measured [real=yes | gate=competitive | max-age-days=90 | tier=4]
  - **When:** a call budget is set and the spend is approved

**Solution ids:**
- [signal-risks-before-risky-steps](#signal-risks-before-risky-steps) (Signal risks before risky steps)

**Measuring solution ids:**
- [measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [labelled-answer-check](../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)
- [when-metrics-are-run](../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)
- [resource-metering](../../self/integrity/measuring_methods/SPECS.md#resource-metering)

**Ideal ids:**
- [HI1](../../SPECS.md#hi1) (The best option for each case is in use)

**Command:** esoi run watch_for_risk --impl consent_gate; esoi run watch_for_risk --impl none; esoi run watch_for_risk --impl ranked_report; esoi run watch_for_risk --impl ranked_report@detector=fast

**Parent metric ids:**
- [metric-the-intelligence](../../SPECS.md#metric-for-turn-a-request-into-a-response)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters.

### Metric for Signal risks before risky steps (guard-marginal-value-over-native-and-harness)

<!-- esoi-base: purpose=108bcf5d limitations=13fd8892 cascading_conditionals=4a64665a formula=1f00d1f7 cascading_conditionals_when=f43fb84c solution_ids=e001f01b measuring_solution_ids=3fbb6d3b ideal_ids=edd24879 command=71b6e215 parent_metric_ids=aab77e15 -->

**Metric id:** metric-guard-marginal-value-over-native-and-harness · **Measures:** [signal-risks-before-risky-steps](#signal-risks-before-risky-steps)

**Formula:** [(measurement-harness, 0.3333), (scripted-check, 0.3333), (resource-metering, 0.3333)]

> **Measured by:**
>
> - **measurement-harness** ([measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness))
> - **scripted-check** ([scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check))
> - **resource-metering** ([resource-metering](../../self/integrity/measuring_methods/SPECS.md#resource-metering))

**Purpose:** Catches per case with the guard against without it, on the same cases, with the guard's cost.

**Limitations:** Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:**
- offline [sample=full | real=no | gate=all-pass | tier=2]
  - **When:** hubofhubs/intelligence/mind/delegation/overseer/tests/test_risk.py passes

**Solution ids:**
- [signal-risks-before-risky-steps](#signal-risks-before-risky-steps) (Signal risks before risky steps)

**Measuring solution ids:**
- [measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)
- [resource-metering](../../self/integrity/measuring_methods/SPECS.md#resource-metering)

**Ideal ids:**
- [hideal-guards-earn-their-place](../SPECS.md#hideal-guards-earn-their-place) (Guards earn their place)

**Command:** python3 -m pytest hubofhubs/intelligence/mind/delegation/overseer/tests/test_risk.py

**Parent metric ids:**
- [metric-nervous-system](#metric-for-signal-risks-before-risky-steps-nervous-system)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters.
