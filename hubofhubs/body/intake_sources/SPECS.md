# Specifications of intake_sources

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [The form and internal context of a system](../SPECS.md#body)

## Solutions

### intake-sources

<!-- esoi-base: name=af51cc89 description=9ce08a72 purpose=8b18024c approach=ca87155f out_of_scope=974a8c9f measures_of_success=8b18024c milestones=13c09f4d parameters=63009b77 inputs=493edc90 outputs=b80f6c64 effects=dc26ea6c usage_notes=af72a355 application_question=f8da2f6e problem_ids=ae23c3a3 ideal_ids=a608b415 metric_ids=0a84de5f implementations=17d7a59e interface_name=1cf886b7 selected=17d7a59e authoritative_metric_id=0a84de5f delegates_to=4fe70674 milestones_sentence=fa72ad47 -->

> Chosen now: [Folder of queued requests](#intake-sourcesfolder_queue) (it is the one selected).

**Name**: Intake Sources

**Description**: Declares where this system's requests come from (a chat, a task queue, a place where meeting action items are written) and reads the requests waiting at each, handing each over once. The hub ships the folder queue; a system declares its own adapter.

**Purpose**: Let a system say where its requests come from and read them, without the hub being written for that system.

**Approach**: Offer one adapter shape for a source of requests (list the sources, pull what waits at one, each handed over once) and let a system declare its own adapter; the hub ships a folder queue.

**Out of scope**: Deciding who a request is from and what to do with it (Request Intake and the flow do that) and reading or writing the system's other data (Internal Context does that).

**Measures of success**: Let a system say where its requests come from and read them, without the hub being written for that system.

**Milestones**:
- let-system-say [metric=metric-intake-sources@tier-2]
  - **Sentence**: Let a system say where its requests come from and read them, without the hub being written for that system. (authoritative metric metric-intake-sources).

**Parameters**: How many waiting requests are read at once (10 when none is given).

**Inputs**: A source name, when one is named.

**Outputs**: The declared sources, and the requests waiting at one of them.

**Effects**: Reads the declared source and removes each request it hands over.

**Usage notes**: `hubofhubs.run("intake-sources", {"source": "", "limit": 10})` takes the waiting requests.

**Application question**: What places do your system's requests come from, and how many should be read at once?

**Problem ids**:
- [hprob-requests-come-from-places-the-system-cannot-see](../../consciousness/SPECS.md#hprob-requests-come-from-places-the-system-cannot-see) (Requests from unseen places)
- [hprob-system-context-not-declared](../SPECS.md#hprob-system-context-not-declared) (System context not declared)

**Ideal ids**:
- [hideal-every-request-is-taken-in-once](../../consciousness/SPECS.md#hideal-every-request-is-taken-in-once) (Every request taken in once)

**Metric ids**:
- [metric-intake-sources](#metric-intake-sources)

**Implementations**:
- [folder_queue](#intake-sourcesfolder_queue) (Folder of queued requests)

**Interface name**: IntakeSourcing

**Selected**: [folder_queue](#intake-sourcesfolder_queue) (Folder of queued requests)

**Authoritative metric id**: [metric-intake-sources](#metric-intake-sources)

**Delegates to**:
- [internal-context](../internal_context/SPECS.md#internal-context) (Internal Context)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Knowledge**: text` to fill one): Knowledge, Tags, Change driver.

## Implementations

### intake-sources:folder_queue

<!-- esoi-base: solution_id=1fa9d92a name=f628150c description=2cd6b15f advantages=b359472f disadvantages=d4d73258 artifacts=eff64cba -->

**Solution id**: [intake-sources](#intake-sources) (Intake Sources)

**Name**: Folder of queued requests

**Description**: Requests queued as JSON files in one folder, taken oldest first and removed once taken so each is handed over once.

**Advantages**: Needs nothing but a folder; any process can queue a request by writing a file.

**Disadvantages**: One source shape; a chat or a task list is a researched candidate with no arm yet.

**Artifacts**:
- [hubofhubs/body/intake_sources/queue.py](queue.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

## Metrics

### metric-intake-sources

<!-- esoi-base: record=70978eb9 cascading_conditionals=4a64665a cascading_conditionals_when=d1bfb358 solution_ids=1fa9d92a measuring_solution_ids=ef3edf3e parameters=dddbc78f ideal_ids=a608b415 command=6918bda0 parent_metric_ids=dc04f5fc -->

**Name**:

**Purpose**:

**Record**: Conformance cases written here over a folder of queued requests. A second consumer's adapter scored by that consumer's code is needed to measure how little code a new source takes. Cannot see: One adapter shape (a folder of files); a chat or a task list is a researched candidate with no arm yet.

**Cascading conditionals**:
- offline [sample=full | real=no | gate=all-pass | tier=2]
  - **When**: tests/test_intake.py passes

**Solution ids**:
- [intake-sources](#intake-sources) (Intake Sources)

**Measuring solution ids**:
- [measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)

**Parameters**: {"measurement-harness": "A case passes when an adapter hands over each waiting request once, skips what is not a request and leaves the rest of the source alone, over a folder of queued requests.", "scripted-check": "Promises: each waiting request is handed over once; a non-request is skipped; the rest of the source is untouched. The scripts are the conformance cases in tests/test_intake.py. Held-out scripts, written after the implementation last changed by someone other than its implementer: none recorded yet. A script that involves timing, injected failure or concurrency is repeated and fails if its runs disagree. A clause with no script is reported."}

**Ideal ids**:
- [hideal-every-request-is-taken-in-once](../../consciousness/SPECS.md#hideal-every-request-is-taken-in-once) (Every request taken in once)

**Command**: python3 -m pytest tests/test_intake.py

**Parent metric ids**:
- [metric-the-body](../../SPECS.md#metric-the-body)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration.
