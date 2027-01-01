# Choose approaches by likelihood

Breadcrumb: [Top](../../../../esoi/README.md) > [Intelligence](../../README.md) > [Critical Thinking](../README.md) > Choose approaches by likelihood

Part of [Critical Thinking](../README.md)

## [Choose approaches by likelihood](README.md) ([`choose-approaches-by-likelihood`](SPECS.md#choose-approaches-by-likelihood))

- **Used by:** [Think critically about a request](../../SPECS.md#think-critically-about-a-request)
- **Entry call:** `hubofhubs.run("choose-approaches-by-likelihood", ...)`
- **Selected implementation:** **[Forecast Choice](SPECS.md#choose-approaches-by-likelihoodforecast_choice):** A candidate that breaks a settled rule is out, on its own quoted words and a second call asked only that. Each rater then reads one candidate at a time and gives three parts (effectiveness for the decision's ideals, the perspectives it answers, and whether what would carry it works here) a level with a reason. ESOI's forecast turns the levels into a likelihood, updated on recorded outcomes. Candidates are compared only on parts all of them could be rated on. The highest is chosen; when others reach the same level the best few are put head to head, an ideal counting only when every rater agrees in both orders, and otherwise the answer is a tie.
- **Metric:** **[Measure likelihood calibration](SPECS.md#metric-for-choose-approaches-by-likelihood):** How often the design chosen before any candidate ran is the one that later proved best, how far two raters who did not see each other agree on each candidate, and how close the stated likelihoods come to what happened.
  - **Formula:** [(labelled-answer-check, 0.5), (second-reading, 0.25), (measure-likelihood-calibration, 0.25)]
  - **Measured by:**
    - **[labelled-answer-check](../../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)**
    - **[second-reading](../../../self/integrity/measuring_methods/SPECS.md#second-reading)**
    - **[Measure likelihood calibration](../../../self/integrity/measuring_methods/SPECS.md#measure-likelihood-calibration)**
- Implemented by: [`hubofhubs/intelligence/critical_thinking/approach_choice/__init__.py`](__init__.py), [`hubofhubs/intelligence/critical_thinking/approach_choice/design_choice_scale.csv`](design_choice_scale.csv), [`hubofhubs/intelligence/critical_thinking/approach_choice/forecast_choice.py`](forecast_choice.py), [`hubofhubs/intelligence/critical_thinking/approach_choice/interface.py`](interface.py), [`hubofhubs/intelligence/critical_thinking/approach_choice/tests/test_forecast_choice.py`](tests/test_forecast_choice.py), [`hubofhubs/intelligence/__init__.py`](../../__init__.py), [`hubofhubs/intelligence/critical_thinking/__init__.py`](../__init__.py), [`hubofhubs/intelligence/critical_thinking/context_sufficiency/__init__.py`](../context_sufficiency/__init__.py) and 430 more

### Top implementations of Choose approaches by likelihood

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Forecast Choice (`forecast_choice`) | score 1.00 (11 of 11 cases) | free | selected |
| 2 | First Named (`first_named`) | score 0.30 (0 of 11 cases) | n/a |  |

How sure: the lead of `forecast_choice` is large enough to expect it on other cases like these.

**How it is scored:** **[Measure likelihood calibration](SPECS.md#metric-for-choose-approaches-by-likelihood)**. How often the design chosen before any candidate ran is the one that later proved best, how far two raters who did not see each other agree on each candidate, and how close the stated likelihoods come to what happened.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Forecast Choice](SPECS.md#choose-approaches-by-likelihoodforecast_choice)** | `choose-approaches-by-likelihood:forecast_choice` | A candidate that breaks a settled rule is out, on its own quoted words and a second call asked only that. Each rater then reads one candidate at a time and gives three parts (effectiveness for the decision's ideals, the perspectives it answers, and whether what would carry it works here) a level with a reason. ESOI's forecast turns the levels into a likelihood, updated on recorded outcomes. Candidates are compared only on parts all of them could be rated on. The highest is chosen; when others reach the same level the best few are put head to head, an ideal counting only when every rater agrees in both orders, and otherwise the answer is a tie. | [`forecast_choice.py`](forecast_choice.py) | selected | none |
| **[First Named](SPECS.md#choose-approaches-by-likelihoodfirst_named)** | `choose-approaches-by-likelihood:first_named` | The first candidate named is taken and the others are not weighed. | [`forecast_choice.py`](forecast_choice.py) |  | none |

## Metrics

- **[Measure likelihood calibration](SPECS.md#metric-for-choose-approaches-by-likelihood):** How often the design chosen before any candidate ran is the one that later proved best, how far two raters who did not see each other agree on each candidate, and how close the stated likelihoods come to what happened. (leader `forecast_choice`, 11 of 11 cases)

## Where to go next

- Up: [hubofhubs](../../../README.md)
- Intent: [Critical Thinking](../README.md)
- Repository: [top README](../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
