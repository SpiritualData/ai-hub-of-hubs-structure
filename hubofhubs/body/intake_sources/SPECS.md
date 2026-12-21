# Specifications of intake_sources

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [The Body](../SPECS.md#body)

## Solutions

### declare-and-read-request-sources

<!-- esoi-base: name=9204acfc approach=ca87155f purpose=8b18024c description=9ce08a72 out_of_scope=974a8c9f measures_of_success=8b18024c milestones=13c09f4d knowledge=3ea09094 parameters=52a1dfcf inputs=6127241f outputs=4ecd2477 effects=d4849084 usage_notes=78ec5ff3 application_question=f8da2f6e problem_ids=ae23c3a3 ideal_ids=a608b415 metric_ids=0a84de5f implementations=17d7a59e interface_name=1cf886b7 selected=17d7a59e authoritative_metric_id=0a84de5f milestones_sentence=fa72ad47 -->

> Chosen now: [Folder of Queued Requests](#declare-and-read-request-sourcesfolder_queue) (it is the one selected).

**Name:** Declare and read request sources

**Approach:** Offer one adapter shape for a source of requests (list the sources, pull what waits at one, each handed over once) and let a system declare its own adapter; the hub ships a folder queue.

**Purpose:** Let a system say where its requests come from and read them, without the hub being written for that system.

**Description:** Declares where this system's requests come from (a chat, a task queue, a place where meeting action items are written) and reads the requests waiting at each, handing each over once. The hub ships the folder queue; a system declares its own adapter.

**Out of scope:** Deciding who a request is from and what to do with it (Request Intake and the flow do that) and reading or writing the system's other data (Internal Context does that).

**Measures of success:** Let a system say where its requests come from and read them, without the hub being written for that system.

**Milestones:**
- let-system-say [metric=metric-intake-sources@tier-2]
  - **Sentence:** Let a system say where its requests come from and read them, without the hub being written for that system. (authoritative metric metric-intake-sources).

**Knowledge:**
- An integration such as email lives in the open-source runner and the product imports it, so the product holds no integration that applies to one organisation only. *(lesson; person:the author, 2026-09-27, 2026-10-08 (said 2 times))* <!-- k-intake-sources-1 -->

**Parameters:** read_limit (how many waiting requests are read at once, 10 when none is given)

**Inputs:** source_name (a source name, when one is named)

**Outputs:**
- declared_sources (the declared sources)
- waiting_requests (the requests waiting at one of the sources)

**Effects:**
- source_read (reads the declared source)
- request_removal (removes each request it hands over)

**Usage notes:** `hubofhubs.run("declare-and-read-request-sources", {"source": "", "limit": 10})` takes the waiting requests.

**Application question:** What places do your system's requests come from, and how many should be read at once?

**Problem ids:**
- [hprob-requests-come-from-places-the-system-cannot-see](../../consciousness/SPECS.md#hprob-requests-come-from-places-the-system-cannot-see) (Requests from unseen places)
- [hprob-system-context-not-declared](../SPECS.md#hprob-system-context-not-declared) (System context not declared)

**Ideal ids:**
- [hideal-every-request-is-taken-in-once](../../consciousness/SPECS.md#hideal-every-request-is-taken-in-once) (Every request taken in once)

**Metric ids:**
- [metric-intake-sources](#metric-for-declare-and-read-request-sources)

**Implementations:**
- [folder_queue](#declare-and-read-request-sourcesfolder_queue) (Folder of Queued Requests)

**Interface name:** IntakeSourcing

**Selected:** [folder_queue](#declare-and-read-request-sourcesfolder_queue) (Folder of Queued Requests)

**Authoritative metric id:** [metric-intake-sources](#metric-for-declare-and-read-request-sources)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Tags:** text` to fill one): Tags.

## Implementations

### declare-and-read-request-sources:folder_queue

<!-- esoi-base: name=470dda03 description=2cd6b15f advantages=b359472f disadvantages=d4d73258 artifacts=eff64cba solution_id=5f2dab88 -->

**Name:** Folder of Queued Requests

**Description:** Requests queued as JSON files in one folder, taken oldest first and removed once taken so each is handed over once.

**Advantages:** Needs nothing but a folder; any process can queue a request by writing a file.

**Disadvantages:** One source shape; a chat or a task list is a researched candidate with no arm yet.

**Artifacts:**
- [hubofhubs/body/intake_sources/queue.py](queue.py)

**Solution id:** [declare-and-read-request-sources](#declare-and-read-request-sources) (Declare and read request sources)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

## Metrics

### Metric for Declare and read request sources

<!-- esoi-base: purpose=70978eb9 limitations=13fd8892 cascading_conditionals=4a64665a formula=99ce181c cascading_conditionals_when=d1bfb358 solution_ids=5f2dab88 measuring_solution_ids=ef3edf3e ideal_ids=a608b415 command=6918bda0 parent_metric_ids=dc04f5fc -->

**Metric id:** metric-intake-sources · **Measures:** [declare-and-read-request-sources](#declare-and-read-request-sources)

**Formula:** [(measurement-harness, 0.5), (scripted-check, 0.5)]

> **Measured by:**
>
> - **measurement-harness** ([measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness))
> - **scripted-check** ([scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check))

**Purpose:** Conformance cases written here over a folder of queued requests. A second consumer's adapter scored by that consumer's code is needed to measure how little code a new source takes. Cannot see: One adapter shape (a folder of files); a chat or a task list is a researched candidate with no arm yet.

**Limitations:** Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:**
- offline [sample=full | real=no | gate=all-pass | tier=2]
  - **When:** tests/test_intake.py passes

**Solution ids:**
- [declare-and-read-request-sources](#declare-and-read-request-sources) (Declare and read request sources)

**Measuring solution ids:**
- [measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)

**Ideal ids:**
- [hideal-every-request-is-taken-in-once](../../consciousness/SPECS.md#hideal-every-request-is-taken-in-once) (Every request taken in once)

**Command:** python3 -m pytest tests/test_intake.py

**Parent metric ids:**
- [metric-the-body](../../SPECS.md#metric-for-fit-the-hub-to-a-system)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters.
