# Judge response quality

**Purpose:** Judge a piece of work against the criteria that apply to it.

Breadcrumb: [Top](../../../../esoi/README.md) > [Intelligence](../../README.md) > [Critical Thinking](../README.md) > Judge response quality

Part of [Critical Thinking](../README.md)

## [Judge response quality](README.md) ([`judge-response-quality`](SPECS.md#judge-response-quality))

**Approach:** Judge each criterion on its own stated scale with a reason, from the perspective asked for, and report one weighted score with who judged.

**Application question:** What must every answer meet, and should the judge know who wrote it?

**Out of scope:** Deciding what the criteria should be, and whether a goal was met.

- **Problems:**
  - **[Answers outrun their evidence](../../SPECS.md#hprob-answers-outrun-their-evidence):** AI answers often claim more than the evidence behind them supports, and the reader cannot tell which claim is unsupported.
  - **[Quality judged by one fixed standard](SPECS.md#hprob-one-quality-standard-for-everyone):** Response quality is usually judged by one fixed standard, though what counts as high quality depends on the person, the situation and the goals above the request.
  - **[Judgement built into each method and product](../../../SPECS.md#hprob-judgement-built-into-each-method-and-product):** A method or a product that needs an AI's judgement (a rating against criteria, a person simulated, a correction recognised) builds its own model calls for it, so the same judgement is made differently in each place and improves in none.
- **Ideals:**
  - **[Answers stay within their evidence](../../SPECS.md#hideal-answers-stay-within-evidence):** Every claim in an answer is supported by evidence the reader can open, or is marked as unsupported.
  - **[Quality is judged per profile](SPECS.md#hideal-quality-is-per-profile):** A response is high quality by the standard of the person and situation it serves, and good by default for someone who has said nothing yet.
  - **[Shared, measured judgement](../../../SPECS.md#hideal-shared-measured-judgement):** A judgement is most trustworthy when its question belongs to whoever asks and its answer comes from the best measured way of answering that anyone knows.
- **Uses:** [Send model calls through one path](../../../world/SPECS.md#send-model-calls-through-one-path), [Check a decision with independent views](../decision_check/README.md)
- **Used by:** [Plan and respond to a request](../../SPECS.md#plan-and-respond-to-a-request), [Think critically about a request](../../SPECS.md#think-critically-about-a-request), [Verify system integrity](../../../self/integrity/README.md)
- **Entry call:** `hubofhubs.run("judge-response-quality", ...)`
- **Selected implementation:** **[Links Held to Their Evidence](SPECS.md#judge-response-qualityevidence_check):** Finds every link in an answer and reports each one the evidence text does not contain.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-judge-response-quality):** A quality profile is a named set of criteria with weights and target values. A profile change is a new version of the metric, so scores under different profiles are never mixed. The leaderboard compares judge-response-quality methods under each profile, the default profile first. The default profile draws on public judge-response-quality recommendations and evaluations (see the Response Quality area of the registry). First stage: fifteen invented, neutral responses with the evidence text they are held to (evaluation/response_quality/build_cases.py), in four families (figure, dash, date, link) plus a clean one; each arm must report exactly the findings the rule of the case gives and nothing for the rules it does not judge. The weights and budgets are fixed in esoi.toml before any arm is scored. Cannot see: Few cases, all invented to exercise one rule each, and they cover the criteria that have an arm (faithfulness to evidence, tone fit); the other criteria of the default profile are not measured. The repair of an arm is covered by its own tests, not by this score.
  - **Formula:** [(measurement-harness, 0.3333), (labelled-answer-check, 0.3333), (resource-metering, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[labelled-answer-check](../../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)**
    - **[resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)**
- Implemented by: [`hubofhubs/intelligence/critical_thinking/response_quality/__init__.py`](__init__.py), [`hubofhubs/intelligence/critical_thinking/response_quality/citations.py`](citations.py), [`hubofhubs/intelligence/critical_thinking/response_quality/date_arithmetic.py`](date_arithmetic.py), [`hubofhubs/intelligence/critical_thinking/response_quality/em_dash_free.py`](em_dash_free.py), [`hubofhubs/intelligence/critical_thinking/response_quality/evidence_check.py`](evidence_check.py), [`hubofhubs/intelligence/critical_thinking/response_quality/figure_grounding.py`](figure_grounding.py), [`hubofhubs/intelligence/critical_thinking/response_quality/interface.py`](interface.py), [`hubofhubs/intelligence/critical_thinking/response_quality/levelled_rating.py`](levelled_rating.py) and 417 more

### Top implementations of Judge response quality

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Day Counts That Match the Calendar (`date_arithmetic`) | score 1.00 (15 of 15 cases) | free |  |
| 2 | No Em Dash (`em_dash_free`) | score 1.00 (15 of 15 cases) | free |  |
| 3 | Links Held to Their Evidence (`evidence_check`) | score 1.00 (15 of 15 cases) | free | selected |

How sure: `date_arithmetic` and `em_dash_free`, `evidence_check`, `grounded_figures` are level.

The one in use is chosen at the deciding stage of the cascade (see the leaderboard), which can differ from the latest run ranked here.

1 more compared; the full list is in the results log.

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-judge-response-quality)**. A quality profile is a named set of criteria with weights and target values.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Links Held to Their Evidence](SPECS.md#judge-response-qualityevidence_check)** | `judge-response-quality:evidence_check` | Finds every link in an answer and reports each one the evidence text does not contain. | [`evidence_check.py`](evidence_check.py) | selected | none |
| **[Day Counts That Match the Calendar](SPECS.md#judge-response-qualitydate_arithmetic)** | `judge-response-quality:date_arithmetic` | Checks each 'N days from today' and each 'N days before/after an event (date)' against the dates the text itself states and the turn's own today. | [`date_arithmetic.py`](date_arithmetic.py) |  | none |
| **[No Em Dash](SPECS.md#judge-response-qualityem_dash_free)** | `judge-response-quality:em_dash_free` | Finds every em dash in a response; its repair rewrites each with the punctuation its place needs (parentheses, colon, 'to', comma). | [`em_dash_free.py`](em_dash_free.py) |  | none |
| **[Figures Held to Their Evidence](SPECS.md#judge-response-qualitygrounded_figures)** | `judge-response-quality:grounded_figures` | Finds every figure in a response that the evidence text does not hold; its repair takes out the sentence that states one, keeping the rest. | [`figure_grounding.py`](figure_grounding.py) |  | none |
| **[Rating on a Stated Scale](SPECS.md#judge-response-qualitylevelled_rating)** | `judge-response-quality:levelled_rating` | A model reads the work, the questions and what each level of the scale means, and answers each question with one level and one reason, quoting the work wherever the level is below the top. It is told whose perspective to take and is given that person's background and earlier feedback. | [`levelled_rating.py`](levelled_rating.py) |  | [Send model calls through one path](../../../world/SPECS.md#send-model-calls-through-one-path) |
| **[Claim-Support Check](SPECS.md#judge-response-qualityclaim_support)** | `judge-response-quality:claim_support` | Splits the output into the claims it makes, finds for each the record that supports it, and marks each claim supported, contradicted or unsupported. Per output it passes only when every claim is supported. A sample is split and marked again by a second reader. Not selected and no code yet. The deterministic arms (grounded figures, evidence check, citations) stay as cheap pre-checks before it. | no code yet |  | [Send model calls through one path](../../../world/SPECS.md#send-model-calls-through-one-path), [Check a decision with independent views](../decision_check/README.md) |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-judge-response-quality):** A quality profile is a named set of criteria with weights and target values. A profile change is a new version of the metric, so scores under different profiles are never mixed. The leaderboard compares judge-response-quality methods under each profile, the default profile first. The default profile draws on public judge-response-quality recommendations and evaluations (see the Response Quality area of the registry). First stage: fifteen invented, neutral responses with the evidence text they are held to (evaluation/response_quality/build_cases.py), in four families (figure, dash, date, link) plus a clean one; each arm must report exactly the findings the rule of the case gives and nothing for the rules it does not judge. The weights and budgets are fixed in esoi.toml before any arm is scored. Cannot see: Few cases, all invented to exercise one rule each, and they cover the criteria that have an arm (faithfulness to evidence, tone fit); the other criteria of the default profile are not measured. The repair of an arm is covered by its own tests, not by this score. (leader `date_arithmetic`, 15 of 15 cases)

## Problems

- **[Quality judged by one fixed standard](SPECS.md#hprob-one-quality-standard-for-everyone):** Response quality is usually judged by one fixed standard, though what counts as high quality depends on the person, the situation and the goals above the request.

## Ideals

- **[Quality is judged per profile](SPECS.md#hideal-quality-is-per-profile):** A response is high quality by the standard of the person and situation it serves, and good by default for someone who has said nothing yet.

## Where to go next

- Up: [hubofhubs](../../../README.md)
- Intent: [Critical Thinking](../README.md)
- Repository: [top README](../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
