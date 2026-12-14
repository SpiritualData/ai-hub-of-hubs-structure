# Asking a model through one measured path

**Vision statement:** Every part asks a model through one path: the tier is chosen by measurement and the vendor behind it can change without any part noticing.

Breadcrumb: [Top](../../../esoi/README.md) > [Awareness of the outside and interaction with it](../README.md) > Asking a model through one measured path

This sub-intent is an implementation of the solution `model-plumbing` of its parent intent [`world`](../README.md). Opportunities: New models, vendors and prices appear outside the system, so the tier choice and the vendor adapters are improved by what is measured about them and not by what was configured once.

## How the solutions fit together

Model Plumbing is how every part asks a model. Model Tier Chooser picks, per tier, the model that did the most passing work per unit of cost. Vendor Model Caller asks that vendor and steps to the next provider when one fails.

## Running experiments

1. `exp-watch-model-releases` Weekly watch of models on the public evaluations: Which models were newly released or newly ranked in the last 7 days on the public evaluations the tier metrics read, and does any change a tier's public stage? (reevaluate 2026-12-08)

## One level below

This intent is implemented by the sub-intents and solutions below it; each shows whether it goes deeper.

- [Model Tier Chooser](model_tier_chooser/README.md) (solution with implementations): Pick, for each model tier, the model that best fits what the tier is for, by that tier's own metric.
- [Vendor Model Caller](vendor_model_caller/README.md) (solution with implementations): Reach one vendor's model, and step to the next provider when one fails.

## Solutions at a glance

| Solution | Handle | Entry call | Selected implementation | Metric |
|---|---|---|---|---|
| Model Tier Chooser: Keep arms with current public numbers, a list price and a published speed that reach the tier's anchored minimums (the held default's scores less a tolerance; tier_metrics.csv over registry/tier_public_scores.csv and tier_prices.csv), then score cost and speed with a small capability bonus; a missing number means not eligible; an arm at an effort the caller does not apply is not eligible; best uses capability alone. | `model-tier-chooser` | `hubofhubs.run("model-tier-chooser", {'available': ['anthropic']})` | Tier metric selector (`tier_selector`) | Tier default by the tier's own public metric, Fast tier default, Balanced tier default, Quality tier default, Best tier default, Role tier by public evaluations, Tier passing work per cost, Model quality on hard maths, Vendor arms answer, Fast roles pooled cases |
| Vendor Model Caller: Wrap each vendor behind one interface and route each call to the provider that serves its model, with a fallback when it fails. | `vendor-model-caller` | `hubofhubs.run("vendor-model-caller", ...)` | Multi-provider router (`multi_provider`) | Provider failover |

## Problems and ideals

**Problems**

- Every part picks its own model (`hprob-every-part-picks-its-own-model`): When each part that needs a model chooses and calls it its own way, tier choice, cost and failover are repeated in each part and drift apart.

## Metrics and their leaders

- Tier default by the tier's own public metric (`metric-model-tier-chooser`): The default for each of the four tiers (fast, balanced, quality, best) is the cheapest and fastest arm that is at least as good as the tier's held default on public evaluations, by metric-tier-fast, -balanced, -quality and -best; best is capability only.: leader `tier_selector`, 36 of 36 cases
- Tier passing work per cost (`metric-tier-passing-work-per-cost`): The selector picks the arm with the most passing work per dollar, with every arm on the same cases.
- Model quality on hard maths (`metric-model-quality`): How well each current model does exact-answer AIME 2025 problems under one prompt, so the tier selector chooses on measured passing work per cost.: leader `deepseek_v4_pro`, 3 of 3 cases
- Vendor arms answer (`metric-vendor-answers`): Each vendor at its cheapest current model answers exact-answer maths word problems, as evidence for which vendor serves a tier (vendors are complementary and are not ranked as rivals).: leader `claude_cli`, 3 of 3 cases
- Fast tier default (`metric-tier-fast`): The fast tier's default is the cheapest and fastest model that is good enough for short structured calls, by public evaluations, list price and published speed.
- Balanced tier default (`metric-tier-balanced`): The balanced tier's default is the cheapest and fastest model that reliably completes multi-step tool and coding work.
- Quality tier default (`metric-tier-quality`): The quality tier's default is the cheapest and fastest model that is strong on the hardest reasoning and long-horizon work.
- Best tier default (`metric-tier-best`): The best tier's default is the arm with the highest independent capability score; cost and speed are not factors.
- Fast roles pooled cases (`metric-fast-roles-pool`): Whether a tier's model does the jobs of the call roles that resolve to the fast tier (classification, representative selection, folder view picking) as well as the tier above, on those roles' own existing cases pooled into one stage.: leader `tier_arm@candidate=3,tier=fast`, 108 of 112 cases
- Role tier by public evaluations (`metric-role-tier`): The tier a call role uses is the lowest tier unless the next tier up shows a significant gain on the public evaluations that speak to the role's kind of call, with the owner's hard constraints applied after the metric and recorded as such. A deep-run role (deep work, main session, sub-agents) instead uses the cheapest tier that is good enough to get most tasks done by recorded evidence, unless the person names a higher one now or in earlier guidance, or a failed task escalates one rung for a stated reason.
- and 1 more: all 11 are in [metrics](#metrics) of the full specifications below

## Where to go next

- Parent intent: [Awareness of the outside and interaction with it](../README.md)
- Repository: [top README](../../../README.md)
- Specifications beside the code: [hubofhubs/world/model_plumbing/model_tier_chooser](model_tier_chooser/README.md), [hubofhubs/world/model_plumbing/vendor_model_caller](vendor_model_caller/README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)
- Specifications: [intent.csv](intent.csv), [problems.csv](problems.csv), [ideals.csv](ideals.csv)
- This intent's solutions, problems and ideals are kept in the folders beside the code listed above; `esoi specs where ID` names the file of any specification

---

## The full specifications

### Problems

- Every part picks its own model (`hprob-every-part-picks-its-own-model`): When each part that needs a model chooses and calls it its own way, tier choice, cost and failover are repeated in each part and drift apart.

### Solutions

| Solution | Handle | Selected | Metric |
|---|---|---|---|
| Model Tier Chooser: Keep arms with current public numbers, a list price and a published speed that reach the tier's anchored minimums (the held default's scores less a tolerance; tier_metrics.csv over registry/tier_public_scores.csv and tier_prices.csv), then score cost and speed with a small capability bonus; a missing number means not eligible; an arm at an effort the caller does not apply is not eligible; best uses capability alone. | `model-tier-chooser` | Tier metric selector (`tier_selector`) | Tier default by the tier's own public metric, Fast tier default, Balanced tier default, Quality tier default, Best tier default, Role tier by public evaluations, Tier passing work per cost, Model quality on hard maths, Vendor arms answer, Fast roles pooled cases |
| Vendor Model Caller: Wrap each vendor behind one interface and route each call to the provider that serves its model, with a fallback when it fails. | `vendor-model-caller` | Multi-provider router (`multi_provider`) | Provider failover |

### Implementations

| Implementation | Handle | Where | Sub-intent |
|---|---|---|---|
| Tier metric selector | `model-tier-chooser:tier_selector` | [hubofhubs/world/model_plumbing/model_tier_chooser/tiers.py](model_tier_chooser/tiers.py) |  |
| Anthropic provider | `vendor-model-caller:anthropic` | [hubofhubs/world/model_plumbing/vendor_model_caller/anthropic.py](vendor_model_caller/anthropic.py) |  |
| DeepSeek provider | `vendor-model-caller:deepseek` | [hubofhubs/world/model_plumbing/vendor_model_caller/openai.py](vendor_model_caller/openai.py) |  |
| Gemini provider | `vendor-model-caller:gemini` | [hubofhubs/world/model_plumbing/vendor_model_caller/gemini.py](vendor_model_caller/gemini.py) |  |
| Multi-provider router | `vendor-model-caller:multi_provider` | [hubofhubs/world/model_plumbing/vendor_model_caller/router.py](vendor_model_caller/router.py) |  |
| OpenAI provider | `vendor-model-caller:openai` | [hubofhubs/world/model_plumbing/vendor_model_caller/openai.py](vendor_model_caller/openai.py) |  |
| Claude Code CLI | `vendor-model-caller:claude_cli` | [hubofhubs/world/model_plumbing/vendor_model_caller/claude_cli.py](vendor_model_caller/claude_cli.py) |  |

### Experiments

- `exp-watch-model-releases` (running, from 2026-11-16, reevaluate 2026-12-08): Which models were newly released or newly ranked in the last 7 days on the public evaluations the tier metrics read, and does any change a tier's public stage? Held fixed: refresh every 7 days; size = quick; a model enters only through the tier metrics.

### Metrics

- Tier default by the tier's own public metric (`metric-model-tier-chooser`): The default for each of the four tiers (fast, balanced, quality, best) is the cheapest and fastest arm that is at least as good as the tier's held default on public evaluations, by metric-tier-fast, -balanced, -quality and -best; best is capability only.; `esoi run reason_and_answer --impl tier_selector`
- Tier passing work per cost (`metric-tier-passing-work-per-cost`): The selector picks the arm with the most passing work per dollar, with every arm on the same cases.; `python3 -m pytest hubofhubs/world/tests/test_tiers.py`
- Model quality on hard maths (`metric-model-quality`): How well each current model does exact-answer AIME 2025 problems under one prompt, so the tier selector chooses on measured passing work per cost.; `esoi run model_quality_aime --impl claude_haiku; esoi run model_quality_aime --impl claude_sonnet; esoi run model_quality_aime --impl claude_opus; esoi run model_quality_aime --impl gemini_2_5_flash_lite; esoi run model_quality_aime --impl gemini_2_5_flash; esoi run model_quality_aime --impl gpt_5_nano; esoi run model_quality_aime --impl gpt_5_mini; esoi run model_quality_aime --impl deepseek_flash`
- Vendor arms answer (`metric-vendor-answers`): Each vendor at its cheapest current model answers exact-answer maths word problems, as evidence for which vendor serves a tier (vendors are complementary and are not ranked as rivals).; `esoi run call_a_model --impl gemini; esoi run call_a_model --impl openai; esoi run call_a_model --impl deepseek; esoi run call_a_model --impl claude_cli`
- Fast tier default (`metric-tier-fast`): The fast tier's default is the cheapest and fastest model that is good enough for short structured calls, by public evaluations, list price and published speed.; `python3 -m pytest hubofhubs/world/model_plumbing/tests/test_tier_public_metric.py`
- Balanced tier default (`metric-tier-balanced`): The balanced tier's default is the cheapest and fastest model that reliably completes multi-step tool and coding work.; `python3 -m pytest hubofhubs/world/model_plumbing/tests/test_tier_public_metric.py`
- Quality tier default (`metric-tier-quality`): The quality tier's default is the cheapest and fastest model that is strong on the hardest reasoning and long-horizon work.; `python3 -m pytest hubofhubs/world/model_plumbing/tests/test_tier_public_metric.py`
- Best tier default (`metric-tier-best`): The best tier's default is the arm with the highest independent capability score; cost and speed are not factors.; `python3 -m pytest hubofhubs/world/model_plumbing/tests/test_tier_public_metric.py`
- Fast roles pooled cases (`metric-fast-roles-pool`): Whether a tier's model does the jobs of the call roles that resolve to the fast tier (classification, representative selection, folder view picking) as well as the tier above, on those roles' own existing cases pooled into one stage.; `esoi run fast_roles_pool --impl tier_arm@tier=fast; esoi run fast_roles_pool --impl tier_arm@tier=balanced; esoi run fast_roles_pool --impl tier_arm@candidate=1,tier=fast; esoi run fast_roles_pool --impl tier_arm@candidate=2,tier=fast; esoi run fast_roles_pool --impl tier_arm@candidate=3,tier=fast`
- Role tier by public evaluations (`metric-role-tier`): The tier a call role uses is the lowest tier unless the next tier up shows a significant gain on the public evaluations that speak to the role's kind of call, with the owner's hard constraints applied after the metric and recorded as such. A deep-run role (deep work, main session, sub-agents) instead uses the cheapest tier that is good enough to get most tasks done by recorded evidence, unless the person names a higher one now or in earlier guidance, or a failed task escalates one rung for a stated reason.; `python3 -m pytest hubofhubs/world/model_plumbing/tests/test_role_tier_metric.py hubofhubs/world/model_plumbing/tests/test_deep_run_tier_rule.py`
- Provider failover (`metric-vendor-model-caller`): A call is still answered when the primary provider fails, and a failure that is not the provider's (a bad request, a bad key) is raised, not hidden.; `esoi run provider_failover --impl multi_provider`


*Generated from the CSV files beside this page by `esoi readmes`. Edit the CSV files, not this page.*
