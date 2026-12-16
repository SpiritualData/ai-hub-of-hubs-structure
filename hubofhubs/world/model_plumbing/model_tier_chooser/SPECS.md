# Specifications of model_tier_chooser

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Asking a model through one measured path](../SPECS.md#model_plumbing)

## Solutions

### model-tier-chooser

<!-- esoi-base: name=1d9fc529 description=9496718e purpose=4ca0fd70 approach=612181c7 out_of_scope=4ed44d04 measures_of_success=c99d374e milestones=8ed74de0 parameters=20742826 inputs=7fa43958 outputs=38f1deee effects=903ea500 usage_notes=7894080d application_question=6835f080 problem_ids=034c6c9e ideal_ids=2219d7ab metric_ids=70a828bf implementations=c26c4a70 interface_name=fb1a486b selected=c26c4a70 authoritative_metric_id=7b948126 delegates_to=9f13165c milestones_sentence=32657b1a -->

> Chosen now: [Tier metric selector](#model-tier-choosertier_selector) (it is the one selected and the metric determines it best, 36 of 36 cases).

**Name**: Model Tier Chooser

**Description**: Picks, for each of the four model tiers (fast, balanced, quality, best), the provider, model and reasoning effort that is the cheapest and fastest of the arms at least as good as the tier's held default on public evaluations (capability only for best); which tier each call role uses is decided by the role-tier metric (role_tiers.csv over role_tier_metrics.csv): for a per-call role the lowest tier unless the next tier up shows a significant gain on the public evaluations that speak to the role's kind of call, with the owner's hard constraints applied after (connected system operations stays on quality by a stated constraint: a wrong operation on a connected system can have a significant downstream effect and no measurement of the tiers on such operations exists); for every deep-run role (deep-work sessions, the main session, sub-agents, the resumed turn after the check, and file editing, which is judged on its own recorded component instead of the deep-work cases, only on a run within 90 days under the model the tier names that day) the cheapest tier whose recorded pass rate on the deep-work cases meets the sufficiency bar, raised only by the person (the current request, then standing guidance on model tiers) or, for one failed task, by the planner one rung with a recorded reason.

**Purpose**: Pick, for each model tier, the model that best fits what the tier is for, by that tier's own metric.

**Approach**: Keep arms with current public numbers, a list price and a published speed that reach the tier's anchored minimums (the held default's scores less a tolerance; tier_metrics.csv over registry/tier_public_scores.csv and tier_prices.csv), then score cost and speed with a small capability bonus; a missing number means not eligible; an arm at an effort the caller does not apply is not eligible; best uses capability alone.

**Out of scope**: Calling the model (the Vendor Model Caller does that) and the wording of the question (each part does that).

**Measures of success**: The chosen model per tier is the top of that tier's public metric, with its score breakdown, runner-up and evidence mark (direct or proxy). Every per-call row of the role-tier table names the public evaluations, the two tiers' scores, the gap against the threshold, the date and whether the evidence is direct or proxy; every deep-run row names the recorded pass rates and the bar; none says unmeasured. A deep run's tier choice comes with its source (current request, standing guidance, default, escalation) and, for an escalation or a sub-agent ask, the reason recorded with the run (tier_reason).

**Milestones**:
- offline-stage-metric [metric=metric-model-tier-chooser@tier-2]
  - **Sentence**: The offline stage of metric-model-tier-chooser has a counting result for the arm.

**Parameters**: The quality bars each tier must clear (the defaults when none are given), the role to choose for (every tier when none is given) and today's date.

**Inputs**: The providers the person has accounts with and the credits left with each; for the selection, the measured results of each tier's candidates, the price list and optional defaults.

**Outputs**: A mapping from each tier to the chosen provider, model and effort, with the reason, the stage, the evidence mark and the score breakdown.

**Effects**: None.

**Usage notes**: The default arm needs nothing from the consumer.

**Application question**: What model accounts and credits do you have, and how good must each tier of work be?

**Problem ids**:
- [HP2](../../../SPECS.md#hp2) (Parts not compared on the job at hand)
- [HP4](../../../SPECS.md#hp4) (Wired to one hub)
- [hprob-harness-dear-and-slow-on-the-subscription](../../SPECS.md#hprob-harness-dear-and-slow-on-the-subscription) (Agent harness costly and slow on a subscription)
- [hprob-every-part-picks-its-own-model](../SPECS.md#hprob-every-part-picks-its-own-model) (Every part picks its own model)

**Ideal ids**:
- [HI1](../../../SPECS.md#hi1) (The best option for each case is in use)
- [HI4](../../../SPECS.md#hi4) (Swappable parts)
- [hideal-cheap-fast-harness-with-ideal-context](../../../SPECS.md#hideal-cheap-fast-harness-with-ideal-context) (Agent work at the lowest cost that does it well)

**Metric ids**:
- [metric-model-tier-chooser](#metric-model-tier-chooser)
- [metric-tier-fast](#metric-tier-fast)
- [metric-tier-balanced](#metric-tier-balanced)
- [metric-tier-quality](#metric-tier-quality)
- [metric-tier-best](#metric-tier-best)
- [metric-role-tier](#metric-role-tier)
- [metric-tier-passing-work-per-cost](#metric-tier-passing-work-per-cost)
- [metric-model-quality](#metric-model-quality)
- [metric-vendor-answers](#metric-vendor-answers)
- [metric-fast-roles-pool](#metric-fast-roles-pool)

**Implementations**:
- [tier_selector](#model-tier-choosertier_selector) (Tier metric selector)

**Interface name**: TierSelection

**Selected**: [tier_selector](#model-tier-choosertier_selector) (Tier metric selector)

**Authoritative metric id**: [metric-model-tier-chooser](#metric-model-tier-chooser)

**Delegates to**:
- [vendor-model-caller](../vendor_model_caller/SPECS.md#vendor-model-caller) (Vendor Model Caller)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Knowledge**: text` to fill one): Knowledge, Tags, Change driver.

## Implementations

### model-tier-chooser:tier_selector

<!-- esoi-base: solution_id=1c19c9d0 name=7de02ba4 description=64dcf251 advantages=a6714a2c disadvantages=18bfc26e artifacts=e584deb5 -->

**Solution id**: [model-tier-chooser](#model-tier-chooser) (Model Tier Chooser)

**Name**: Tier metric selector

**Description**: Keeps the arms at least as good as the tier's held default on public evaluations (anchored minimums) and picks the cheapest and fastest of them by list price and published speed (public_metric.py); passing work per dollar on shared cases stays available as select and pick over measured arms. Role_tiers.py computes the tier of each per-call role from the same public rows (the lowest tier unless the next tier up shows a significant gain on the evaluations of the role's kind) and applies the owner's hard constraints after; a deep-run role takes the cheapest tier whose recorded pass rate on the deep-work cases (for file editing, on its own component, own_pass_rates) meets the sufficiency bar (sufficient_tier), and choose_tier, escalate and sub_agent_choice resolve a person's tier (current request, then standing guidance through the StandingTierGuidance port), a one-rung per-task escalation with a recorded reason, and a sub-agent's own default.

**Advantages**: Free, offline and deterministic, with the weights, their reasons, the public numbers and their dates in data files.

**Disadvantages**: Only as good as the public numbers (one aggregator supplies every scored number) and the owner's minimums and weights; a leaderboard revision moves the ranking until the rows are refreshed.

**Artifacts**:
- [hubofhubs/world/model_plumbing/model_tier_chooser/tiers.py](tiers.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

## Metrics

### metric-model-tier-chooser

<!-- esoi-base: record=4b0903f3 cascading_conditionals=7b435ca3 cascading_conditionals_when=131027c0 solution_ids=1c19c9d0 measuring_solution_ids=9ad0d4e9 parameters=7f1f7299 ideal_ids=0af7042a command=cc705358 parent_metric_ids=10771f41 -->

**Name**:

**Purpose**:

**Record**: Per tier: the arms' public evaluation rows (tier_public_scores.csv), list prices (tier_prices.csv), the tier's minimums and weights (tier_metrics.csv), the score breakdown, and which arm the chooser picks and why. The hub's own measurements do not decide the model of a tier: which tier a call role uses is decided by the role-tier metric (metric-role-tier) over the same public rows, and passing work per cost (metric-tier-passing-work-per-cost) stays as the function select over measured arms. Cannot see: A changed price, a new model or a leaderboard revision moves the ranking unseen until the rows are refreshed (45 days); the anchors are the held defaults, so a tier moves up only by a recorded change to its anchor; the public evaluations are an aggregator's, not the hub's own tasks.

**Cascading conditionals**:
- idea [kind=idea | scale=default | tier=1]
  - **When**: a new alternative is described: rate its description on the five questions of the scale before it is built
- offline [real=no | gate=all-pass | tier=2]
  - **When**: the registry and tier-selection tests pass
- one [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **When**: a single real case runs end to end and is hand-read
- staged [sample=sample | real=yes | gate=competitive | max-age-days=90 | tier=4]
  - **When**: the tier default is being challenged and the spend is approved

**Solution ids**:
- [model-tier-chooser](#model-tier-chooser) (Model Tier Chooser)

**Measuring solution ids**:
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [public-evidence](../../../self/integrity/measuring_methods/SPECS.md#public-evidence)

**Parameters**: {"measurement-harness": "Draft composite of the four tier metrics. The default for each of the four tiers (fast, balanced, quality, best) is the cheapest and fastest arm that is at least as good as the tier's held default on public evaluations; best is capability only. The chooser's pick and the reason are recorded per tier, with the score breakdown.", "public-evidence": "Per tier: the arms' public evaluation rows (tier_public_scores.csv), list prices (tier_prices.csv), the tier's minimums and weights (tier_metrics.csv). A public result enters only when it measures the same kind of work with the same scoring, states its test was kept out of training, and was not published by the candidate's maker. A source's weight is the lower end of the 95 percent interval of the share of candidate pairs it ranked the same way as our cases (zero until there are such pairs). The hub's own measurements do not decide the model of a tier; the role-tier metric decides which tier a call role uses."}

**Ideal ids**:
- [HI1](../../../SPECS.md#hi1) (The best option for each case is in use)
- [HI4](../../../SPECS.md#hi4) (Swappable parts)

**Command**: esoi run reason_and_answer --impl tier_selector

**Parent metric ids**:
- [metric-model-plumbing](../../SPECS.md#metric-model-plumbing)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration.

### metric-tier-passing-work-per-cost

<!-- esoi-base: record=ba0c63b9 cascading_conditionals=f83242bc cascading_conditionals_when=4c848bbd solution_ids=1c19c9d0 measuring_solution_ids=1e0d122d parameters=ecd976ac ideal_ids=0af7042a command=7b7f07ed parent_metric_ids=7b948126 -->

**Name**:

**Purpose**:

**Record**: Per tier: passing cases, tokens and the price on file for each arm. Cannot see: A price that changed since its checked date moves the ranking unseen.

**Cascading conditionals**:
- idea [kind=idea | scale=default | tier=1]
  - **When**: a new alternative is described: rate its description on the five questions of the scale before it is built
- offline [real=no | gate=all-pass | tier=2]
  - **When**: hubofhubs/world/tests/test_tiers.py passes
- one [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **When**: a single real case runs end to end and is hand-read
- measured [real=yes | gate=competitive | max-age-days=90 | tier=4]
  - **When**: the held arm and the candidate are both measured on the shared cases and every price row has a current checked_on

**Solution ids**:
- [model-tier-chooser](#model-tier-chooser) (Model Tier Chooser)

**Measuring solution ids**:
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)
- [when-metrics-are-run](../../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)

**Parameters**: {"measurement-harness": "The selector picks the arm with the most passing work per dollar, with every arm on the same cases: per tier, the passing cases, the tokens and the price on file for each arm.", "resource-metering": "The price on file for each arm, with its checked date; a price that changed since moves the ranking unseen. No per-case bound is set.", "when-metrics-are-run": "The spend bound for one run is not set for this metric; paid arms are never run by `esoi run --stale` without `--include-paid`."}

**Ideal ids**:
- [HI1](../../../SPECS.md#hi1) (The best option for each case is in use)
- [HI4](../../../SPECS.md#hi4) (Swappable parts)

**Command**: python3 -m pytest hubofhubs/world/tests/test_tiers.py

**Parent metric ids**:
- [metric-model-tier-chooser](#metric-model-tier-chooser)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration.

### metric-model-quality

<!-- esoi-base: record=e91110b7 cascading_conditionals=03d423a3 cascading_conditionals_when=b171f192 solution_ids=1c19c9d0 measuring_solution_ids=dac9b872 parameters=ce8f5adb ideal_ids=f52f1be1 command=60e50bcb parent_metric_ids=7b948126 -->

**Name**:

**Purpose**:

**Record**: Cases passed over the 30 AIME 2025 I and II problems; tokens priced from tier_prices.csv or counted in calls on a subscription. Cannot see: 30 problems and one run per model leave wide intervals; the problem text is fetched from a pinned mirror, not committed.

**Cascading conditionals**:
- idea [kind=idea | scale=default | tier=1]
  - **When**: a new alternative is described: rate its description on the five questions of the scale before it is built
- offline [sample=full | real=no | gate=all-pass | tier=2]
  - **When**: the scorer passes the reference answer of every case and fails the no-answer floor; no model, no cost
- one [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **When**: a model answers one problem end to end and is hand-read
- sample [sample=sample:3 | real=yes | gate=competitive | tier=4]
  - **When**: the one passed
- whole [sample=full | real=yes | max-age-days=90 | tier=5]
  - **When**: the three passed and the spend is approved

**Solution ids**:
- [model-tier-chooser](#model-tier-chooser) (Model Tier Chooser)

**Measuring solution ids**:
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [labelled-answer-check](../../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)
- [resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)
- [public-evidence](../../../self/integrity/measuring_methods/SPECS.md#public-evidence)
- [when-metrics-are-run](../../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)

**Parameters**: {"measurement-harness": "A case passes when the model's exact answer to an AIME 2025 problem is right, over the 30 AIME 2025 I and II problems under one prompt, one run per model; tokens priced from tier_prices.csv or counted in calls on a subscription. The problem text is fetched from a pinned mirror, not committed.", "labelled-answer-check": "The exact numeric answer of each of the 30 problems, fixed before scoring.", "resource-metering": "Tokens priced from tier_prices.csv, or counted in calls on a subscription; no per-case bound is set.", "public-evidence": "AIME 2025 results others published for the same models may be compared with ours only under the admission conditions below. A public result enters only when it measures the same kind of work with the same scoring, states its test was kept out of training, and was not published by the candidate's maker. A source's weight is the lower end of the 95 percent interval of the share of candidate pairs it ranked the same way as our cases (zero until there are such pairs).", "when-metrics-are-run": "The spend bound for one run is not set for this metric; paid arms are never run by `esoi run --stale` without `--include-paid`."}

**Ideal ids**:
- [HI4](../../../SPECS.md#hi4) (Swappable parts)

**Command**: esoi run model_quality_aime --impl claude_haiku; esoi run model_quality_aime --impl claude_sonnet; esoi run model_quality_aime --impl claude_opus; esoi run model_quality_aime --impl gemini_2_5_flash_lite; esoi run model_quality_aime --impl gemini_2_5_flash; esoi run model_quality_aime --impl gpt_5_nano; esoi run model_quality_aime --impl gpt_5_mini; esoi run model_quality_aime --impl deepseek_flash

**Parent metric ids**:
- [metric-model-tier-chooser](#metric-model-tier-chooser)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration.

### metric-vendor-answers

<!-- esoi-base: record=b4b23c0e cascading_conditionals=d6ab4e80 cascading_conditionals_when=65429591 solution_ids=1c19c9d0 measuring_solution_ids=9b2692c4 parameters=ef326d5b ideal_ids=f52f1be1 command=6404411c parent_metric_ids=7b948126 -->

**Name**:

**Purpose**:

**Record**: Cases passed over a fixed sample of 50 GSM8K test problems, with tokens priced at the cheapest model of each vendor and the cost counted in the score. Cannot see: Vendor arms are not ranked: 50 problems and one prompt leave wide intervals.

**Cascading conditionals**:
- idea [kind=idea | scale=default | tier=1]
  - **When**: a new alternative is described: rate its description on the five questions of the scale before it is built
- offline [sample=full | real=no | gate=all-pass | tier=2]
  - **When**: the scorer passes the reference answer of every case and fails the no-answer floor; no model, no cost
- one [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **When**: a vendor key or subscription is available: one problem answers end to end and is hand-read
- sample [sample=sample:10 | real=yes | min-pass-rate=0.8 | tier=4]
  - **When**: the one passed
- whole [sample=full | real=yes | max-age-days=90 | tier=5]
  - **When**: the ten passed and the spend is approved; the vendors are evidence for the tier choice and are not ranked

**Solution ids**:
- [model-tier-chooser](#model-tier-chooser) (Model Tier Chooser)

**Measuring solution ids**:
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [labelled-answer-check](../../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)
- [resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)
- [when-metrics-are-run](../../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)

**Parameters**: {"measurement-harness": "A case passes when each vendor at its cheapest current model answers an exact-answer maths word problem correctly, over a fixed sample of 50 GSM8K test problems, with the cost counted in the score. Vendors are complementary and are not ranked as rivals; 50 problems and one prompt leave wide intervals.", "labelled-answer-check": "The exact numeric answer of each of the 50 problems, fixed before scoring.", "resource-metering": "Tokens priced at the cheapest model of each vendor, counted in the score; no per-case bound is set.", "when-metrics-are-run": "The spend bound for one run is not set for this metric; paid arms are never run by `esoi run --stale` without `--include-paid`."}

**Ideal ids**:
- [HI4](../../../SPECS.md#hi4) (Swappable parts)

**Command**: esoi run call_a_model --impl gemini; esoi run call_a_model --impl openai; esoi run call_a_model --impl deepseek; esoi run call_a_model --impl claude_cli

**Parent metric ids**:
- [metric-model-tier-chooser](#metric-model-tier-chooser)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration.

### metric-tier-fast

<!-- esoi-base: record=8b70d90e cascading_conditionals=fc140c10 cascading_conditionals_when=7da8a2da solution_ids=1c19c9d0 measuring_solution_ids=b1e1a721 parameters=4d7c3080 ideal_ids=0af7042a command=3dd8da4c parent_metric_ids=7b948126 -->

**Name**:

**Purpose**:

**Record**: Form: the cheapest and fastest model that is at least as good as what does the tier's job today. The minimum on each evaluation the tier names is the score of the tier's held default (tier_arms.csv; the anchor, recorded with its model and date in tier_metrics.csv) at its documented default effort, less a 5 percent tolerance for benchmark noise (the evaluations publish no interval in our data); an evaluation on which the anchor has no current number is dropped from the minimums and listed, never guessed. An arm is eligible with a current number on every remaining evaluation, a list price (input plus output USD per million tokens, the price row in force today) and a published output speed; it clears when it reaches every minimum, so the held default always clears its own and a tier never moves to a dearer model merely because a stronger one exists. Among clearing arms score = K^wc x S^ws x (1 + bonus x C), where K is the cheapest clearing arm's price divided by the arm's, S the arm's output speed divided by the fastest clearing arm's, wc + ws = 1, and C (0 to 1) the weighted share of the best value on the evaluations. Nothing is imputed; rows older than 45 days are not used; an arm at an effort other than the model's documented default competes only when its caller applies the effort. Weights, bonus and anchors are in tier_metrics.csv with their reasons. Fast anchor: the held default of the fast tier; factors cost 0.5, speed 0.5; capability bonus at most 10 percent. The result is marked proxy evidence. Cannot see: This form replaced two earlier ones, both written after rankings were seen: a floor relative to the best eligible arm let the strongest model push the next one out, and hand-set absolute minimums were guesses on benchmark scales we do not own and again chose the top model on a one-provider install (the mid model missed one minimum by 0.04 and 0.01). Raising a tier's bar is a recorded change to its anchor with the solution-level evidence that the tier's work needs more; that is where a solution's own measurements come in. No public evaluation covers classification or extraction on current models, so every fast evaluation is a proxy (marked proxy evidence in the result); speed is output tokens per second and ignores reasoning latency; one aggregator supplies the numbers. The role-tier metric (metric-role-tier, role_tiers.csv) decides which tier a call role uses, not which model the tier maps to.

**Cascading conditionals**:
- idea [kind=idea | scale=default | tier=1]
  - **When**: a new alternative is described: rate its description on the five questions of the scale before it is built
- offline [real=no | gate=all-pass | tier=2]
  - **When**: hubofhubs/world/model_plumbing/tests/test_tier_public_metric.py passes
- public [real=no | gate=competitive | max-age-days=45]
  - **When**: every required public row of the arm is present and no older than 45 days

**Solution ids**:
- [model-tier-chooser](#model-tier-chooser) (Model Tier Chooser)

**Measuring solution ids**:
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [public-evidence](../../../self/integrity/measuring_methods/SPECS.md#public-evidence)
- [scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)

**Parameters**: {"measurement-harness": "The fast tier's default is the cheapest and fastest model that is good enough for short structured calls, by public evaluations, list price and published speed. The minimum on each evaluation the tier names is the score of the tier's held default (tier_arms.csv, the anchor, recorded with its model and date in tier_metrics.csv) at its documented default effort, less a 5 percent tolerance for benchmark noise; an evaluation on which the anchor has no current number is dropped and listed, never guessed. An arm is eligible with a current number on every remaining evaluation, a list price and a published output speed, and clears when it reaches every minimum, so the held default always clears its own and a tier never moves to a dearer model merely because a stronger one exists. Among clearing arms the cheapest and fastest is chosen. No public evaluation covers classification or extraction on current models, so every fast evaluation is a proxy (marked proxy evidence in the result).", "public-evidence": "Sources: the aggregator's public evaluation rows (tier_public_scores.csv, refreshed within 45 days), list prices (tier_prices.csv), and published output speed. A public result enters only when it measures the same kind of work with the same scoring, states its test was kept out of training, and was not published by the candidate's maker. A source's weight is the lower end of the 95 percent interval of the share of candidate pairs it ranked the same way as our cases (zero until there are such pairs).", "scripted-check": "Promise: the rule above is computed as written. The scripts are hubofhubs/world/model_plumbing/tests/test_tier_public_metric.py. Held-out scripts, written after the implementation last changed by someone other than its implementer: none recorded yet. A script that involves timing, injected failure or concurrency is repeated and fails if its runs disagree. A clause with no script is reported."}

**Ideal ids**:
- [HI1](../../../SPECS.md#hi1) (The best option for each case is in use)
- [HI4](../../../SPECS.md#hi4) (Swappable parts)

**Command**: python3 -m pytest hubofhubs/world/model_plumbing/tests/test_tier_public_metric.py

**Parent metric ids**:
- [metric-model-tier-chooser](#metric-model-tier-chooser)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration.

### metric-tier-balanced

<!-- esoi-base: record=b3cfaed5 cascading_conditionals=fc140c10 cascading_conditionals_when=7da8a2da solution_ids=1c19c9d0 measuring_solution_ids=b1e1a721 parameters=6ff29343 ideal_ids=0af7042a command=3dd8da4c parent_metric_ids=7b948126 -->

**Name**:

**Purpose**:

**Record**: Form: the cheapest and fastest model that is at least as good as what does the tier's job today. The minimum on each evaluation the tier names is the score of the tier's held default (tier_arms.csv; the anchor, recorded with its model and date in tier_metrics.csv) at its documented default effort, less a 5 percent tolerance for benchmark noise (the evaluations publish no interval in our data); an evaluation on which the anchor has no current number is dropped from the minimums and listed, never guessed. An arm is eligible with a current number on every remaining evaluation, a list price (input plus output USD per million tokens, the price row in force today) and a published output speed; it clears when it reaches every minimum, so the held default always clears its own and a tier never moves to a dearer model merely because a stronger one exists. Among clearing arms score = K^wc x S^ws x (1 + bonus x C), where K is the cheapest clearing arm's price divided by the arm's, S the arm's output speed divided by the fastest clearing arm's, wc + ws = 1, and C (0 to 1) the weighted share of the best value on the evaluations. Nothing is imputed; rows older than 45 days are not used; an arm at an effort other than the model's documented default competes only when its caller applies the effort. Weights, bonus and anchors are in tier_metrics.csv with their reasons. Balanced anchor: the held default of the balanced tier; factors cost 0.6, speed 0.4; capability bonus at most 30 percent. Cannot see: This form replaced two earlier ones, both written after rankings were seen: a floor relative to the best eligible arm let the strongest model push the next one out, and hand-set absolute minimums were guesses on benchmark scales we do not own and again chose the top model on a one-provider install (the mid model missed one minimum by 0.04 and 0.01). Raising a tier's bar is a recorded change to its anchor with the solution-level evidence that the tier's work needs more; that is where a solution's own measurements come in. Price is list price per token, which ignores the reasoning tokens a model spends; speed ignores reasoning latency; coding scores come from one harness; GDPval-AA is missing for some models, which makes them ineligible here.

**Cascading conditionals**:
- idea [kind=idea | scale=default | tier=1]
  - **When**: a new alternative is described: rate its description on the five questions of the scale before it is built
- offline [real=no | gate=all-pass | tier=2]
  - **When**: hubofhubs/world/model_plumbing/tests/test_tier_public_metric.py passes
- public [real=no | gate=competitive | max-age-days=45]
  - **When**: every required public row of the arm is present and no older than 45 days

**Solution ids**:
- [model-tier-chooser](#model-tier-chooser) (Model Tier Chooser)

**Measuring solution ids**:
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [public-evidence](../../../self/integrity/measuring_methods/SPECS.md#public-evidence)
- [scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)

**Parameters**: {"measurement-harness": "The balanced tier's default is the cheapest and fastest model that reliably completes multi-step tool and coding work. The minimum on each evaluation the tier names is the score of the tier's held default (tier_arms.csv, the anchor, recorded with its model and date in tier_metrics.csv) at its documented default effort, less a 5 percent tolerance for benchmark noise; an evaluation on which the anchor has no current number is dropped and listed, never guessed. An arm is eligible with a current number on every remaining evaluation, a list price and a published output speed, and clears when it reaches every minimum, so the held default always clears its own and a tier never moves to a dearer model merely because a stronger one exists. Among clearing arms the cheapest and fastest is chosen. GDPval-AA is missing for some models, which makes them ineligible here.", "public-evidence": "Sources: the aggregator's public evaluation rows (tier_public_scores.csv, refreshed within 45 days), list prices (tier_prices.csv), and published output speed. A public result enters only when it measures the same kind of work with the same scoring, states its test was kept out of training, and was not published by the candidate's maker. A source's weight is the lower end of the 95 percent interval of the share of candidate pairs it ranked the same way as our cases (zero until there are such pairs).", "scripted-check": "Promise: the rule above is computed as written. The scripts are hubofhubs/world/model_plumbing/tests/test_tier_public_metric.py. Held-out scripts, written after the implementation last changed by someone other than its implementer: none recorded yet. A script that involves timing, injected failure or concurrency is repeated and fails if its runs disagree. A clause with no script is reported."}

**Ideal ids**:
- [HI1](../../../SPECS.md#hi1) (The best option for each case is in use)
- [HI4](../../../SPECS.md#hi4) (Swappable parts)

**Command**: python3 -m pytest hubofhubs/world/model_plumbing/tests/test_tier_public_metric.py

**Parent metric ids**:
- [metric-model-tier-chooser](#metric-model-tier-chooser)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration.

### metric-tier-quality

<!-- esoi-base: record=c32c2d2b cascading_conditionals=fc140c10 cascading_conditionals_when=7da8a2da solution_ids=1c19c9d0 measuring_solution_ids=b1e1a721 parameters=16102d50 ideal_ids=0af7042a command=3dd8da4c parent_metric_ids=7b948126 -->

**Name**:

**Purpose**:

**Record**: Form: the cheapest and fastest model that is at least as good as what does the tier's job today. The minimum on each evaluation the tier names is the score of the tier's held default (tier_arms.csv; the anchor, recorded with its model and date in tier_metrics.csv) at its documented default effort, less a 5 percent tolerance for benchmark noise (the evaluations publish no interval in our data); an evaluation on which the anchor has no current number is dropped from the minimums and listed, never guessed. An arm is eligible with a current number on every remaining evaluation, a list price (input plus output USD per million tokens, the price row in force today) and a published output speed; it clears when it reaches every minimum, so the held default always clears its own and a tier never moves to a dearer model merely because a stronger one exists. Among clearing arms score = K^wc x S^ws x (1 + bonus x C), where K is the cheapest clearing arm's price divided by the arm's, S the arm's output speed divided by the fastest clearing arm's, wc + ws = 1, and C (0 to 1) the weighted share of the best value on the evaluations. Nothing is imputed; rows older than 45 days are not used; an arm at an effort other than the model's documented default competes only when its caller applies the effort. Weights, bonus and anchors are in tier_metrics.csv with their reasons. Quality anchor: the held default of the quality tier; factors cost 0.6, speed 0.4; capability bonus at most 60 percent. Cannot see: This form replaced two earlier ones, both written after rankings were seen: a floor relative to the best eligible arm let the strongest model push the next one out, and hand-set absolute minimums were guesses on benchmark scales we do not own and again chose the top model on a one-provider install (the mid model missed one minimum by 0.04 and 0.01). Raising a tier's bar is a recorded change to its anchor with the solution-level evidence that the tier's work needs more; that is where a solution's own measurements come in. Hard-subset evaluations have few tasks, so close arms are not separated; price and speed ignore reasoning tokens and latency.

**Cascading conditionals**:
- idea [kind=idea | scale=default | tier=1]
  - **When**: a new alternative is described: rate its description on the five questions of the scale before it is built
- offline [real=no | gate=all-pass | tier=2]
  - **When**: hubofhubs/world/model_plumbing/tests/test_tier_public_metric.py passes
- public [real=no | gate=competitive | max-age-days=45]
  - **When**: every required public row of the arm is present and no older than 45 days

**Solution ids**:
- [model-tier-chooser](#model-tier-chooser) (Model Tier Chooser)

**Measuring solution ids**:
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [public-evidence](../../../self/integrity/measuring_methods/SPECS.md#public-evidence)
- [scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)

**Parameters**: {"measurement-harness": "The quality tier's default is the cheapest and fastest model that is strong on the hardest reasoning and long-horizon work. The minimum on each evaluation the tier names is the score of the tier's held default (tier_arms.csv, the anchor, recorded with its model and date in tier_metrics.csv) at its documented default effort, less a 5 percent tolerance for benchmark noise; an evaluation on which the anchor has no current number is dropped and listed, never guessed. An arm is eligible with a current number on every remaining evaluation, a list price and a published output speed, and clears when it reaches every minimum, so the held default always clears its own and a tier never moves to a dearer model merely because a stronger one exists. Among clearing arms the cheapest and fastest is chosen. Hard-subset evaluations have few tasks, so close arms are not separated.", "public-evidence": "Sources: the aggregator's public evaluation rows (tier_public_scores.csv, refreshed within 45 days), list prices (tier_prices.csv), and published output speed. A public result enters only when it measures the same kind of work with the same scoring, states its test was kept out of training, and was not published by the candidate's maker. A source's weight is the lower end of the 95 percent interval of the share of candidate pairs it ranked the same way as our cases (zero until there are such pairs).", "scripted-check": "Promise: the rule above is computed as written. The scripts are hubofhubs/world/model_plumbing/tests/test_tier_public_metric.py. Held-out scripts, written after the implementation last changed by someone other than its implementer: none recorded yet. A script that involves timing, injected failure or concurrency is repeated and fails if its runs disagree. A clause with no script is reported."}

**Ideal ids**:
- [HI1](../../../SPECS.md#hi1) (The best option for each case is in use)
- [HI4](../../../SPECS.md#hi4) (Swappable parts)

**Command**: python3 -m pytest hubofhubs/world/model_plumbing/tests/test_tier_public_metric.py

**Parent metric ids**:
- [metric-model-tier-chooser](#metric-model-tier-chooser)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration.

### metric-tier-best

<!-- esoi-base: record=4a919ee2 cascading_conditionals=fc140c10 cascading_conditionals_when=698f9f83 solution_ids=1c19c9d0 measuring_solution_ids=b1e1a721 parameters=e65d2ef6 ideal_ids=f52f1be1 command=3dd8da4c parent_metric_ids=7b948126 -->

**Name**:

**Purpose**:

**Record**: Score = the Artificial Analysis Intelligence Index (v5.0.1, nine evaluations in its published weights) share of the best arm. No minimum; cost and speed never enter. No imputation; rows older than 45 days are not used; an arm at a non-default effort competes only when its caller applies the effort. Cannot see: A single composite from one aggregator; the index publishes no interval, so close arms at the top are not separated.

**Cascading conditionals**:
- idea [kind=idea | scale=default | tier=1]
  - **When**: a new alternative is described: rate its description on the five questions of the scale before it is built
- offline [real=no | gate=all-pass | tier=2]
  - **When**: hubofhubs/world/model_plumbing/tests/test_tier_public_metric.py passes
- public [real=no | gate=competitive | max-age-days=45]
  - **When**: the arm's index row is present and no older than 45 days

**Solution ids**:
- [model-tier-chooser](#model-tier-chooser) (Model Tier Chooser)

**Measuring solution ids**:
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [public-evidence](../../../self/integrity/measuring_methods/SPECS.md#public-evidence)
- [scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)

**Parameters**: {"measurement-harness": "The best tier's default is the arm with the highest independent capability score; cost and speed are not factors. Score = the Artificial Analysis Intelligence Index (v5.0.1, nine evaluations in its published weights) share of the best arm; no minimum, no imputation, rows older than 45 days not used, and an arm at a non-default effort competes only when its caller applies the effort.", "public-evidence": "Source: the Artificial Analysis Intelligence Index, a single composite from one aggregator that publishes no interval. A public result enters only when it measures the same kind of work with the same scoring, states its test was kept out of training, and was not published by the candidate's maker. A source's weight is the lower end of the 95 percent interval of the share of candidate pairs it ranked the same way as our cases (zero until there are such pairs).", "scripted-check": "Promise: the rule above is computed as written. The scripts are hubofhubs/world/model_plumbing/tests/test_tier_public_metric.py. Held-out scripts, written after the implementation last changed by someone other than its implementer: none recorded yet. A script that involves timing, injected failure or concurrency is repeated and fails if its runs disagree. A clause with no script is reported."}

**Ideal ids**:
- [HI4](../../../SPECS.md#hi4) (Swappable parts)

**Command**: python3 -m pytest hubofhubs/world/model_plumbing/tests/test_tier_public_metric.py

**Parent metric ids**:
- [metric-model-tier-chooser](#metric-model-tier-chooser)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration.

### metric-fast-roles-pool

<!-- esoi-base: record=3531a008 cascading_conditionals=d55e6942 cascading_conditionals_when=ff216eaf solution_ids=1c19c9d0 measuring_solution_ids=9b2692c4 parameters=92c1da35 ideal_ids=f52f1be1 command=0a8c7463 parent_metric_ids=7b948126 -->

**Name**:

**Purpose**:

**Record**: Pooled pass rate over the cases of the fast roles (request classification, representative selection, folder view picking), each with its source's label; per-role and per-kind rates, hand-offs of a goal a person must keep, tokens and the cost the provider reports. Fixed before scoring: every case counts once; a reply that cannot be read fails; a tier is adequate when its pooled rate is within a 5 percent tolerance of the reference's (evaluation/fast_roles_pool/score.py). Cannot see: The pool is easy for current models (the no-model baseline already passes all but one of the folder view cases, the cases are one call each and mostly single-label), so it can show a tier is not worse but cannot rank close models; one run per arm; the roles request_extraction, context_retrieval, card_building, web_search, learning_investigation, liveness_review, status_narration and frame_building have no case set that fits one call and stay unmeasured.

**Cascading conditionals**:
- idea [kind=idea | scale=default | tier=1]
  - **When**: a new alternative is described: rate its description on the five questions of the scale before it is built
- offline [sample=full | real=no | gate=all-pass | tier=2]
  - **When**: the pool loads and the no-answer baseline scores below the floor of the evidence arm alone; no model, no cost
- one [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **When**: a tier's model answers one pooled case end to end and it is hand-read
- whole [sample=full | real=yes | max-age-days=90 | tier=4]
  - **When**: the sample passed and the spend is approved

**Solution ids**:
- [model-tier-chooser](#model-tier-chooser) (Model Tier Chooser)

**Measuring solution ids**:
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [labelled-answer-check](../../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)
- [resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)
- [when-metrics-are-run](../../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)

**Parameters**: {"measurement-harness": "A tier is adequate when its pooled pass rate over the cases of the fast roles (request classification, representative selection, folder view picking) is within a 5 percent tolerance of the reference's; every case counts once and a reply that cannot be read fails. Per-role and per-kind rates, hand-offs of a goal a person must keep, tokens and the cost the provider reports are recorded. The roles request_extraction, context_retrieval, card_building, web_search, learning_investigation, liveness_review, status_narration and frame_building have no case set that fits one call and stay unmeasured.", "labelled-answer-check": "The label of each pooled case from its source set, each with its source's label; the pool is easy for current models, so it can show a tier is not worse but cannot rank close models.", "resource-metering": "Per case at most $0.01 and 10 seconds ([balance.fast_roles_pool]).", "when-metrics-are-run": "The spend bound for one run is not set for this metric; paid arms are never run by `esoi run --stale` without `--include-paid`."}

**Ideal ids**:
- [HI4](../../../SPECS.md#hi4) (Swappable parts)

**Command**: esoi run fast_roles_pool --impl tier_arm@tier=fast; esoi run fast_roles_pool --impl tier_arm@tier=balanced; esoi run fast_roles_pool --impl tier_arm@candidate=1,tier=fast; esoi run fast_roles_pool --impl tier_arm@candidate=2,tier=fast; esoi run fast_roles_pool --impl tier_arm@candidate=3,tier=fast

**Parent metric ids**:
- [metric-model-tier-chooser](#metric-model-tier-chooser)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration.

### metric-role-tier

<!-- esoi-base: record=381b82c4 cascading_conditionals=fc140c10 cascading_conditionals_when=1d7b3f9f solution_ids=1c19c9d0 measuring_solution_ids=83a6d10c parameters=3bd519cc ideal_ids=0af7042a command=ef582c2a parent_metric_ids=7b948126 -->

**Name**:

**Purpose**:

**Record**: Per role: its kind, frequency class and stakes class (role_tiers.csv); per kind the public evaluations with a weight and a direct or proxy mark, one ladder, the base gain, the frequency and stakes factors and the price premium (role_tier_metrics.csv, written 2026-11-11 before any role was computed); the models that fill the tiers from the tier choice and their rows in tier_public_scores.csv and prices in tier_prices.csv. Rule: gain = the weighted share of the better of the two tiers' models that the higher one adds, over the kind's evaluations (an Elo rating read as a chance of beating the better one; an evaluation with no number on both is dropped and listed); the role steps up when gain reaches the larger of the noise floor (0.10) and 3 x the expected added cost / the value of a full gain, where the added cost is calls per turn or run (many 10, turn 2, rare 0.5) x the list price differences times the role's input and output tokens per call (measured where a measurement exists, else an estimated class small, medium or large; deep-work sessions use the measured median of recorded sessions, with cache reads and writes priced at their multipliers of the input price), and the value of a full gain is stated by the stakes class (call 0.05, turn 1, task 10, structure 50 USD); the metric climbs only as far as quality. The form was revised once on the owner's instruction on 2026-11-11 after the first table was seen (his words and the changes are the revision rows of role_tier_metrics.csv). Deep-run roles (the deep_run rows of role_tier_metrics.csv: the four deep-work roles by task kind, main_session, sub_agent, after_check_resume, the solution agents, the structure and foundational task roles, and file editing) do not use that climb. File editing is judged on its own recorded measurement, the component file_edit_goals of esoi/results.csv (the own_evidence rows), under the same bar of 0.66; a run counts only within 90 days and when recorded under the model the tier names on the day of the computation, otherwise that tier is unmeasured and the rule's fallback applies (the previous tier is kept, and the row says why). Their definition, from the owner's instruction of 2026-11-12 (revision 4), is: (1) default = the lowest tier whose measured pass rate on the recorded hard deep-work cases meets the sufficiency bar of 0.66 (stated once in role_tier_metrics.csv; source: the min-pass-rate of the whole stage of metric-delegated-agent-sessions-hard, set before this rule), measured as passed over total of every recorded arm row of the tier in arm_standings.json beside delegated_agent_sessions; a tier with no measurement is skipped, so the default is the cheapest measured tier that meets the bar and the row says so; (2) the person may set higher: the tier named in the current request wins, then the tier a standing-guidance function the consumer supplies names (StandingTierGuidance; the hub holds no preference store), then the default; (3) when the default fails a task (the after-run check, the stop decision or a review says the result is insufficient) the planner may move that task up one rung, never to best, with a specific reason that is recorded with the run as tier_reason (with tier, tier_source and tier_from in the run record), and the next task starts again from (2); (4) a sub-agent runs on its own default whatever the main session runs on, unless the main session asks for a named tier and gives a reason. main_session follows the implementation role when the kind is not known. Hard constraints after the metric, each with its reason in the file: classification fast only, a response a person reads at least balanced, best only for the structure watch (or a person's request), and connected system operations at least quality (an operation on a connected system can have a significant downstream effect if wrong and no measurement of the tiers on such operations exists; a person may set it higher). Each row's evidence names the evaluations, the two tiers' scores, the gap against the threshold, the date, direct or proxy, and the metric alone's pick where a constraint set the tier. Numbers older than the 45 day limit are reported in the row and the previous tier is kept. hubofhubs.world.model_plumbing.model_tier_chooser.role_tiers.compute_table recomputes the table; a test pins the file to it. Cannot see: This metric family was retuned after seeing results three times; the rule was written first and is changed only as a new recorded row with the table recomputed once. No public evaluation measures classification, orchestration or review directly (those kinds rest on proxies); one aggregator supplies every number; the evaluations publish no interval, so the base gain is a choice twice the tier tolerance; the two tiers' models run at different default reasoning efforts and list price ignores reasoning tokens; the frequency and stakes class of each role is read from its call path. Plainly: (1) the added cost uses list prices and the tokens per call of the role, which are measured for some roles (the classification, folder view, card, search, file editing and structure watch roles, from small evaluation cases; the deep-work roles, from the median of 1373 recorded Claude Code sessions of at least 10 assistant messages measured 2026-11-11, with cache writes and reads priced at the registry's multipliers of 1.25 and 0.1 of the input price for the models that carry them, and no discount assumed where a multiplier is blank) and estimated for the rest (small, medium and large classes); the sessions sampled are all kinds of work on one machine, not only the task kinds the roles name, and the median session is used, not the larger ones (the 75th percentile is recorded in role_tier_metrics.csv, not used); list price ignores reasoning tokens; the dollar values of a full gain by stakes class (0.05, 1, 10 and 50 USD) and the cost weight of 3 are ASSUMPTIONS with no recorded source (the owner's tier meanings fix their order, not their size). Since revision 4 these assumptions govern the per-call roles only; no deep-run role depends on them (pinned by a test); (2) the models that fill two tiers run at different default reasoning efforts, so part of a gap between them is effort and one board cannot separate it; (3) several steps sit close to their thresholds (the balanced to quality step of the work kind is a gain of 0.117 against a bound of 0.10 for file editing and connected system operations (noise floor); the critical review step is close to its bound too), so a small change in a score or weight flips the tier and those rows are not strong signals; (4) the non-hallucination evaluation scores the lower tier's model higher than the higher tier's, so the weight a kind gives it decides the gap for gather, orchestrate, write and review kinds, and that weight is a choice made before computing, not a measurement. The earlier forms put deep implementation on quality by a margin of 0.001 under those assumed weights; revision 4 replaced weight balancing for the deep-run roles with the sufficiency rule, whose weaknesses are: only the fast tier has a recorded deep-work measurement (the hard cases of delegated agent sessions on three harnesses; the balanced and quality tiers have none, so the rule cannot say whether they would do better, and escalation is the planner's remedy); the cases are repository tasks, not structure work or review as such, so the same evidence serves every deep-run role; a small case set gives wide intervals around the pass rate that is compared with the bar; the bar is the hub's existing floor for counting an arm, not a derived measure of what most tasks need; passing the cases says nothing of a task's quality beyond the case checks; and the standing-guidance source is a function the consumer must supply, so a consumer that does not supply one gets only the current request and the default.

**Cascading conditionals**:
- idea [kind=idea | scale=default | tier=1]
  - **When**: a new alternative is described: rate its description on the five questions of the scale before it is built
- offline [real=no | gate=all-pass | tier=2]
  - **When**: hubofhubs/world/model_plumbing/tests/test_role_tier_metric.py passes
- public [real=no | gate=competitive | max-age-days=45]
  - **When**: the tier models' rows of every evaluation the role's kind names are present and no older than 45 days

**Solution ids**:
- [model-tier-chooser](#model-tier-chooser) (Model Tier Chooser)

**Measuring solution ids**:
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [public-evidence](../../../self/integrity/measuring_methods/SPECS.md#public-evidence)
- [scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)
- [resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)

**Parameters**: {"measurement-harness": "The tier a call role uses is the lowest tier unless the next tier up shows a significant gain on the public evaluations that speak to the role's kind of call, with the owner's hard constraints applied after the metric and recorded as such. A deep-run role (deep work, main session, sub-agents) instead uses the cheapest tier that is good enough to get most tasks done by recorded evidence, unless the person names a higher one now or in earlier guidance, or a failed task escalates one rung for a stated reason. Per role: its kind, frequency class and stakes class (role_tiers.csv); per kind the public evaluations with a weight and a direct or proxy mark, one ladder, the base gain, the frequency and stakes factors and the price premium (role_tier_metrics.csv, written 2026-11-11 before any role was computed). Rule: gain = the weighted share of the better of the two tiers' models that the higher one adds; the role steps up when gain reaches the larger of the noise floor (0.10) and 3 times the expected added cost over the value of a full gain.", "public-evidence": "Sources: the public evaluations per kind of call, with a weight and a direct or proxy mark; the models that fill the tiers and their rows in tier_public_scores.csv and prices in tier_prices.csv. A public result enters only when it measures the same kind of work with the same scoring, states its test was kept out of training, and was not published by the candidate's maker. A source's weight is the lower end of the 95 percent interval of the share of candidate pairs it ranked the same way as our cases (zero until there are such pairs).", "scripted-check": "Promise: the rule above is computed as written, and no deep-run role depends on the assumed dollar values of a full gain (pinned by a test). The scripts are the tests the metric's command names. Held-out scripts, written after the implementation last changed by someone other than its implementer: none recorded yet. A script that involves timing, injected failure or concurrency is repeated and fails if its runs disagree. A clause with no script is reported.", "resource-metering": "The added cost uses list prices and the tokens per call of the role, measured for some roles and estimated for the rest (small, medium and large classes); the deep-work roles use the median of 1373 recorded Claude Code sessions of at least 10 assistant messages measured 2026-11-11, with cache writes and reads priced at the registry's multipliers."}

**Ideal ids**:
- [HI1](../../../SPECS.md#hi1) (The best option for each case is in use)
- [HI4](../../../SPECS.md#hi4) (Swappable parts)

**Command**: python3 -m pytest hubofhubs/world/model_plumbing/tests/test_role_tier_metric.py hubofhubs/world/model_plumbing/tests/test_deep_run_tier_rule.py

**Parent metric ids**:
- [metric-model-tier-chooser](#metric-model-tier-chooser)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration.
