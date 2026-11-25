# Vendor Model Caller

**Purpose:** Reach one vendor's model, and step to the next provider when one fails.

Breadcrumb: [Top](../../../../esoi/README.md) > [Awareness of the outside and interaction with it](../../README.md) > [Asking a model through one measured path](../README.md) > Vendor Model Caller

Part of [Asking a model through one measured path](../README.md)

## Vendor Model Caller (`vendor-model-caller`)

- Out of scope: Choosing the tier (the Model Tier Chooser does that) and the wording of the question (each part does that).
- Delegates to: model-tier-chooser
- Entry call: `hubofhubs.run("vendor-model-caller", ...)`
- Selected implementation: Multi-provider router (`multi_provider`)
- Metric: Provider failover
- Implemented by: [`hubofhubs/world/__init__.py`](../../__init__.py), [`hubofhubs/world/flow.py`](../../flow.py), [`hubofhubs/world/interface.py`](../../interface.py), [`hubofhubs/world/learning/__init__.py`](../../learning/__init__.py), [`hubofhubs/world/learning/interface.py`](../../learning/interface.py), [`hubofhubs/world/learning/investigation_record.py`](../../learning/investigation_record.py), [`hubofhubs/world/learning/investigation_store.py`](../../learning/investigation_store.py), [`hubofhubs/world/learning/recorded_research.py`](../../learning/recorded_research.py) and 215 more

### Top implementations of Vendor Model Caller

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Multi-provider router (`multi_provider`) | 100% (30 of 30 cases) | free | selected |
| 2 | `single_provider` | 40% (12 of 30 cases) | free |  |

**How it is scored:** Provider failover. A call is still answered when the primary provider fails, and a failure that is not the provider's (a bad request, a bad key) is raised, not hidden.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Anthropic provider | `vendor-model-caller:anthropic` | Plans, answers, searches the web and lists models through the Anthropic SDK. | [`hubofhubs/world/model_plumbing/vendor_model_caller/anthropic.py`](anthropic.py) |  |
| DeepSeek provider | `vendor-model-caller:deepseek` | DeepSeek's OpenAI-compatible API through the OpenAI adapter, thinking off by default. | [`hubofhubs/world/model_plumbing/vendor_model_caller/openai.py`](openai.py) |  |
| Gemini provider | `vendor-model-caller:gemini` | Plans, answers, searches with Google Search grounding, fetches URLs and lists models through the Google SDK. | [`hubofhubs/world/model_plumbing/vendor_model_caller/gemini.py`](gemini.py) |  |
| Multi-provider router | `vendor-model-caller:multi_provider` | Routes each call to the provider that serves its model, and steps to a fallback model on a quota, billing, timeout or outage error, and, when given a call guard (call_guard.py), counts every routed call per named job and per rolling hour, runs a request above balanced on balanced after many calls in one job, runs best on quality unless a person asked for it or the role is allowed, refuses models a consumer lists as never used, and in keyless mode refuses any call that would use an API key. | [`hubofhubs/world/model_plumbing/vendor_model_caller/router.py`](router.py) | selected |
| OpenAI provider | `vendor-model-caller:openai` | Plans, answers and lists models over the OpenAI chat API, or any compatible endpoint by base url. | [`hubofhubs/world/model_plumbing/vendor_model_caller/openai.py`](openai.py) |  |
| Claude Code CLI | `vendor-model-caller:claude_cli` | Asks Claude through the claude program on a Claude Code subscription, with no API key. | [`hubofhubs/world/model_plumbing/vendor_model_caller/claude_cli.py`](claude_cli.py) |  |

## Metrics

- Provider failover (`metric-vendor-model-caller`): leader `multi_provider`, 30 of 30 cases

## Where to go next

- Up: [hubofhubs](../../../README.md)
- Intent: [Asking a model through one measured path](../README.md)
- Repository: [top README](../../../../README.md)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
