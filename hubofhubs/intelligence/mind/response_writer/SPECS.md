# Specifications of response_writer

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [What the Mind sees and does for one request](../SPECS.md#mind)

## Solutions

### response-writer

<!-- esoi-base: name=23a93ca8 description=65c63081 purpose=96164448 approach=5d1fc65a out_of_scope=c5aa4798 measures_of_success=e219c8fb milestones=339b942b parameters=903ea500 inputs=5025e395 outputs=5c021bcf effects=f798d6d9 usage_notes=cb0d58a8 application_question=21b93008 problem_ids=a13ac673 ideal_ids=6b6d74b6 metric_ids=33ee6180 implementations=5eb7ee5b interface_name=6833d669 selected=2b649316 authoritative_metric_id=33ee6180 delegates_to=065d56cd milestones_sentence=2f8def73 -->

> Chosen now: [Cited results](#response-writercited_results) (it is the one selected and the metric determines it best, 44 of 44 cases).

**Name**: Response Writer

**Description**: Outputs the plan, the request or the communication the Mind produced, in the form its reader needs and to the quality profile that applies.

**Purpose**: Write what the Mind outputs for its reader.

**Approach**: Write the reply from the results of the delegated pieces to the profile's criteria, saying plainly what a step could not do, and nothing a result did not hold.

**Out of scope**: Judging the response against the quality profile (Response Quality does that) and deciding what to say (the Planner and workers do that).

**Measures of success**: The written plan, request or communication meets the quality profile that applies.

**Milestones**:
- written-plan-request [metric=metric-response-writer@tier-2]
  - **Sentence**: The written plan, request or communication meets the quality profile that applies (authoritative metric metric-response-writer).

**Parameters**: None.

**Inputs**: The results of the pieces, the reader and the quality profile.

**Outputs**: The written plan, request or communication.

**Effects**: Reads and writes nothing itself: it calls the entry points of the parts it uses.

**Usage notes**: `hubofhubs.run("response-writer", {"results": [], "profile": None})` returns the written text.

**Application question**: Who will read the answer, and how should it sound to them?

**Problem ids**:
- [hprob-one-prompt-carries-every-instruction](../SPECS.md#hprob-one-prompt-carries-every-instruction) (One prompt carries every instruction)

**Ideal ids**:
- [hideal-only-the-instructions-a-task-needs](../SPECS.md#hideal-only-the-instructions-a-task-needs) (Only the instructions a task needs)

**Metric ids**:
- [metric-response-writer](#metric-response-writer)

**Implementations**:
- [cited_results](#response-writercited_results) (Cited results)
- [model_synthesis](#response-writermodel_synthesis) (Model synthesis)

**Interface name**: ResponseWriting

**Selected**: [cited_results](#response-writercited_results) (Cited results)

**Authoritative metric id**: [metric-response-writer](#metric-response-writer)

**Delegates to**:
- [response-quality](../../critical_thinking/response_quality/SPECS.md#response-quality) (Response Quality)
- [planner](../planner/SPECS.md#planner) (Planner)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Knowledge**: text` to fill one): Knowledge, Tags, Change driver.

## Implementations

### response-writer:cited_results

<!-- esoi-base: solution_id=d32a6213 name=df39ea6f description=be22bd7b advantages=13c4c1b7 disadvantages=e19ee2a2 artifacts=b674fb9e -->

**Solution id**: [response-writer](#response-writer) (Response Writer)

**Name**: Cited results

**Description**: Writes the results in order, one paragraph each, then the sources by title and link, and says plainly when a piece was refused or failed.

**Advantages**: Free; every link is one the results hold; nothing is added that a result did not say.

**Disadvantages**: No rewording for the reader's tone or length.

**Artifacts**:
- [hubofhubs/intelligence/mind/response_writer/writer.py](writer.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### response-writer:model_synthesis

<!-- esoi-base: solution_id=d32a6213 name=5dad85c1 description=b4f06293 advantages=f43dba3c disadvantages=b262b1ff artifacts=b674fb9e uses_solution_ids=a154addd -->

**Solution id**: [response-writer](#response-writer) (Response Writer)

**Name**: Model synthesis

**Description**: One model call writes the reply from the results under the profile's criteria.

**Advantages**: Can fit tone, length and the reader.

**Disadvantages**: Costs a call, and can add words the results did not say.

**Artifacts**:
- [hubofhubs/intelligence/mind/response_writer/writer.py](writer.py)

**Uses solution ids**:
- [model-plumbing](../../../world/SPECS.md#model-plumbing) (Model Plumbing)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent.

## Metrics

### metric-response-writer

<!-- esoi-base: record=6022af21 cascading_conditionals=d0d53fab cascading_conditionals_when=2b7ff49e solution_ids=d32a6213 measuring_solution_ids=ef3edf3e parameters=63555faa ideal_ids=6b6d74b6 command=540f82dc parent_metric_ids=1660c6b4 -->

**Name**:

**Purpose**:

**Record**: Forty-four cases (evaluation/response_writing/build_cases.py): forty questions with their gold answer and gold links from the web-search set, and four pieces that were refused or failed. One number: the share of cases passed. The model-backed arm costs a call per case and has no run yet. Cannot see: Faithfulness and completeness of the words, not tone or concision, which the quality profile names and no case measures yet.

**Cascading conditionals**:
- free [sample=full | real=no | gate=competitive | tier=2]
  - **When**: the arm and its rivals were recorded on the same cases

**Solution ids**:
- [response-writer](#response-writer) (Response Writer)

**Measuring solution ids**:
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)

**Parameters**: {"measurement-harness": "A case passes when the response contains the answer, names only links the results hold, names at least one of them, and says plainly when a piece was not done. Forty-four cases: forty questions with their gold answer and gold links from the web-search set, and four pieces that were refused or failed.", "scripted-check": "Promises: the answer present, only held links named, at least one named, a refused piece said plainly. The scripts check the response text by code. Faithfulness and completeness of the words are checked, not tone or concision. Held-out scripts, written after the implementation last changed by someone other than its implementer: none recorded yet. A script that involves timing, injected failure or concurrency is repeated and fails if its runs disagree. A clause with no script is reported."}

**Ideal ids**:
- [hideal-only-the-instructions-a-task-needs](../SPECS.md#hideal-only-the-instructions-a-task-needs) (Only the instructions a task needs)

**Command**: esoi run response_writing --impl cited_results

**Parent metric ids**:
- [metric-the-mind](../../SPECS.md#metric-the-mind)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration.
