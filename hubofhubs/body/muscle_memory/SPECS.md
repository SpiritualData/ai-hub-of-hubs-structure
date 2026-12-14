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

<!-- esoi-base: name=bd166263 description=be2f199e purpose=5f1278a4 approach=5927ff19 out_of_scope=f45ddfef measures_of_success=62a633a4 milestones=9451b485 parameters=53afd562 inputs=1ea8c788 outputs=0af66f50 effects=d7cd93b4 problem_ids=842bc664 ideal_ids=d93225f8 metric_ids=ae3ec99d implementations=ccdacdcf usage_notes=5ba3be73 interface_name=1767e417 selected=be1437e0 authoritative_metric_id=ae3ec99d delegates_to=887e23c8 milestones_sentence=917fa4bb -->

> Chosen now: [Declared operations by wording](#muscle-memorydeclared_operations) (it is the one selected and it leads the metric, 20 of 20 cases).

**Name**: Muscle Memory

**Description**: The common operations a system supports and the response each one supports, declared once, so a common request is carried out by its practiced operation instead of being planned or coded from scratch. A practiced movement runs without deliberation and the conscious mind only picks the goal; here the system declares the movement and the Mind still chooses whether to use it.

**Purpose**: Let a common request be answered by the operation the system already supports for it, with the reply it supports, instead of being planned or coded again.

**Approach**: Declare each operation a system supports with the requests it serves, the exact call and the reply it gives, recall the ones a request fits, and offer them before any planning.

**Out of scope**: Running an operation (the consumer or a tool does that), deciding whether to use a candidate (the Mind does that, never a keyword rule), making the system's integrations reachable (Hands does that), saying where data lives (Internal Context does that), saying where requests come from (Intake Sources does that) and calling a tool in general (Tools does that). Justification against each sibling: Hands keeps enduring integrations accessible and used but does not say which operation serves which request or what reply it supports; Internal Context declares where the data lives, not what can be done with it; Intake Sources declares where requests arrive, not which operation answers one; Tools calls any tool in general and does not know the system's own common operations or their supported replies.

**Measures of success**: The correct operation is recalled first for the requests the system supports, and nothing is recalled for those it does not.

**Milestones**:
- right-declared-operation [metric=metric-muscle-memory@tier-2]
  - **Sentence**: The right declared operation is recalled first for a supported request and nothing is recalled for an unsupported one (metric-muscle-memory).
- examples-recall-unlike-wording [metric=metric-muscle-memory@tier-2]
  - **Sentence**: Requests worded unlike any declaration recall their practiced operation through labeled examples, compared with the wording arm on the same cases.
- one-real-store [metric=metric-muscle-memory@tier-3]
  - **Sentence**: One real request recalls its practiced operation from a system's own hosted vector store, end to end.

**Parameters**: The system's declared operations (name, when, examples, call, parameters, response, read_only), a request and a limit.

**Inputs**: A request in words and the operations the system declared.

**Outputs**: Operations best first: name, when, call, parameters, response, read_only, score and why it was recalled; an empty list means no declared operation is close enough.

**Effects**: Reads only the declaration it is given; writes nothing, runs nothing and makes no model call.

**Problem ids**:
- [hprob-common-request-replanned-each-time](#hprob-common-request-replanned-each-time) (A common request is planned from scratch each time)

**Ideal ids**:
- [hideal-a-common-request-runs-its-practiced-operation](#hideal-a-common-request-runs-its-practiced-operation) (A common request runs its practiced operation)

**Metric ids**:
- [metric-muscle-memory](#metric-muscle-memory) (Supported requests run their practiced operation)

**Implementations**:
- [declared_operations](#muscle-memorydeclared_operations) (Declared operations by wording)
- [labeled_examples](#muscle-memorylabeled_examples) (Nearest labeled examples)
- [confirmed_recall](#muscle-memoryconfirmed_recall) (Candidates confirmed by a model)

**Usage notes**: `hubofhubs.run("muscle-memory", {"request": "what is on my schedule tomorrow?"})` returns the recalled operations; a consumer constructs the arm with its own declared operations. Body's describe also lists the practiced operations. A recalled operation is a candidate for the Mind or the planner, never a command.

**Interface name**: Practicing

**Selected**: [declared_operations](#muscle-memorydeclared_operations) (Declared operations by wording)

**Authoritative metric id**: [metric-muscle-memory](#metric-muscle-memory) (Supported requests run their practiced operation)

**Delegates to**:
- [hands](../hands/SPECS.md#hands) (Hands)
- [internal-context](../internal_context/SPECS.md#internal-context) (Internal Context)
- [intake-sources](../intake_sources/SPECS.md#intake-sources) (Intake Sources)
- [the-tools](../../world/SPECS.md#the-tools) (Tools)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Application question**: text` to fill one): Application question, Application answer, Certainty, Knowledge, Tags, Change driver.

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

## Metrics

### metric-muscle-memory

<!-- esoi-base: name=59c6064c purpose=5387ea06 record=34318c06 limitations=fe6bd3cf cascading_conditionals=835af2bc cascading_conditionals_when=9477c5c0 solution_ids=c817b631 ideal_ids=d93225f8 command=88e0ef77 parent_metric_ids=dc04f5fc -->

**Name**: Supported requests run their practiced operation

**Purpose**: For a request the system supports, its practiced operation is the first one recalled, and for a request it does not support nothing is recalled.

**Record**: Twenty invented neutral cases (evaluation/muscle_memory/build_cases.py, source tag invented-neutral) on two made-up systems, a calendar-and-tasks app and a notes app, each with a declared catalog: fourteen supported requests (a rewording of what one operation serves; the case passes when that operation is recalled first) and six unsupported ones (the case passes when nothing is recalled). One number: the share of cases passed; details carry the share passed per kind. No consumer's own operations are in this set.

**Limitations**: Invented catalogs and wordings: a real consumer's catalog and the way its users phrase requests would test the floor harder; the number is accuracy only and the balance in esoi.toml records that both arms are free and local.

**Cascading conditionals**:
- free [sample=full | real=no | gate=competitive | tier=2]
  - **When**: the arms that call no model were recorded on the same cases
- one [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **When**: the cases without a model call pass: one real case runs end to end and is read by the intent owner

**Solution ids**:
- [muscle-memory](#muscle-memory) (Muscle Memory)

**Ideal ids**:
- [hideal-a-common-request-runs-its-practiced-operation](#hideal-a-common-request-runs-its-practiced-operation) (A common request runs its practiced operation)

**Command**: esoi run muscle_memory --impl declared_operations

**Parent metric ids**:
- [metric-the-body](../../SPECS.md#metric-the-body) (A system fits by declaration)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration.
