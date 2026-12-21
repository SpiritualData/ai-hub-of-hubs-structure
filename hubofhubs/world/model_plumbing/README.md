# Model Plumbing

**Vision statement:** Every part asks a model through one path: the tier is chosen by measurement and the vendor behind it can change without any part noticing.

Breadcrumb: [Top](../../../esoi/README.md) > [The World](../README.md) > Model Plumbing

This sub-intent is an implementation of the solution `send-model-calls-through-one-path` of its parent intent [`world`](../README.md).

Opportunities: New models, vendors and prices appear outside the system, so the tier choice and the vendor adapters are improved by what is measured about them and not by what was configured once.

## How the solutions fit together

Model Plumbing is how every part asks a model. Model Tier Chooser picks, per tier, the model that did the most passing work per unit of cost. Vendor Model Caller asks that vendor and steps to the next provider when one fails.

## Code view

Each solution as a function call: inputs by position, parameters by name, outputs on the left.

```python
tier_choices = choose_a_model_for_each_tier(provider_accounts, credits_left, tier_results, price_list, defaults, quality_bars=quality_bars, role=role, today=today)
text, plan, model_list = call_a_vendors_model(model_id, prompt, planning_request, vendor_settings=vendor_settings)
```

## Running experiments

1. `exp-watch-model-releases` Weekly watch of models on the public evaluations: Which models were newly released or newly ranked in the last 7 days on the public evaluations the tier metrics read, and does any change a tier's public stage? (reevaluate 2026-12-08)

## Problems and ideals

**Problems**

- **[Every part picks its own model](SPECS.md#hprob-every-part-picks-its-own-model):** When each part that needs a model chooses and calls it its own way, tier choice, cost and failover are repeated in each part and drift apart.

## Solutions

### [Choose a model for each tier](model_tier_chooser/README.md) (`choose-a-model-for-each-tier`)

**Purpose:** Pick, for each model tier, the model that best fits what the tier is for, by that tier's own metric.

**Approach:** Keep arms with current public numbers, a list price and a published speed that reach the tier's anchored minimums (the held default's scores less a tolerance; tier_metrics.csv over registry/tier_public_scores.csv and tier_prices.csv), then score cost and speed with a small capability bonus; a missing number means not eligible; an arm at an effort the caller does not apply is not eligible; best uses capability alone.

**Application question:** What model accounts and credits do you have, and how good must each tier of work be?

**Out of scope:** Calling the model (the Vendor Model Caller does that) and the wording of the question (each part does that).

- **Problems:**
  - **[Parts not compared on the job at hand](../../SPECS.md#hp2):** Lists of hubs say what exists, not which works best for a given job or how well parts work together. Public benchmarks rank some parts, but rarely on the cases a team actually has, and rarely together.
  - **[Wired to one hub](../../SPECS.md#hp4):** When a system is wired to one hub, that hub's outage, price change or shutdown can stop the system or raise its cost, and switching usually means changing code.
  - **[Agent harness costly and slow on a subscription](../SPECS.md#hprob-harness-dear-and-slow-on-the-subscription):** An agent harness used on a flat subscription is slow and spends more tokens than the work needs, partly because the context it is given is poor and partly because it repeats work through sub-agents and recursion.
  - **[Every part picks its own model](SPECS.md#hprob-every-part-picks-its-own-model):** When each part that needs a model chooses and calls it its own way, tier choice, cost and failover are repeated in each part and drift apart.
- **Ideals:**
  - **[The best option for each case is in use](../../SPECS.md#hi1):** The implementations selected for solutions always reflect the best alternative available across all known resources and methods.
  - **[Swappable parts](../../SPECS.md#hi4):** When a better part appears or a part fails, the system keeps working with the better or the working one, and no caller changes.
  - **[Agent work at the lowest cost that does it well](../../SPECS.md#hideal-cheap-fast-harness-with-ideal-context):** Work handed to an agent finishes at the lowest cost and time that keeps the same quality, with context that is enough and no more.
- **Used by:** [Edit files as asked](../tools/file_editing/README.md), [Send model calls through one path](../SPECS.md#send-model-calls-through-one-path)
- **Entry call:** `hubofhubs.run("choose-a-model-for-each-tier", {'available': ['anthropic']})`
- **Selected implementation:** **[Tier Metric Selector](model_tier_chooser/SPECS.md#choose-a-model-for-each-tiertier_selector):** Keeps the arms at least as good as the tier's held default on public evaluations (anchored minimums) and picks the cheapest and fastest of them by list price and published speed (public_metric.py); passing work per dollar on shared cases stays available as select and pick over measured arms. Role_tiers.py computes the tier of each per-call role from the same public rows (the lowest tier unless the next tier up shows a significant gain on the evaluations of the role's kind) and applies the owner's hard constraints after; a deep-run role takes the cheapest tier whose recorded pass rate on the deep-work cases (for file editing, on its own component, own_pass_rates) meets the sufficiency bar (sufficient_tier), and choose_tier, escalate and sub_agent_choice resolve a person's tier (current request, then standing guidance through the StandingTierGuidance port), a one-rung per-task escalation with a recorded reason, and a sub-agent's own default.
- **Metric:** **[Measure implementations on real cases](model_tier_chooser/SPECS.md#metric-for-choose-a-model-for-each-tier-model-tier-chooser):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.5), (public-evidence, 0.5)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[public-evidence](../../self/integrity/measuring_methods/SPECS.md#public-evidence)**
- **Metric:** **[Measure implementations on real cases](model_tier_chooser/SPECS.md#metric-for-choose-a-model-for-each-tier-tier-passing-work-per-cost):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.3333), (resource-metering, 0.3333), (when-metrics-are-run, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[resource-metering](../../self/integrity/measuring_methods/SPECS.md#resource-metering)**
    - **[when-metrics-are-run](../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)**
- **Metric:** **[Measure implementations on real cases](model_tier_chooser/SPECS.md#metric-for-choose-a-model-for-each-tier-model-quality):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.2), (labelled-answer-check, 0.2), (resource-metering, 0.2), (public-evidence, 0.2), (when-metrics-are-run, 0.2)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[labelled-answer-check](../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)**
    - **[resource-metering](../../self/integrity/measuring_methods/SPECS.md#resource-metering)**
    - **[public-evidence](../../self/integrity/measuring_methods/SPECS.md#public-evidence)**
    - **[when-metrics-are-run](../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)**
- **Metric:** **[Measure implementations on real cases](model_tier_chooser/SPECS.md#metric-for-choose-a-model-for-each-tier-vendor-answers):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.25), (labelled-answer-check, 0.25), (resource-metering, 0.25), (when-metrics-are-run, 0.25)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[labelled-answer-check](../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)**
    - **[resource-metering](../../self/integrity/measuring_methods/SPECS.md#resource-metering)**
    - **[when-metrics-are-run](../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)**
- **Metric:** **[Measure implementations on real cases](model_tier_chooser/SPECS.md#metric-for-choose-a-model-for-each-tier-tier-fast):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.3333), (public-evidence, 0.3333), (scripted-check, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[public-evidence](../../self/integrity/measuring_methods/SPECS.md#public-evidence)**
    - **[scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
- **Metric:** **[Measure implementations on real cases](model_tier_chooser/SPECS.md#metric-for-choose-a-model-for-each-tier-tier-balanced):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.3333), (public-evidence, 0.3333), (scripted-check, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[public-evidence](../../self/integrity/measuring_methods/SPECS.md#public-evidence)**
    - **[scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
- **Metric:** **[Measure implementations on real cases](model_tier_chooser/SPECS.md#metric-for-choose-a-model-for-each-tier-tier-quality):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.3333), (public-evidence, 0.3333), (scripted-check, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[public-evidence](../../self/integrity/measuring_methods/SPECS.md#public-evidence)**
    - **[scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
- **Metric:** **[Measure implementations on real cases](model_tier_chooser/SPECS.md#metric-for-choose-a-model-for-each-tier-tier-best):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.3333), (public-evidence, 0.3333), (scripted-check, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[public-evidence](../../self/integrity/measuring_methods/SPECS.md#public-evidence)**
    - **[scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
- **Metric:** **[Measure implementations on real cases](model_tier_chooser/SPECS.md#metric-for-choose-a-model-for-each-tier-fast-roles-pool):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.25), (labelled-answer-check, 0.25), (resource-metering, 0.25), (when-metrics-are-run, 0.25)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[labelled-answer-check](../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)**
    - **[resource-metering](../../self/integrity/measuring_methods/SPECS.md#resource-metering)**
    - **[when-metrics-are-run](../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)**
- **Metric:** **[Measure implementations on real cases](model_tier_chooser/SPECS.md#metric-for-choose-a-model-for-each-tier-role-tier):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.25), (public-evidence, 0.25), (scripted-check, 0.25), (resource-metering, 0.25)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[public-evidence](../../self/integrity/measuring_methods/SPECS.md#public-evidence)**
    - **[scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[resource-metering](../../self/integrity/measuring_methods/SPECS.md#resource-metering)**

### [Call a vendor's model](vendor_model_caller/README.md) (`call-a-vendors-model`)

**Purpose:** Reach one vendor's model, and step to the next provider when one fails.

**Approach:** Wrap each vendor behind one interface and route each call to the provider that serves its model, with a fallback when it fails.

**Application question:** What model do you want to ask, what do you want to ask it, and what should be tried if it fails?

**Out of scope:** Choosing the tier (the Model Tier Chooser does that) and the wording of the question (each part does that).

- **Problems:**
  - **[Parts not compared on the job at hand](../../SPECS.md#hp2):** Lists of hubs say what exists, not which works best for a given job or how well parts work together. Public benchmarks rank some parts, but rarely on the cases a team actually has, and rarely together.
  - **[Wired to one hub](../../SPECS.md#hp4):** When a system is wired to one hub, that hub's outage, price change or shutdown can stop the system or raise its cost, and switching usually means changing code.
  - **[Every part picks its own model](SPECS.md#hprob-every-part-picks-its-own-model):** When each part that needs a model chooses and calls it its own way, tier choice, cost and failover are repeated in each part and drift apart.
- **Ideals:**
  - **[Swappable parts](../../SPECS.md#hi4):** When a better part appears or a part fails, the system keeps working with the better or the working one, and no caller changes.
- **Used by:** [Retrieve context within a token budget](../../intelligence/subconscious/context_retriever/README.md), [Edit files as asked](../tools/file_editing/README.md), [Propose cards from files](../../intelligence/subconscious/local_file_context/cards_from_files/README.md), [Send model calls through one path](../SPECS.md#send-model-calls-through-one-path)
- **Entry call:** `hubofhubs.run("call-a-vendors-model", ...)`
- **Selected implementation:** **[Multi-Provider Router](vendor_model_caller/SPECS.md#call-a-vendors-modelmulti_provider):** Routes each call to the provider that serves its model, and steps to a fallback model on a quota, billing, timeout or outage error, and, when given a call guard (call_guard.py), counts every routed call per named job and per rolling hour, runs a request above balanced on balanced after many calls in one job, runs best on quality unless a person asked for it or the role is allowed, refuses models a consumer lists as never used, and in keyless mode refuses any call that would use an API key.
- **Metric:** **[Measure implementations on real cases](vendor_model_caller/SPECS.md#metric-for-call-a-vendors-model):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.3333), (scripted-check, 0.3333), (resource-metering, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[resource-metering](../../self/integrity/measuring_methods/SPECS.md#resource-metering)**

## One level below

This intent is implemented by the sub-intents and solutions below it; each shows whether it goes deeper.

- **[Choose a model for each tier](model_tier_chooser/README.md)** (solution with implementations): Pick, for each model tier, the model that best fits what the tier is for, by that tier's own metric.
- **[Call a vendor's model](vendor_model_caller/README.md)** (solution with implementations): Reach one vendor's model, and step to the next provider when one fails.

## Specification files

- Specifications beside the code: [hubofhubs/world/model_plumbing/model_tier_chooser](model_tier_chooser/README.md), [hubofhubs/world/model_plumbing/vendor_model_caller](vendor_model_caller/README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)
- Specifications: [intent.csv](intent.csv), [problems.csv](problems.csv), [ideals.csv](ideals.csv)
- This intent's solutions, problems and ideals are kept in the folders beside the code listed above; `esoi specs where ID` names the file of any specification

*Generated from the CSV files beside this page by `esoi readmes`. Edit the CSV files, not this page.*
