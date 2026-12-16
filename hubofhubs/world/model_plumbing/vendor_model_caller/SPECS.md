# Specifications of vendor_model_caller

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Asking a model through one measured path](../SPECS.md#model_plumbing)

## Solutions

### vendor-model-caller

<!-- esoi-base: name=9ae99b4f description=cd74ce59 purpose=7d84df1e approach=6984cb1a out_of_scope=0690c05a measures_of_success=9400e9ad milestones=79d03847 knowledge=e0fc73f2 tags=3c462384 parameters=a675793f inputs=70ca67b0 outputs=e45a5e92 effects=c89e0eee usage_notes=5dae1445 application_question=0b5871c0 problem_ids=a5dce775 ideal_ids=f52f1be1 metric_ids=ca4b1246 implementations=8616af2a interface_name=3755f5e0 selected=775e17be authoritative_metric_id=ca4b1246 delegates_to=1c19c9d0 milestones_sentence=a9586ae6 -->

> Chosen now: [Multi-provider router](#vendor-model-callermulti_provider) (it is the one selected and the metric determines it best, 30 of 30 cases).

**Name**: Vendor Model Caller

**Description**: Plans, answers and lists models for one vendor, or for several through a router that steps to the next model when a provider fails.

**Purpose**: Reach one vendor's model, and step to the next provider when one fails.

**Approach**: Wrap each vendor behind one interface and route each call to the provider that serves its model, with a fallback when it fails.

**Out of scope**: Choosing the tier (the Model Tier Chooser does that) and the wording of the question (each part does that).

**Measures of success**: A call is answered when the primary provider fails, and a failure that is not the provider's is raised. Vendor answer quality is measured on model-tier-chooser (metric-vendor-answers).

**Milestones**:
- arms-main-vendors [metric=metric-vendor-model-caller@tier-2]
  - **Sentence**: Arms for the main vendors and the Claude Code program, a router that fails over, and recorded failover and answer checks.

**Knowledge**:
- Each vendor's SDK and the claude program have their own limits, listed beside the arm in the requirements table. *(best guess; the solution's knowledge field of vendor-model-caller, migrated 2026-11-08)* <!-- k-vendor-model-caller-1 -->

**Tags**: external

**Parameters**: Per vendor: key, base url, options and fallback models, all constructor arguments; nothing is read from the environment.

**Inputs**: A model id and a prompt, or a planning request.

**Outputs**: Text, a plan or a list of models.

**Effects**: Network calls to the vendor; token totals are kept per calling thread.

**Usage notes**: The router (multi_provider) is the arm the failover metric selects and the one a consumer wires; the vendor adapters and the keyless claude_cli program are the providers it routes to, recorded as complementary arms of the call_a_model component and never ranked against it. What a subscription call costs counts inside the balanced number of the tier choice, not as a default typed into the selection.

**Application question**: What model do you want to ask, what do you want to ask it, and what should be tried if it fails?

**Problem ids**:
- [HP2](../../../SPECS.md#hp2) (Parts not compared on the job at hand)
- [HP4](../../../SPECS.md#hp4) (Wired to one hub)
- [hprob-every-part-picks-its-own-model](../SPECS.md#hprob-every-part-picks-its-own-model) (Every part picks its own model)

**Ideal ids**:
- [HI4](../../../SPECS.md#hi4) (Swappable parts)

**Metric ids**:
- [metric-vendor-model-caller](#metric-vendor-model-caller)

**Implementations**:
- [anthropic](#vendor-model-calleranthropic) (Anthropic provider)
- [deepseek](#vendor-model-callerdeepseek) (DeepSeek provider)
- [gemini](#vendor-model-callergemini) (Gemini provider)
- [multi_provider](#vendor-model-callermulti_provider) (Multi-provider router)
- [openai](#vendor-model-calleropenai) (OpenAI provider)
- [claude_cli](#vendor-model-callerclaude_cli) (Claude Code CLI)

**Interface name**: ModelCalling

**Selected**: [multi_provider](#vendor-model-callermulti_provider) (Multi-provider router)

**Authoritative metric id**: [metric-vendor-model-caller](#metric-vendor-model-caller)

**Delegates to**:
- [model-tier-chooser](../model_tier_chooser/SPECS.md#model-tier-chooser) (Model Tier Chooser)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Change driver**: text` to fill one): Change driver.

## Implementations

### vendor-model-caller:anthropic

<!-- esoi-base: solution_id=9f13165c name=12039f03 description=e8f76b0d advantages=d1ba4a10 disadvantages=8b69acc3 artifacts=2b054dbb -->

**Solution id**: [vendor-model-caller](#vendor-model-caller) (Vendor Model Caller)

**Name**: Anthropic provider

**Description**: Plans, answers, searches the web and lists models through the Anthropic SDK.

**Advantages**: Native server-side web search tool.

**Disadvantages**: Needs the anthropic extra and a key; not measured in the vendor stage while the account is capped.

**Artifacts**:
- [hubofhubs/world/model_plumbing/vendor_model_caller/anthropic.py](anthropic.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### vendor-model-caller:deepseek

<!-- esoi-base: solution_id=9f13165c name=7fb19b72 description=1a304ec4 advantages=f3b62f39 disadvantages=cc57ee7f artifacts=700a4012 -->

**Solution id**: [vendor-model-caller](#vendor-model-caller) (Vendor Model Caller)

**Name**: DeepSeek provider

**Description**: DeepSeek's OpenAI-compatible API through the OpenAI adapter, thinking off by default.

**Advantages**: Low price per token.

**Disadvantages**: Thinking off by default trades some quality for speed and tokens.

**Artifacts**:
- [hubofhubs/world/model_plumbing/vendor_model_caller/openai.py](openai.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### vendor-model-caller:gemini

<!-- esoi-base: solution_id=9f13165c name=348a9a6a description=bdf74e35 advantages=5ca3457f disadvantages=e185c895 artifacts=d11ad1bd -->

**Solution id**: [vendor-model-caller](#vendor-model-caller) (Vendor Model Caller)

**Name**: Gemini provider

**Description**: Plans, answers, searches with Google Search grounding, fetches URLs and lists models through the Google SDK.

**Advantages**: Grounded search and URL reading built in.

**Disadvantages**: Needs the gemini extra and a key.

**Artifacts**:
- [hubofhubs/world/model_plumbing/vendor_model_caller/gemini.py](gemini.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### vendor-model-caller:multi_provider

<!-- esoi-base: solution_id=9f13165c name=cbed79e0 description=25056224 advantages=ac994a48 disadvantages=3658428e artifacts=29fda64c -->

**Solution id**: [vendor-model-caller](#vendor-model-caller) (Vendor Model Caller)

**Name**: Multi-provider router

**Description**: Routes each call to the provider that serves its model, and steps to a fallback model on a quota, billing, timeout or outage error, and, when given a call guard (call_guard.py), counts every routed call per named job and per rolling hour, runs a request above balanced on balanced after many calls in one job, runs best on quality unless a person asked for it or the role is allowed, refuses models a consumer lists as never used, and in keyless mode refuses any call that would use an API key.

**Advantages**: Keeps answering when one vendor fails; no vendor lock in the consumer.

**Disadvantages**: Adds a hop of logic; a misconfigured fallback can hide a real fault.

**Artifacts**:
- [hubofhubs/world/model_plumbing/vendor_model_caller/router.py](router.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### vendor-model-caller:openai

<!-- esoi-base: solution_id=9f13165c name=6a685f24 description=e2cae52e advantages=000d0d05 disadvantages=46745959 artifacts=700a4012 -->

**Solution id**: [vendor-model-caller](#vendor-model-caller) (Vendor Model Caller)

**Name**: OpenAI provider

**Description**: Plans, answers and lists models over the OpenAI chat API, or any compatible endpoint by base url.

**Advantages**: Works with proxies and self-hosted servers.

**Disadvantages**: Needs the openai extra; no native web search.

**Artifacts**:
- [hubofhubs/world/model_plumbing/vendor_model_caller/openai.py](openai.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### vendor-model-caller:claude_cli

<!-- esoi-base: solution_id=9f13165c name=5491a460 description=56417bb8 advantages=bcbda4a7 disadvantages=9b6b4541 artifacts=92aa5d86 -->

**Solution id**: [vendor-model-caller](#vendor-model-caller) (Vendor Model Caller)

**Name**: Claude Code CLI

**Description**: Asks Claude through the claude program on a Claude Code subscription, with no API key.

**Advantages**: No key and no per-call bill beyond the subscription.

**Disadvantages**: Starts a program per call, so it is slower than a direct API call and needs the program installed and logged in.

**Artifacts**:
- [hubofhubs/world/model_plumbing/vendor_model_caller/claude_cli.py](claude_cli.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

## Metrics

### metric-vendor-model-caller

<!-- esoi-base: record=48c5dd7c cascading_conditionals=fc3dd0ae cascading_conditionals_when=39677ec2 solution_ids=9f13165c measuring_solution_ids=3fbb6d3b parameters=a5153c45 ideal_ids=f52f1be1 command=9951232c parent_metric_ids=1dcde1d4 -->

**Name**:

**Purpose**:

**Record**: Cases passed over 30 recorded provider failures (billing, quota, timeout, outage, none) against fake providers: no model, no network, no key. Cannot see: Fake providers use the vendors' published error wordings; a vendor that changes its wording is not seen until the cases are updated.

**Cascading conditionals**:
- idea [kind=idea | scale=default | tier=1]
  - **When**: a new alternative is described: rate its description on the five questions of the scale before it is built
- offline [sample=full | real=no | gate=competitive | tier=2]
  - **When**: fake providers raise each recorded failure; free, so the whole set always runs

**Solution ids**:
- [vendor-model-caller](#vendor-model-caller) (Vendor Model Caller)

**Measuring solution ids**:
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)
- [resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)

**Parameters**: {"measurement-harness": "A case passes when a call is still answered when the primary provider fails, and a failure that is not the provider's (a bad request, a bad key) is raised, not hidden. Thirty recorded provider failures (billing, quota, timeout, outage, none) against fake providers: no model, no network, no key.", "scripted-check": "Promises: failover on a provider failure; a bad request or key is raised. One script per recorded failure; fake providers use the vendors' published error wordings, so a vendor that changes its wording is not seen until the cases are updated. Held-out scripts, written after the implementation last changed by someone other than its implementer: none recorded yet. A script that involves timing, injected failure or concurrency is repeated and fails if its runs disagree. A clause with no script is reported.", "resource-metering": "Per case at most $0.001 and 1 seconds ([balance.provider_failover] in esoi.toml); an arm that spends the whole of either gets zero for it."}

**Ideal ids**:
- [HI4](../../../SPECS.md#hi4) (Swappable parts)

**Command**: esoi run provider_failover --impl multi_provider

**Parent metric ids**:
- [metric-model-plumbing](../../SPECS.md#metric-model-plumbing)
- [metric-cards-from-files](../../../intelligence/subconscious/local_file_context/cards_from_files/SPECS.md#metric-cards-from-files)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration.
