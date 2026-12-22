# Specifications of approach_choice

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Critical Thinking](../SPECS.md#critical_thinking)

## Solutions

### choose-approaches-by-likelihood

<!-- esoi-base: name=35a8e0a9 metric_ids=ddf19988 implementations=c18a33e2 interface_name=05bc3045 selected=ba5009ee authoritative_metric_id=ddf19988 adopts=39a83a15 -->

> Chosen now: [Forecast Choice](#choose-approaches-by-likelihoodforecast_choice) (it is the one selected and the metric determines it best, 11 of 11 cases).

**Name:** Choose approaches by likelihood

**Approach:**

**Purpose:**

**Description:**

**Measures of success:**

**Milestones:**

**Metric ids:**
- [metric-choose-approaches-by-likelihood](#metric-for-choose-approaches-by-likelihood)

**Implementations:**
- [forecast_choice](#choose-approaches-by-likelihoodforecast_choice) (Forecast Choice)
- [first_named](#choose-approaches-by-likelihoodfirst_named) (First Named)

**Interface name:** ApproachChoosing

**Selected:** [forecast_choice](#choose-approaches-by-likelihoodforecast_choice) (Forecast Choice)

**Authoritative metric id:** [metric-choose-approaches-by-likelihood](#metric-for-choose-approaches-by-likelihood)

**Adopts:** @esoi/approach-choice

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Out of scope:** text` to fill one): Out of scope, Knowledge, Tags, Parameters, Inputs, Outputs, Effects, Usage notes, Application question, Problem ids, Ideal ids.

## Implementations

### choose-approaches-by-likelihood:forecast_choice

<!-- esoi-base: name=bb1158d2 description=3f82b3e1 advantages=ad11ac79 disadvantages=7a7b9c78 artifacts=72555fb3 solution_id=eb93b629 -->

**Name:** Forecast Choice

**Description:** A candidate that breaks a settled rule is out, on its own quoted words and a second call asked only that. Each rater then reads one candidate at a time and gives three parts (effectiveness for the decision's ideals, the perspectives it answers, and whether what would carry it works here) a level with a reason. ESOI's forecast turns the levels into a likelihood, updated on recorded outcomes. Candidates are compared only on parts all of them could be rated on. The highest is chosen; when others reach the same level the best few are put head to head, an ideal counting only when every rater agrees in both orders, and otherwise the answer is a tie.

**Advantages:** The reasons and the likelihood are written down before anything is built, so a wrong choice can be traced to the part that was misread. It says when the ratings do not separate the candidates.

**Disadvantages:** About twenty calls when the best are close. It reads only the facts it is given. On its first real decision it ruled the weakest design out every time and separated the best three only in some runs.

**Artifacts:**
- [hubofhubs/intelligence/critical_thinking/approach_choice/forecast_choice.py::ForecastChoice](forecast_choice.py)
- [hubofhubs/intelligence/critical_thinking/approach_choice/design_choice_scale.csv](design_choice_scale.csv)

**Solution id:** [choose-approaches-by-likelihood](#choose-approaches-by-likelihood) (Choose approaches by likelihood)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### choose-approaches-by-likelihood:first_named

<!-- esoi-base: name=f6a68db8 description=4bc8419a advantages=5a2afe07 disadvantages=e310a969 artifacts=fe84b56e solution_id=eb93b629 -->

**Name:** First Named

**Description:** The first candidate named is taken and the others are not weighed.

**Advantages:** Costs nothing.

**Disadvantages:** Leaves no reason, no likelihood and nothing a later outcome could correct.

**Artifacts:**
- [hubofhubs/intelligence/critical_thinking/approach_choice/forecast_choice.py::FirstNamed](forecast_choice.py)

**Solution id:** [choose-approaches-by-likelihood](#choose-approaches-by-likelihood) (Choose approaches by likelihood)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

## Metrics

### Metric for Choose approaches by likelihood

<!-- esoi-base: purpose=0690d3f9 limitations=3b7e8c4f cascading_conditionals=2be4b7eb formula=ebe1700a cascading_conditionals_instruction=e8e73c88 cascading_conditionals_pass=f6e4cda3 cascading_conditionals_when=19a36073 solution_ids=eb93b629 measuring_solution_ids=2b5c10da command=65e6f7ec parent_metric_ids=22b78ed3 -->

**Metric id:** metric-choose-approaches-by-likelihood · **Measures:** [choose-approaches-by-likelihood](#choose-approaches-by-likelihood)

**Formula:** [(labelled-answer-check, 0.5), (second-reading, 0.25), (measure-likelihood-calibration, 0.25)]

> **Measured by:**
>
> - **labelled-answer-check** ([labelled-answer-check](../../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check))
> - **second-reading** ([second-reading](../../../self/integrity/measuring_methods/SPECS.md#second-reading))
> - **Measure likelihood calibration** ([measure-likelihood-calibration](../../../self/integrity/measuring_methods/SPECS.md#measure-likelihood-calibration))

**Purpose:** How often the design chosen before any candidate ran is the one that later proved best, how far two raters who did not see each other agree on each candidate, and how close the stated likelihoods come to what happened.

**Limitations:** Formula weights: choosing the design that proved best matters more than agreement and calibration, and how much more is not known, so it is a node of its own with half the weight and the other two share the rest (ESOI Weighing D4, D3). Written cases show that the rule holds, never that a real rater reads a design well. A design nobody built has no outcome, so the best candidate can be one that was never tried. Two raters of one model family can share a blind spot, and whoever writes the facts can lean the choice.

**Cascading conditionals:**
- free [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction:** Eleven written decisions with scripted raters (evaluation/approach_choice): the candidate chosen, how it was settled and what was ruled out equal what is expected.
  - **Pass:** Every case.
  - **When:** a change to the arm or the scale
- one [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **Instruction:** One real decision with two raters, run twice, read by whoever owns it.
  - **Pass:** No settled rule is broken by the choice, no part is disputed, and both runs choose the same candidate.
  - **When:** the free stage passes
- past-decisions [sample=sample:30 | real=yes | gate=competitive | tier=4]
  - **Instruction:** Thirty decisions already made and since lived with, each labelled with the candidate that proved best by the metric of the solution it was for, given with only the facts known at the time.
  - **Pass:** The share chosen right is above the baseline that takes the first candidate named.
  - **When:** thirty past decisions are labelled
- calibration [sample=full | real=yes | tier=final]
  - **Instruction:** The outcome of each recorded choice, taken from the metric of the solution the design was for, against the likelihood stated for it, level by level.
  - **Pass:** Each level's observed share lies within the 90% interval of its stated prior.
  - **When:** twenty outcomes are recorded, and on each twenty after

**Solution ids:**
- [choose-approaches-by-likelihood](#choose-approaches-by-likelihood) (Choose approaches by likelihood)

**Measuring solution ids:**
- [labelled-answer-check](../../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)
- [second-reading](../../../self/integrity/measuring_methods/SPECS.md#second-reading)
- [measure-likelihood-calibration](../../../self/integrity/measuring_methods/SPECS.md#measure-likelihood-calibration) (Measure likelihood calibration)

**Command:** esoi run approach_choice --impl forecast_choice; esoi run approach_choice --impl first_named

**Parent metric ids:**
- [metric-critical-thinking](../../SPECS.md#metric-for-think-critically-about-a-request)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters, Ideal ids.
