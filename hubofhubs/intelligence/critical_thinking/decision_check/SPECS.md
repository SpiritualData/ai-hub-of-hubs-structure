# Specifications of decision_check

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Critical Thinking](../SPECS.md#critical_thinking)

## Problems

### hprob-cheap-model-decisions-unreliable

<!-- esoi-base: name=08c8cc71 description=856eebbe who_has_it=0bb44077 significance=c455ce97 impediment=4c5a8811 workarounds=17af171d solution_ids=fa6bda49 ideal_ids=453a46e1 parent_problem_ids=65c534e6 -->

**Name:** Cheap model decisions are unreliable

**Description:** A cheap model asked for a decision in one prompt that mixes every kind of evidence (rules, past examples, descriptions, tool records) often picks wrongly, and the pick is seldom checked against the evidence it should rest on.

**Who has it:** Anyone who runs an AI on a cheap model tier to place work, pick an option or reply to a person.

**Significance:** A wrong pick or an unsupported claim reaches a person silently, and the cost of a stronger model on every decision is not affordable.

**Impediment:** A model that judges its own mixed prompt tends to repeat its first answer; one extra verify call over the same mixed evidence has not helped.

**Workarounds:** One stronger model for every call; a single verify step after the pick.

**Solution ids:**
- [check-a-decision-with-independent-views](#check-a-decision-with-independent-views) (Check a decision with independent views)

**Ideal ids:**
- [hideal-decisions-held-by-independent-checks](#hideal-decisions-held-by-independent-checks) (Decisions held by independent checks)

**Parent problem ids:**
- [HP5](../../../SPECS.md#hp5) (Parts not judged by what they add to the whole)

> Not filled in (add a line such as `**Constraints:** text` to fill one): Constraints.

### hprob-same-mistakes-repeat

<!-- esoi-base: name=5903dd81 description=1e8f254c who_has_it=4b773446 significance=7ebf9214 impediment=d1602fe7 workarounds=a68debec solution_ids=fa6bda49 ideal_ids=da2f968f parent_problem_ids=65c534e6 -->

**Name:** The same mistakes repeat

**Description:** A check makes the same kind of mistake again and again, though each one was found (an eval failure, a person's correction, a disagreement that was settled), because the lesson stays in a log and does not reach the prompt.

**Who has it:** Anyone whose AI is corrected by people or by its own evaluation and still repeats the error.

**Significance:** People correct the same thing repeatedly and lose trust; evaluation failures are fixed one by one in code or prompt text with no record of what paid.

**Impediment:** Which lesson helps which check is not obvious, a lesson can overfit the cases it came from, and a line that helped once can stop helping.

**Workarounds:** Editing prompts by hand after a failure; a pile of rules added to every prompt.

**Solution ids:**
- [check-a-decision-with-independent-views](#check-a-decision-with-independent-views) (Check a decision with independent views)

**Ideal ids:**
- [hideal-found-mistakes-not-repeated](#hideal-found-mistakes-not-repeated) (Found mistakes not repeated)

**Parent problem ids:**
- [HP5](../../../SPECS.md#hp5) (Parts not judged by what they add to the whole)

> Not filled in (add a line such as `**Constraints:** text` to fill one): Constraints.

## Ideals

### hideal-decisions-held-by-independent-checks

<!-- esoi-base: name=767c557a principle=dcdd834a state_description=bc830188 hints_of_measurement=f0369247 problem_ids=852c1f0d solution_ids=fa6bda49 parent_ideal_ids=38294d4e -->

**Name:** Decisions held by independent checks

**Principle:** A decision is accepted when small checks that each saw only their own evidence agree, and is settled from quoted evidence or not at all when they do not.

**State description:** A cheap model's decisions are as reliable as the evidence allows, and what cannot be settled is said.

**Hints of measurement:** Fewer wrong decisions than the draft as given at a declared number of calls per decision.

**Problem ids:**
- [hprob-cheap-model-decisions-unreliable](#hprob-cheap-model-decisions-unreliable) (Cheap model decisions are unreliable)

**Solution ids:**
- [check-a-decision-with-independent-views](#check-a-decision-with-independent-views) (Check a decision with independent views)

**Parent ideal ids:**
- [HI1](../../../SPECS.md#hi1) (The best option for each case is in use)

### hideal-found-mistakes-not-repeated

<!-- esoi-base: name=22b24c78 principle=9334493d state_description=e67af63b hints_of_measurement=a9e81eb1 problem_ids=e52b0663 solution_ids=fa6bda49 parent_ideal_ids=38294d4e -->

**Name:** Found mistakes not repeated

**Principle:** A mistake found once becomes a short lesson in the check that made it, kept only while the metric says it pays.

**State description:** The same correction is not needed twice.

**Hints of measurement:** A line is adopted only when the metric rises on held-out cases, and retired when it stops.

**Problem ids:**
- [hprob-same-mistakes-repeat](#hprob-same-mistakes-repeat) (The same mistakes repeat)

**Solution ids:**
- [check-a-decision-with-independent-views](#check-a-decision-with-independent-views) (Check a decision with independent views)

**Parent ideal ids:**
- [HI1](../../../SPECS.md#hi1) (The best option for each case is in use)

## Solutions

### check-a-decision-with-independent-views

<!-- esoi-base: name=7abacb59 approach=8b08ce90 purpose=ffa4071f description=84a4beaa out_of_scope=b9a5e2cb measures_of_success=90063a6e milestones=5b47b758 knowledge=889bf57d parameters=6a4635f5 inputs=3fde01dd outputs=7b9a66b2 effects=93b2a80b usage_notes=da529661 application_question=14996fb2 problem_ids=ea527d48 ideal_ids=e2433e86 metric_ids=f944b553 implementations=614c100e interface_name=2567b941 selected=1c1ec38a authoritative_metric_id=f944b553 milestones_sentence=8c3d29a0 -->

> Chosen now: [Independent Views, Adjudicated on Disagreement](#check-a-decision-with-independent-viewsagreement_check) (it is the one selected and the metric determines it best, 20 of 21 cases).

**Name:** Check a decision with independent views

**Approach:** Run the checks in parallel, accept where they agree, decide a disagreement from quoted evidence or abstain, repair only the failing part, and learn the mistakes found.

**Purpose:** Give a draft decision to small independent checks that check each other's work, within a declared number of calls.

**Description:** Checks a draft decision (a pick among options, or a reply) by small independent checks, each a short structured call that sees only the slice of evidence it needs, so that a cheap model gives a reliable decision through structure. When the views agree the draft is accepted at no extra cost; when they disagree one call sees only the disagreeing views and must quote the deciding evidence, or the check abstains. A failing part of a reply is rewritten or removed alone. The checks that failed before become known-mistake lines that the check's prompt carries, adopted only while the check's metric says they pay.

**Out of scope:** Judging a reply against a person's quality profile (Response Quality does that), whether the goal was met (Goal Completion does that), producing the draft, and the consumer's evidence, prompts and records of mistakes (the consumer supplies them).

**Measures of success:** The share of decisions right, the wrong decisions, the model calls per decision and the share of decisions the views agreed on.

**Milestones:**
- labelled-cases-agreement [metric=metric-decision-check@tier-5]
  - **Sentence:** On the labelled cases the agreement check makes no more wrong decisions than the draft as given, within its call cap (authoritative metric metric-decision-check).
- known-mistake-line [metric=metric-decision-check@tier-5]
  - **Sentence:** A known-mistake line is adopted only when this metric rises on held-out cases.

**Knowledge:**
- A single verify call shown all the evidence did not help placement. *(best guess; the solution's knowledge field of check-a-decision-with-independent-views, migrated 2026-11-08)* <!-- k-decision-check-1 -->
- independent views that each see one kind of evidence, with a cheap adjudication only on disagreement, are the alternative measured here. *(best guess; the solution's knowledge field of check-a-decision-with-independent-views, migrated 2026-11-08)* <!-- k-decision-check-2 -->

**Parameters:**
- call_cap (the most model calls the checks may use, 6 when none is given)
- parallelism (how many checks run at once, 4 when none is given)
- mistake_tokens (how many tokens of known mistakes each check sees, 300 when none is given)
- model_call (optionally, the model call to use)

**Inputs:**
- draft (a draft: an option id or a reply text)
- draft_kind (whether it is a pick among options or a reply to repair)
- options (the options for a pick)
- views (for each view, an instruction and the evidence slice it alone sees)

**Outputs:**
- outcome (the outcome)
- result (the pick or the repaired text)
- calls_used (the calls used against the cap)
- agreement (the agreement and the reason)
- findings (every view and finding)

**Effects:** model_calls_via_plumbing (reads and writes nothing itself; each model-calling arm makes its calls through Model Plumbing at the cheap tier, or through the call the caller hands in)

**Usage notes:** `hubofhubs.run("check-a-decision-with-independent-views", {"draft": ..., "binding": {...}})`. The learning loop (`Mistake`, `MistakeLog`, `distill`, `LineBook`, `adopt`, `retire`) is imported from hubofhubs.api and run offline by the consumer on its own records; its lines go back in through `binding.known`.

**Application question:** What decision is being checked, what are its options, and how many checks is it worth?

**Problem ids:**
- [hprob-cheap-model-decisions-unreliable](#hprob-cheap-model-decisions-unreliable) (Cheap model decisions are unreliable)
- [hprob-same-mistakes-repeat](#hprob-same-mistakes-repeat) (The same mistakes repeat)

**Ideal ids:**
- [hideal-decisions-held-by-independent-checks](#hideal-decisions-held-by-independent-checks) (Decisions held by independent checks)
- [hideal-found-mistakes-not-repeated](#hideal-found-mistakes-not-repeated) (Found mistakes not repeated)

**Metric ids:**
- [metric-decision-check](#metric-for-check-a-decision-with-independent-views)

**Implementations:**
- [agreement_check](#check-a-decision-with-independent-viewsagreement_check) (Independent Views, Adjudicated on Disagreement)
- [majority_vote](#check-a-decision-with-independent-viewsmajority_vote) (Independent Views, Decided by Majority)
- [agreement_with_known_mistakes](#check-a-decision-with-independent-viewsagreement_with_known_mistakes) (Independent Views with Known Mistakes)
- [single_verify](#check-a-decision-with-independent-viewssingle_verify) (One Verify Call over All the Evidence)
- [draft_as_given](#check-a-decision-with-independent-viewsdraft_as_given) (Draft as Given)

**Interface name:** DecisionChecking

**Selected:** [agreement_check](#check-a-decision-with-independent-viewsagreement_check) (Independent Views, Adjudicated on Disagreement)

**Authoritative metric id:** [metric-decision-check](#metric-for-check-a-decision-with-independent-views)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Tags:** text` to fill one): Tags.

## Implementations

### check-a-decision-with-independent-views:agreement_check

<!-- esoi-base: name=55c1eaea description=f2bc4cbd advantages=d160992d disadvantages=c78e6893 artifacts=ab34ad6a solution_id=fa6bda49 uses_solution_ids=b6c95c58 -->

**Name:** Independent Views, Adjudicated on Disagreement

**Description:** Runs one short structured call per view in parallel, each shown only its slice of evidence, counts the draft and any vote the consumer holds, and reconciles by agreement; a disagreement goes to one call that sees only the disagreeing views and must quote evidence that code finds in them. For a reply, each span a view lists is confirmed by an independent call and only a confirmed span is rewritten or removed.

**Advantages:** A cheap model is reliable on a small slice; agreement costs only the views; a quote that is not in the evidence is never accepted; every decision reports calls, agreement and why.

**Disadvantages:** Costs one call per view; a view can be wrong the same way as the draft, and then they agree.

**Artifacts:**
- [hubofhubs/intelligence/critical_thinking/decision_check/agreement.py](agreement.py)

**Solution id:** [check-a-decision-with-independent-views](#check-a-decision-with-independent-views) (Check a decision with independent views)

**Uses solution ids:**
- [send-model-calls-through-one-path](../../../world/SPECS.md#send-model-calls-through-one-path) (Send model calls through one path)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent, Baseline.

### check-a-decision-with-independent-views:majority_vote

<!-- esoi-base: name=35dacc11 description=5964e896 advantages=c3c116df disadvantages=a28cdbd2 artifacts=ab34ad6a solution_id=fa6bda49 uses_solution_ids=b6c95c58 -->

**Name:** Independent Views, Decided by Majority

**Description:** Runs one short structured call per view in parallel, each pick standing only with a quote code finds in its evidence; the pick more than half of the opinions hold is the decision, and only a tie goes to the adjudication call.

**Advantages:** Several cheap samples of one question decide together, so no single sample decides; no extra call when a majority exists.

**Disadvantages:** Views that share a blind spot can still agree wrongly; costs one call per view.

**Artifacts:**
- [hubofhubs/intelligence/critical_thinking/decision_check/agreement.py](agreement.py)

**Solution id:** [check-a-decision-with-independent-views](#check-a-decision-with-independent-views) (Check a decision with independent views)

**Uses solution ids:**
- [send-model-calls-through-one-path](../../../world/SPECS.md#send-model-calls-through-one-path) (Send model calls through one path)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent, Baseline.

### check-a-decision-with-independent-views:agreement_with_known_mistakes

<!-- esoi-base: name=aa15cd06 description=67dd38dc advantages=5f5e5965 disadvantages=2107445c artifacts=ab34ad6a solution_id=fa6bda49 uses_solution_ids=b6c95c58 -->

**Name:** Independent Views with Known Mistakes

**Description:** The agreement check with each view's known-mistake lines in its prompt, most frequent first and within a token cap, and a twin view built on those lines while the call cap allows.

**Advantages:** Brings the mistakes already found into the checks that made them; the twin is an extra independent opinion.

**Disadvantages:** Costs a call more per view that has lines; a line that does not pay must be retired by the metric.

**Artifacts:**
- [hubofhubs/intelligence/critical_thinking/decision_check/agreement.py](agreement.py)

**Solution id:** [check-a-decision-with-independent-views](#check-a-decision-with-independent-views) (Check a decision with independent views)

**Uses solution ids:**
- [send-model-calls-through-one-path](../../../world/SPECS.md#send-model-calls-through-one-path) (Send model calls through one path)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent, Baseline.

### check-a-decision-with-independent-views:single_verify

<!-- esoi-base: name=e7ecc3ee description=374c8a6f advantages=d3b478d6 disadvantages=aa66a183 artifacts=ab34ad6a solution_id=fa6bda49 uses_solution_ids=b6c95c58 -->

**Name:** One Verify Call over All the Evidence

**Description:** One call is shown all the evidence at once with the draft and decides; a reply loses the spans it lists.

**Advantages:** One call; simple.

**Disadvantages:** The way a single verify step was tried before; one small model reading mixed evidence is the failure the independent views avoid. Kept as the bound.

**Artifacts:**
- [hubofhubs/intelligence/critical_thinking/decision_check/agreement.py](agreement.py)

**Solution id:** [check-a-decision-with-independent-views](#check-a-decision-with-independent-views) (Check a decision with independent views)

**Uses solution ids:**
- [send-model-calls-through-one-path](../../../world/SPECS.md#send-model-calls-through-one-path) (Send model calls through one path)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent, Baseline.

## Baselines

### check-a-decision-with-independent-views:draft_as_given

<!-- esoi-base: name=6c346e86 description=e6c77870 advantages=aae50a1c disadvantages=10651538 artifacts=ab34ad6a solution_id=fa6bda49 baseline=4ac5034a -->

**Name:** Draft as Given

**Description:** The draft stands and no call is made.

**Advantages:** Free; the floor every other arm must beat.

**Disadvantages:** Checks nothing.

**Artifacts:**
- [hubofhubs/intelligence/critical_thinking/decision_check/agreement.py](agreement.py)

**Solution id:** [check-a-decision-with-independent-views](#check-a-decision-with-independent-views) (Check a decision with independent views)

**Baseline:** 2026-12-14: A comparison that does not carry out the approach of its solution, kept to measure against.

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

## Metrics

### Metric for Check a decision with independent views

<!-- esoi-base: purpose=a284c36b limitations=13fd8892 cascading_conditionals=9d63bfe0 formula=f7f9ceee cascading_conditionals_when=0bd92eaa solution_ids=fa6bda49 measuring_solution_ids=eaef1704 ideal_ids=453a46e1 command=b6c8a8cc parent_metric_ids=22b78ed3 -->

**Metric id:** metric-decision-check · **Measures:** [check-a-decision-with-independent-views](#check-a-decision-with-independent-views)

**Formula:** [(measurement-harness, 0.3333), (labelled-answer-check, 0.3333), (when-metrics-are-run, 0.3333)]

> **Measured by:**
>
> - **measurement-harness** ([measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness))
> - **labelled-answer-check** ([labelled-answer-check](../../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check))
> - **when-metrics-are-run** ([when-metrics-are-run](../../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run))

**Purpose:** Twenty-one invented, neutral cases (evaluation/decision_check/build_cases.py): picks among options where the views hold the deciding evidence, the draft is right or wrong, the views split or agree on a wrong pick, and the evidence does not decide; and replies with a claim the executed actions or the reads contradict, with a clean reply, and with a statement that only looks wrong. One number: the share of decisions right; beside it the wrong decisions, the calls per decision and the share the views agreed on. The learning loop is judged here too: a known-mistake line is adopted only when this number rises on held-out cases, and retired when removing it does not lower it. Cannot see: Invented cases show the failure kinds, not their frequency; the model-free floor is the only arm recorded offline, and the model-calling arms are measured by the consumer on its own labelled decisions with a model of the cheap tier.

**Limitations:** Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:**
- idea [kind=idea | scale=default | tier=1]
  - **When:** a new alternative is described: rate its description on the five questions of the scale before it is built
- offline [sample=full | real=no | gate=competitive | tier=2]
  - **When:** the model-free floor was recorded on the cases
- one [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **When:** a single real case runs end to end through a model-calling arm and is hand-read
- staged [sample=sample | real=yes | gate=competitive | max-age-days=90 | tier=4]
  - **When:** a call budget is set and the spend is approved
- whole [sample=full | real=yes | max-age-days=90 | tier=5]
  - **When:** the staged sample did not decide

**Solution ids:**
- [check-a-decision-with-independent-views](#check-a-decision-with-independent-views) (Check a decision with independent views)

**Measuring solution ids:**
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [labelled-answer-check](../../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)
- [when-metrics-are-run](../../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)

**Ideal ids:**
- [hideal-decisions-held-by-independent-checks](#hideal-decisions-held-by-independent-checks) (Decisions held by independent checks)

**Command:** esoi run decision_check --impl draft_as_given; esoi run decision_check --impl agreement_check --max-calls 100; esoi run decision_check --impl single_verify --max-calls 50

**Parent metric ids:**
- [metric-critical-thinking](../../SPECS.md#metric-for-think-critically-about-a-request)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters.
