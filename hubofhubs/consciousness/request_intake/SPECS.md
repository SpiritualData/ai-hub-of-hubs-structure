# Specifications of request_intake

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Adapting to the humans the system works with](../SPECS.md#consciousness)

## Solutions

### request-intake

<!-- esoi-base: name=10e48e9b description=76a38d10 purpose=be0c59b9 approach=74145c86 out_of_scope=0fee5c74 measures_of_success=be0c59b9 milestones=8466ecc6 parameters=903ea500 inputs=1f219c52 outputs=a4944b0d effects=16868b29 usage_notes=605d4f64 application_question=f4928400 problem_ids=a905396d ideal_ids=a608b415 metric_ids=38e899fe implementations=94cdba25 interface_name=591a3bd1 selected=94cdba25 authoritative_metric_id=38e899fe delegates_to=2910783c milestones_sentence=c35be28a -->

> Chosen now: [Every declared source](#request-intakeevery_declared_source) (it is the one selected).

**Name**: Request Intake

**Description**: Takes in the requests people make from every source Body declares and attaches each to the person who made it, so the rest of the flow can ask for that person's Representative.

**Purpose**: Take in every request a person makes, once, from wherever the system listens.

**Approach**: For each source Body declares, pull the waiting requests once, attach each to the person it is from, and hand them to the flow.

**Out of scope**: Where requests come from (Body's Intake Sources define the adapters), answering them (the flow does that) and what each person is allowed (Representatives do that).

**Measures of success**: Take in every request a person makes, once, from wherever the system listens.

**Milestones**:
- take-request-person [metric=metric-request-intake@tier-2]
  - **Sentence**: Take in every request a person makes, once, from wherever the system listens. (authoritative metric metric-request-intake).

**Parameters**: None.

**Inputs**: Which sources to read, and optionally one person.

**Outputs**: A list of requests, each with its text, person and source.

**Effects**: Reads the sources through Intake Sources and takes each request out of its source so it is handed over once.

**Usage notes**: `hubofhubs.run("request-intake", {"person": ""})` returns the waiting requests.

**Application question**: Where do people make requests to your system, and whose requests do you want read?

**Problem ids**:
- [hprob-requests-come-from-places-the-system-cannot-see](../SPECS.md#hprob-requests-come-from-places-the-system-cannot-see) (Requests from unseen places)

**Ideal ids**:
- [hideal-every-request-is-taken-in-once](../SPECS.md#hideal-every-request-is-taken-in-once) (Every request taken in once)

**Metric ids**:
- [metric-request-intake](#metric-request-intake)

**Implementations**:
- [every_declared_source](#request-intakeevery_declared_source) (Every declared source)

**Interface name**: RequestIntaking

**Selected**: [every_declared_source](#request-intakeevery_declared_source) (Every declared source)

**Authoritative metric id**: [metric-request-intake](#metric-request-intake)

**Delegates to**:
- [intake-sources](../../body/intake_sources/SPECS.md#intake-sources) (Intake Sources)
- [representatives](../representatives/SPECS.md#representatives) (Representatives)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Knowledge**: text` to fill one): Knowledge, Tags, Change driver.

## Implementations

### request-intake:every_declared_source

<!-- esoi-base: solution_id=1a9cae73 name=d1d06e69 description=4eeb4e5d advantages=f4a9ccf8 disadvantages=3779c9a8 artifacts=361fcff0 uses_solution_ids=1fa9d92a -->

**Solution id**: [request-intake](#request-intake) (Request Intake)

**Name**: Every declared source

**Description**: Pulls from each declared source (or the ones named), drops a request with no text, a duplicate and a request from another person, and keeps arrival order.

**Advantages**: Nothing a person asked is lost or taken twice.

**Disadvantages**: It only reads sources Body declared.

**Artifacts**:
- [hubofhubs/consciousness/request_intake/intake.py](intake.py)

**Uses solution ids**:
- [intake-sources](../../body/intake_sources/SPECS.md#intake-sources) (Intake Sources)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent.

## Metrics

### metric-request-intake

<!-- esoi-base: record=56b70b02 cascading_conditionals=4a64665a cascading_conditionals_when=d1bfb358 solution_ids=1a9cae73 measuring_solution_ids=ef3edf3e parameters=6d749d15 ideal_ids=a608b415 command=6918bda0 parent_metric_ids=d1dab7d3 -->

**Name**:

**Purpose**:

**Record**: Conformance cases written here over the folder queue: one request per file, duplicates, an empty request, a request of another person. A replay of real decision requests and the requests of a real team would measure effective interaction and awareness; none is in this set. Cannot see: Checks that requests are taken in once and attached, not that a person was well served.

**Cascading conditionals**:
- offline [sample=full | real=no | gate=all-pass | tier=2]
  - **When**: tests/test_intake.py passes

**Solution ids**:
- [request-intake](#request-intake) (Request Intake)

**Measuring solution ids**:
- [measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)

**Parameters**: {"measurement-harness": "A case passes when a request from a declared source is taken in once, with its person, and a request with no text or from another person is not, over a folder queue.", "scripted-check": "Promises: one request per file taken in once; a duplicate, an empty request and a request of another person are not. The scripts are the conformance cases in tests/test_intake.py. Held-out scripts, written after the implementation last changed by someone other than its implementer: none recorded yet. A script that involves timing, injected failure or concurrency is repeated and fails if its runs disagree. A clause with no script is reported."}

**Ideal ids**:
- [hideal-every-request-is-taken-in-once](../SPECS.md#hideal-every-request-is-taken-in-once) (Every request taken in once)

**Command**: python3 -m pytest tests/test_intake.py

**Parent metric ids**:
- [metric-the-consciousness](../../SPECS.md#metric-the-consciousness)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration.
