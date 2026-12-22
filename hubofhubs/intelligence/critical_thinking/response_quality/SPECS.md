# Specifications of response_quality

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Critical Thinking](../SPECS.md#critical_thinking)

## Problems

### hprob-one-quality-standard-for-everyone

<!-- esoi-base: name=00566140 description=0f64c780 who_has_it=681f9602 significance=17880f5d impediment=b8ddccad workarounds=4dbaa58d solution_ids=20157bc7 ideal_ids=8cc4e9c3 parent_problem_ids=65c534e6 -->

**Name:** Quality judged by one fixed standard

**Description:** Response quality is usually judged by one fixed standard, though what counts as high quality depends on the person, the situation and the goals above the request.

**Who has it:** People whose AI answers well by a standard that is not theirs.

**Significance:** A response can pass every check and still miss what this person needed.

**Impediment:** Preferences are partly implied, change with feedback and differ by context.

**Workarounds:** A fixed rubric or a single judge prompt.

**Solution ids:**
- [judge-response-quality](#judge-response-quality) (Judge response quality)

**Ideal ids:**
- [hideal-quality-is-per-profile](#hideal-quality-is-per-profile) (Quality is judged per profile)

**Parent problem ids:**
- [HP5](../../../SPECS.md#hp5) (Parts not judged by what they add to the whole)

> Not filled in (add a line such as `**Constraints:** text` to fill one): Constraints.

## Ideals

### hideal-quality-is-per-profile

<!-- esoi-base: name=0c5071c7 principle=fdb44416 state_description=f09a3fb9 hints_of_measurement=9c029740 problem_ids=40a04692 solution_ids=20157bc7 parent_ideal_ids=38294d4e -->

**Name:** Quality is judged per profile

**Principle:** A response is high quality by the standard of the person and situation it serves, and good by default for someone who has said nothing yet.

**State description:** Quality means what the person would call high quality.

**Hints of measurement:** One balanced score per profile, compared across methods under each profile with the default profile first.

**Problem ids:**
- [hprob-one-quality-standard-for-everyone](#hprob-one-quality-standard-for-everyone) (Quality judged by one fixed standard)

**Solution ids:**
- [judge-response-quality](#judge-response-quality) (Judge response quality)

**Parent ideal ids:**
- [HI1](../../../SPECS.md#hi1) (The best option for each case is in use)

## Solutions

### judge-response-quality

<!-- esoi-base: name=5410d6f0 approach=88918557 purpose=65b267d0 description=313e15da out_of_scope=80bb344c measures_of_success=52b4d500 milestones=60fad30f knowledge=0f7c6953 parameters=275a5bc2 inputs=95d49eb4 outputs=ce11775c effects=dee589a9 usage_notes=b20bb8c5 application_question=930587aa problem_ids=c9185f05 ideal_ids=8eb71d9b metric_ids=0694b7d1 implementations=d1d179d1 interface_name=91a80d5c selected=dcff1939 authoritative_metric_id=0694b7d1 milestones_sentence=2e2b503b -->

> Chosen now: [Links Held to Their Evidence](#judge-response-qualityevidence_check) (it is the one selected). [Day Counts That Match the Calendar](#judge-response-qualitydate_arithmetic) is a challenger at free.

**Name:** Judge response quality

**Approach:** Judge each criterion on its own stated scale with a reason, from the perspective asked for, and report one weighted score with who judged.

**Purpose:** Judge a piece of work against the criteria that apply to it.

**Description:** Whatever is to be judged is judged by the asker's own criteria, never by a standard built into the judge: a person's own standard for a reply, or a metric's own questions and scale for a rating. Every judgement gives its reasons and names who judged and from whose perspective.

**Out of scope:** Deciding what the criteria should be, and whether a goal was met.

**Measures of success:** How often a judgement lands where the asker's own would, and how often a fault that is there is found while sound work is left alone.

**Milestones:**
- balanced-score-quality [metric=metric-response-quality@tier-2]
  - **Sentence:** A set of scripted work with known faults exists, and with no model call the judge of each criterion reports exactly the faults that are there and none for work that is sound.
- rating-lands-with-owner [metric=metric-response-quality@tier-3]
  - **Sentence:** Then, on one real specification, a blind rating on its metric's own scale lands within one level of the intent owner's rating on every question.
- gap-1-pinned-model
  - **Sentence:** The judge model and its version are pinned: levelled_rating.LevelledRating takes a tier, not a pinned model id, and asks through Model Plumbing at that tier, so today neither is pinned.
- gap-2-second-model-for-gate
  - **Sentence:** A breach of a gate counts only when a second, different pinned model agrees: no arm of Response Quality asks a second model, and levelled_rating.LevelledRating.rate returns one rating from one model.
- gap-3-self-and-person-agreement
  - **Sentence:** The judge's disagreement with itself on a second reading of the same output, and with a person, are produced: levelled_rating.LevelledRating.rate and levelled_rating.scored return the levels, reasons and weighted score only, so today neither is counted.

**Knowledge:**
- knowledge.csv: k-response-quality-1, k-response-quality-2, k-response-quality-3, k-response-quality-4, k-response-quality-5, k-response-quality-6
- - 2026-12-22, standing rule from the owner ("What even is the length limit I never specified one"): no built-in sentence or character limit on any kind of reply, and no rewrite or trim that enforces one. Length applies only when the person, or a preference they set, asks for it, and even then completeness and truth come first. A reply read aloud keeps brevity as guidance, never by cutting.

**Parameters:**
- blind_judge (whether the judge is kept blind to who wrote the work, yes when none is given)
- case_criteria (for a judge that reads outputs against a case's criteria, the criteria for each case, written as the need and not as words to include, and checked by someone who did not write them)
- judge_model (the judge model and its version, pinned)
- second_model (a second, different pinned model whose agreement a breach of a gate needs)

**Inputs:**
- work (the work)
- evidence (the evidence or context behind the work)
- criteria (the criteria, each with its weight and a scale whose levels say what they mean)
- perspective_person (the person whose perspective the judge takes)

**Outputs:**
- criterion_levels (a level and a one-sentence reason for each criterion)
- weighted_score (the weighted score)
- passes (whether the work passes)
- judge (who judged)
- faults (for a criterion that can only hold or fail, the faults found)
- mended_work (the work with those faults mended where they can be)
- case_verdicts (for a judge that reads outputs against a case's criteria, a verdict and reason per case)
- rereading_difference (how often the judge's verdict differs when it reads the same output again, on the cases a person also read)
- person_disagreement (the judge's disagreement with a person, from second reading)
- confirmed_breaches (gate breaches confirmed by the second model)

**Effects:** none_beyond_judgement (none beyond the judgement it returns)

**Usage notes:** Give the same criteria to every piece of work that is to be compared, and ask for a rater who did not write the work when the judgement must be objective. Second reading is done by the solution `check-a-decision-with-independent-views` (the vote of independent views). Limitations of the model judge: a judge may prefer output that fits the criteria's words over output that serves the person, which second reading shows; criteria that misstate the need are scored wrong until corrected.

**Application question:** What do you want judged, what makes it good, and whose view should the judge take?

**Problem ids:**
- [hprob-answers-outrun-their-evidence](../../SPECS.md#hprob-answers-outrun-their-evidence) (Answers outrun their evidence)
- [hprob-one-quality-standard-for-everyone](#hprob-one-quality-standard-for-everyone) (Quality judged by one fixed standard)
- [hprob-judgement-built-into-each-method-and-product](../../../SPECS.md#hprob-judgement-built-into-each-method-and-product) (Judgement built into each method and product)

**Ideal ids:**
- [hideal-answers-stay-within-evidence](../../SPECS.md#hideal-answers-stay-within-evidence) (Answers stay within their evidence)
- [hideal-quality-is-per-profile](#hideal-quality-is-per-profile) (Quality is judged per profile)
- [hideal-shared-measured-judgement](../../../SPECS.md#hideal-shared-measured-judgement) (Shared, measured judgement)

**Metric ids:**
- [metric-response-quality](#metric-for-judge-response-quality)

**Implementations:**
- [evidence_check](#judge-response-qualityevidence_check) (Links Held to Their Evidence)
- [date_arithmetic](#judge-response-qualitydate_arithmetic) (Day Counts That Match the Calendar)
- [em_dash_free](#judge-response-qualityem_dash_free) (No Em Dash)
- [grounded_figures](#judge-response-qualitygrounded_figures) (Figures Held to Their Evidence)
- [levelled_rating](#judge-response-qualitylevelled_rating) (Rating on a Stated Scale)
- [claim_support](#judge-response-qualityclaim_support) (Claim-Support Check)

**Interface name:** ResponseJudging

**Selected:** [evidence_check](#judge-response-qualityevidence_check) (Links Held to Their Evidence)

**Authoritative metric id:** [metric-response-quality](#metric-for-judge-response-quality)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Tags:** text` to fill one): Tags.

## Implementations

### judge-response-quality:evidence_check

<!-- esoi-base: name=ff25eaf2 description=6820c224 advantages=8f42a10c disadvantages=1ecc7a51 artifacts=98c98dbf solution_id=20157bc7 -->

**Name:** Links Held to Their Evidence

**Description:** Finds every link in an answer and reports each one the evidence text does not contain.

**Advantages:** Deterministic and free: no model call, no network.

**Disadvantages:** It checks links only, not whether a claim without a link is true.

**Artifacts:**
- [hubofhubs/intelligence/critical_thinking/response_quality/evidence_check.py](evidence_check.py)

**Solution id:** [judge-response-quality](#judge-response-quality) (Judge response quality)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### judge-response-quality:date_arithmetic

<!-- esoi-base: name=837a1bfe description=d5063838 advantages=e1715d49 disadvantages=41ae265c artifacts=e1d40877 solution_id=20157bc7 -->

**Name:** Day Counts That Match the Calendar

**Description:** Checks each 'N days from today' and each 'N days before/after an event (date)' against the dates the text itself states and the turn's own today.

**Advantages:** Deterministic and free: pure date arithmetic, no model call.

**Disadvantages:** Reports only: which number is wrong is unknown, so it has no safe repair. Judges only the explicit forms.

**Artifacts:**
- [hubofhubs/intelligence/critical_thinking/response_quality/date_arithmetic.py](date_arithmetic.py)

**Solution id:** [judge-response-quality](#judge-response-quality) (Judge response quality)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### judge-response-quality:em_dash_free

<!-- esoi-base: name=d17cdaad description=3313c343 advantages=7c3fa213 disadvantages=b7eee3a3 artifacts=aa734f0f solution_id=20157bc7 -->

**Name:** No Em Dash

**Description:** Finds every em dash in a response; its repair rewrites each with the punctuation its place needs (parentheses, colon, 'to', comma).

**Advantages:** Deterministic and free; the repair reads punctuation only, never meaning.

**Disadvantages:** Judges one house rule only, not tone in general.

**Artifacts:**
- [hubofhubs/intelligence/critical_thinking/response_quality/em_dash_free.py](em_dash_free.py)

**Solution id:** [judge-response-quality](#judge-response-quality) (Judge response quality)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### judge-response-quality:grounded_figures

<!-- esoi-base: name=63144e75 description=9465e1c9 advantages=400762fb disadvantages=899e4990 artifacts=da32da2c solution_id=20157bc7 -->

**Name:** Figures Held to Their Evidence

**Description:** Finds every figure in a response that the evidence text does not hold; its repair takes out the sentence that states one, keeping the rest.

**Advantages:** Deterministic and free: digits only, no meaning read; a reply that would be left empty is kept whole.

**Disadvantages:** Compares whole numbers by their digits, so a figure that is derived (a sum, a rounding) counts as unsupported.

**Artifacts:**
- [hubofhubs/intelligence/critical_thinking/response_quality/figure_grounding.py](figure_grounding.py)

**Solution id:** [judge-response-quality](#judge-response-quality) (Judge response quality)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### judge-response-quality:levelled_rating

<!-- esoi-base: name=75cc96d1 description=0fb740d2 advantages=7525e53e disadvantages=e8272e8e artifacts=6671cc1d solution_id=20157bc7 uses_solution_ids=b6c95c58 -->

**Name:** Rating on a Stated Scale

**Description:** A model reads the work, the questions and what each level of the scale means, and answers each question with one level and one reason, quoting the work wherever the level is below the top. It is told whose perspective to take and is given that person's background and earlier feedback.

**Advantages:** Serves the idea, review and trial tiers of any metric in the metric's own words, so a rating means what the metric says it means. A rater that did not write the work can be asked for, which a writer rating its own work cannot give.

**Disadvantages:** One model call for each rating. A rater that has seen the work or its author's reasoning is lenient.

**Artifacts:**
- [hubofhubs/intelligence/critical_thinking/response_quality/levelled_rating.py](levelled_rating.py)

**Solution id:** [judge-response-quality](#judge-response-quality) (Judge response quality)

**Uses solution ids:**
- [send-model-calls-through-one-path](../../../world/SPECS.md#send-model-calls-through-one-path) (Send model calls through one path)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

### judge-response-quality:claim_support

<!-- esoi-base: name=934f389c description=80e722ab advantages=df82af35 disadvantages=37aa5440 solution_id=20157bc7 uses_solution_ids=3eb2917e -->

**Name:** Claim-Support Check

**Description:** Splits the output into the claims it makes, finds for each the record that supports it, and marks each claim supported, contradicted or unsupported. Per output it passes only when every claim is supported. A sample is split and marked again by a second reader. Not selected and no code yet. The deterministic arms (grounded figures, evidence check, citations) stay as cheap pre-checks before it.

**Advantages:** Checks claims that carry no link or figure, which the deterministic arms cannot see, and names the record each claim rests on.

**Disadvantages:** A claim the splitter misses is not checked; a claim supported by a wrong record passes. Reading by a model costs calls that the pre-checks do not.

**Solution id:** [judge-response-quality](#judge-response-quality) (Judge response quality)

**Uses solution ids:**
- [send-model-calls-through-one-path](../../../world/SPECS.md#send-model-calls-through-one-path) (Send model calls through one path)
- [check-a-decision-with-independent-views](../decision_check/SPECS.md#check-a-decision-with-independent-views) (Check a decision with independent views)

> Not filled in (add a line such as `**Artifacts:** text` to fill one): Artifacts, Sub intent.

## Metrics

### Metric for Judge response quality

<!-- esoi-base: purpose=d6dc835f limitations=13fd8892 cascading_conditionals=835af2bc formula=b802b04e cascading_conditionals_when=01364918 solution_ids=20157bc7 measuring_solution_ids=df7138e5 ideal_ids=21d54253 command=e558c8f3 parent_metric_ids=22b78ed3 -->

**Metric id:** metric-response-quality · **Measures:** [judge-response-quality](#judge-response-quality)

**Formula:** [(measurement-harness, 0.3333), (labelled-answer-check, 0.3333), (resource-metering, 0.3333)]

> **Measured by:**
>
> - **measurement-harness** ([measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness))
> - **labelled-answer-check** ([labelled-answer-check](../../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check))
> - **resource-metering** ([resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering))

**Purpose:** A quality profile is a named set of criteria with weights and target values. A profile change is a new version of the metric, so scores under different profiles are never mixed. The leaderboard compares judge-response-quality methods under each profile, the default profile first. The default profile draws on public judge-response-quality recommendations and evaluations (see the Response Quality area of the registry). First stage: fifteen invented, neutral responses with the evidence text they are held to (evaluation/response_quality/build_cases.py), in four families (figure, dash, date, link) plus a clean one; each arm must report exactly the findings the rule of the case gives and nothing for the rules it does not judge. The weights and budgets are fixed in esoi.toml before any arm is scored. Cannot see: Few cases, all invented to exercise one rule each, and they cover the criteria that have an arm (faithfulness to evidence, tone fit); the other criteria of the default profile are not measured. The repair of an arm is covered by its own tests, not by this score.

**Limitations:** Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:**
- free [sample=full | real=no | gate=competitive | tier=2]
  - **When:** the arm and its rivals were recorded on the same cases
- one [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **When:** the cases without a model call pass: one real case runs end to end and is read by the intent owner

**Solution ids:**
- [judge-response-quality](#judge-response-quality) (Judge response quality)

**Measuring solution ids:**
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [labelled-answer-check](../../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)
- [resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)

**Ideal ids:**
- [hideal-answers-stay-within-evidence](../../SPECS.md#hideal-answers-stay-within-evidence) (Answers stay within their evidence)

**Command:** esoi run response_quality --impl evidence_check; esoi run response_quality --impl grounded_figures; esoi run response_quality --impl em_dash_free; esoi run response_quality --impl date_arithmetic

**Parent metric ids:**
- [metric-critical-thinking](../../SPECS.md#metric-for-think-critically-about-a-request)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters.
