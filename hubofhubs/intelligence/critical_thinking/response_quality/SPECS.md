# Specifications of response_quality

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Holding a request to a measure](../SPECS.md#critical_thinking)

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

<!-- esoi-base: name=d76061a6 description=1455e73d purpose=b4207618 approach=1d57d0ea out_of_scope=41c55e50 measures_of_success=4d752d18 milestones=801e8280 parameters=903ea500 inputs=50355a23 outputs=fc96a17f effects=f798d6d9 problem_ids=a11e7c0d ideal_ids=e1634683 metric_ids=0694b7d1 implementations=fe0f76f3 usage_notes=269031dd interface_name=91a80d5c selected=dcff1939 authoritative_metric_id=0694b7d1 delegates_to=6f40aeac milestones_sentence=d26ac28f -->

> Chosen now: [Links held to their evidence](#response-qualityevidence_check) (it is the one selected). [Day counts that match the calendar](#response-qualitydate_arithmetic) is a challenger at free.

**Name**: Response Quality

**Description**: Judges a response against a quality profile: a named set of criteria with weights and target values. The profile is resolved for each request from the Representative, Guidance and Prioritization, and falls back to a default profile. Each arm judges one criterion and can also repair: links held to the evidence, figures held to the evidence, no em dash, and day counts that match the calendar.

**Purpose**: Judge a response against the quality profile that applies to this request.

**Approach**: Resolve the profile, judge each criterion, and report one balanced score per profile.

**Out of scope**: A person's own profile (Representatives own that), context-specific criteria (Guidance owns those), translating implied priorities into weights (Prioritization owns that), updating a profile from feedback (Feedback Learning owns that) and whether the goal was met (Goal Completion).

**Measures of success**: One balanced score for each quality profile, with the weights and targets of the profile fixed before any method is scored.

**Milestones**:
- balanced-score-quality
  - **Sentence**: One balanced score for each quality profile, with the weights and targets of the profile fixed before any method is scored (authoritative metric metric-response-quality).

**Parameters**: None.

**Inputs**: A response, the evidence behind it and the resolved quality profile (the default profile when none is given).

**Outputs**: The findings against each criterion of the profile; an empty list means the response held.

**Effects**: Reads and writes nothing itself: it calls the entry points of the parts it uses.

**Problem ids**:
- [hprob-answers-outrun-their-evidence](../../SPECS.md#hprob-answers-outrun-their-evidence) (Answers outrun their evidence)
- [hprob-one-quality-standard-for-everyone](#hprob-one-quality-standard-for-everyone) (Quality judged by one fixed standard)

**Ideal ids**:
- [hideal-answers-stay-within-evidence](../../SPECS.md#hideal-answers-stay-within-evidence) (Answers stay within their evidence)
- [hideal-quality-is-per-profile](#hideal-quality-is-per-profile) (Quality is judged per profile)

**Metric ids**:
- [metric-response-quality](#metric-response-quality) (Balanced score of a response against its quality profile)

**Implementations**:
- [evidence_check](#response-qualityevidence_check) (Links held to their evidence)
- [date_arithmetic](#response-qualitydate_arithmetic) (Day counts that match the calendar)
- [em_dash_free](#response-qualityem_dash_free) (No em dash)
- [grounded_figures](#response-qualitygrounded_figures) (Figures held to their evidence)

**Usage notes**: Each arm judges one criterion; the other criteria of the default profile have no arm yet. A consumer that wants a repair rather than a verdict imports the arm's functions by name from hubofhubs.api (remove_em_dashes, strip_unsupported, evidence_of, day_count_errors, relativize).

**Interface name**: ResponseJudging

**Selected**: [evidence_check](#response-qualityevidence_check) (Links held to their evidence)

**Authoritative metric id**: [metric-response-quality](#metric-response-quality) (Balanced score of a response against its quality profile)

**Delegates to**:
- [representatives](../../../consciousness/representatives/SPECS.md#representatives) (Representatives)
- [guidance](../../higher_mind/guidance/SPECS.md#guidance) (Guidance)
- [prioritization](../../../consciousness/prioritization/SPECS.md#prioritization) (Prioritization)
- [feedback-learning](../../../consciousness/feedback_learning/SPECS.md#feedback-learning) (Feedback Learning)
- [goal-completion](../goal_completion/SPECS.md#goal-completion) (Goal Completion)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Application question**: text` to fill one): Application question, Application answer, Certainty, Knowledge, Tags, Change driver.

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

## Metrics

### metric-response-quality

<!-- esoi-base: name=1c7dd223 purpose=4d752d18 record=b4846f03 limitations=45cdfce4 cascading_conditionals=d0d53fab cascading_conditionals_when=2b7ff49e solution_ids=8f52b97e ideal_ids=21d54253 command=e558c8f3 parent_metric_ids=22b78ed3 -->

**Name**: Balanced score of a response against its quality profile

**Purpose**: One balanced score for each quality profile, with the weights and targets of the profile fixed before any method is scored.

**Record**: A quality profile is a named set of criteria with weights and target values. A profile change is a new version of the metric, so scores under different profiles are never mixed. The leaderboard compares response-quality methods under each profile, the default profile first. The default profile draws on public response-quality recommendations and evaluations (see the Response Quality area of the registry). First stage: fifteen invented, neutral responses with the evidence text they are held to (evaluation/response_quality/build_cases.py), in four families (figure, dash, date, link) plus a clean one; each arm must report exactly the findings the rule of the case gives and nothing for the rules it does not judge. The weights and budgets are fixed in esoi.toml before any arm is scored.

**Limitations**: Few cases, all invented to exercise one rule each, and they cover the criteria that have an arm (faithfulness to evidence, tone fit); the other criteria of the default profile are not measured. The repair of an arm is covered by its own tests, not by this score.

**Cascading conditionals**:
- free [sample=full | real=no | gate=competitive | tier=2]
  - **When**: the arm and its rivals were recorded on the same cases

**Solution ids**:
- [response-quality](#response-quality) (Response Quality)

**Ideal ids**:
- [hideal-answers-stay-within-evidence](../../SPECS.md#hideal-answers-stay-within-evidence) (Answers stay within their evidence)

**Command**: esoi run response_quality --impl evidence_check; esoi run response_quality --impl grounded_figures; esoi run response_quality --impl em_dash_free; esoi run response_quality --impl date_arithmetic

**Parent metric ids**:
- [metric-critical-thinking](../../SPECS.md#metric-critical-thinking) (Unmet goals pursued within their budget)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration.
