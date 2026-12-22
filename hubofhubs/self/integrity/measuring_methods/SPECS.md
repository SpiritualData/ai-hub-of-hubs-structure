# Specifications of measuring_methods

**Measuring Methods**
*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Parent intent: [The Self](../../SPECS.md#self)

**Sub-intents**:
- [built_world](built_world/SPECS.md#built_world) (The Built World)

## Intent

### measuring_methods

<!-- esoi-base: name=7b91efac vision_statement=78d34dd4 opportunities=873563b0 solution_coherence=ff27793c implements=584f0427 artifacts=342d2299 disadvantages=ce7e8c75 advantages=c857967c description=d73ab360 uses_solution_ids=937e732a -->

**Name:** Measuring Methods

**Vision statement:** Every metric of the hub applies a measuring solution with its own parameters, and no measure is written twice.

**Opportunities:** A measure improved once reaches every metric that applies it, and a measure that many metrics apply can be found by what it measures. A request that acts on accounts, records or outside services can be measured end to end in a built world with no real system touched.

**Solution coherence:** Measuring Solutions adopts, by reference to ESOI, the ways of measuring that the hub's metrics name: Measure implementations on real cases runs a metric's cases, Check promises with scripts, Check answers against labels and Check returned sets against references decide each case, Meter case resources counts what a case costs, Replay real use, Observe outcomes of results and Compare second readings read what people really asked and did, Grade public evidence pools others' results, Confirm against the parent metric holds a part to the whole it serves, Run metrics when they can change a decision bounds what a run may spend and Measure measurement quality rates a measure on a scale. Build a world for a request to act on is the hub's own measure: it builds the accounts, records and outside services a case acts on, so what a request changed can be read from the built state and judged by the scripted checks. Response Quality and Decision Check measure a piece of work and a decision with the judge and the independent checks the hub also uses to guard its answers. System integrity keeps them true to the metrics that name them.

**Implements:** [verify-system-integrity](../SPECS.md#verify-system-integrity) (Verify system integrity)

**Artifacts:**
- [hubofhubs/self/integrity/measuring_methods/](.)

**Disadvantages:** Response Quality and Decision Check guard answers at run time as well, so their records stay beside their code in Critical Thinking and this hierarchy refers to them instead of holding them.

**Advantages:** Every measure of the hub is found in one place, one definition per way of measuring, with each metric's own answers beside it in the metric's parameters.

**Description:** The measuring solutions the hub applies. The hub's measuring hierarchy, mirroring ESOI's Measuring Solutions: it adopts from ESOI each measuring solution that a metric of the hub applies, keeping the ESOI id as the local id, and holds the measuring solutions the hub defines for itself (Built World). The hub's other measuring solutions stay with the runtime parts whose code they are (Response Quality with its model judge and claim-support check, Decision Check) and are named here as the solutions this hierarchy uses.

**Uses solution ids:**
- [judge-response-quality](../../../intelligence/critical_thinking/response_quality/SPECS.md#judge-response-quality) (Judge response quality)
- [check-a-decision-with-independent-views](../../../intelligence/critical_thinking/decision_check/SPECS.md#check-a-decision-with-independent-views) (Check a decision with independent views)

> Not filled in (add a line such as `**Solution diagram:** text` to fill one): Solution diagram.

## Solutions

> **Solutions of this intent at a glance** (generated)
>
> - [measurement-harness](#measurement-harness) No implementation is selected yet.
> - [scripted-check](#scripted-check) No implementation is selected yet.
> - [labelled-answer-check](#labelled-answer-check) No implementation is selected yet.
> - [reference-set-check](#reference-set-check) No implementation is selected yet.
> - [resource-metering](#resource-metering) No implementation is selected yet.
> - [real-use-replay](#real-use-replay) No implementation is selected yet.
> - [outcome-observation](#outcome-observation) No implementation is selected yet.
> - [second-reading](#second-reading) No implementation is selected yet.
> - [public-evidence](#public-evidence) No implementation is selected yet.
> - [parent-confirmation](#parent-confirmation) No implementation is selected yet.
> - [when-metrics-are-run](#when-metrics-are-run) No implementation is selected yet.
> - [measure-measurement-quality](#measure-measurement-quality) No implementation is selected yet.
> - [build-a-world-for-a-request-to-act-on](#build-a-world-for-a-request-to-act-on): Build the accounts, records and earlier conversation a case needs, run the request through the implementation, and record what changed and the reply. Chosen now: [The Built World](built_world/SPECS.md#built_world) (it is the one selected).
> - [measure-likelihood-calibration](#measure-likelihood-calibration) No implementation is selected yet.

### measurement-harness

<!-- esoi-base: adopts=b341de7f -->

> No implementation is selected yet.

**Name:**

**Approach:**

**Purpose:**

**Description:**

**Measures of success:**

**Milestones:**

**Adopts:** @esoi/measurement-harness

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Out of scope:** text` to fill one): Out of scope, Knowledge, Tags, Parameters, Inputs, Outputs, Effects, Usage notes, Application question, Problem ids, Ideal ids, Metric ids, Implementations, Interface name, Selected, Authoritative metric id.

### scripted-check

<!-- esoi-base: adopts=10bb458d -->

> No implementation is selected yet.

**Name:**

**Approach:**

**Purpose:**

**Description:**

**Measures of success:**

**Milestones:**

**Adopts:** @esoi/scripted-check

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Out of scope:** text` to fill one): Out of scope, Knowledge, Tags, Parameters, Inputs, Outputs, Effects, Usage notes, Application question, Problem ids, Ideal ids, Metric ids, Implementations, Interface name, Selected, Authoritative metric id.

### labelled-answer-check

<!-- esoi-base: adopts=05d7f3a2 -->

> No implementation is selected yet.

**Name:**

**Approach:**

**Purpose:**

**Description:**

**Measures of success:**

**Milestones:**

**Adopts:** @esoi/labelled-answer-check

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Out of scope:** text` to fill one): Out of scope, Knowledge, Tags, Parameters, Inputs, Outputs, Effects, Usage notes, Application question, Problem ids, Ideal ids, Metric ids, Implementations, Interface name, Selected, Authoritative metric id.

### reference-set-check

<!-- esoi-base: adopts=4692fbd0 -->

> No implementation is selected yet.

**Name:**

**Approach:**

**Purpose:**

**Description:**

**Measures of success:**

**Milestones:**

**Adopts:** @esoi/reference-set-check

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Out of scope:** text` to fill one): Out of scope, Knowledge, Tags, Parameters, Inputs, Outputs, Effects, Usage notes, Application question, Problem ids, Ideal ids, Metric ids, Implementations, Interface name, Selected, Authoritative metric id.

### resource-metering

<!-- esoi-base: adopts=6d409093 -->

> No implementation is selected yet.

**Name:**

**Approach:**

**Purpose:**

**Description:**

**Measures of success:**

**Milestones:**

**Adopts:** @esoi/resource-metering

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Out of scope:** text` to fill one): Out of scope, Knowledge, Tags, Parameters, Inputs, Outputs, Effects, Usage notes, Application question, Problem ids, Ideal ids, Metric ids, Implementations, Interface name, Selected, Authoritative metric id.

### real-use-replay

<!-- esoi-base: adopts=62796335 -->

> No implementation is selected yet.

**Name:**

**Approach:**

**Purpose:**

**Description:**

**Measures of success:**

**Milestones:**

**Adopts:** @esoi/real-use-replay

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Out of scope:** text` to fill one): Out of scope, Knowledge, Tags, Parameters, Inputs, Outputs, Effects, Usage notes, Application question, Problem ids, Ideal ids, Metric ids, Implementations, Interface name, Selected, Authoritative metric id.

### outcome-observation

<!-- esoi-base: adopts=8900c08b -->

> No implementation is selected yet.

**Name:**

**Approach:**

**Purpose:**

**Description:**

**Measures of success:**

**Milestones:**

**Adopts:** @esoi/outcome-observation

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Out of scope:** text` to fill one): Out of scope, Knowledge, Tags, Parameters, Inputs, Outputs, Effects, Usage notes, Application question, Problem ids, Ideal ids, Metric ids, Implementations, Interface name, Selected, Authoritative metric id.

### second-reading

<!-- esoi-base: adopts=e838f2a0 -->

> No implementation is selected yet.

**Name:**

**Approach:**

**Purpose:**

**Description:**

**Measures of success:**

**Milestones:**

**Adopts:** @esoi/second-reading

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Out of scope:** text` to fill one): Out of scope, Knowledge, Tags, Parameters, Inputs, Outputs, Effects, Usage notes, Application question, Problem ids, Ideal ids, Metric ids, Implementations, Interface name, Selected, Authoritative metric id.

### public-evidence

<!-- esoi-base: adopts=bc99449e -->

> No implementation is selected yet.

**Name:**

**Approach:**

**Purpose:**

**Description:**

**Measures of success:**

**Milestones:**

**Adopts:** @esoi/public-evidence

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Out of scope:** text` to fill one): Out of scope, Knowledge, Tags, Parameters, Inputs, Outputs, Effects, Usage notes, Application question, Problem ids, Ideal ids, Metric ids, Implementations, Interface name, Selected, Authoritative metric id.

### parent-confirmation

<!-- esoi-base: adopts=5d498247 -->

> No implementation is selected yet.

**Name:**

**Approach:**

**Purpose:**

**Description:**

**Measures of success:**

**Milestones:**

**Adopts:** @esoi/parent-confirmation

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Out of scope:** text` to fill one): Out of scope, Knowledge, Tags, Parameters, Inputs, Outputs, Effects, Usage notes, Application question, Problem ids, Ideal ids, Metric ids, Implementations, Interface name, Selected, Authoritative metric id.

### when-metrics-are-run

<!-- esoi-base: adopts=1f8aa74e -->

> No implementation is selected yet.

**Name:**

**Approach:**

**Purpose:**

**Description:**

**Measures of success:**

**Milestones:**

**Adopts:** @esoi/when-metrics-are-run

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Out of scope:** text` to fill one): Out of scope, Knowledge, Tags, Parameters, Inputs, Outputs, Effects, Usage notes, Application question, Problem ids, Ideal ids, Metric ids, Implementations, Interface name, Selected, Authoritative metric id.

### measure-measurement-quality

<!-- esoi-base: adopts=d93f0d19 -->

> No implementation is selected yet.

**Name:**

**Approach:**

**Purpose:**

**Description:**

**Measures of success:**

**Milestones:**

**Adopts:** @esoi/measure-measurement-quality

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Out of scope:** text` to fill one): Out of scope, Knowledge, Tags, Parameters, Inputs, Outputs, Effects, Usage notes, Application question, Problem ids, Ideal ids, Metric ids, Implementations, Interface name, Selected, Authoritative metric id.

### build-a-world-for-a-request-to-act-on

<!-- esoi-base: name=d42556f3 approach=e740e524 purpose=4118f389 description=e0390e23 out_of_scope=d6e82fd6 measures_of_success=7db4079d milestones=9e24a0c7 parameters=09dc2bf9 inputs=a7643654 outputs=0a960273 effects=da1d96c7 usage_notes=61437e56 application_question=fc02b407 problem_ids=dc36817f ideal_ids=9dbfb85f metric_ids=c37fc242 implementations=83c421a6 selected=83c421a6 authoritative_metric_id=c37fc242 milestones_sentence=b9cb374d -->

> Chosen now: [The Built World](built_world/SPECS.md#built_world) (it is the one selected).

**Name:** Build a world for a request to act on

**Approach:** Build the accounts, records and earlier conversation a case needs, run the request through the implementation, and record what changed and the reply.

**Purpose:** Build the accounts, records and outside services a request acts on and run the request end to end in them.

**Description:** The accounts and records a request acts on, and the outside services it calls, are built for each case and the request is run end to end in them, so what changed can be checked against what must and must not change. It stands in for the world a request acts on, as Simulated People stands in for the people a measurement needs.

**Out of scope:** Deciding whether the change was right (a scripted check does that), judging the reply, and reaching a real outside system.

**Measures of success:** Every case builds the same state each time it is run, and what changed in it is recorded exactly.

**Milestones:**
- interface-and-scripted-check
  - **Sentence:** An interface for building a case's world exists, and a scripted check compares what changed in it with what must and must not change.
- systems-implementation-adopts
  - **Sentence:** A systems implementation adopts the interface and runs a request end to end in a built world.

**Parameters:**
- case_state (each case's built state)
- earlier_turns (each case's earlier turns)
- expected_changes (each case's expected changes)
- forbidden_changes (each case's forbidden changes)
- recorded_services (outside services stood in by recorded responses)
- fixed_day (a fixed calendar day for the run)

**Inputs:** implementation (the implementation or variant to run)

**Outputs:**
- case_changes (for each case, what changed)
- case_reply (for each case, the reply)

**Effects:** simulated_run (builds state and runs the request in it; nothing real is read or changed)

**Usage notes:** No code exists for it yet. Checking what changed against what must and must not change is done by the scripted-check method of ESOI (id scripted-check). Outside services are stood in by recorded responses, built on the cassette support of ESOI's measurement harness. A request that needs a real outside system is measured only against its stand-in.

**Application question:** What does each request act on, and what must and must not change?

**Problem ids:**
- [hprob-requests-judged-without-the-world-they-act-on](built_world/SPECS.md#hprob-requests-judged-without-the-world-they-act-on) (Requests judged by reply, not by what they changed)
- [hprob-what-a-request-did-outside-is-taken-from-its-reply](../../../world/SPECS.md#hprob-what-a-request-did-outside-is-taken-from-its-reply) (What a request did outside is taken from its reply)

**Ideal ids:**
- [hideal-what-changed-is-what-was-meant](built_world/SPECS.md#hideal-what-changed-is-what-was-meant) (Changes that match the request)

**Metric ids:**
- [metric-built-world](#metric-for-build-a-world-for-a-request-to-act-on)

**Implementations:**
- [built_world](built_world/SPECS.md#built_world) (The Built World)

**Selected:** [built_world](built_world/SPECS.md#built_world) (The Built World)

**Authoritative metric id:** [metric-built-world](#metric-for-build-a-world-for-a-request-to-act-on)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Knowledge:** text` to fill one): Knowledge, Tags, Interface name, Adopts.

### measure-likelihood-calibration

<!-- esoi-base: name=f479a0e5 adopts=c5b42fd5 -->

> No implementation is selected yet.

**Name:** Measure likelihood calibration

**Approach:**

**Purpose:**

**Description:**

**Measures of success:**

**Milestones:**

**Adopts:** @esoi/measure-likelihood-calibration

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Out of scope:** text` to fill one): Out of scope, Knowledge, Tags, Parameters, Inputs, Outputs, Effects, Usage notes, Application question, Problem ids, Ideal ids, Metric ids, Implementations, Interface name, Selected, Authoritative metric id.

## Metrics

### Metric for Build a world for a request to act on

<!-- esoi-base: purpose=7469ad67 limitations=13fd8892 cascading_conditionals=b138bf67 formula=99ce181c cascading_conditionals_when=a71a7e86 solution_ids=92e1f051 measuring_solution_ids=ef3edf3e parameters=f3ba60aa ideal_ids=9dbfb85f parent_metric_ids=9a16955d -->

**Metric id:** metric-built-world · **Measures:** [build-a-world-for-a-request-to-act-on](#build-a-world-for-a-request-to-act-on)

**Formula:** [(measurement-harness, 0.5), (scripted-check, 0.5)]

> **Measured by:**
>
> - **measurement-harness** ([measurement-harness](#measurement-harness))
> - **scripted-check** ([scripted-check](#scripted-check))

**Purpose:** What a request changes in the world built for it matches what must change and nothing that must not. Draft: no cases or runs exist yet. Cannot see: A request that needs a real outside system is measured only against recorded responses.

**Limitations:** Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:**
- idea [kind=idea | scale=default | tier=1]
  - **When:** a new alternative is described: rate its specification before it is built
- offline [real=no | gate=all-pass | tier=2]
  - **When:** the arm exists: scripted cases with no model call
- one [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **When:** the offline cases pass: one real case runs end to end and is read by the intent owner

**Solution ids:**
- [build-a-world-for-a-request-to-act-on](#build-a-world-for-a-request-to-act-on) (Build a world for a request to act on)

**Measuring solution ids:**
- [measurement-harness](#measurement-harness)
- [scripted-check](#scripted-check)

**Parameters:**

- **measurement-harness** ([measurement-harness](#measurement-harness))
  - **Question:** What do you measure, and what counts as success?
  - **Answer:** Draft, no cases or runs yet. Intended pass rule: what a request changes in the world built for it matches what must change and nothing that must not.
- **scripted-check** ([scripted-check](#scripted-check))
  - **Question:** What do you measure, and what counts as success?
  - **Answer:** Promise: the changes the built state shows equal the expected changes and include no forbidden change. No scripts are written yet. A request that needs a real outside system is measured only against recorded responses.

**Ideal ids:**
- [hideal-what-changed-is-what-was-meant](built_world/SPECS.md#hideal-what-changed-is-what-was-meant) (Changes that match the request)

**Parent metric ids:**
- [metric-the-world](../../../SPECS.md#metric-for-bring-in-the-outside-world)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Command.
