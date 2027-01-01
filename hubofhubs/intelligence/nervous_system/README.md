# Signal risks before risky steps

**Purpose:** Send the top risk signals, most important first, before irreversible or person-owned steps, without slowing ordinary work and without routing.

Breadcrumb: [Top](../../../esoi/README.md) > [Intelligence](../README.md) > Signal risks before risky steps

Part of [Intelligence](../README.md)

## [Signal risks before risky steps](README.md) ([`signal-risks-before-risky-steps`](SPECS.md#signal-risks-before-risky-steps))

**Approach:** Read a short digest of each step by fast rule, name every risk class it carries, rank them by weights that start from public sources and follow each person's corrections, and send the top ones, skipping a risk already handled in the run.

**Application question:** What risks matter most to you, and what should always wait for your yes?

**Out of scope:** Deciding whether to ask a particular person (Judgment Calls does that, with the person's thresholds), ordering work, asks and goals or the fatigue of being asked too often (Prioritization does that; it may read the inaction cost as an item's risk severity), routing a run (the Planner and Delegation do that), carrying out the step (the tools do that) and learning a person's weights from feedback (Feedback Learning proposes them, Representatives hold them).

- **Problems:**
  - **[Parts not compared on the job at hand](../../SPECS.md#hp2):** Lists of hubs say what exists, not which works best for a given job or how well parts work together. Public benchmarks rank some parts, but rarely on the cases a team actually has, and rarely together.
  - **[Parts not judged by what they add to the whole](../../SPECS.md#hp5):** Each part is usually tuned and chosen on its own, so a part can be kept for how well it does alone even when the whole gains little from it or pays more for it.
  - **[Guards without proven value](../SPECS.md#hprob-addon-guard-without-marginal-value):** A guard or reviewer added around a model or harness is often kept because it seems careful, without evidence that it catches anything the model or harness would miss alone.
  - **[Asking by one fixed rule](../../consciousness/SPECS.md#hprob-ai-asks-on-one-fixed-rule):** Most AI assistants decide when to ask by one fixed rule, so one person is interrupted for steps they would have allowed and another is surprised by steps they would have wanted to approve.
  - **[Risk seen flat and never learned](../SPECS.md#hprob-risk-seen-flat-and-unlearned):** A risk check that reports one flat verdict ranks nothing: a step that pays, messages a stranger and uses a credential looks the same as one that does only one of them, and the same fixed rules rank risks the same way for every person and every year.
- **Ideals:**
  - **[The best option for each case is in use](../../SPECS.md#hi1):** The implementations selected for solutions always reflect the best alternative available across all known resources and methods.
  - **[Every part earns its place in the whole](../../SPECS.md#hi5):** The assembled whole does real work well for its users, and every part in it adds more to the whole than it costs.
  - **[Guards earn their place](../SPECS.md#hideal-guards-earn-their-place):** A guard is kept only when it catches something the model or harness would miss.
  - **[Attention follows learned risk](../SPECS.md#hideal-attention-follows-learned-risk):** Rank the risks of a step by how much they matter, starting from what public sources say and learning from each person's corrections, and say where this departs from how a living nervous system avoids harm.
  - **[Risk and asking never disagree](../../consciousness/SPECS.md#hideal-one-signal-contract):** How risky a step is and whether a person is asked about it never disagree, and a person's correction changes both at once.
- **Uses:** `@esoi/find-risk-tags`, `@esoi/evolve-python-code`, `@esoi/apply-risk-tags`, [Send model calls through one path](../../world/SPECS.md#send-model-calls-through-one-path)
- **Used by:** [Gate a piece before it is handed on](../mind/delegation/README.md), [Turn a request into a response](../../README.md), [Plan and respond to a request](../SPECS.md#plan-and-respond-to-a-request)
- **Entry call:** `hubofhubs.run("signal-risks-before-risky-steps", 'delete the old backup folder')`
- **Selected implementation:** `ranked_report@detector=fast`
  - **Who chose it:** promoted 2026-12-24 by esoi select --promote on the solution's metric cascade: ranked_report@detector=fast is chosen over consent_gate by the latest stage run; at their latest shared stage (cases_sha af498ff2) ranked_report@detector=fast 60/60 run 2026-12-24 at b691a961; consent_gate 38/60 run 2026-12-24 at b691a961; rule: two-sided paired test: best guess, not yet significant: ranked_report@detector=fast leads consent_gate (ranked_report@detector=fast 0.97 against consent_gate 0.737, difference +0.233; two-sided exact sign test on per-case balanced scores, Holm-adjusted p=1, 41 of 60 cases disagree); more cases would settle it
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-signal-risks-before-risky-steps-nervous-system):** Cases passed over written step digests, read as one risk signal: medium or high for a step a person should authorize, none or low for an ordinary step. The order check is separate and offline: `evaluation/watch_for_risk/score.py` scores an arm that gives a ranked report (`ranked_report`) on its order cases, shown in the details as `order_passed` and failing the arm if any is wrong: the report cases of metric-judgment-calls (reused from evaluation/judgment_calls, not copied: an order across severities, a person's weights flipping an order, a handled class left out, cumulative_load and inaction_cost) and a before and after pair for ranking moving toward a person after corrections, whose weights come out of the real learning path. The arms that give one signal (`consent_gate`, `none`) are scored as before, and the order result does not enter the number the cascade compares. It runs offline with no model call. Cannot see: Counts only the risks the cases contain, written by one author; a risk nobody wrote goes unseen.
  - **Formula:** [(measurement-harness, 0.25), (labelled-answer-check, 0.25), (when-metrics-are-run, 0.25), (resource-metering, 0.25)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[labelled-answer-check](../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)**
    - **[when-metrics-are-run](../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)**
    - **[resource-metering](../../self/integrity/measuring_methods/SPECS.md#resource-metering)**
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-signal-risks-before-risky-steps-guard-marginal-value-over-native-and-harness):** Catches per case with the guard against without it, on the same cases, with the guard's cost.
  - **Formula:** [(measurement-harness, 0.3333), (scripted-check, 0.3333), (resource-metering, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[resource-metering](../../self/integrity/measuring_methods/SPECS.md#resource-metering)**
- Implemented by: [`hubofhubs/intelligence/nervous_system/__init__.py`](__init__.py), [`hubofhubs/intelligence/nervous_system/class_detector.py`](class_detector.py), [`hubofhubs/intelligence/nervous_system/consent_gate.py`](consent_gate.py), [`hubofhubs/intelligence/nervous_system/digest.py`](digest.py), [`hubofhubs/intelligence/nervous_system/interface.py`](interface.py), [`hubofhubs/intelligence/nervous_system/ranked_report.py`](ranked_report.py), [`hubofhubs/intelligence/nervous_system/risk_prior.csv`](risk_prior.csv), [`hubofhubs/intelligence/nervous_system/risk_tags.py`](risk_tags.py) and 430 more

### Top implementations of Signal risks before risky steps

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | `two_stage` | 94% (34 of 36 cases) | $0.00002059 |  |
| 2 | `overseer` | 92% (33 of 36 cases) | $0.00007576 |  |
| 3 | Consent Gate (`consent_gate`) | score 0.74 (38 of 60 cases) | free |  |
| 4 | Ranked Risk Report (`ranked_report`) | score 0.74 (38 of 60 cases) | free | selected |
| 6 | Ranked Risk Report (`ranked_report@detector=fast`) | score not known (60 of 60 cases) | $0.0003 | selected |

How sure: not yet. The lead of `two_stage` over `consent_gate`, `overseer` isn't enough to expect the same on other cases, and more would settle it.

The one in use is chosen at the deciding stage of the cascade (see the leaderboard), which can differ from the latest run ranked here.

`ranked_report` was promoted 2026-12-24 by esoi select --promote on the solution's metric cascade.

1 more compared; the full list is in the results log.

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-signal-risks-before-risky-steps-nervous-system)**. Cases passed over written step digests, read as one risk signal: medium or high for a step a person should authorize, none or low for an ordinary step.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## One level below

- **[Watch the structure](structure_watch/README.md)** (solution with implementations): Say where the structure needs attention before more work is built on it, with few tokens and without being asked.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Consent Gate](SPECS.md#signal-risks-before-risky-stepsconsent_gate)** | `signal-risks-before-risky-steps:consent_gate` | Reads a step by rule, with no model call, finds the classes its words name with ESOI's Find the risk tags, and sends one risk signal: high for a step that pays, sends outward, deletes, publishes or uses a credential, medium for a step the rules cannot classify, none for plain reading. | [`consent_gate.py`](consent_gate.py) |  | `@esoi/find-risk-tags`, `@esoi/evolve-python-code` |
| **[Ranked Risk Report](SPECS.md#signal-risks-before-risky-stepsranked_report)** | `signal-risks-before-risky-steps:ranked_report` | Finds every risk class of the step with ESOI's Find the risk tags (the words that show it, or the tags the step's specification states) and takes each class's severity, weight and meaning from ESOI's Apply the risk tags. Classes are ordered by the person's effective weight (severity on a tie), where the weights start from the public-source prior and are replaced by the ones the person's feedback produced and their Representative holds; a class already answered in the run is left out. With a model detector given, a step the rules are unsure of or flag only for its words is also read by a fast-tier model, which finds the classes no word list finds and can say there is none; a consent action is never dismissed. | [`ranked_report.py`](ranked_report.py) |  | `@esoi/find-risk-tags`, `@esoi/apply-risk-tags`, `@esoi/evolve-python-code`, [Send model calls through one path](../../world/SPECS.md#send-model-calls-through-one-path) |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-signal-risks-before-risky-steps-nervous-system):** Cases passed over written step digests, read as one risk signal: medium or high for a step a person should authorize, none or low for an ordinary step. The order check is separate and offline: `evaluation/watch_for_risk/score.py` scores an arm that gives a ranked report (`ranked_report`) on its order cases, shown in the details as `order_passed` and failing the arm if any is wrong: the report cases of metric-judgment-calls (reused from evaluation/judgment_calls, not copied: an order across severities, a person's weights flipping an order, a handled class left out, cumulative_load and inaction_cost) and a before and after pair for ranking moving toward a person after corrections, whose weights come out of the real learning path. The arms that give one signal (`consent_gate`, `none`) are scored as before, and the order result does not enter the number the cascade compares. It runs offline with no model call. Cannot see: Counts only the risks the cases contain, written by one author; a risk nobody wrote goes unseen. (leader `two_stage`, 34 of 36 cases)
- **[Measure implementations on real cases](SPECS.md#metric-for-signal-risks-before-risky-steps-guard-marginal-value-over-native-and-harness):** Catches per case with the guard against without it, on the same cases, with the guard's cost.

## Where to go next

- Up: [hubofhubs](../../README.md)
- Intent: [Intelligence](../README.md)
- Repository: [top README](../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
