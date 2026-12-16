# Model Tier Chooser

**Purpose:** Pick, for each model tier, the model that best fits what the tier is for, by that tier's own metric.

Breadcrumb: [Top](../../../../esoi/README.md) > [Awareness of the outside and interaction with it](../../README.md) > [Asking a model through one measured path](../README.md) > Model Tier Chooser

Part of [Asking a model through one measured path](../README.md)

## Model Tier Chooser (`model-tier-chooser`)

- Out of scope: Calling the model (the Vendor Model Caller does that) and the wording of the question (each part does that).
- Delegates to: vendor-model-caller
- Entry call: `hubofhubs.run("model-tier-chooser", {'available': ['anthropic']})`
- Selected implementation: Tier metric selector (`tier_selector`)
- Metric: none yet
- Implemented by: [`hubofhubs/world/__init__.py`](../../__init__.py), [`hubofhubs/world/flow.py`](../../flow.py), [`hubofhubs/world/interface.py`](../../interface.py), [`hubofhubs/world/learning/__init__.py`](../../learning/__init__.py), [`hubofhubs/world/learning/interface.py`](../../learning/interface.py), [`hubofhubs/world/learning/investigation_record.py`](../../learning/investigation_record.py), [`hubofhubs/world/learning/investigation_store.py`](../../learning/investigation_store.py), [`hubofhubs/world/learning/recorded_research.py`](../../learning/recorded_research.py) and 215 more

### Top implementations of Model Tier Chooser

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Tier metric selector (`tier_selector`) | 100% (36 of 36 cases) | free | selected |

**How it is scored:** Real measurement. Measure every implementation as it is truly used.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Tier metric selector | `model-tier-chooser:tier_selector` | Keeps the arms at least as good as the tier's held default on public evaluations (anchored minimums) and picks the cheapest and fastest of them by list price and published speed (public_metric.py); passing work per dollar on shared cases stays available as select and pick over measured arms. Role_tiers.py computes the tier of each per-call role from the same public rows (the lowest tier unless the next tier up shows a significant gain on the evaluations of the role's kind) and applies the owner's hard constraints after; a deep-run role takes the cheapest tier whose recorded pass rate on the deep-work cases (for file editing, on its own component, own_pass_rates) meets the sufficiency bar (sufficient_tier), and choose_tier, escalate and sub_agent_choice resolve a person's tier (current request, then standing guidance through the StandingTierGuidance port), a one-rung per-task escalation with a recorded reason, and a sub-agent's own default. | [`tiers.py`](tiers.py) | selected |

## Metrics

- Real measurement (`metric-model-tier-chooser`): Measure every implementation as it is truly used. (leader `tier_selector`, 36 of 36 cases)
- Real measurement (`metric-tier-passing-work-per-cost`): Measure every implementation as it is truly used.
- Real measurement (`metric-model-quality`): Measure every implementation as it is truly used. (leader `deepseek_v4_pro`, 3 of 3 cases)
- Real measurement (`metric-vendor-answers`): Measure every implementation as it is truly used. (leader `claude_cli`, 3 of 3 cases)
- Real measurement (`metric-tier-fast`): Measure every implementation as it is truly used.
- Real measurement (`metric-tier-balanced`): Measure every implementation as it is truly used.
- Real measurement (`metric-tier-quality`): Measure every implementation as it is truly used.
- Real measurement (`metric-tier-best`): Measure every implementation as it is truly used.
- Real measurement (`metric-fast-roles-pool`): Measure every implementation as it is truly used. (leader `tier_arm@candidate=3,tier=fast`, 108 of 112 cases)
- Real measurement (`metric-role-tier`): Measure every implementation as it is truly used.

## Where to go next

- Up: [hubofhubs](../../../README.md)
- Intent: [Asking a model through one measured path](../README.md)
- Repository: [top README](../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
