# Response Quality

**Purpose:** Judge a piece of work against the criteria that apply to it.

Breadcrumb: [Top](../../../../esoi/README.md) > [How the AI processes information](../../README.md) > [Holding a request to a measure by reasoned judgement](../README.md) > Response Quality

Part of [Holding a request to a measure by reasoned judgement](../README.md)

## Response Quality (`response-quality`)

- Out of scope: Deciding what the criteria should be, and whether a goal was met.
- Delegates to: representatives, guidance, prioritization, feedback-learning, goal-completion, decision-check
- Entry call: `hubofhubs.run("response-quality", ...)`
- Selected implementation: Links held to their evidence (`evidence_check`)
- Metric: Judgements that land where the asker's own would
- Implemented by: [`hubofhubs/intelligence/__init__.py`](../../__init__.py), [`hubofhubs/intelligence/critical_thinking/__init__.py`](../__init__.py), [`hubofhubs/intelligence/critical_thinking/decision_check/__init__.py`](../decision_check/__init__.py), [`hubofhubs/intelligence/critical_thinking/decision_check/agreement.py`](../decision_check/agreement.py), [`hubofhubs/intelligence/critical_thinking/decision_check/checks.py`](../decision_check/checks.py), [`hubofhubs/intelligence/critical_thinking/decision_check/interface.py`](../decision_check/interface.py), [`hubofhubs/intelligence/critical_thinking/decision_check/mistakes.py`](../decision_check/mistakes.py), [`hubofhubs/intelligence/critical_thinking/decision_check/remainder.py`](../decision_check/remainder.py) and 329 more

### Top implementations of Response Quality

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Day counts that match the calendar (`date_arithmetic`) | score 1.00 (15 of 15 cases) | free |  |
| 2 | No em dash (`em_dash_free`) | score 1.00 (15 of 15 cases) | free |  |
| 3 | Links held to their evidence (`evidence_check`) | score 1.00 (15 of 15 cases) | free | selected |

The one in use is chosen at the deciding stage of the cascade (see the leaderboard), which can differ from the latest run ranked here.

1 more compared; the full list is in the results log.

**How it is scored:** Judgements that land where the asker's own would. Ensures a judgement of a piece of work lands where the asker's own judgement would, on the asker's own criteria, so it can stand in for theirs.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Links held to their evidence | `response-quality:evidence_check` | Finds every link in an answer and reports each one the evidence text does not contain. | [`evidence_check.py`](evidence_check.py) | selected |
| Day counts that match the calendar | `response-quality:date_arithmetic` | Checks each 'N days from today' and each 'N days before/after an event (date)' against the dates the text itself states and the turn's own today. | [`date_arithmetic.py`](date_arithmetic.py) |  |
| No em dash | `response-quality:em_dash_free` | Finds every em dash in a response; its repair rewrites each with the punctuation its place needs (parentheses, colon, 'to', comma). | [`em_dash_free.py`](em_dash_free.py) |  |
| Figures held to their evidence | `response-quality:grounded_figures` | Finds every figure in a response that the evidence text does not hold; its repair takes out the sentence that states one, keeping the rest. | [`figure_grounding.py`](figure_grounding.py) |  |
| Rating on a stated scale | `response-quality:levelled_rating` | A model reads the work, the questions and what each level of the scale means, and answers each question with one level and one reason, quoting the work wherever the level is below the top. It is told whose perspective to take and is given that person's background and earlier feedback. | [`levelled_rating.py`](levelled_rating.py) |  |
| Claim-support check | `response-quality:claim_support` | Splits the output into the claims it makes, finds for each the record that supports it, and marks each claim supported, contradicted or unsupported. Per output it passes only when every claim is supported. A sample is split and marked again by a second reader. Not selected and no code yet. The deterministic arms (grounded figures, evidence check, citations) stay as cheap pre-checks before it. | no code yet |  |

## Metrics

- Judgements that land where the asker's own would (`metric-response-quality`): Ensures a judgement of a piece of work lands where the asker's own judgement would, on the asker's own criteria, so it can stand in for theirs. (leader `date_arithmetic`, 15 of 15 cases)

## Problems

- Quality judged by one fixed standard (`hprob-one-quality-standard-for-everyone`): Response quality is usually judged by one fixed standard, though what counts as high quality depends on the person, the situation and the goals above the request.

## Ideals

- Quality is judged per profile (`hideal-quality-is-per-profile`): A response is high quality by the standard of the person and situation it serves, and good by default for someone who has said nothing yet.

## Where to go next

- Up: [hubofhubs](../../../README.md)
- Intent: [Holding a request to a measure by reasoned judgement](../README.md)
- Repository: [top README](../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
