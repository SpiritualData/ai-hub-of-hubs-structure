# Call a vendor's model

**Purpose:** Reach one vendor's model, and step to the next provider when one fails.

Breadcrumb: [Top](../../../../esoi/README.md) > [The World](../../README.md) > [Model Plumbing](../README.md) > Call a vendor's model

Part of [Model Plumbing](../README.md)

## [Call a vendor's model](README.md) ([`call-a-vendors-model`](SPECS.md#call-a-vendors-model))

**Approach:** Wrap each vendor behind one interface and route each call to the provider that serves its model, with a fallback when it fails.

**Application question:** What model providers do you use?

**Out of scope:** Choosing the tier (the Model Tier Chooser does that) and the wording of the question (each part does that).

- **Problems:**
  - **[Parts not compared on the job at hand](../../../SPECS.md#hp2):** Lists of hubs say what exists, not which works best for a given job or how well parts work together. Public benchmarks rank some parts, but rarely on the cases a team actually has, and rarely together.
  - **[Wired to one hub](../../../SPECS.md#hp4):** When a system is wired to one hub, that hub's outage, price change or shutdown can stop the system or raise its cost, and switching usually means changing code.
  - **[Every part picks its own model](../SPECS.md#hprob-every-part-picks-its-own-model):** When each part that needs a model chooses and calls it its own way, tier choice, cost and failover are repeated in each part and drift apart.
- **Ideals:**
  - **[Swappable parts](../../../SPECS.md#hi4):** When a better part appears or a part fails, the system keeps working with the better or the working one, and no caller changes.
- **Used by:** [Plan and respond to a request](../../../intelligence/SPECS.md#plan-and-respond-to-a-request), [Retrieve context within a token budget](../../../intelligence/subconscious/context_retriever/README.md), [Edit files as asked](../../tools/file_editing/README.md), [Propose cards from files](../../../intelligence/subconscious/local_file_context/cards_from_files/README.md), [Send model calls through one path](../../SPECS.md#send-model-calls-through-one-path)
- **Entry call:** `hubofhubs.run("call-a-vendors-model", ...)`
- **Selected implementation:** **[Multi-Provider Router](SPECS.md#call-a-vendors-modelmulti_provider):** Routes each call to the provider that serves its model, and steps to a fallback model on a quota, billing, timeout or outage error, and, when given a call guard (call_guard.py), counts every routed call per named job and per rolling hour, runs a request above balanced on balanced after many calls in one job, runs best on quality unless a person asked for it or the role is allowed, refuses models a consumer lists as never used, and in keyless mode refuses any call that would use an API key.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-call-a-vendors-model):** Cases passed over 30 recorded provider failures (billing, quota, timeout, outage, none) against fake providers: no model, no network, no key. Cannot see: Fake providers use the vendors' published error wordings; a vendor that changes its wording is not seen until the cases are updated.
  - **Formula:** [(measurement-harness, 0.3333), (scripted-check, 0.3333), (resource-metering, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)**
- Implemented by: [`hubofhubs/world/model_plumbing/vendor_model_caller/__init__.py`](__init__.py), [`hubofhubs/world/model_plumbing/vendor_model_caller/anthropic.py`](anthropic.py), [`hubofhubs/world/model_plumbing/vendor_model_caller/call_guard.py`](call_guard.py), [`hubofhubs/world/model_plumbing/vendor_model_caller/claude_cli.py`](claude_cli.py), [`hubofhubs/world/model_plumbing/vendor_model_caller/claude_cli_turns.py`](claude_cli_turns.py), [`hubofhubs/world/model_plumbing/vendor_model_caller/family.py`](family.py), [`hubofhubs/world/model_plumbing/vendor_model_caller/gemini.py`](gemini.py), [`hubofhubs/world/model_plumbing/vendor_model_caller/interface.py`](interface.py) and 289 more

### Top implementations of Call a vendor's model

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Multi-Provider Router (`multi_provider`) | 100% (30 of 30 cases) | free | selected |
| 2 | `single_provider` | 40% (12 of 30 cases) | free |  |

How sure: the lead of `multi_provider` is large enough to expect it on other cases like these.

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-call-a-vendors-model)**. Cases passed over 30 recorded provider failures (billing, quota, timeout, outage, none) against fake providers: no model, no network, no key.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Anthropic Provider](SPECS.md#call-a-vendors-modelanthropic)** | `call-a-vendors-model:anthropic` | Plans, answers, searches the web and lists models through the Anthropic SDK. | [`anthropic.py`](anthropic.py) |  | none |
| **[DeepSeek Provider](SPECS.md#call-a-vendors-modeldeepseek)** | `call-a-vendors-model:deepseek` | DeepSeek's OpenAI-compatible API through the OpenAI adapter, thinking off by default. | [`openai.py`](openai.py) |  | none |
| **[Gemini Provider](SPECS.md#call-a-vendors-modelgemini)** | `call-a-vendors-model:gemini` | Plans, answers, searches with Google Search grounding, fetches URLs and lists models through the Google SDK. | [`gemini.py`](gemini.py) |  | none |
| **[Multi-Provider Router](SPECS.md#call-a-vendors-modelmulti_provider)** | `call-a-vendors-model:multi_provider` | Routes each call to the provider that serves its model, and steps to a fallback model on a quota, billing, timeout or outage error, and, when given a call guard (call_guard.py), counts every routed call per named job and per rolling hour, runs a request above balanced on balanced after many calls in one job, runs best on quality unless a person asked for it or the role is allowed, refuses models a consumer lists as never used, and in keyless mode refuses any call that would use an API key. | [`router.py`](router.py) | selected | none |
| **[OpenAI Provider](SPECS.md#call-a-vendors-modelopenai)** | `call-a-vendors-model:openai` | Plans, answers and lists models over the OpenAI chat API, or any compatible endpoint by base url. | [`openai.py`](openai.py) |  | none |
| **[Claude Code CLI](SPECS.md#call-a-vendors-modelclaude_cli)** | `call-a-vendors-model:claude_cli` | Asks Claude through the claude program on a Claude Code subscription, with no API key. | [`claude_cli.py`](claude_cli.py) |  | none |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-call-a-vendors-model):** Cases passed over 30 recorded provider failures (billing, quota, timeout, outage, none) against fake providers: no model, no network, no key. Cannot see: Fake providers use the vendors' published error wordings; a vendor that changes its wording is not seen until the cases are updated. (leader `multi_provider`, 30 of 30 cases)

## Where to go next

- Up: [hubofhubs](../../../README.md)
- Intent: [Model Plumbing](../README.md)
- Repository: [top README](../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
