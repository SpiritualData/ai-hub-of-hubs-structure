# Specifications of response_quality

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Holding a request to a measure by reasoned judgement](../SPECS.md#critical_thinking)

## Problems

### hprob-one-quality-standard-for-everyone

<!-- esoi-base: name=00566140 description=0f64c780 who_has_it=681f9602 significance=17880f5d impediment=b8ddccad workarounds=4dbaa58d solution_ids=8f52b97e ideal_ids=8cc4e9c3 parent_problem_ids=65c534e6 -->

**Name**: Quality judged by one fixed standard

**Description**: Response quality is usually judged by one fixed standard, though what counts as high quality depends on the person, the situation and the goals above the request.

**Who has it**: People whose AI answers well by a standard that is not theirs.

**Significance**: A response can pass every check and still miss what this person needed.

**Impediment**: Preferences are partly implied, change with feedback and differ by context.

**Workarounds**: A fixed rubric or a single judge prompt.

**Solution ids**:
- [response-quality](#response-quality) (Response Quality)

**Ideal ids**:
- [hideal-quality-is-per-profile](#hideal-quality-is-per-profile) (Quality is judged per profile)

**Parent problem ids**:
- [HP5](../../../SPECS.md#hp5) (Parts not judged by what they add to the whole)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints.

## Ideals

### hideal-quality-is-per-profile

<!-- esoi-base: name=0c5071c7 principle=fdb44416 state_description=f09a3fb9 hints_of_measurement=9c029740 problem_ids=40a04692 solution_ids=8f52b97e parent_ideal_ids=38294d4e -->

**Name**: Quality is judged per profile

**Principle**: A response is high quality by the standard of the person and situation it serves, and good by default for someone who has said nothing yet.

**State description**: Quality means what the person would call high quality.

**Hints of measurement**: One balanced score per profile, compared across methods under each profile with the default profile first.

**Problem ids**:
- [hprob-one-quality-standard-for-everyone](#hprob-one-quality-standard-for-everyone) (Quality judged by one fixed standard)

**Solution ids**:
- [response-quality](#response-quality) (Response Quality)

**Parent ideal ids**:
- [HI1](../../../SPECS.md#hi1) (The best option for each case is in use)

## Solutions

### response-quality

<!-- esoi-base: name=d76061a6 description=313e15da purpose=65b267d0 approach=88918557 out_of_scope=80bb344c measures_of_success=52b4d500 milestones=60fad30f parameters=cf707689 inputs=350c24fa outputs=f8c388cf effects=7d9e2234 usage_notes=2ecc66b7 application_question=930587aa problem_ids=c9185f05 ideal_ids=8eb71d9b metric_ids=0694b7d1 implementations=d1d179d1 interface_name=91a80d5c selected=dcff1939 authoritative_metric_id=0694b7d1 delegates_to=3adfd745 milestones_sentence=2e2b503b -->

> Chosen now: [Links held to their evidence](#response-qualityevidence_check) (it is the one selected). [Day counts that match the calendar](#response-qualitydate_arithmetic) is a challenger at free.

**Name**: Response Quality

**Description**: Whatever is to be judged is judged by the asker's own criteria, never by a standard built into the judge: a person's own standard for a reply, or a metric's own questions and scale for a rating. Every judgement gives its reasons and names who judged and from whose perspective.

**Purpose**: Judge a piece of work against the criteria that apply to it.

**Approach**: Judge each criterion on its own stated scale with a reason, from the perspective asked for, and report one weighted score with who judged.

**Out of scope**: Deciding what the criteria should be, and whether a goal was met.

**Measures of success**: How often a judgement lands where the asker's own would, and how often a fault that is there is found while sound work is left alone.

**Milestones**:
- balanced-score-quality [metric=metric-response-quality@tier-2]
  - **Sentence**: A set of scripted work with known faults exists, and with no model call the judge of each criterion reports exactly the faults that are there and none for work that is sound.
- rating-lands-with-owner [metric=metric-response-quality@tier-3]
  - **Sentence**: Then, on one real specification, a blind rating on its metric's own scale lands within one level of the intent owner's rating on every question.
- gap-1-pinned-model
  - **Sentence**: The judge model and its version are pinned: levelled_rating.LevelledRating takes a tier, not a pinned model id, and asks through Model Plumbing at that tier, so today neither is pinned.
- gap-2-second-model-for-gate
  - **Sentence**: A breach of a gate counts only when a second, different pinned model agrees: no arm of Response Quality asks a second model, and levelled_rating.LevelledRating.rate returns one rating from one model.
- gap-3-self-and-person-agreement
  - **Sentence**: The judge's disagreement with itself on a second reading of the same output, and with a person, are produced: levelled_rating.LevelledRating.rate and levelled_rating.scored return the levels, reasons and weighted score only, so today neither is counted.

**Parameters**: Whether the judge is kept blind to who wrote the work (yes when none is given). For a judge that reads outputs against a case's criteria: the criteria for each case, written as the need and not as words to include, and checked by someone who did not write them; the judge model and its version, pinned; a second, different pinned model whose agreement a breach of a gate needs.

**Inputs**: The work, the evidence or context behind it, the criteria (each with its weight and a scale whose levels say what they mean), and the person whose perspective the judge takes.

**Outputs**: A level and a one-sentence reason for each criterion, the weighted score, whether it passes, and who judged. For a criterion that can only hold or fail: the faults found, and the work with those faults mended where they can be. For a judge that reads outputs against a case's criteria: a verdict and reason per case; how often the judge's verdict differs when it reads the same output again, on the cases a person also read; its disagreement with a person, from second reading; gate breaches confirmed by the second model.

**Effects**: None beyond the judgement it returns.

**Usage notes**: Give the same criteria to every piece of work that is to be compared, and ask for a rater who did not write the work when the judgement must be objective. Second reading is done by the solution `decision-check` (the vote of independent views). Limitations of the model judge: a judge may prefer output that fits the criteria's words over output that serves the person, which second reading shows; criteria that misstate the need are scored wrong until corrected.

**Application question**: What do you want judged, what makes it good, and whose view should the judge take?

**Problem ids**:
- [hprob-answers-outrun-their-evidence](../../SPECS.md#hprob-answers-outrun-their-evidence) (Answers outrun their evidence)
- [hprob-one-quality-standard-for-everyone](#hprob-one-quality-standard-for-everyone) (Quality judged by one fixed standard)
- [hprob-judgement-built-into-each-method-and-product](../../../SPECS.md#hprob-judgement-built-into-each-method-and-product) (Judgement built into each method and product)

**Ideal ids**:
- [hideal-answers-stay-within-evidence](../../SPECS.md#hideal-answers-stay-within-evidence) (Answers stay within their evidence)
- [hideal-quality-is-per-profile](#hideal-quality-is-per-profile) (Quality is judged per profile)
- [hideal-shared-measured-judgement](../../../SPECS.md#hideal-shared-measured-judgement) (Shared, measured judgement)

**Metric ids**:
- [metric-response-quality](#metric-response-quality)

**Implementations**:
- [evidence_check](#response-qualityevidence_check) (Links held to their evidence)
- [date_arithmetic](#response-qualitydate_arithmetic) (Day counts that match the calendar)
- [em_dash_free](#response-qualityem_dash_free) (No em dash)
- [grounded_figures](#response-qualitygrounded_figures) (Figures held to their evidence)
- [levelled_rating](#response-qualitylevelled_rating) (Rating on a stated scale)
- [claim_support](#response-qualityclaim_support) (Claim-support check)

**Interface name**: ResponseJudging

**Selected**: [evidence_check](#response-qualityevidence_check) (Links held to their evidence)

**Authoritative metric id**: [metric-response-quality](#metric-response-quality)

**Delegates to**:
- [representatives](../../../consciousness/representatives/SPECS.md#representatives) (Representatives)
- [guidance](../../higher_mind/guidance/SPECS.md#guidance) (Guidance)
- [prioritization](../../../consciousness/prioritization/SPECS.md#prioritization) (Prioritization)
- [feedback-learning](../../../consciousness/feedback_learning/SPECS.md#feedback-learning) (Feedback Learning)
- [goal-completion](../goal_completion/SPECS.md#goal-completion) (Goal Completion)
- [decision-check](../decision_check/SPECS.md#decision-check) (Decision Check)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Knowledge**: text` to fill one): Knowledge, Tags, Change driver.

## Implementations

### response-quality:evidence_check

<!-- esoi-base: solution_id=8f52b97e name=96fa95e7 description=6820c224 advantages=8f42a10c disadvantages=1ecc7a51 artifacts=98c98dbf -->

**Solution id**: [response-quality](#response-quality) (Response Quality)

**Name**: Links held to their evidence

**Description**: Finds every link in an answer and reports each one the evidence text does not contain.

**Advantages**: Deterministic and free: no model call, no network.

**Disadvantages**: It checks links only, not whether a claim without a link is true.

**Artifacts**:
- [hubofhubs/intelligence/critical_thinking/response_quality/evidence_check.py](evidence_check.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### response-quality:date_arithmetic

<!-- esoi-base: solution_id=8f52b97e name=480d9802 description=d5063838 advantages=e1715d49 disadvantages=41ae265c artifacts=e1d40877 -->

**Solution id**: [response-quality](#response-quality) (Response Quality)

**Name**: Day counts that match the calendar

**Description**: Checks each 'N days from today' and each 'N days before/after an event (date)' against the dates the text itself states and the turn's own today.

**Advantages**: Deterministic and free: pure date arithmetic, no model call.

**Disadvantages**: Reports only: which number is wrong is unknown, so it has no safe repair. Judges only the explicit forms.

**Artifacts**:
- [hubofhubs/intelligence/critical_thinking/response_quality/date_arithmetic.py](date_arithmetic.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### response-quality:em_dash_free

<!-- esoi-base: solution_id=8f52b97e name=e0f1db91 description=3313c343 advantages=7c3fa213 disadvantages=b7eee3a3 artifacts=aa734f0f -->

**Solution id**: [response-quality](#response-quality) (Response Quality)

**Name**: No em dash

**Description**: Finds every em dash in a response; its repair rewrites each with the punctuation its place needs (parentheses, colon, 'to', comma).

**Advantages**: Deterministic and free; the repair reads punctuation only, never meaning.

**Disadvantages**: Judges one house rule only, not tone in general.

**Artifacts**:
- [hubofhubs/intelligence/critical_thinking/response_quality/em_dash_free.py](em_dash_free.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### response-quality:grounded_figures

<!-- esoi-base: solution_id=8f52b97e name=2fab6ce6 description=9465e1c9 advantages=400762fb disadvantages=899e4990 artifacts=da32da2c -->

**Solution id**: [response-quality](#response-quality) (Response Quality)

**Name**: Figures held to their evidence

**Description**: Finds every figure in a response that the evidence text does not hold; its repair takes out the sentence that states one, keeping the rest.

**Advantages**: Deterministic and free: digits only, no meaning read; a reply that would be left empty is kept whole.

**Disadvantages**: Compares whole numbers by their digits, so a figure that is derived (a sum, a rounding) counts as unsupported.

**Artifacts**:
- [hubofhubs/intelligence/critical_thinking/response_quality/figure_grounding.py](figure_grounding.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### response-quality:levelled_rating

<!-- esoi-base: solution_id=8f52b97e name=07e7893b description=0fb740d2 advantages=7525e53e disadvantages=e8272e8e artifacts=6671cc1d uses_solution_ids=a154addd -->

**Solution id**: [response-quality](#response-quality) (Response Quality)

**Name**: Rating on a stated scale

**Description**: A model reads the work, the questions and what each level of the scale means, and answers each question with one level and one reason, quoting the work wherever the level is below the top. It is told whose perspective to take and is given that person's background and earlier feedback.

**Advantages**: Serves the idea, review and trial tiers of any metric in the metric's own words, so a rating means what the metric says it means. A rater that did not write the work can be asked for, which a writer rating its own work cannot give.

**Disadvantages**: One model call for each rating. A rater that has seen the work or its author's reasoning is lenient.

**Artifacts**:
- [hubofhubs/intelligence/critical_thinking/response_quality/levelled_rating.py](levelled_rating.py)

**Uses solution ids**:
- [model-plumbing](../../../world/SPECS.md#model-plumbing) (Model Plumbing)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent.

### response-quality:claim_support

<!-- esoi-base: solution_id=8f52b97e name=d008b219 description=80e722ab advantages=df82af35 disadvantages=37aa5440 uses_solution_ids=d6cd3416 -->

**Solution id**: [response-quality](#response-quality) (Response Quality)

**Name**: Claim-support check

**Description**: Splits the output into the claims it makes, finds for each the record that supports it, and marks each claim supported, contradicted or unsupported. Per output it passes only when every claim is supported. A sample is split and marked again by a second reader. Not selected and no code yet. The deterministic arms (grounded figures, evidence check, citations) stay as cheap pre-checks before it.

**Advantages**: Checks claims that carry no link or figure, which the deterministic arms cannot see, and names the record each claim rests on.

**Disadvantages**: A claim the splitter misses is not checked; a claim supported by a wrong record passes. Reading by a model costs calls that the pre-checks do not.

**Uses solution ids**:
- [model-plumbing](../../../world/SPECS.md#model-plumbing) (Model Plumbing)
- [decision-check](../decision_check/SPECS.md#decision-check) (Decision Check)

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent.

## Metrics

### metric-response-quality

<!-- esoi-base: record=c594292b cascading_conditionals=835af2bc cascading_conditionals_when=01364918 solution_ids=8f52b97e measuring_solution_ids=df7138e5 parameters=8b50f095 ideal_ids=21d54253 command=e558c8f3 parent_metric_ids=22b78ed3 -->

**Name**:

**Purpose**:

**Record**: A quality profile is a named set of criteria with weights and target values. A profile change is a new version of the metric, so scores under different profiles are never mixed. The leaderboard compares response-quality methods under each profile, the default profile first. The default profile draws on public response-quality recommendations and evaluations (see the Response Quality area of the registry). First stage: fifteen invented, neutral responses with the evidence text they are held to (evaluation/response_quality/build_cases.py), in four families (figure, dash, date, link) plus a clean one; each arm must report exactly the findings the rule of the case gives and nothing for the rules it does not judge. The weights and budgets are fixed in esoi.toml before any arm is scored. Cannot see: Few cases, all invented to exercise one rule each, and they cover the criteria that have an arm (faithfulness to evidence, tone fit); the other criteria of the default profile are not measured. The repair of an arm is covered by its own tests, not by this score.

**Cascading conditionals**:
- free [sample=full | real=no | gate=competitive | tier=2]
  - **When**: the arm and its rivals were recorded on the same cases
- one [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **When**: the cases without a model call pass: one real case runs end to end and is read by the intent owner

**Solution ids**:
- [response-quality](#response-quality) (Response Quality)

**Measuring solution ids**:
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [labelled-answer-check](../../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)
- [resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)

**Parameters**: {"measurement-harness": "A case passes when the arm reports exactly the findings the rule of the case gives and nothing for the rules it does not judge. First stage: fifteen invented, neutral responses with the evidence text they are held to, in four families (figure, dash, date, link) plus a clean one. A profile change is a new version of the metric, so scores under different profiles are never mixed.", "labelled-answer-check": "The expected findings of each case, fixed before scoring. The default profile draws on public response-quality recommendations; the criteria with no arm (all but faithfulness to evidence and tone fit) are not measured.", "resource-metering": "Per case at most $0.001 and 1 seconds ([balance.response_quality] in esoi.toml); an arm that spends the whole of either gets zero for it."}

**Ideal ids**:
- [hideal-answers-stay-within-evidence](../../SPECS.md#hideal-answers-stay-within-evidence) (Answers stay within their evidence)

**Command**: esoi run response_quality --impl evidence_check; esoi run response_quality --impl grounded_figures; esoi run response_quality --impl em_dash_free; esoi run response_quality --impl date_arithmetic

**Parent metric ids**:
- [metric-critical-thinking](../../SPECS.md#metric-critical-thinking)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration.
