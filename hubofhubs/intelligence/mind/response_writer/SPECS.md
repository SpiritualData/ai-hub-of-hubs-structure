# Specifications of response_writer

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [The Mind](../SPECS.md#mind)

## Solutions

### write-the-response

<!-- esoi-base: name=5fd173d5 approach=5d1fc65a purpose=96164448 description=65c63081 out_of_scope=c5aa4798 measures_of_success=e219c8fb milestones=339b942b knowledge=55aa9d66 parameters=903ea500 inputs=c5a6ee6f outputs=dd785aac effects=a05c2e34 usage_notes=2c95445c application_question=21b93008 problem_ids=a13ac673 ideal_ids=6b6d74b6 metric_ids=33ee6180 implementations=5eb7ee5b interface_name=6833d669 selected=2b649316 authoritative_metric_id=33ee6180 milestones_sentence=2f8def73 -->

> Chosen now: [Cited Results](#write-the-responsecited_results) (it is the one selected and the metric determines it best, 44 of 44 cases).

**Name:** Write the response

**Approach:** Write the reply from the results of the delegated pieces to the profile's criteria, saying plainly what a step could not do, and nothing a result did not hold.

**Purpose:** Write what the Mind outputs for its reader.

**Description:** Outputs the plan, the request or the communication the Mind produced, in the form its reader needs and to the quality profile that applies.

**Out of scope:** Judging the response against the quality profile (Response Quality does that) and deciding what to say (the Planner and workers do that).

**Measures of success:** The written plan, request or communication meets the quality profile that applies.

**Milestones:**
- written-plan-request [metric=metric-response-writer@tier-2]
  - **Sentence:** The written plan, request or communication meets the quality profile that applies (authoritative metric metric-response-writer).

**Knowledge:** knowledge.csv: k-response-writer-1, k-response-writer-2

**Parameters:** None.

**Inputs:**
- piece_results (the results of the pieces)
- reader (the reader)
- quality_profile (the quality profile)

**Outputs:** written_output (the written plan, request or communication)

**Effects:** delegated_calls (reads and writes nothing itself: it calls the entry points of the parts it uses)

**Usage notes:** `hubofhubs.run("write-the-response", {"results": [], "profile": None})` returns the written text.

**Application question:** Who will read the answer, and how should it sound to them?

**Problem ids:**
- [hprob-one-prompt-carries-every-instruction](../SPECS.md#hprob-one-prompt-carries-every-instruction) (One prompt carries every instruction)

**Ideal ids:**
- [hideal-only-the-instructions-a-task-needs](../SPECS.md#hideal-only-the-instructions-a-task-needs) (Only the instructions a task needs)

**Metric ids:**
- [metric-response-writer](#metric-for-write-the-response)

**Implementations:**
- [cited_results](#write-the-responsecited_results) (Cited Results)
- [model_synthesis](#write-the-responsemodel_synthesis) (Model Synthesis)

**Interface name:** ResponseWriting

**Selected:** [cited_results](#write-the-responsecited_results) (Cited Results)

**Authoritative metric id:** [metric-response-writer](#metric-for-write-the-response)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Tags:** text` to fill one): Tags.

## Implementations

### write-the-response:cited_results

<!-- esoi-base: name=1514848c description=be22bd7b advantages=13c4c1b7 disadvantages=e19ee2a2 artifacts=b674fb9e solution_id=79af3379 -->

**Name:** Cited Results

**Description:** Writes the results in order, one paragraph each, then the sources by title and link, and says plainly when a piece was refused or failed.

**Advantages:** Free; every link is one the results hold; nothing is added that a result did not say.

**Disadvantages:** No rewording for the reader's tone or length.

**Artifacts:**
- [hubofhubs/intelligence/mind/response_writer/writer.py](writer.py)

**Solution id:** [write-the-response](#write-the-response) (Write the response)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### write-the-response:model_synthesis

<!-- esoi-base: name=a3f0e7f4 description=b4f06293 advantages=f43dba3c disadvantages=b262b1ff artifacts=b674fb9e solution_id=79af3379 uses_solution_ids=b6c95c58 -->

**Name:** Model Synthesis

**Description:** One model call writes the reply from the results under the profile's criteria.

**Advantages:** Can fit tone, length and the reader.

**Disadvantages:** Costs a call, and can add words the results did not say.

**Artifacts:**
- [hubofhubs/intelligence/mind/response_writer/writer.py](writer.py)

**Solution id:** [write-the-response](#write-the-response) (Write the response)

**Uses solution ids:**
- [send-model-calls-through-one-path](../../../world/SPECS.md#send-model-calls-through-one-path) (Send model calls through one path)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

## Metrics

### Metric for Write the response

<!-- esoi-base: purpose=440080b4 limitations=13fd8892 cascading_conditionals=d0d53fab formula=99ce181c cascading_conditionals_when=2b7ff49e solution_ids=79af3379 measuring_solution_ids=ef3edf3e ideal_ids=6b6d74b6 command=540f82dc parent_metric_ids=1660c6b4 -->

**Metric id:** metric-response-writer · **Measures:** [write-the-response](#write-the-response)

**Formula:** [(measurement-harness, 0.5), (scripted-check, 0.5)]

> **Measured by:**
>
> - **measurement-harness** ([measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness))
> - **scripted-check** ([scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check))

**Purpose:** Forty-four cases (evaluation/response_writing/build_cases.py): forty questions with their gold answer and gold links from the search-the-web set, and four pieces that were refused or failed. One number: the share of cases passed. The model-backed arm costs a call per case and has no run yet. Cannot see: Faithfulness and completeness of the words, not tone or concision, which the quality profile names and no case measures yet.

**Limitations:** Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:**
- free [sample=full | real=no | gate=competitive | tier=2]
  - **When:** the arm and its rivals were recorded on the same cases

**Solution ids:**
- [write-the-response](#write-the-response) (Write the response)

**Measuring solution ids:**
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)

**Ideal ids:**
- [hideal-only-the-instructions-a-task-needs](../SPECS.md#hideal-only-the-instructions-a-task-needs) (Only the instructions a task needs)

**Command:** esoi run response_writing --impl cited_results

**Parent metric ids:**
- [metric-the-mind](../../SPECS.md#metric-for-plan-and-respond-to-a-request)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters.
