# Specifications of vendor_model_caller

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Model Plumbing](../SPECS.md#model_plumbing)

## Solutions

### call-a-vendors-model

<!-- esoi-base: name=753878f9 approach=6984cb1a purpose=7d84df1e description=cd74ce59 out_of_scope=0690c05a measures_of_success=39ed5367 milestones=79d03847 knowledge=6357cb0c tags=3c462384 parameters=a7a0d89f inputs=05a8fda1 outputs=5f7b7d9b effects=eed1a04e usage_notes=5dae1445 application_question=0b5871c0 problem_ids=a5dce775 ideal_ids=f52f1be1 metric_ids=ca4b1246 implementations=8616af2a interface_name=3755f5e0 selected=775e17be authoritative_metric_id=ca4b1246 milestones_sentence=a9586ae6 -->

> Chosen now: [Multi-Provider Router](#call-a-vendors-modelmulti_provider) (it is the one selected and the metric determines it best, 30 of 30 cases).

**Name:** Call a vendor's model

**Approach:** Wrap each vendor behind one interface and route each call to the provider that serves its model, with a fallback when it fails.

**Purpose:** Reach one vendor's model, and step to the next provider when one fails.

**Description:** Plans, answers and lists models for one vendor, or for several through a router that steps to the next model when a provider fails.

**Out of scope:** Choosing the tier (the Model Tier Chooser does that) and the wording of the question (each part does that).

**Measures of success:** A call is answered when the primary provider fails, and a failure that is not the provider's is raised. Vendor answer quality is measured on choose-a-model-for-each-tier (metric-vendor-answers).

**Milestones:**
- arms-main-vendors [metric=metric-vendor-model-caller@tier-2]
  - **Sentence:** Arms for the main vendors and the Claude Code program, a router that fails over, and recorded failover and answer checks.

**Knowledge:** knowledge.csv: k-vendor-model-caller-1, k-vendor-model-caller-2, k-vendor-model-caller-3

**Tags:** external

**Parameters:** vendor_settings (per vendor: key, base url, options and fallback models, all constructor arguments; nothing is read from the environment)

**Inputs:**
- model_id (a model id)
- prompt (a prompt)
- planning_request (a planning request)

**Outputs:**
- text (text)
- plan (a plan)
- model_list (a list of models)

**Effects:**
- network_calls (network calls to the vendor)
- token_totals (token totals are kept per calling thread)

**Usage notes:** The router (multi_provider) is the arm the failover metric selects and the one a consumer wires; the vendor adapters and the keyless claude_cli program are the providers it routes to, recorded as complementary arms of the call_a_model component and never ranked against it. What a subscription call costs counts inside the balanced number of the tier choice, not as a default typed into the selection.

**Application question:** What model do you want to ask, what do you want to ask it, and what should be tried if it fails?

**Problem ids:**
- [HP2](../../../SPECS.md#hp2) (Parts not compared on the job at hand)
- [HP4](../../../SPECS.md#hp4) (Wired to one hub)
- [hprob-every-part-picks-its-own-model](../SPECS.md#hprob-every-part-picks-its-own-model) (Every part picks its own model)

**Ideal ids:**
- [HI4](../../../SPECS.md#hi4) (Swappable parts)

**Metric ids:**
- [metric-vendor-model-caller](#metric-for-call-a-vendors-model)

**Implementations:**
- [anthropic](#call-a-vendors-modelanthropic) (Anthropic Provider)
- [deepseek](#call-a-vendors-modeldeepseek) (DeepSeek Provider)
- [gemini](#call-a-vendors-modelgemini) (Gemini Provider)
- [multi_provider](#call-a-vendors-modelmulti_provider) (Multi-Provider Router)
- [openai](#call-a-vendors-modelopenai) (OpenAI Provider)
- [claude_cli](#call-a-vendors-modelclaude_cli) (Claude Code CLI)

**Interface name:** ModelCalling

**Selected:** [multi_provider](#call-a-vendors-modelmulti_provider) (Multi-Provider Router)

**Authoritative metric id:** [metric-vendor-model-caller](#metric-for-call-a-vendors-model)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

## Implementations

### call-a-vendors-model:anthropic

<!-- esoi-base: name=0bf298ec description=e8f76b0d advantages=d1ba4a10 disadvantages=8b69acc3 artifacts=2b054dbb solution_id=204542ee -->

**Name:** Anthropic Provider

**Description:** Plans, answers, searches the web and lists models through the Anthropic SDK.

**Advantages:** Native server-side web search tool.

**Disadvantages:** Needs the anthropic extra and a key; not measured in the vendor stage while the account is capped.

**Artifacts:**
- [hubofhubs/world/model_plumbing/vendor_model_caller/anthropic.py](anthropic.py)

**Solution id:** [call-a-vendors-model](#call-a-vendors-model) (Call a vendor's model)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### call-a-vendors-model:deepseek

<!-- esoi-base: name=4436c733 description=1a304ec4 advantages=f3b62f39 disadvantages=cc57ee7f artifacts=700a4012 solution_id=204542ee -->

**Name:** DeepSeek Provider

**Description:** DeepSeek's OpenAI-compatible API through the OpenAI adapter, thinking off by default.

**Advantages:** Low price per token.

**Disadvantages:** Thinking off by default trades some quality for speed and tokens.

**Artifacts:**
- [hubofhubs/world/model_plumbing/vendor_model_caller/openai.py](openai.py)

**Solution id:** [call-a-vendors-model](#call-a-vendors-model) (Call a vendor's model)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### call-a-vendors-model:gemini

<!-- esoi-base: name=c0142e02 description=bdf74e35 advantages=5ca3457f disadvantages=e185c895 artifacts=d11ad1bd solution_id=204542ee -->

**Name:** Gemini Provider

**Description:** Plans, answers, searches with Google Search grounding, fetches URLs and lists models through the Google SDK.

**Advantages:** Grounded search and URL reading built in.

**Disadvantages:** Needs the gemini extra and a key.

**Artifacts:**
- [hubofhubs/world/model_plumbing/vendor_model_caller/gemini.py](gemini.py)

**Solution id:** [call-a-vendors-model](#call-a-vendors-model) (Call a vendor's model)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### call-a-vendors-model:multi_provider

<!-- esoi-base: name=56c30ee5 description=25056224 advantages=ac994a48 disadvantages=3658428e artifacts=29fda64c solution_id=204542ee -->

**Name:** Multi-Provider Router

**Description:** Routes each call to the provider that serves its model, and steps to a fallback model on a quota, billing, timeout or outage error, and, when given a call guard (call_guard.py), counts every routed call per named job and per rolling hour, runs a request above balanced on balanced after many calls in one job, runs best on quality unless a person asked for it or the role is allowed, refuses models a consumer lists as never used, and in keyless mode refuses any call that would use an API key.

**Advantages:** Keeps answering when one vendor fails; no vendor lock in the consumer.

**Disadvantages:** Adds a hop of logic; a misconfigured fallback can hide a real fault.

**Artifacts:**
- [hubofhubs/world/model_plumbing/vendor_model_caller/router.py](router.py)

**Solution id:** [call-a-vendors-model](#call-a-vendors-model) (Call a vendor's model)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### call-a-vendors-model:openai

<!-- esoi-base: name=54ad4148 description=e2cae52e advantages=000d0d05 disadvantages=46745959 artifacts=700a4012 solution_id=204542ee -->

**Name:** OpenAI Provider

**Description:** Plans, answers and lists models over the OpenAI chat API, or any compatible endpoint by base url.

**Advantages:** Works with proxies and self-hosted servers.

**Disadvantages:** Needs the openai extra; no native web search.

**Artifacts:**
- [hubofhubs/world/model_plumbing/vendor_model_caller/openai.py](openai.py)

**Solution id:** [call-a-vendors-model](#call-a-vendors-model) (Call a vendor's model)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### call-a-vendors-model:claude_cli

<!-- esoi-base: name=5491a460 description=56417bb8 advantages=bcbda4a7 disadvantages=9b6b4541 artifacts=92aa5d86 solution_id=204542ee -->

**Name:** Claude Code CLI

**Description:** Asks Claude through the claude program on a Claude Code subscription, with no API key.

**Advantages:** No key and no per-call bill beyond the subscription.

**Disadvantages:** Starts a program per call, so it is slower than a direct API call and needs the program installed and logged in.

**Artifacts:**
- [hubofhubs/world/model_plumbing/vendor_model_caller/claude_cli.py](claude_cli.py)

**Solution id:** [call-a-vendors-model](#call-a-vendors-model) (Call a vendor's model)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

## Metrics

### Metric for Call a vendor's model

<!-- esoi-base: purpose=48c5dd7c limitations=13fd8892 cascading_conditionals=fc3dd0ae formula=1f00d1f7 cascading_conditionals_when=39677ec2 solution_ids=204542ee measuring_solution_ids=3fbb6d3b ideal_ids=f52f1be1 command=9951232c parent_metric_ids=1dcde1d4 -->

**Metric id:** metric-vendor-model-caller · **Measures:** [call-a-vendors-model](#call-a-vendors-model)

**Formula:** [(measurement-harness, 0.3333), (scripted-check, 0.3333), (resource-metering, 0.3333)]

> **Measured by:**
>
> - **measurement-harness** ([measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness))
> - **scripted-check** ([scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check))
> - **resource-metering** ([resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering))

**Purpose:** Cases passed over 30 recorded provider failures (billing, quota, timeout, outage, none) against fake providers: no model, no network, no key. Cannot see: Fake providers use the vendors' published error wordings; a vendor that changes its wording is not seen until the cases are updated.

**Limitations:** Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:**
- idea [kind=idea | scale=default | tier=1]
  - **When:** a new alternative is described: rate its description on the five questions of the scale before it is built
- offline [sample=full | real=no | gate=competitive | tier=2]
  - **When:** fake providers raise each recorded failure; free, so the whole set always runs

**Solution ids:**
- [call-a-vendors-model](#call-a-vendors-model) (Call a vendor's model)

**Measuring solution ids:**
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)
- [resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)

**Ideal ids:**
- [HI4](../../../SPECS.md#hi4) (Swappable parts)

**Command:** esoi run provider_failover --impl multi_provider

**Parent metric ids:**
- [metric-model-plumbing](../../SPECS.md#metric-for-send-model-calls-through-one-path)
- [metric-cards-from-files](../../../intelligence/subconscious/local_file_context/cards_from_files/SPECS.md#metric-for-propose-cards-from-files)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters.
