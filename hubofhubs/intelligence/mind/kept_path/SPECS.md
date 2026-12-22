# Specifications of kept_path

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [The Mind](../SPECS.md#mind)

## Solutions

### continue-a-path-from-kept-outputs

<!-- esoi-base: name=87509ae7 approach=382580a1 purpose=eb55b73e description=62ccf9d0 out_of_scope=6bb07060 measures_of_success=ba384b6d milestones=4194de4f parameters=e42e5af1 inputs=19ee3666 outputs=a4f11b54 effects=584ab4e1 usage_notes=b118988d application_question=76efd8a2 problem_ids=f99a83e7 ideal_ids=46e2df23 metric_ids=65eca3df implementations=fbe2c0c4 interface_name=43cca7c0 selected=eefda1ad authoritative_metric_id=65eca3df milestones_sentence=b70b14cf -->

> Chosen now: [Outputs Kept by What Fed Them](#continue-a-path-from-kept-outputskept_by_digest) (it is the one selected and the metric determines it best, 30 of 30 cases).

**Name:** Continue a path from kept outputs

**Approach:** Keep each step's output under everything that fed it and each write under a claim made before it, so a path that stops goes on from there and a changed answer runs only what rests on it.

**Purpose:** Let a person take their time, change their mind or lose the connection without the AI paying twice, or doing twice, what it already did.

**Description:** Runs a path of steps where some are an AI's answers and some change something outside. An output is kept under a digest of its step, version, inputs, question and the values of the steps it needs, so a step whose needs come out the same is not run again whatever changed above it. Everything that does not have to wait runs before the person is asked, once, for what Limit confirmations along a path says. Their answer stands in for the AI's and is never run again. A write is claimed before it runs: after a crash the step looks whether it happened, or the person says, and it is never repeated on a guess. When what fed a finished write changes, the write is changed in place, or taken back and made again, or named as one only the person can settle. Where rows are kept is a port: a folder on one machine, a database for a host.

**Out of scope:** What the steps are and what they do, which answers to confirm, and showing the questions.

**Measures of success:** Model calls made over the fewest the path allows, with no write made twice and the final outputs equal to a fresh run with the final answers.

**Milestones:**
- nothing-paid-or-done-twice [metric=metric-kept-path@tier-4]
  - **Sentence:** Over thirty paths that stop, continue and change, the calls made equal the fewest the path allows and no write is made twice (metric-kept-path).

**Parameters:**
- store (where rows are kept, this process when none is given)
- limiter (who chooses the confirmations, the selected arm when none is given)
- lease (how many seconds a claimed write is taken to be still running, 900 when none is given)

**Inputs:**
- path (the id of the path, the same each time it is continued)
- steps (the steps, each with what it needs, its version, its question or whether it writes, and the harm of a wrong value)
- answers (what the person answered since)
- person (whose record of answers is read and kept)

**Outputs:**
- status (done, waiting, busy or failed)
- outputs (each step's value)
- asks (the one batch to put to the person)
- later (what to confirm afterwards)
- stuck (writes only a person can settle)
- check_again (answers given before something under them changed)
- ran (the steps that ran)
- reused (the steps answered from what was kept)

**Effects:** rows_kept (writes each output, claim and answer through the store it is given), steps_run (runs the caller's own steps, which may call models or write)

**Usage notes:** `hubofhubs.api.KeptByDigest(FolderKept(folder)).carry_on("trip", steps)`, then the same call with `answers`. A step's `version` names the code, prompt and model that make its output (`esoi.runtime.reuse_outputs.reuse.version_of`). A write that failed before changing anything raises `NothingHappened`; any other error is taken as unknown. `KeptAsk` keeps single model calls on a path the same way.

**Application question:** Which steps change something outside, and for each: can it look whether it already happened, be changed, or be taken back?

**Problem ids:**
- [hprob-a-retry-forgets-what-already-worked](../SPECS.md#hprob-a-retry-forgets-what-already-worked) (A retry forgets what already worked)

**Ideal ids:**
- [hideal-a-retry-does-only-what-is-left](../SPECS.md#hideal-a-retry-does-only-what-is-left) (A retry does only what is left)

**Metric ids:**
- [metric-kept-path](#metric-for-continue-a-path-from-kept-outputs)

**Implementations:**
- [kept_by_digest](#continue-a-path-from-kept-outputskept_by_digest) (Outputs Kept by What Fed Them)
- [start_over](#continue-a-path-from-kept-outputsstart_over) (Start Over with the Answers)

**Interface name:** PathContinuing

**Selected:** [kept_by_digest](#continue-a-path-from-kept-outputskept_by_digest) (Outputs Kept by What Fed Them)

**Authoritative metric id:** [metric-kept-path](#metric-for-continue-a-path-from-kept-outputs)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Knowledge:** text` to fill one): Knowledge, Tags, Specializes.

## Implementations

### continue-a-path-from-kept-outputs:kept_by_digest

<!-- esoi-base: name=5739c338 description=484c2f24 advantages=ba7e0a89 disadvantages=0f9c7a3e artifacts=592321ae solution_id=8d71d763 uses_solution_ids=a0fe3b6b -->

**Name:** Outputs Kept by What Fed Them

**Description:** Keeps each output under a digest of what fed it and each write under a claim, sweeps the path until only what waits is left, asks once and goes on with the answers. Digests and versions are ESOI's Reuse unchanged outputs; what it adds is the graph, the person's answers, the claims and a store that can be a database.

**Advantages:** Runs each step once for what feeds it, survives a crash in the middle of a write, and serves a folder and a database with the same code.

**Disadvantages:** A step's version is the caller's to give: one that is not changed with the prompt or model answers from the old one. A write that crashed is taken as running for fifteen minutes.

**Artifacts:**
- [hubofhubs/intelligence/mind/kept_path/continuing.py](continuing.py)
- [hubofhubs/intelligence/mind/kept_path/stores.py](stores.py)

**Solution id:** [continue-a-path-from-kept-outputs](#continue-a-path-from-kept-outputs) (Continue a path from kept outputs)

**Uses solution ids:**
- [limit-confirmations-along-a-path](../../../consciousness/judgment_calls/path_confirmations/SPECS.md#limit-confirmations-along-a-path) (Limit confirmations along a path)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent, Baseline.

## Baselines

### continue-a-path-from-kept-outputs:start_over

<!-- esoi-base: name=0087fe86 description=9beaf35d advantages=774ec891 disadvantages=cca619ee artifacts=b8a8643a solution_id=8d71d763 baseline=3e807c40 -->

**Name:** Start Over with the Answers

**Description:** Keeps only the person's answers and runs every step again each time.

**Advantages:** Nothing is stored but the answers.

**Disadvantages:** Pays for every step at every stop and repeats every write.

**Artifacts:**
- [hubofhubs/intelligence/mind/kept_path/continuing.py](continuing.py)

**Solution id:** [continue-a-path-from-kept-outputs](#continue-a-path-from-kept-outputs) (Continue a path from kept outputs)

**Baseline:** 2026-12-22: A comparison that does not carry out the approach of its solution, kept to measure against.

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

## Metrics

### Metric for Continue a path from kept outputs

<!-- esoi-base: purpose=2f887299 limitations=e01c8166 cascading_conditionals=02f68522 formula=1f00d1f7 cascading_conditionals_instruction=af2cd216 cascading_conditionals_pass=e2d4a2fc cascading_conditionals_when=3daebf19 solution_ids=8d71d763 measuring_solution_ids=3fbb6d3b ideal_ids=46e2df23 command=747ca976 parent_metric_ids=1660c6b4 -->

**Metric id:** metric-kept-path · **Measures:** [continue-a-path-from-kept-outputs](#continue-a-path-from-kept-outputs)

**Formula:** [(measurement-harness, 0.3333), (scripted-check, 0.3333), (resource-metering, 0.3333)]

> **Measured by:**
>
> - **measurement-harness** ([measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness))
> - **scripted-check** ([scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check))
> - **resource-metering** ([resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering))

**Purpose:** Thirty paths of four to eleven steps (evaluation/kept_path), each stopped for a person, continued, run again with nothing new and then given one changed answer, by a fresh arm over the same store each time. One number: the mean of the fewest model calls the path allows over the calls made, 0 for a path that makes a write twice or ends with other outputs than a fresh run with the final answers.

**Limitations:** Cannot see: the steps stand in for model calls, so a real model's cost and its different answer on a second call are not here; crashes, two runs at once and a database are in the tests beside the code and in the host's own; and a version the caller forgot to change. Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:**
- counted [sample=full | real=no | gate=all-pass | tier=4]
  - **Instruction:** Calls, writes and changes to writes are counted on each path.
  - **Pass:** Every path makes the fewest calls and no write twice.
  - **When:** The tests beside the code pass.
- lived [sample=sample:30 | real=yes | tier=5]
  - **Instruction:** Thirty real paths continued after a person answered: the calls repeated and the writes repeated are counted from the rows kept.
  - **Pass:** No write is repeated and no unchanged step is run again.
  - **When:** Thirty real paths have been continued.

**Solution ids:**
- [continue-a-path-from-kept-outputs](#continue-a-path-from-kept-outputs) (Continue a path from kept outputs)

**Measuring solution ids:**
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)
- [resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)

**Ideal ids:**
- [hideal-a-retry-does-only-what-is-left](../SPECS.md#hideal-a-retry-does-only-what-is-left) (A retry does only what is left)

**Command:** esoi run kept_path --impl kept_by_digest; esoi run kept_path --impl start_over

**Parent metric ids:**
- [metric-the-mind](../../SPECS.md#metric-for-plan-and-respond-to-a-request)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters.
