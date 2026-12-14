# Model Tier Chooser

**Purpose:** Pick, for each model tier, the model that best fits what the tier is for, by that tier's own metric.

Breadcrumb: [Top](../../../../esoi/README.md) > [Awareness of the outside and interaction with it](../../README.md) > [Asking a model through one measured path](../README.md) > Model Tier Chooser

Part of [Asking a model through one measured path](../README.md)

## Model Tier Chooser (`model-tier-chooser`)

- Out of scope: Calling the model (the Vendor Model Caller does that) and the wording of the question (each part does that).
- Delegates to: vendor-model-caller
- Entry call: `hubofhubs.run("model-tier-chooser", {'available': ['anthropic']})`
- Selected implementation: Tier metric selector (`tier_selector`)
- Metric: Tier default by the tier's own public metric, Fast tier default, Balanced tier default, Quality tier default, Best tier default, Role tier by public evaluations, Tier passing work per cost, Model quality on hard maths, Vendor arms answer, Fast roles pooled cases
- Implemented by: [`hubofhubs/world/__init__.py`](../../__init__.py), [`hubofhubs/world/flow.py`](../../flow.py), [`hubofhubs/world/interface.py`](../../interface.py), [`hubofhubs/world/learning/__init__.py`](../../learning/__init__.py), [`hubofhubs/world/learning/interface.py`](../../learning/interface.py), [`hubofhubs/world/learning/investigation_record.py`](../../learning/investigation_record.py), [`hubofhubs/world/learning/investigation_store.py`](../../learning/investigation_store.py), [`hubofhubs/world/learning/recorded_research.py`](../../learning/recorded_research.py) and 215 more

### Top implementations of Model Tier Chooser

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Tier metric selector (`tier_selector`) | 100% (36 of 36 cases) | free | selected |

**How it is scored:** Tier default by the tier's own public metric. The default for each of the four tiers (fast, balanced, quality, best) is the cheapest and fastest arm that is at least as good as the tier's held default on public evaluations, by metric-tier-fast, -balanced, -quality and -best; best is capability only.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Tier metric selector | `model-tier-chooser:tier_selector` | Keeps the arms at least as good as the tier's held default on public evaluations (anchored minimums) and picks the cheapest and fastest of them by list price and published speed (public_metric.py); passing work per dollar on shared cases stays available as select and pick over measured arms. Role_tiers.py computes the tier of each per-call role from the same public rows (the lowest tier unless the next tier up shows a significant gain on the evaluations of the role's kind) and applies the owner's hard constraints after; a deep-run role takes the cheapest tier whose recorded pass rate on the deep-work cases (for file editing, on its own component, own_pass_rates) meets the sufficiency bar (sufficient_tier), and choose_tier, escalate and sub_agent_choice resolve a person's tier (current request, then standing guidance through the StandingTierGuidance port), a one-rung per-task escalation with a recorded reason, and a sub-agent's own default. | [`tiers.py`](tiers.py) | selected |

## Metrics

- Tier default by the tier's own public metric (`metric-model-tier-chooser`): The default for each of the four tiers (fast, balanced, quality, best) is the cheapest and fastest arm that is at least as good as the tier's held default on public evaluations, by metric-tier-fast, -balanced, -quality and -best; best is capability only. (leader `tier_selector`, 36 of 36 cases)
- Tier passing work per cost (`metric-tier-passing-work-per-cost`): The selector picks the arm with the most passing work per dollar, with every arm on the same cases.
- Model quality on hard maths (`metric-model-quality`): How well each current model does exact-answer AIME 2025 problems under one prompt, so the tier selector chooses on measured passing work per cost. (leader `deepseek_v4_pro`, 3 of 3 cases)
- Vendor arms answer (`metric-vendor-answers`): Each vendor at its cheapest current model answers exact-answer maths word problems, as evidence for which vendor serves a tier (vendors are complementary and are not ranked as rivals). (leader `claude_cli`, 3 of 3 cases)
- Fast tier default (`metric-tier-fast`): The fast tier's default is the cheapest and fastest model that is good enough for short structured calls, by public evaluations, list price and published speed.
- Balanced tier default (`metric-tier-balanced`): The balanced tier's default is the cheapest and fastest model that reliably completes multi-step tool and coding work.
- Quality tier default (`metric-tier-quality`): The quality tier's default is the cheapest and fastest model that is strong on the hardest reasoning and long-horizon work.
- Best tier default (`metric-tier-best`): The best tier's default is the arm with the highest independent capability score; cost and speed are not factors.
- Fast roles pooled cases (`metric-fast-roles-pool`): Whether a tier's model does the jobs of the call roles that resolve to the fast tier (classification, representative selection, folder view picking) as well as the tier above, on those roles' own existing cases pooled into one stage. (leader `tier_arm@candidate=3,tier=fast`, 108 of 112 cases)
- Role tier by public evaluations (`metric-role-tier`): The tier a call role uses is the lowest tier unless the next tier up shows a significant gain on the public evaluations that speak to the role's kind of call, with the owner's hard constraints applied after the metric and recorded as such. A deep-run role (deep work, main session, sub-agents) instead uses the cheapest tier that is good enough to get most tasks done by recorded evidence, unless the person names a higher one now or in earlier guidance, or a failed task escalates one rung for a stated reason.

## Where to go next

- Up: [hubofhubs](../../../README.md)
- Intent: [Asking a model through one measured path](../README.md)
- Repository: [top README](../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
