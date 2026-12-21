# Check a decision with independent views

**Purpose:** Give a draft decision to small independent checks that check each other's work, within a declared number of calls.

Breadcrumb: [Top](../../../../esoi/README.md) > [Intelligence](../../README.md) > [Critical Thinking](../README.md) > Check a decision with independent views

Part of [Critical Thinking](../README.md)

## [Check a decision with independent views](README.md) (`check-a-decision-with-independent-views`)

**Approach:** Run the checks in parallel, accept where they agree, decide a disagreement from quoted evidence or abstain, repair only the failing part, and learn the mistakes found.

**Application question:** What decision is being checked, what are its options, and how many checks is it worth?

**Out of scope:** Judging a reply against a person's quality profile (Response Quality does that), whether the goal was met (Goal Completion does that), producing the draft, and the consumer's evidence, prompts and records of mistakes (the consumer supplies them).

- **Problems:**
  - **[Cheap model decisions are unreliable](SPECS.md#hprob-cheap-model-decisions-unreliable):** A cheap model asked for a decision in one prompt that mixes every kind of evidence (rules, past examples, descriptions, tool records) often picks wrongly, and the pick is seldom checked against the evidence it should rest on.
  - **[The same mistakes repeat](SPECS.md#hprob-same-mistakes-repeat):** A check makes the same kind of mistake again and again, though each one was found (an eval failure, a person's correction, a disagreement that was settled), because the lesson stays in a log and does not reach the prompt.
- **Ideals:**
  - **[Decisions held by independent checks](SPECS.md#hideal-decisions-held-by-independent-checks):** A decision is accepted when small checks that each saw only their own evidence agree, and is settled from quoted evidence or not at all when they do not.
  - **[Found mistakes not repeated](SPECS.md#hideal-found-mistakes-not-repeated):** A mistake found once becomes a short lesson in the check that made it, kept only while the metric says it pays.
- **Uses:** [Send model calls through one path](../../../world/SPECS.md#send-model-calls-through-one-path)
- **Used by:** [Keep milestones measurable](../metric_upkeep/README.md), [Judge response quality](../response_quality/README.md), [Think critically about a request](../../SPECS.md#think-critically-about-a-request), [Verify system integrity](../../../self/integrity/README.md)
- **Entry call:** `hubofhubs.run("check-a-decision-with-independent-views")`
- **Selected implementation:** **[Independent Views, Adjudicated on Disagreement](SPECS.md#check-a-decision-with-independent-viewsagreement_check):** Runs one short structured call per view in parallel, each shown only its slice of evidence, counts the draft and any vote the consumer holds, and reconciles by agreement; a disagreement goes to one call that sees only the disagreeing views and must quote evidence that code finds in them. For a reply, each span a view lists is confirmed by an independent call and only a confirmed span is rewritten or removed.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-check-a-decision-with-independent-views):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.3333), (labelled-answer-check, 0.3333), (when-metrics-are-run, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[labelled-answer-check](../../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)**
    - **[when-metrics-are-run](../../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)**
- Implemented by: [`hubofhubs/intelligence/__init__.py`](../../__init__.py), [`hubofhubs/intelligence/critical_thinking/__init__.py`](../__init__.py), [`hubofhubs/intelligence/critical_thinking/context_sufficiency/__init__.py`](../context_sufficiency/__init__.py), [`hubofhubs/intelligence/critical_thinking/context_sufficiency/interface.py`](../context_sufficiency/interface.py), [`hubofhubs/intelligence/critical_thinking/context_sufficiency/judge.py`](../context_sufficiency/judge.py), [`hubofhubs/intelligence/critical_thinking/context_sufficiency/tests/test_judge.py`](../context_sufficiency/tests/test_judge.py), [`hubofhubs/intelligence/critical_thinking/decision_check/__init__.py`](__init__.py), [`hubofhubs/intelligence/critical_thinking/decision_check/agreement.py`](agreement.py) and 340 more

### Top implementations of Check a decision with independent views

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Independent Views, Adjudicated on Disagreement (`agreement_check`) | 95% (20 of 21 cases) | free | selected |
| 2 | One Verify Call over All the Evidence (`single_verify`) | 95% (20 of 21 cases) | free |  |
| 3 | Draft as Given (`draft_as_given`) | 48% (10 of 21 cases) | free |  |

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-check-a-decision-with-independent-views)**. Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Independent Views, Adjudicated on Disagreement](SPECS.md#check-a-decision-with-independent-viewsagreement_check)** | `check-a-decision-with-independent-views:agreement_check` | Runs one short structured call per view in parallel, each shown only its slice of evidence, counts the draft and any vote the consumer holds, and reconciles by agreement; a disagreement goes to one call that sees only the disagreeing views and must quote evidence that code finds in them. For a reply, each span a view lists is confirmed by an independent call and only a confirmed span is rewritten or removed. | [`agreement.py`](agreement.py) | selected | [Send model calls through one path](../../../world/SPECS.md#send-model-calls-through-one-path) |
| **[Independent Views, Decided by Majority](SPECS.md#check-a-decision-with-independent-viewsmajority_vote)** | `check-a-decision-with-independent-views:majority_vote` | Runs one short structured call per view in parallel, each pick standing only with a quote code finds in its evidence; the pick more than half of the opinions hold is the decision, and only a tie goes to the adjudication call. | [`agreement.py`](agreement.py) |  | [Send model calls through one path](../../../world/SPECS.md#send-model-calls-through-one-path) |
| **[Independent Views with Known Mistakes](SPECS.md#check-a-decision-with-independent-viewsagreement_with_known_mistakes)** | `check-a-decision-with-independent-views:agreement_with_known_mistakes` | The agreement check with each view's known-mistake lines in its prompt, most frequent first and within a token cap, and a twin view built on those lines while the call cap allows. | [`agreement.py`](agreement.py) |  | [Send model calls through one path](../../../world/SPECS.md#send-model-calls-through-one-path) |
| **[One Verify Call over All the Evidence](SPECS.md#check-a-decision-with-independent-viewssingle_verify)** | `check-a-decision-with-independent-views:single_verify` | One call is shown all the evidence at once with the draft and decides; a reply loses the spans it lists. | [`agreement.py`](agreement.py) |  | [Send model calls through one path](../../../world/SPECS.md#send-model-calls-through-one-path) |
| **[Draft as Given](SPECS.md#check-a-decision-with-independent-viewsdraft_as_given)** | `check-a-decision-with-independent-views:draft_as_given` | The draft stands and no call is made. | [`agreement.py`](agreement.py) |  | none |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-check-a-decision-with-independent-views):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use. (leader `agreement_check`, 20 of 21 cases)

## Problems

- **[Cheap model decisions are unreliable](SPECS.md#hprob-cheap-model-decisions-unreliable):** A cheap model asked for a decision in one prompt that mixes every kind of evidence (rules, past examples, descriptions, tool records) often picks wrongly, and the pick is seldom checked against the evidence it should rest on.
- **[The same mistakes repeat](SPECS.md#hprob-same-mistakes-repeat):** A check makes the same kind of mistake again and again, though each one was found (an eval failure, a person's correction, a disagreement that was settled), because the lesson stays in a log and does not reach the prompt.

## Ideals

- **[Decisions held by independent checks](SPECS.md#hideal-decisions-held-by-independent-checks):** A decision is accepted when small checks that each saw only their own evidence agree, and is settled from quoted evidence or not at all when they do not.
- **[Found mistakes not repeated](SPECS.md#hideal-found-mistakes-not-repeated):** A mistake found once becomes a short lesson in the check that made it, kept only while the metric says it pays.

## Where to go next

- Up: [hubofhubs](../../../README.md)
- Intent: [Critical Thinking](../README.md)
- Repository: [top README](../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
