# Specifications of muscle_memory

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [The form and internal context of a system](../SPECS.md#body)

## Problems

### hprob-common-request-replanned-each-time

<!-- esoi-base: name=18b708e9 description=60a9d293 who_has_it=8c788204 significance=df9b5da2 impediment=1b600706 workarounds=29cde1b4 solution_ids=c817b631 ideal_ids=d93225f8 parent_problem_ids=64e5f6f4 -->

**Name**: A common request is planned from scratch each time

**Description**: A request the system handles every day, such as asking what is on tomorrow's schedule, is planned again by the model or coded again by a person each time, even though the system already has an operation that serves it and a known reply.

**Who has it**: Teams whose AI answers the same kinds of requests over a system that already supports them.

**Significance**: Each re-plan costs a model round, can pick a different operation than last time and can reply in a shape the system does not support.

**Impediment**: The system's supported operations and their replies are known to its developers but are not declared anywhere the AI can recall them from.

**Workarounds**: Prompt text listing the operations, hand-written routing rules by keyword inside each product.

**Solution ids**:
- [muscle-memory](#muscle-memory) (Muscle Memory)

**Ideal ids**:
- [hideal-a-common-request-runs-its-practiced-operation](#hideal-a-common-request-runs-its-practiced-operation) (A common request runs its practiced operation)

**Parent problem ids**:
- [HP2](../../SPECS.md#hp2) (Parts not compared on the job at hand)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints.

## Ideals

### hideal-a-common-request-runs-its-practiced-operation

<!-- esoi-base: name=3368951d principle=67bbde57 state_description=912fe71b hints_of_measurement=4cd02b77 problem_ids=842bc664 solution_ids=c817b631 parent_ideal_ids=f52f1be1 -->

**Name**: A common request runs its practiced operation

**Principle**: A request the system already supports is carried out by its practiced operation, and the conscious step is only choosing the goal.

**State description**: For a supported request the AI is offered the system's own operation and the reply it supports before it plans anything.

**Hints of measurement**: The share of supported requests whose correct operation is recalled first, and of unsupported requests that recall nothing.

**Problem ids**:
- [hprob-common-request-replanned-each-time](#hprob-common-request-replanned-each-time) (A common request is planned from scratch each time)

**Solution ids**:
- [muscle-memory](#muscle-memory) (Muscle Memory)

**Parent ideal ids**:
- [HI4](../../SPECS.md#hi4) (Swappable parts)

## Solutions

### muscle-memory

<!-- esoi-base: name=bd166263 description=8c53385b purpose=5f1278a4 approach=5262d3fb out_of_scope=c83c78cf measures_of_success=3dec642a milestones=b53bf459 knowledge=70f88f4c parameters=a4e606f0 inputs=ab04d42d outputs=e2f67803 effects=e230d69a usage_notes=11c39f3d application_question=f61633ca problem_ids=842bc664 ideal_ids=d93225f8 metric_ids=ae3ec99d implementations=6faa9cab interface_name=1767e417 selected=be1437e0 authoritative_metric_id=ae3ec99d delegates_to=48df4c75 milestones_sentence=c230b2a6 -->

> Chosen now: [Declared operations by wording](#muscle-memorydeclared_operations) (it is the one selected and it leads the metric, 20 of 20 cases).

**Name**: Muscle Memory

**Description**: A request a system handles every day is carried out by the operation the system already practices for it, in seconds and with one or two small model calls, without the planning, reading and checking a new request needs. Everything else goes to the Mind unchanged, so everyday requests are fast and the Mind is kept for what is new.

**Purpose**: Let a common request be answered by the operation the system already supports for it, with the reply it supports, instead of being planned or coded again.

**Approach**: Declare each operation a system practices with the requests it serves, its steps, its reply and how it is corrected or undone; confirm with one model call which operation a request asks for and what it needs, ask only for what is missing, carry it out directly or hold it for the person's approval, and leave everything else to the Mind.

**Out of scope**: Running a step (the system's own governed path does that, with its consent and guards), anything a request asks beyond one practiced operation (the Mind does that), and saying where a system's data lives or where its requests arrive.

**Measures of success**: No operation carried out that the request did not ask for; the share of supported requests carried out directly; the seconds and model calls each one takes; and the share of direct actions the person then corrected or undid.

**Milestones**:
- supported-requests-practiced-operation [metric=metric-muscle-memory@tier-2]
  - **Sentence**: With no model call, a request worded as an operation is declared recalls that operation, and an unsupported request recalls nothing.
- carried-out-directly [metric=metric-muscle-memory@tier-2]
  - **Sentence**: On scripted requests, a supported request is carried out with one model call for a read and two for a write that needs a choice, and nothing runs for a request that is unsupported, incomplete or asks for more.
- seconds-on-a-real-system [metric=metric-muscle-memory@tier-3]
  - **Sentence**: On one real system, adding an item, reading the current items, reading a day and moving an item each finish within seconds and a handful of model calls, with no wrong action.
- learned-from-use [metric=metric-muscle-memory@tier-3]
  - **Sentence**: A request the Mind carried out with exactly the steps of one practiced operation is carried out directly the next time it is asked, and a correction undoes that.
- seen-approved-corrected-undone [metric=metric-muscle-memory@tier-3]
  - **Sentence**: On one real system, a direct action shows what was run with which values, a change waits for approval when the person requires it, and a later message or an edit of the values corrects or undoes the same item.

**Knowledge**: On one product (2026-12-14) everyday requests carried out directly finished in seconds with very few model calls, where the planned path took several times as long and many times the calls. A reply taken raw from a tool showed internal ids, so the reply is declared with the operation and ids are resolved to names. The confirming model sometimes declines a request it should take, which only sends the request down the planned path.

**Parameters**: How many candidate operations are put to confirmation (3 when none is given), and whether a change runs at once or waits for the person's approval (at once when none is given).

**Inputs**: A request, the operations a system declares with the example requests, steps and reply of each, and the system's own way of running a step.

**Outputs**: The operation carried out, with its reply in the form the operation declares and a record of what was run with which values; or the operation held for approval with the values it would use; or the one question for a value still missing; or that the request is not one practiced operation, with the candidate when there was one.

**Effects**: The steps of a confirmed operation run through the system's own governed path, at once or after the person approves. A correction changes the same item, and an undo reverses it. One or two small model calls.

**Usage notes**: A system declares for each operation: example requests, steps, the reply (a sentence filled from the results, the result itself, or one worded call for a narrower question), and where it applies how to correct and how to undo. With approval required for changes, a confirmed change is held and shown with its values, which the person may edit before it runs. The record of each direct action lets a later message or a form correct or undo it. An operation with no declared undo is shown as not undoable.

**Application question**: What requests does your system get every day, and what does it already do for each?

**Problem ids**:
- [hprob-common-request-replanned-each-time](#hprob-common-request-replanned-each-time) (A common request is planned from scratch each time)

**Ideal ids**:
- [hideal-a-common-request-runs-its-practiced-operation](#hideal-a-common-request-runs-its-practiced-operation) (A common request runs its practiced operation)

**Metric ids**:
- [metric-muscle-memory](#metric-muscle-memory)

**Implementations**:
- [declared_operations](#muscle-memorydeclared_operations) (Declared operations by wording)
- [labeled_examples](#muscle-memorylabeled_examples) (Nearest labeled examples)
- [confirmed_recall](#muscle-memoryconfirmed_recall) (Candidates confirmed by a model)
- [carried_out](#muscle-memorycarried_out) (Confirmed operation carried out directly)

**Interface name**: Practicing

**Selected**: [declared_operations](#muscle-memorydeclared_operations) (Declared operations by wording)

**Authoritative metric id**: [metric-muscle-memory](#metric-muscle-memory)

**Delegates to**:
- [hands](../hands/SPECS.md#hands) (Hands)
- [internal-context](../internal_context/SPECS.md#internal-context) (Internal Context)
- [intake-sources](../intake_sources/SPECS.md#intake-sources) (Intake Sources)
- [the-tools](../../world/SPECS.md#the-tools) (Tools)
- [example-matching](../example_matching/SPECS.md#example-matching) (Example Matching)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Tags**: text` to fill one): Tags, Change driver.

## Implementations

### muscle-memory:declared_operations

<!-- esoi-base: solution_id=c817b631 name=e18574ea description=4682cf11 advantages=b30ce2d1 disadvantages=7d37dab1 artifacts=5b061287 -->

**Solution id**: [muscle-memory](#muscle-memory) (Muscle Memory)

**Name**: Declared operations by wording

**Description**: The consumer declares its operations with the requests each serves; a request is ranked against each operation's `when` and `examples` text by TF-IDF cosine, and the operations above a floor are returned, best first, within the limit.

**Advantages**: Free, local, deterministic, needs no log or model; an operation the system adds is recalled as soon as it is declared.

**Disadvantages**: Recalls by shared words only, so a request that means the same with other words may be missed unless the declaration lists that phrasing; a model arm that judges meaning (not built) is the untried alternative.

**Artifacts**:
- [hubofhubs/body/muscle_memory/declared_operations.py](declared_operations.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### muscle-memory:labeled_examples

<!-- esoi-base: solution_id=c817b631 name=507a7f5f description=5c02a6b9 advantages=830060c7 disadvantages=49126155 artifacts=bf29fd91 -->

**Solution id**: [muscle-memory](#muscle-memory) (Muscle Memory)

**Name**: Nearest labeled examples

**Description**: Recalls the operations whose labeled example requests lie nearest the request by meaning, through a vector search the system supplies, with the best example of each operation deciding its rank.

**Advantages**: A request worded unlike any declaration still finds its operation, and a new phrasing is taught by adding one labeled example.

**Disadvantages**: Needs an embedding and a vector store from the system. An example labeled wrongly recalls the wrong operation.

**Artifacts**:
- [hubofhubs/body/muscle_memory/labeled_examples.py](labeled_examples.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### muscle-memory:confirmed_recall

<!-- esoi-base: solution_id=c817b631 name=3366290d description=3f4e8ced advantages=88273605 disadvantages=bc9cd866 artifacts=268ca72e -->

**Solution id**: [muscle-memory](#muscle-memory) (Muscle Memory)

**Name**: Candidates confirmed by a model

**Description**: Every way of recalling proposes candidates (shared wording, nearness to a labeled example), and one fast model call names the candidate the request asks for, or none.

**Advantages**: A request worded unlike any declaration reaches its operation, and a request the system does not support reaches none, because meaning is judged by a model and not by shared words or nearness.

**Disadvantages**: One model call on each request that has a candidate.

**Artifacts**:
- [hubofhubs/body/muscle_memory/confirmed_recall.py](confirmed_recall.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### muscle-memory:carried_out

<!-- esoi-base: solution_id=c817b631 name=c5f62f61 description=f7afe386 advantages=0b96ba4c disadvantages=8c791c1b artifacts=090da517 -->

**Solution id**: [muscle-memory](#muscle-memory) (Muscle Memory)

**Name**: Confirmed operation carried out directly

**Description**: One model call confirms which candidate operation the request asks for and fills what its first steps need; each step then runs through the system's own governed path, a second small call fills any step that depends on what the first steps returned, and the reply is the one the operation declares.

**Advantages**: An everyday request finishes in one or two small model calls with no planning. Anything unreadable, unsure, incomplete or beyond one operation runs nothing and goes to the Mind.

**Disadvantages**: Only as good as the candidates it is handed and the steps a system declares. A request that needs judgement between steps is not for it.

**Artifacts**:
- [hubofhubs/body/muscle_memory/carried_out.py](carried_out.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

## Metrics

### metric-muscle-memory

<!-- esoi-base: record=86a4a4c9 cascading_conditionals=835af2bc cascading_conditionals_when=b20cd4bc solution_ids=c817b631 measuring_solution_ids=a54cc9af parameters=2c8232ca ideal_ids=d93225f8 command=88e0ef77 parent_metric_ids=dc04f5fc -->

**Name**:

**Purpose**:

**Record**: On the same labelled requests: how many operations were carried out that the request did not ask for (the bar is none), the share of supported requests carried out directly, and the seconds and model calls of each. From use: the share of direct actions the person then corrected or undid. Cannot see: Requests nobody labelled are not represented. Seconds depend on the system the steps run in, so they are compared on one system at a time. A wrong action the person leaves uncorrected is not counted.

**Cascading conditionals**:
- free [sample=full | real=no | gate=competitive | tier=2]
  - **When**: the implementations that call no model are recorded on the same requests
- one [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **When**: the requests that need no model call pass: one real request runs end to end and is read by the intent owner

**Solution ids**:
- [muscle-memory](#muscle-memory) (Muscle Memory)

**Measuring solution ids**:
- [measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [labelled-answer-check](../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)
- [outcome-observation](../../self/integrity/measuring_methods/SPECS.md#outcome-observation)
- [resource-metering](../../self/integrity/measuring_methods/SPECS.md#resource-metering)

**Parameters**: {"measurement-harness": "A case passes when a practiced request is carried out directly, rightly and fast, with no operation the request did not ask for (the bar is none). Reported beside it: the share of supported requests carried out directly, and the seconds and model calls of each.", "labelled-answer-check": "The same labelled requests for every implementation, with the operations each one asks for, fixed before scoring.", "outcome-observation": "From use: the share of direct actions the person then corrected or undid. The actions that count are a correction or an undo of the direct action; the window and the privacy terms for linking them are not yet written.", "resource-metering": "Seconds depend on the system the steps run in, so they are compared on one system at a time; seconds and model calls are recorded for each request."}

**Ideal ids**:
- [hideal-a-common-request-runs-its-practiced-operation](#hideal-a-common-request-runs-its-practiced-operation) (A common request runs its practiced operation)

**Command**: esoi run muscle_memory --impl declared_operations

**Parent metric ids**:
- [metric-the-body](../../SPECS.md#metric-the-body)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration.
