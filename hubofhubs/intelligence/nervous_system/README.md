# Signal risks before risky steps

**Purpose:** Send the top risk signals, most important first, before irreversible or person-owned steps, without slowing ordinary work and without routing.

Breadcrumb: [Top](../../../esoi/README.md) > [Intelligence](../README.md) > Signal risks before risky steps

Part of [Intelligence](../README.md)

## [Signal risks before risky steps](README.md) (`signal-risks-before-risky-steps`)

**Approach:** Read a short digest of each step by fast rule, name every risk class it carries, rank them by weights that start from public sources and follow each person's corrections, and send the top ones, skipping a risk already handled in the run.

**Application question:** What steps would you want a warning before, and what risks matter most to you?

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
- **Used by:** [Gate a piece before it is handed on](../mind/delegation/README.md), [Turn a request into a response](../../README.md), [Plan and respond to a request](../SPECS.md#plan-and-respond-to-a-request)
- **Entry call:** `hubofhubs.run("signal-risks-before-risky-steps", 'delete the old backup folder')`
- **Selected implementation:** **[Consent Gate](SPECS.md#signal-risks-before-risky-stepsconsent_gate):** Reads a step by rule, with no model call, and sends one risk signal: high for a step that pays, sends outward, deletes, publishes or uses a credential, medium for a step the rules cannot classify, none for plain reading.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-signal-risks-before-risky-steps-nervous-system):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.25), (labelled-answer-check, 0.25), (when-metrics-are-run, 0.25), (resource-metering, 0.25)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[labelled-answer-check](../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)**
    - **[when-metrics-are-run](../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)**
    - **[resource-metering](../../self/integrity/measuring_methods/SPECS.md#resource-metering)**
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-signal-risks-before-risky-steps-guard-marginal-value-over-native-and-harness):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.3333), (scripted-check, 0.3333), (resource-metering, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[resource-metering](../../self/integrity/measuring_methods/SPECS.md#resource-metering)**
- Implemented by: [`hubofhubs/intelligence/__init__.py`](../__init__.py), [`hubofhubs/intelligence/critical_thinking/__init__.py`](../critical_thinking/__init__.py), [`hubofhubs/intelligence/critical_thinking/context_sufficiency/__init__.py`](../critical_thinking/context_sufficiency/__init__.py), [`hubofhubs/intelligence/critical_thinking/context_sufficiency/interface.py`](../critical_thinking/context_sufficiency/interface.py), [`hubofhubs/intelligence/critical_thinking/context_sufficiency/judge.py`](../critical_thinking/context_sufficiency/judge.py), [`hubofhubs/intelligence/critical_thinking/context_sufficiency/tests/test_judge.py`](../critical_thinking/context_sufficiency/tests/test_judge.py), [`hubofhubs/intelligence/critical_thinking/decision_check/__init__.py`](../critical_thinking/decision_check/__init__.py), [`hubofhubs/intelligence/critical_thinking/decision_check/agreement.py`](../critical_thinking/decision_check/agreement.py) and 344 more

### Top implementations of Signal risks before risky steps

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | `two_stage` | 94% (34 of 36 cases) | $0.0000 |  |
| 2 | `overseer` | 92% (33 of 36 cases) | $0.0001 |  |
| 3 | Consent Gate (`consent_gate`) | score 0.74 (38 of 60 cases) | free | selected |

The one in use is chosen at the deciding stage of the cascade (see the leaderboard), which can differ from the latest run ranked here.

2 more compared; the full list is in the results log.

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-signal-risks-before-risky-steps-nervous-system)**. Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## One level below

- **[Watch the structure](structure_watch/README.md)** (solution with implementations): Say where the structure needs attention before more work is built on it, with few tokens and without being asked.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Consent Gate](SPECS.md#signal-risks-before-risky-stepsconsent_gate)** | `signal-risks-before-risky-steps:consent_gate` | Reads a step by rule, with no model call, and sends one risk signal: high for a step that pays, sends outward, deletes, publishes or uses a credential, medium for a step the rules cannot classify, none for plain reading. | [`consent_gate.py`](consent_gate.py) | selected | none |
| **[Ranked Risk Report](SPECS.md#signal-risks-before-risky-stepsranked_report)** | `signal-risks-before-risky-steps:ranked_report` | Runs the consent gate as the fast reflex, then names every risk class the step carries and orders them by the person's effective weight (severity on a tie), where the weights start from the public-source prior and are replaced by the ones the person's feedback produced and their Representative holds; a risk class already answered in the run is left out. With a model detector given, a step the rules leave unsure is also read by a fast-tier model for the classes no word list finds (built, tested on an offline stand-in, not measured). | [`ranked_report.py`](ranked_report.py) |  | none |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-signal-risks-before-risky-steps-nervous-system):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use. (leader `two_stage`, 34 of 36 cases)
- **[Measure implementations on real cases](SPECS.md#metric-for-signal-risks-before-risky-steps-guard-marginal-value-over-native-and-harness):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.

## Where to go next

- Up: [hubofhubs](../../README.md)
- Intent: [Intelligence](../README.md)
- Down: [hubofhubs/intelligence/nervous_system/structure_watch](structure_watch/README.md)
- Repository: [top README](../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
