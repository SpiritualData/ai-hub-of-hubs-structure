# decision_check

Breadcrumb: [Top](../../../../esoi/README.md) > [Intelligence](../../README.md) > [Critical Thinking](../README.md) > decision_check

Part of [Critical Thinking](../README.md)

## [Check a decision with independent views](README.md) ([`check-a-decision-with-independent-views`](SPECS.md#check-a-decision-with-independent-views))

**Purpose:** Give a draft decision to small independent checks that check each other's work, within a declared number of calls.

**Approach:** Run the checks in parallel, accept where they agree, decide a disagreement from quoted evidence or abstain, repair only the failing part, and learn the mistakes found.

**Application question:** How many independent checks is your decision worth?

**Out of scope:** Judging a reply against a person's quality profile (Response Quality does that), whether the goal was met (Goal Completion does that), producing the draft, and the consumer's evidence, prompts and records of mistakes (the consumer supplies them).

- **Problems:**
  - **[Cheap model decisions are unreliable](SPECS.md#hprob-cheap-model-decisions-unreliable):** A cheap model asked for a decision in one prompt that mixes every kind of evidence (rules, past examples, descriptions, tool records) often picks wrongly, and the pick is seldom checked against the evidence it should rest on.
  - **[The same mistakes repeat](SPECS.md#hprob-same-mistakes-repeat):** A check makes the same kind of mistake again and again, though each one was found (an eval failure, a person's correction, a disagreement that was settled), because the lesson stays in a log and does not reach the prompt.
- **Ideals:**
  - **[Decisions held by independent checks](SPECS.md#hideal-decisions-held-by-independent-checks):** A decision is accepted when small checks that each saw only their own evidence agree, and is settled from quoted evidence or not at all when they do not.
  - **[Found mistakes not repeated](SPECS.md#hideal-found-mistakes-not-repeated):** A mistake found once becomes a short lesson in the check that made it, kept only while the metric says it pays.
- **Uses:** [Send model calls through one path](../../../world/SPECS.md#send-model-calls-through-one-path), [Judge a claim against evidence](README.md)
- **Used by:** [Keep milestones measurable](../metric_upkeep/README.md), [Judge response quality](../response_quality/README.md), [Think critically about a request](../../SPECS.md#think-critically-about-a-request), [Verify system integrity](../../../self/integrity/README.md)
- **Entry call:** `hubofhubs.run("check-a-decision-with-independent-views")`
- **Selected implementation:** **[Independent Views, Adjudicated on Disagreement](SPECS.md#check-a-decision-with-independent-viewsagreement_check):** Runs one short structured call per view in parallel, each shown only its slice of evidence, counts the draft and any vote the consumer holds, and reconciles by agreement; a disagreement goes to one call that sees only the disagreeing views and must quote evidence that code finds in them. For a reply, each span a view lists is confirmed by an independent call and only a confirmed span is rewritten or removed.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-check-a-decision-with-independent-views):** Twenty-one invented, neutral cases (evaluation/decision_check/build_cases.py): picks among options where the views hold the deciding evidence, the draft is right or wrong, the views split or agree on a wrong pick, and the evidence does not decide; and replies with a claim the executed actions or the reads contradict, with a clean reply, and with a statement that only looks wrong. One number: the share of decisions right; beside it the wrong decisions, the calls per decision and the share the views agreed on. The learning loop is judged here too: a known-mistake line is adopted only when this number rises on held-out cases, and retired when removing it does not lower it. Cannot see: Invented cases show the failure kinds, not their frequency; the model-free floor is the only arm recorded offline, and the model-calling arms are measured by the consumer on its own labelled decisions with a model of the cheap tier.
  - **Formula:** [(measurement-harness, 0.3333), (labelled-answer-check, 0.3333), (when-metrics-are-run, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[labelled-answer-check](../../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)**
    - **[when-metrics-are-run](../../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)**
- Implemented by: [`hubofhubs/intelligence/critical_thinking/decision_check/__init__.py`](__init__.py), [`hubofhubs/intelligence/critical_thinking/decision_check/agreement.py`](agreement.py), [`hubofhubs/intelligence/critical_thinking/decision_check/checks.py`](checks.py), [`hubofhubs/intelligence/critical_thinking/decision_check/failures_named.py`](failures_named.py), [`hubofhubs/intelligence/critical_thinking/decision_check/interface.py`](interface.py), [`hubofhubs/intelligence/critical_thinking/decision_check/mistakes.py`](mistakes.py), [`hubofhubs/intelligence/critical_thinking/decision_check/remainder.py`](remainder.py), [`hubofhubs/intelligence/critical_thinking/decision_check/sentence_ends.py`](sentence_ends.py) and 418 more

### Top implementations of Check a decision with independent views

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | One Verify Call over All the Evidence (`single_verify`) | 95% (20 of 21 cases) | free |  |
| 2 | Independent Views, Adjudicated on Disagreement (`agreement_check`) | 89% (33 of 37 cases) | free | selected |
| 3 | Draft as Given (`draft_as_given`) | 48% (10 of 21 cases) | free |  |

How sure: `single_verify` and `agreement_check` are level.

The one in use is chosen at the deciding stage of the cascade (see the leaderboard), which can differ from the latest run ranked here.

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-check-a-decision-with-independent-views)**. Twenty-one invented, neutral cases (evaluation/decision_check/build_cases.py): picks among options where the views hold the deciding evidence, the draft is right or wrong, the views split or agree on a wrong pick, and the evidence does not decide; and replies with a claim the executed actions or the reads contradict, with a clean reply, and with a statement that only looks wrong.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## [Judge a claim against evidence](README.md) ([`judge-a-claim-against-evidence`](SPECS.md#judge-a-claim-against-evidence))

**Purpose:** Decide, for each claim, whether it fails the task on this evidence, so a check of a decision, a reply or a piece of work rests on quoted proof and on the standards of the intent it serves.

**Approach:** Give the model the task a claim is judged for, the numbered claims and the only evidence it may use as data, with the standards the claim is held to when the caller's intent has any (selected from ESOI records for the claim, never the whole set), and have it fill one input: a verdict per claim with the words of the evidence that show it.

**Out of scope:** Finding which claims to judge (the findings step of a check does that), repairing a claim that fails (the repair step does that) and deciding among options (Choose among options).

- **Problems:**
  - **[Cheap model decisions are unreliable](SPECS.md#hprob-cheap-model-decisions-unreliable):** A cheap model asked for a decision in one prompt that mixes every kind of evidence (rules, past examples, descriptions, tool records) often picks wrongly, and the pick is seldom checked against the evidence it should rest on.
  - **[Prompts written by hand at each call site](../../../world/model_plumbing/SPECS.md#hprob-prompts-written-by-hand):** When each call site writes its own prompt text, the same parts (the question, what each value means, how sure the model is, the reply shape) are written again in each, in different words, and none of them can be rated or improved with the others.
- **Ideals:**
  - **[Decisions held by independent checks](SPECS.md#hideal-decisions-held-by-independent-checks):** A decision is accepted when small checks that each saw only their own evidence agree, and is settled from quoted evidence or not at all when they do not.
  - **[Every prompt is a solution](../../../world/model_plumbing/SPECS.md#hideal-every-prompt-is-a-solution):** A prompt is the application of a solution, so it has the solution's purpose, interface, risks and metric, and nothing about it is written twice.
- **Uses:** [Form a prompt from its solution](../../../world/model_plumbing/solution_prompts/README.md), [Select knowledge for a slot](../../../world/model_plumbing/solution_prompts/README.md)
- **Used by:** [Plan and respond to a request](../../SPECS.md#plan-and-respond-to-a-request), [Check a decision with independent views](README.md), [Think critically about a request](../../SPECS.md#think-critically-about-a-request)
- **Entry call:** `hubofhubs.run("judge-a-claim-against-evidence", ...)`
- **Selected implementation:** **[Formed Prompt](SPECS.md#judge-a-claim-against-evidenceformed_prompt):** The prompt is formed from this solution's own row and knowledge by the core, with the task, claims and evidence given, the standards supplied from ESOI records when the caller names an intent, and the verdicts asked.
- **Metric:** **[Claims are judged from the record](SPECS.md#metric-for-judge-a-claim-against-evidence):** Whether a claim is judged as the evidence and the intent's standards say. The deciding stages are real calls on thirty-one distinct cases with hand-written verdicts (evaluation/judge_real_claims: contradictions, silence, sums, scope, causes, plans told as deeds, an order hidden in the evidence, and pairs only a standard decides); a case passes when every claim's verdict is right and every quote is in the evidence, and the false claims let through are counted apart. The offline stage (evaluation/judge_a_claim, scripted replies) only says whether a verdict is read right from a reply.
  - **Formula:** [(scripted-check, 0.5), (measurement-harness, 0.5)]
  - **Measured by:**
    - **[scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
- Implemented by: [`hubofhubs/intelligence/critical_thinking/decision_check/__init__.py`](__init__.py), [`hubofhubs/intelligence/critical_thinking/decision_check/agreement.py`](agreement.py), [`hubofhubs/intelligence/critical_thinking/decision_check/checks.py`](checks.py), [`hubofhubs/intelligence/critical_thinking/decision_check/failures_named.py`](failures_named.py), [`hubofhubs/intelligence/critical_thinking/decision_check/interface.py`](interface.py), [`hubofhubs/intelligence/critical_thinking/decision_check/mistakes.py`](mistakes.py), [`hubofhubs/intelligence/critical_thinking/decision_check/remainder.py`](remainder.py), [`hubofhubs/intelligence/critical_thinking/decision_check/sentence_ends.py`](sentence_ends.py) and 419 more

### Top implementations of Judge a claim against evidence

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Formed Prompt (`formed_prompt`) | score 1.00 (30 of 30 cases) | free | selected |

**How it is scored:** **[Claims are judged from the record](SPECS.md#metric-for-judge-a-claim-against-evidence)**. Whether a claim is judged as the evidence and the intent's standards say.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Diagram

Each arrow points to a solution that uses the outputs of the one it comes from, and its label names those outputs.

```mermaid
flowchart LR
    accTitle: How the solutions of critical_thinking connect
    accDescr: 2 solutions and 1 arrow. Each arrow runs from a solution to one that uses what it gives. The list below the diagram says the same in words.
    s0["Check a decision with independent views<br/>(check-a-decision-with-independent-views)"]
    s1["Judge a claim against evidence<br/>(judge-a-claim-against-evidence)"]
    s1 -->|"failing"| s0
```

The same in words:

- Judge a claim against evidence gives failing to Check a decision with independent views

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Independent Views, Adjudicated on Disagreement](SPECS.md#check-a-decision-with-independent-viewsagreement_check)** | `check-a-decision-with-independent-views:agreement_check` | Runs one short structured call per view in parallel, each shown only its slice of evidence, counts the draft and any vote the consumer holds, and reconciles by agreement; a disagreement goes to one call that sees only the disagreeing views and must quote evidence that code finds in them. For a reply, each span a view lists is confirmed by an independent call and only a confirmed span is rewritten or removed. | [`agreement.py`](agreement.py) | selected | [Send model calls through one path](../../../world/SPECS.md#send-model-calls-through-one-path), [Judge a claim against evidence](README.md) |
| **[Independent Views, Decided by Majority](SPECS.md#check-a-decision-with-independent-viewsmajority_vote)** | `check-a-decision-with-independent-views:majority_vote` | Runs one short structured call per view in parallel, each pick standing only with a quote code finds in its evidence; the pick more than half of the opinions hold is the decision, and only a tie goes to the adjudication call. | [`agreement.py`](agreement.py) |  | [Send model calls through one path](../../../world/SPECS.md#send-model-calls-through-one-path), [Judge a claim against evidence](README.md) |
| **[Independent Views with Known Mistakes](SPECS.md#check-a-decision-with-independent-viewsagreement_with_known_mistakes)** | `check-a-decision-with-independent-views:agreement_with_known_mistakes` | The agreement check with each view's known-mistake lines in its prompt, most frequent first and within a token cap, and a twin view built on those lines while the call cap allows. | [`agreement.py`](agreement.py) |  | [Send model calls through one path](../../../world/SPECS.md#send-model-calls-through-one-path), [Judge a claim against evidence](README.md) |
| **[One Verify Call over All the Evidence](SPECS.md#check-a-decision-with-independent-viewssingle_verify)** | `check-a-decision-with-independent-views:single_verify` | One call is shown all the evidence at once with the draft and decides; a reply loses the spans it lists. | [`agreement.py`](agreement.py) |  | [Send model calls through one path](../../../world/SPECS.md#send-model-calls-through-one-path) |
| **[Draft as Given](SPECS.md#check-a-decision-with-independent-viewsdraft_as_given)** | `check-a-decision-with-independent-views:draft_as_given` | The draft stands and no call is made. | [`agreement.py`](agreement.py) |  | none |
| **[Formed Prompt](SPECS.md#judge-a-claim-against-evidenceformed_prompt)** | `judge-a-claim-against-evidence:formed_prompt` | The prompt is formed from this solution's own row and knowledge by the core, with the task, claims and evidence given, the standards supplied from ESOI records when the caller names an intent, and the verdicts asked. | [`checks.py`](checks.py) | selected | [Form a prompt from its solution](../../../world/model_plumbing/solution_prompts/README.md), [Select knowledge for a slot](../../../world/model_plumbing/solution_prompts/README.md) |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-check-a-decision-with-independent-views):** Twenty-one invented, neutral cases (evaluation/decision_check/build_cases.py): picks among options where the views hold the deciding evidence, the draft is right or wrong, the views split or agree on a wrong pick, and the evidence does not decide; and replies with a claim the executed actions or the reads contradict, with a clean reply, and with a statement that only looks wrong. One number: the share of decisions right; beside it the wrong decisions, the calls per decision and the share the views agreed on. The learning loop is judged here too: a known-mistake line is adopted only when this number rises on held-out cases, and retired when removing it does not lower it. Cannot see: Invented cases show the failure kinds, not their frequency; the model-free floor is the only arm recorded offline, and the model-calling arms are measured by the consumer on its own labelled decisions with a model of the cheap tier. (leader `single_verify`, 20 of 21 cases)
- **[Claims are judged from the record](SPECS.md#metric-for-judge-a-claim-against-evidence):** Whether a claim is judged as the evidence and the intent's standards say. The deciding stages are real calls on thirty-one distinct cases with hand-written verdicts (evaluation/judge_real_claims: contradictions, silence, sums, scope, causes, plans told as deeds, an order hidden in the evidence, and pairs only a standard decides); a case passes when every claim's verdict is right and every quote is in the evidence, and the false claims let through are counted apart. The offline stage (evaluation/judge_a_claim, scripted replies) only says whether a verdict is read right from a reply. (leader `formed_prompt`, 30 of 30 cases)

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
