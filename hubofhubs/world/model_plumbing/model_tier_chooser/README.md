# Choose a model for each tier

**Purpose:** Pick, for each model tier, the model that best fits what the tier is for, by that tier's own metric.

Breadcrumb: [Top](../../../../esoi/README.md) > [The World](../../README.md) > [Model Plumbing](../README.md) > Choose a model for each tier

Part of [Model Plumbing](../README.md)

## [Choose a model for each tier](README.md) ([`choose-a-model-for-each-tier`](SPECS.md#choose-a-model-for-each-tier))

**Approach:** Keep arms with current public numbers, a list price and a published speed that reach the tier's anchored minimums (the held default's scores less a tolerance; tier_metrics.csv over registry/tier_public_scores.csv and tier_prices.csv), then score cost and speed with a small capability bonus; a missing number means not eligible; an arm at an effort the caller does not apply is not eligible; best uses capability alone.

**Application question:** How good must each kind of work be?

**Out of scope:** Calling the model (the Vendor Model Caller does that) and the wording of the question (each part does that).

- **Problems:**
  - **[Parts not compared on the job at hand](../../../SPECS.md#hp2):** Lists of hubs say what exists, not which works best for a given job or how well parts work together. Public benchmarks rank some parts, but rarely on the cases a team actually has, and rarely together.
  - **[Wired to one hub](../../../SPECS.md#hp4):** When a system is wired to one hub, that hub's outage, price change or shutdown can stop the system or raise its cost, and switching usually means changing code.
  - **[Agent harness costly and slow on a subscription](../../SPECS.md#hprob-harness-dear-and-slow-on-the-subscription):** An agent harness used on a flat subscription is slow and spends more tokens than the work needs, partly because the context it is given is poor and partly because it repeats work through sub-agents and recursion.
  - **[Every part picks its own model](../SPECS.md#hprob-every-part-picks-its-own-model):** When each part that needs a model chooses and calls it its own way, tier choice, cost and failover are repeated in each part and drift apart.
- **Ideals:**
  - **[The best option for each case is in use](../../../SPECS.md#hi1):** The implementations selected for solutions always reflect the best alternative available across all known resources and methods.
  - **[Swappable parts](../../../SPECS.md#hi4):** When a better part appears or a part fails, the system keeps working with the better or the working one, and no caller changes.
  - **[Agent work at the lowest cost that does it well](../../../SPECS.md#hideal-cheap-fast-harness-with-ideal-context):** Work handed to an agent finishes at the lowest cost and time that keeps the same quality, with context that is enough and no more.
- **Used by:** [Plan and respond to a request](../../../intelligence/SPECS.md#plan-and-respond-to-a-request), [Edit files as asked](../../tools/file_editing/README.md), [Search the web](../../tools/web_search/README.md), [Send model calls through one path](../../SPECS.md#send-model-calls-through-one-path)
- **Entry call:** `hubofhubs.run("choose-a-model-for-each-tier", {'available': ['anthropic']})`
- **Selected implementation:** **[Tier Metric Selector](SPECS.md#choose-a-model-for-each-tiertier_selector):** Keeps the arms at least as good as the tier's held default on public evaluations (anchored minimums) and picks the cheapest and fastest of them by list price and published speed (public_metric.py); passing work per dollar on shared cases stays available as select and pick over measured arms. Role_tiers.py computes the tier of each per-call role from the same public rows (the lowest tier unless the next tier up shows a significant gain on the evaluations of the role's kind) and applies the owner's hard constraints after; a deep-run role takes the cheapest tier whose recorded pass rate on the deep-work cases (for file editing, on its own component, own_pass_rates) meets the sufficiency bar (sufficient_tier), and choose_tier, escalate and sub_agent_choice resolve a person's tier (current request, then standing guidance through the StandingTierGuidance port), a one-rung per-task escalation with a recorded reason, and a sub-agent's own default.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-choose-a-model-for-each-tier-model-tier-chooser):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.5), (public-evidence, 0.5)]
  - **Measured by:**
    - **[measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[public-evidence](../../../self/integrity/measuring_methods/SPECS.md#public-evidence)**
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-choose-a-model-for-each-tier-tier-passing-work-per-cost):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.3333), (resource-metering, 0.3333), (when-metrics-are-run, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)**
    - **[when-metrics-are-run](../../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)**
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-choose-a-model-for-each-tier-model-quality):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.2), (labelled-answer-check, 0.2), (resource-metering, 0.2), (public-evidence, 0.2), (when-metrics-are-run, 0.2)]
  - **Measured by:**
    - **[measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[labelled-answer-check](../../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)**
    - **[resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)**
    - **[public-evidence](../../../self/integrity/measuring_methods/SPECS.md#public-evidence)**
    - **[when-metrics-are-run](../../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)**
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-choose-a-model-for-each-tier-vendor-answers):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.25), (labelled-answer-check, 0.25), (resource-metering, 0.25), (when-metrics-are-run, 0.25)]
  - **Measured by:**
    - **[measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[labelled-answer-check](../../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)**
    - **[resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)**
    - **[when-metrics-are-run](../../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)**
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-choose-a-model-for-each-tier-tier-fast):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.3333), (public-evidence, 0.3333), (scripted-check, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[public-evidence](../../../self/integrity/measuring_methods/SPECS.md#public-evidence)**
    - **[scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-choose-a-model-for-each-tier-tier-balanced):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.3333), (public-evidence, 0.3333), (scripted-check, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[public-evidence](../../../self/integrity/measuring_methods/SPECS.md#public-evidence)**
    - **[scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-choose-a-model-for-each-tier-tier-quality):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.3333), (public-evidence, 0.3333), (scripted-check, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[public-evidence](../../../self/integrity/measuring_methods/SPECS.md#public-evidence)**
    - **[scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-choose-a-model-for-each-tier-tier-best):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.3333), (public-evidence, 0.3333), (scripted-check, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[public-evidence](../../../self/integrity/measuring_methods/SPECS.md#public-evidence)**
    - **[scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-choose-a-model-for-each-tier-fast-roles-pool):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.25), (labelled-answer-check, 0.25), (resource-metering, 0.25), (when-metrics-are-run, 0.25)]
  - **Measured by:**
    - **[measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[labelled-answer-check](../../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)**
    - **[resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)**
    - **[when-metrics-are-run](../../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)**
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-choose-a-model-for-each-tier-role-tier):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.25), (public-evidence, 0.25), (scripted-check, 0.25), (resource-metering, 0.25)]
  - **Measured by:**
    - **[measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[public-evidence](../../../self/integrity/measuring_methods/SPECS.md#public-evidence)**
    - **[scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)**
- Implemented by: [`hubofhubs/world/model_plumbing/model_tier_chooser/__init__.py`](__init__.py), [`hubofhubs/world/model_plumbing/model_tier_chooser/interface.py`](interface.py), [`hubofhubs/world/model_plumbing/model_tier_chooser/model_registry.py`](model_registry.py), [`hubofhubs/world/model_plumbing/model_tier_chooser/public_metric.py`](public_metric.py), [`hubofhubs/world/model_plumbing/model_tier_chooser/role_tier_metrics.csv`](role_tier_metrics.csv), [`hubofhubs/world/model_plumbing/model_tier_chooser/role_tiers.csv`](role_tiers.csv), [`hubofhubs/world/model_plumbing/model_tier_chooser/role_tiers.py`](role_tiers.py), [`hubofhubs/world/model_plumbing/model_tier_chooser/tier_metrics.csv`](tier_metrics.csv) and 284 more

### Top implementations of Choose a model for each tier

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Tier Metric Selector (`tier_selector`) | 100% (36 of 36 cases) | free | selected |

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-choose-a-model-for-each-tier-model-tier-chooser)**. Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Tier Metric Selector](SPECS.md#choose-a-model-for-each-tiertier_selector)** | `choose-a-model-for-each-tier:tier_selector` | Keeps the arms at least as good as the tier's held default on public evaluations (anchored minimums) and picks the cheapest and fastest of them by list price and published speed (public_metric.py); passing work per dollar on shared cases stays available as select and pick over measured arms. Role_tiers.py computes the tier of each per-call role from the same public rows (the lowest tier unless the next tier up shows a significant gain on the evaluations of the role's kind) and applies the owner's hard constraints after; a deep-run role takes the cheapest tier whose recorded pass rate on the deep-work cases (for file editing, on its own component, own_pass_rates) meets the sufficiency bar (sufficient_tier), and choose_tier, escalate and sub_agent_choice resolve a person's tier (current request, then standing guidance through the StandingTierGuidance port), a one-rung per-task escalation with a recorded reason, and a sub-agent's own default. | [`tiers.py`](tiers.py) | selected | none |
| **[Subscription Allowance Limit Detector](SPECS.md#choose-a-model-for-each-tierusage_limit)** | `choose-a-model-for-each-tier:usage_limit` | Detects a subscription usage-limit message in a run's result, parses its reset time and zone, computes a resume time, and records the limit lane-wide with optional persistence so other work waits. | [`usage_limit.py`](usage_limit.py) |  | none |
| **[Live Tier Registry](SPECS.md#choose-a-model-for-each-tiermodel_registry)** | `choose-a-model-for-each-tier:model_registry` | Maps a tier name to the newest live model id by bucketing a provider's latest-first list by family, caching the result, using a last-known fallback only when the live list is empty, and exposing the next lower tier and vision capability. | [`model_registry.py`](model_registry.py) |  | none |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-choose-a-model-for-each-tier-model-tier-chooser):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use. (leader `tier_selector`, 36 of 36 cases)
- **[Measure implementations on real cases](SPECS.md#metric-for-choose-a-model-for-each-tier-tier-passing-work-per-cost):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
- **[Measure implementations on real cases](SPECS.md#metric-for-choose-a-model-for-each-tier-model-quality):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use. (leader `deepseek_v4_pro`, 3 of 3 cases)
- **[Measure implementations on real cases](SPECS.md#metric-for-choose-a-model-for-each-tier-vendor-answers):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use. (leader `claude_cli`, 3 of 3 cases)
- **[Measure implementations on real cases](SPECS.md#metric-for-choose-a-model-for-each-tier-tier-fast):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
- **[Measure implementations on real cases](SPECS.md#metric-for-choose-a-model-for-each-tier-tier-balanced):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
- **[Measure implementations on real cases](SPECS.md#metric-for-choose-a-model-for-each-tier-tier-quality):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
- **[Measure implementations on real cases](SPECS.md#metric-for-choose-a-model-for-each-tier-tier-best):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
- **[Measure implementations on real cases](SPECS.md#metric-for-choose-a-model-for-each-tier-fast-roles-pool):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use. (leader `tier_arm@candidate=3,tier=fast`, 108 of 112 cases)
- **[Measure implementations on real cases](SPECS.md#metric-for-choose-a-model-for-each-tier-role-tier):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.

## Where to go next

- Up: [hubofhubs](../../../README.md)
- Intent: [Model Plumbing](../README.md)
- Repository: [top README](../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
