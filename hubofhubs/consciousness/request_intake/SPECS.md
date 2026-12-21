# Specifications of request_intake

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Consciousness](../SPECS.md#consciousness)

## Solutions

### take-in-requests-once

<!-- esoi-base: name=6ab7c9a4 approach=74145c86 purpose=be0c59b9 description=76a38d10 out_of_scope=0fee5c74 measures_of_success=be0c59b9 milestones=8466ecc6 parameters=903ea500 inputs=9f50119a outputs=7d39ac41 effects=69893f8d usage_notes=65e89aa9 application_question=f4928400 problem_ids=a905396d ideal_ids=a608b415 metric_ids=38e899fe implementations=94cdba25 interface_name=591a3bd1 selected=94cdba25 authoritative_metric_id=38e899fe milestones_sentence=c35be28a -->

> Chosen now: [Every Declared Source](#take-in-requests-onceevery_declared_source) (it is the one selected).

**Name:** Take in requests once

**Approach:** For each source Body declares, pull the waiting requests once, attach each to the person it is from, and hand them to the flow.

**Purpose:** Take in every request a person makes, once, from wherever the system listens.

**Description:** Takes in the requests people make from every source Body declares and attaches each to the person who made it, so the rest of the flow can ask for that person's Representative.

**Out of scope:** Where requests come from (Body's Intake Sources define the adapters), answering them (the flow does that) and what each person is allowed (Representatives do that).

**Measures of success:** Take in every request a person makes, once, from wherever the system listens.

**Milestones:**
- take-request-person [metric=metric-request-intake@tier-2]
  - **Sentence:** Take in every request a person makes, once, from wherever the system listens. (authoritative metric metric-request-intake).

**Parameters:** None.

**Inputs:**
- sources (which sources to read)
- person (optionally one person)

**Outputs:** requests (a list of requests, each with its text, person and source)

**Effects:**
- source_reads (reads the sources through Intake Sources)
- request_removal (takes each request out of its source so it is handed over once)

**Usage notes:** `hubofhubs.run("take-in-requests-once", {"person": ""})` returns the waiting requests.

**Application question:** Where do people make requests to your system, and whose requests do you want read?

**Problem ids:**
- [hprob-requests-come-from-places-the-system-cannot-see](../SPECS.md#hprob-requests-come-from-places-the-system-cannot-see) (Requests from unseen places)

**Ideal ids:**
- [hideal-every-request-is-taken-in-once](../SPECS.md#hideal-every-request-is-taken-in-once) (Every request taken in once)

**Metric ids:**
- [metric-request-intake](#metric-for-take-in-requests-once)

**Implementations:**
- [every_declared_source](#take-in-requests-onceevery_declared_source) (Every Declared Source)

**Interface name:** RequestIntaking

**Selected:** [every_declared_source](#take-in-requests-onceevery_declared_source) (Every Declared Source)

**Authoritative metric id:** [metric-request-intake](#metric-for-take-in-requests-once)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Knowledge:** text` to fill one): Knowledge, Tags.

## Implementations

### take-in-requests-once:every_declared_source

<!-- esoi-base: name=a8728fca description=4eeb4e5d advantages=f4a9ccf8 disadvantages=3779c9a8 artifacts=361fcff0 solution_id=bf6fe4ba uses_solution_ids=5f2dab88 -->

**Name:** Every Declared Source

**Description:** Pulls from each declared source (or the ones named), drops a request with no text, a duplicate and a request from another person, and keeps arrival order.

**Advantages:** Nothing a person asked is lost or taken twice.

**Disadvantages:** It only reads sources Body declared.

**Artifacts:**
- [hubofhubs/consciousness/request_intake/intake.py](intake.py)

**Solution id:** [take-in-requests-once](#take-in-requests-once) (Take in requests once)

**Uses solution ids:**
- [declare-and-read-request-sources](../../body/intake_sources/SPECS.md#declare-and-read-request-sources) (Declare and read request sources)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

## Metrics

### Metric for Take in requests once

<!-- esoi-base: purpose=56b70b02 limitations=13fd8892 cascading_conditionals=4a64665a formula=99ce181c cascading_conditionals_when=d1bfb358 solution_ids=bf6fe4ba measuring_solution_ids=ef3edf3e ideal_ids=a608b415 command=6918bda0 parent_metric_ids=d1dab7d3 -->

**Metric id:** metric-request-intake · **Measures:** [take-in-requests-once](#take-in-requests-once)

**Formula:** [(measurement-harness, 0.5), (scripted-check, 0.5)]

> **Measured by:**
>
> - **measurement-harness** ([measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness))
> - **scripted-check** ([scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check))

**Purpose:** Conformance cases written here over the folder queue: one request per file, duplicates, an empty request, a request of another person. A replay of real decision requests and the requests of a real team would measure effective interaction and awareness; none is in this set. Cannot see: Checks that requests are taken in once and attached, not that a person was well served.

**Limitations:** Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:**
- offline [sample=full | real=no | gate=all-pass | tier=2]
  - **When:** tests/test_intake.py passes

**Solution ids:**
- [take-in-requests-once](#take-in-requests-once) (Take in requests once)

**Measuring solution ids:**
- [measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)

**Ideal ids:**
- [hideal-every-request-is-taken-in-once](../SPECS.md#hideal-every-request-is-taken-in-once) (Every request taken in once)

**Command:** python3 -m pytest tests/test_intake.py

**Parent metric ids:**
- [metric-the-consciousness](../../SPECS.md#metric-for-align-with-the-people-served)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters.
