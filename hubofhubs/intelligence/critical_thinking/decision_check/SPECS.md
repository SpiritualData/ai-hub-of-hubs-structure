# Specifications of decision_check

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Holding a request to a measure by reasoned judgement](../SPECS.md#critical_thinking)

## Problems

### hprob-cheap-model-decisions-unreliable

<!-- esoi-base: name=08c8cc71 description=856eebbe who_has_it=0bb44077 significance=c455ce97 impediment=4c5a8811 workarounds=17af171d solution_ids=73a7d628 ideal_ids=453a46e1 parent_problem_ids=65c534e6 -->

**Name**: Cheap model decisions are unreliable

**Description**: A cheap model asked for a decision in one prompt that mixes every kind of evidence (rules, past examples, descriptions, tool records) often picks wrongly, and the pick is seldom checked against the evidence it should rest on.

**Who has it**: Anyone who runs an AI on a cheap model tier to place work, pick an option or reply to a person.

**Significance**: A wrong pick or an unsupported claim reaches a person silently, and the cost of a stronger model on every decision is not affordable.

**Impediment**: A model that judges its own mixed prompt tends to repeat its first answer; one extra verify call over the same mixed evidence has not helped.

**Workarounds**: One stronger model for every call; a single verify step after the pick.

**Solution ids**:
- [decision-check](#decision-check) (Decision Check)

**Ideal ids**:
- [hideal-decisions-held-by-independent-checks](#hideal-decisions-held-by-independent-checks) (Decisions held by independent checks)

**Parent problem ids**:
- [HP5](../../../SPECS.md#hp5) (Parts not judged by what they add to the whole)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints.

### hprob-same-mistakes-repeat

<!-- esoi-base: name=5903dd81 description=1e8f254c who_has_it=4b773446 significance=7ebf9214 impediment=d1602fe7 workarounds=a68debec solution_ids=73a7d628 ideal_ids=da2f968f parent_problem_ids=65c534e6 -->

**Name**: The same mistakes repeat

**Description**: A check makes the same kind of mistake again and again, though each one was found (an eval failure, a person's correction, a disagreement that was settled), because the lesson stays in a log and does not reach the prompt.

**Who has it**: Anyone whose AI is corrected by people or by its own evaluation and still repeats the error.

**Significance**: People correct the same thing repeatedly and lose trust; evaluation failures are fixed one by one in code or prompt text with no record of what paid.

**Impediment**: Which lesson helps which check is not obvious, a lesson can overfit the cases it came from, and a line that helped once can stop helping.

**Workarounds**: Editing prompts by hand after a failure; a pile of rules added to every prompt.

**Solution ids**:
- [decision-check](#decision-check) (Decision Check)

**Ideal ids**:
- [hideal-found-mistakes-not-repeated](#hideal-found-mistakes-not-repeated) (Found mistakes not repeated)

**Parent problem ids**:
- [HP5](../../../SPECS.md#hp5) (Parts not judged by what they add to the whole)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints.

## Ideals

### hideal-decisions-held-by-independent-checks

<!-- esoi-base: name=767c557a principle=dcdd834a state_description=bc830188 hints_of_measurement=f0369247 problem_ids=852c1f0d solution_ids=73a7d628 parent_ideal_ids=38294d4e -->

**Name**: Decisions held by independent checks

**Principle**: A decision is accepted when small checks that each saw only their own evidence agree, and is settled from quoted evidence or not at all when they do not.

**State description**: A cheap model's decisions are as reliable as the evidence allows, and what cannot be settled is said.

**Hints of measurement**: Fewer wrong decisions than the draft as given at a declared number of calls per decision.

**Problem ids**:
- [hprob-cheap-model-decisions-unreliable](#hprob-cheap-model-decisions-unreliable) (Cheap model decisions are unreliable)

**Solution ids**:
- [decision-check](#decision-check) (Decision Check)

**Parent ideal ids**:
- [HI1](../../../SPECS.md#hi1) (The best option for each case is in use)

### hideal-found-mistakes-not-repeated

<!-- esoi-base: name=22b24c78 principle=9334493d state_description=e67af63b hints_of_measurement=a9e81eb1 problem_ids=e52b0663 solution_ids=73a7d628 parent_ideal_ids=38294d4e -->

**Name**: Found mistakes not repeated

**Principle**: A mistake found once becomes a short lesson in the check that made it, kept only while the metric says it pays.

**State description**: The same correction is not needed twice.

**Hints of measurement**: A line is adopted only when the metric rises on held-out cases, and retired when it stops.

**Problem ids**:
- [hprob-same-mistakes-repeat](#hprob-same-mistakes-repeat) (The same mistakes repeat)

**Solution ids**:
- [decision-check](#decision-check) (Decision Check)

**Parent ideal ids**:
- [HI1](../../../SPECS.md#hi1) (The best option for each case is in use)

## Solutions

### decision-check

<!-- esoi-base: name=c4b2d0f4 description=84a4beaa purpose=ffa4071f approach=8b08ce90 out_of_scope=b9a5e2cb measures_of_success=90063a6e milestones=5b47b758 knowledge=f0e8d662 parameters=7ffb663b inputs=9164bfc8 outputs=004be0a6 effects=a3e92baf usage_notes=5abcaaaa application_question=14996fb2 problem_ids=ea527d48 ideal_ids=e2433e86 metric_ids=f944b553 implementations=614c100e interface_name=2567b941 selected=1c1ec38a authoritative_metric_id=f944b553 delegates_to=127fae2b milestones_sentence=8c3d29a0 -->

> Chosen now: [Independent views, adjudicated on disagreement](#decision-checkagreement_check) (it is the one selected and the metric determines it best, 20 of 21 cases).

**Name**: Decision Check

**Description**: Checks a draft decision (a pick among options, or a reply) by small independent checks, each a short structured call that sees only the slice of evidence it needs, so that a cheap model gives a reliable decision through structure. When the views agree the draft is accepted at no extra cost; when they disagree one call sees only the disagreeing views and must quote the deciding evidence, or the check abstains. A failing part of a reply is rewritten or removed alone. The checks that failed before become known-mistake lines that the check's prompt carries, adopted only while the check's metric says they pay.

**Purpose**: Give a draft decision to small independent checks that check each other's work, within a declared number of calls.

**Approach**: Run the checks in parallel, accept where they agree, decide a disagreement from quoted evidence or abstain, repair only the failing part, and learn the mistakes found.

**Out of scope**: Judging a reply against a person's quality profile (Response Quality does that), whether the goal was met (Goal Completion does that), producing the draft, and the consumer's evidence, prompts and records of mistakes (the consumer supplies them).

**Measures of success**: The share of decisions right, the wrong decisions, the model calls per decision and the share of decisions the views agreed on.

**Milestones**:
- labelled-cases-agreement [metric=metric-decision-check@tier-5]
  - **Sentence**: On the labelled cases the agreement check makes no more wrong decisions than the draft as given, within its call cap (authoritative metric metric-decision-check).
- known-mistake-line [metric=metric-decision-check@tier-5]
  - **Sentence**: A known-mistake line is adopted only when this metric rises on held-out cases.

**Knowledge**:
- A single verify call shown all the evidence did not help placement. *(best guess; the solution's knowledge field of decision-check, migrated 2026-11-08)* <!-- k-decision-check-1 -->
- independent views that each see one kind of evidence, with a cheap adjudication only on disagreement, are the alternative measured here. *(best guess; the solution's knowledge field of decision-check, migrated 2026-11-08)* <!-- k-decision-check-2 -->

**Parameters**: The most model calls the checks may use (6 when none is given), how many run at once (4 when none is given), how many tokens of known mistakes each check sees (300 when none is given), and optionally the model call to use.

**Inputs**: A draft (an option id or a reply text), whether it is a pick among options or a reply to repair, the options for a pick, and for each view an instruction and the evidence slice it alone sees.

**Outputs**: The outcome, the pick or the repaired text, the calls used against the cap, the agreement and the reason, with every view and finding.

**Effects**: Reads and writes nothing itself; each model-calling arm makes its calls through Model Plumbing at the cheap tier, or through the call the caller hands in.

**Usage notes**: `hubofhubs.run("decision-check", {"draft": ..., "binding": {...}})`. The learning loop (`Mistake`, `MistakeLog`, `distill`, `LineBook`, `adopt`, `retire`) is imported from hubofhubs.api and run offline by the consumer on its own records; its lines go back in through `binding.known`.

**Application question**: What decision is being checked, what are its options, and how many checks is it worth?

**Problem ids**:
- [hprob-cheap-model-decisions-unreliable](#hprob-cheap-model-decisions-unreliable) (Cheap model decisions are unreliable)
- [hprob-same-mistakes-repeat](#hprob-same-mistakes-repeat) (The same mistakes repeat)

**Ideal ids**:
- [hideal-decisions-held-by-independent-checks](#hideal-decisions-held-by-independent-checks) (Decisions held by independent checks)
- [hideal-found-mistakes-not-repeated](#hideal-found-mistakes-not-repeated) (Found mistakes not repeated)

**Metric ids**:
- [metric-decision-check](#metric-decision-check)

**Implementations**:
- [agreement_check](#decision-checkagreement_check) (Independent views, adjudicated on disagreement)
- [majority_vote](#decision-checkmajority_vote) (Independent views, decided by majority)
- [agreement_with_known_mistakes](#decision-checkagreement_with_known_mistakes) (Independent views with known mistakes)
- [single_verify](#decision-checksingle_verify) (One verify call over all the evidence)
- [draft_as_given](#decision-checkdraft_as_given) (Draft as given)

**Interface name**: DecisionChecking

**Selected**: [agreement_check](#decision-checkagreement_check) (Independent views, adjudicated on disagreement)

**Authoritative metric id**: [metric-decision-check](#metric-decision-check)

**Delegates to**:
- [model-plumbing](../../../world/SPECS.md#model-plumbing) (Model Plumbing)
- [response-quality](../response_quality/SPECS.md#response-quality) (Response Quality)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Tags**: text` to fill one): Tags, Change driver.

## Implementations

### decision-check:agreement_check

<!-- esoi-base: solution_id=73a7d628 name=ba907fd8 description=f2bc4cbd advantages=d160992d disadvantages=c78e6893 artifacts=ab34ad6a uses_solution_ids=a154addd -->

**Solution id**: [decision-check](#decision-check) (Decision Check)

**Name**: Independent views, adjudicated on disagreement

**Description**: Runs one short structured call per view in parallel, each shown only its slice of evidence, counts the draft and any vote the consumer holds, and reconciles by agreement; a disagreement goes to one call that sees only the disagreeing views and must quote evidence that code finds in them. For a reply, each span a view lists is confirmed by an independent call and only a confirmed span is rewritten or removed.

**Advantages**: A cheap model is reliable on a small slice; agreement costs only the views; a quote that is not in the evidence is never accepted; every decision reports calls, agreement and why.

**Disadvantages**: Costs one call per view; a view can be wrong the same way as the draft, and then they agree.

**Artifacts**:
- [hubofhubs/intelligence/critical_thinking/decision_check/agreement.py](agreement.py)

**Uses solution ids**:
- [model-plumbing](../../../world/SPECS.md#model-plumbing) (Model Plumbing)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent, Baseline.

### decision-check:majority_vote

<!-- esoi-base: solution_id=73a7d628 name=cd24ea14 description=5964e896 advantages=c3c116df disadvantages=a28cdbd2 artifacts=ab34ad6a uses_solution_ids=a154addd -->

**Solution id**: [decision-check](#decision-check) (Decision Check)

**Name**: Independent views, decided by majority

**Description**: Runs one short structured call per view in parallel, each pick standing only with a quote code finds in its evidence; the pick more than half of the opinions hold is the decision, and only a tie goes to the adjudication call.

**Advantages**: Several cheap samples of one question decide together, so no single sample decides; no extra call when a majority exists.

**Disadvantages**: Views that share a blind spot can still agree wrongly; costs one call per view.

**Artifacts**:
- [hubofhubs/intelligence/critical_thinking/decision_check/agreement.py](agreement.py)

**Uses solution ids**:
- [model-plumbing](../../../world/SPECS.md#model-plumbing) (Model Plumbing)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent, Baseline.

### decision-check:agreement_with_known_mistakes

<!-- esoi-base: solution_id=73a7d628 name=b054f8fc description=67dd38dc advantages=5f5e5965 disadvantages=2107445c artifacts=ab34ad6a uses_solution_ids=a154addd -->

**Solution id**: [decision-check](#decision-check) (Decision Check)

**Name**: Independent views with known mistakes

**Description**: The agreement check with each view's known-mistake lines in its prompt, most frequent first and within a token cap, and a twin view built on those lines while the call cap allows.

**Advantages**: Brings the mistakes already found into the checks that made them; the twin is an extra independent opinion.

**Disadvantages**: Costs a call more per view that has lines; a line that does not pay must be retired by the metric.

**Artifacts**:
- [hubofhubs/intelligence/critical_thinking/decision_check/agreement.py](agreement.py)

**Uses solution ids**:
- [model-plumbing](../../../world/SPECS.md#model-plumbing) (Model Plumbing)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent, Baseline.

### decision-check:single_verify

<!-- esoi-base: solution_id=73a7d628 name=4b7c6f78 description=374c8a6f advantages=d3b478d6 disadvantages=aa66a183 artifacts=ab34ad6a uses_solution_ids=a154addd -->

**Solution id**: [decision-check](#decision-check) (Decision Check)

**Name**: One verify call over all the evidence

**Description**: One call is shown all the evidence at once with the draft and decides; a reply loses the spans it lists.

**Advantages**: One call; simple.

**Disadvantages**: The way a single verify step was tried before; one small model reading mixed evidence is the failure the independent views avoid. Kept as the bound.

**Artifacts**:
- [hubofhubs/intelligence/critical_thinking/decision_check/agreement.py](agreement.py)

**Uses solution ids**:
- [model-plumbing](../../../world/SPECS.md#model-plumbing) (Model Plumbing)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent, Baseline.

## Baselines

### decision-check:draft_as_given

<!-- esoi-base: solution_id=73a7d628 name=98760123 description=e6c77870 advantages=aae50a1c disadvantages=10651538 artifacts=ab34ad6a baseline=4ac5034a -->

**Solution id**: [decision-check](#decision-check) (Decision Check)

**Name**: Draft as given

**Description**: The draft stands and no call is made.

**Advantages**: Free; the floor every other arm must beat.

**Disadvantages**: Checks nothing.

**Artifacts**:
- [hubofhubs/intelligence/critical_thinking/decision_check/agreement.py](agreement.py)

**Baseline**: 2026-12-14: A comparison that does not carry out the approach of its solution, kept to measure against.

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

## Metrics

### metric-decision-check

<!-- esoi-base: record=a284c36b cascading_conditionals=9d63bfe0 cascading_conditionals_when=0bd92eaa solution_ids=73a7d628 measuring_solution_ids=eaef1704 parameters=d02775a8 ideal_ids=453a46e1 command=b6c8a8cc parent_metric_ids=22b78ed3 -->

**Name**:

**Purpose**:

**Record**: Twenty-one invented, neutral cases (evaluation/decision_check/build_cases.py): picks among options where the views hold the deciding evidence, the draft is right or wrong, the views split or agree on a wrong pick, and the evidence does not decide; and replies with a claim the executed actions or the reads contradict, with a clean reply, and with a statement that only looks wrong. One number: the share of decisions right; beside it the wrong decisions, the calls per decision and the share the views agreed on. The learning loop is judged here too: a known-mistake line is adopted only when this number rises on held-out cases, and retired when removing it does not lower it. Cannot see: Invented cases show the failure kinds, not their frequency; the model-free floor is the only arm recorded offline, and the model-calling arms are measured by the consumer on its own labelled decisions with a model of the cheap tier.

**Cascading conditionals**:
- idea [kind=idea | scale=default | tier=1]
  - **When**: a new alternative is described: rate its description on the five questions of the scale before it is built
- offline [sample=full | real=no | gate=competitive | tier=2]
  - **When**: the model-free floor was recorded on the cases
- one [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **When**: a single real case runs end to end through a model-calling arm and is hand-read
- staged [sample=sample | real=yes | gate=competitive | max-age-days=90 | tier=4]
  - **When**: a call budget is set and the spend is approved
- whole [sample=full | real=yes | max-age-days=90 | tier=5]
  - **When**: the staged sample did not decide

**Solution ids**:
- [decision-check](#decision-check) (Decision Check)

**Measuring solution ids**:
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [labelled-answer-check](../../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)
- [when-metrics-are-run](../../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)

**Parameters**: {"measurement-harness": "A case passes when the decision after the check is right, within the declared number of model calls, and a decision the checks cannot settle is an abstain and not a guess. Twenty-one invented neutral cases: picks among options where the views hold the deciding evidence (the draft right or wrong, the views split, or agreeing on a wrong pick, or the evidence not deciding), and replies with a claim the executed actions or reads contradict, a clean reply, and a statement that only looks wrong. A known-mistake line is adopted only when this number rises on held-out cases and retired when removing it does not lower it.", "labelled-answer-check": "The right decision of each case, fixed before scoring; the wrong decisions, the calls per decision and the share the views agreed on are recorded beside the number. The model-calling arms are measured by the consumer on its own labelled decisions with a model of the cheap tier (the staged and whole stages); the labels are the consumer's.", "when-metrics-are-run": "The spend bound for one run is not set for this metric; paid arms are never run by `esoi run --stale` without `--include-paid`."}

**Ideal ids**:
- [hideal-decisions-held-by-independent-checks](#hideal-decisions-held-by-independent-checks) (Decisions held by independent checks)

**Command**: esoi run decision_check --impl draft_as_given; esoi run decision_check --impl agreement_check --max-calls 100; esoi run decision_check --impl single_verify --max-calls 50

**Parent metric ids**:
- [metric-critical-thinking](../../SPECS.md#metric-critical-thinking)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration.
