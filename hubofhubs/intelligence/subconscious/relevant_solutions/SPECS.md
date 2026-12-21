# Specifications of relevant_solutions

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [The Subconscious](../SPECS.md#subconscious)

## Solutions

### find-relevant-solutions

<!-- esoi-base: name=046c3177 approach=ddd4da8d purpose=0f15b31c description=ff26a3d6 out_of_scope=2fa7df51 measures_of_success=e2b501db milestones=eb45fc91 knowledge=010b1499 parameters=682077e7 inputs=2dabc2d9 outputs=99d62386 effects=42fc90c7 usage_notes=9a8857d9 application_question=8d7f8120 problem_ids=9afa141c ideal_ids=46e4c6e7 metric_ids=98c0066b implementations=ec83b735 interface_name=757c5169 selected=d24dd5f9 authoritative_metric_id=98c0066b milestones_sentence=a91327c6 -->

> Chosen now: [Records Index](#find-relevant-solutionsrecords_index) (it is the one selected and it leads the metric, 49 of 62 cases).

**Name:** Find relevant solutions

**Approach:** Rank the records the request matches in the records' own specification index, carry each match to the solution it belongs to or links to, and add each solution's chain of parents and its dependents.

**Purpose:** Find, for any request, every solution of the consumer's records that deserves its own consideration, so none is skipped.

**Description:** Names the consumer's ESOI solutions a request concerns, best first, each with the scopes above it and the solutions that rely on it, so each gets its own consideration.

**Out of scope:** Forming each solution's prompt and picking its knowledge (the Subconscious composition does that with Cards From Files and Context Retriever), judging the request against a solution (Solution Passes does that) and ranking cards for an answer (Context Retriever does that).

**Measures of success:** Every solution that needed its own consideration is named on most cases, with at least a quarter of those named needed.

**Milestones:**
- recall-solutions-needed [metric=metric-relevant-solutions@tier-4]
  - **Sentence:** Recall of the solutions that needed consideration on the hub's relevance cases at the precision floor (metric-relevant-solutions).
- cheap-model-classifier [metric=metric-relevant-solutions@tier-4]
  - **Sentence:** A cheap model classifier arm measured on a staged sample.

**Knowledge:**
- A missed solution is a skipped consideration, so recall counts most; a precision floor keeps the fan-out of passes affordable. *(best guess; the solution's knowledge field of find-relevant-solutions, migrated 2026-11-08)* <!-- k-relevant-solutions-1 -->
- Lexical matching misses a request that shares no word with any record, which is where a model arm earns its cost. *(best guess; the solution's knowledge field of find-relevant-solutions, migrated 2026-11-08)* <!-- k-relevant-solutions-2 -->

**Parameters:**
- limit (how many solutions are returned before their chains, 5 by default)
- depth (how many levels of the chain are followed, 3 by default)

**Inputs:**
- request (the request)
- records_source (where the consumer's ESOI records are: a records root the esoi library reads, or an object with the same methods)

**Outputs:** solutions (solutions best first, each with its name, score, the records that reached it, its chain of parents and its dependents)

**Effects:** read_only (none; it reads the records only)

**Usage notes:** Called by the Subconscious composition's prepare step when the consumer passes records. Justification against siblings: Context Retriever picks text units for an answer by a balanced retrieval score, Cards From Files builds cards and Intuition offers what is near; none names the solutions a request concerns, and its definition of best (recall of solutions needing consideration) differs from theirs.

**Application question:** What are you asking about, and where are your specification records?

**Problem ids:**
- [hprob-context-too-broad-or-missing](../SPECS.md#hprob-context-too-broad-or-missing) (Context too broad or missing)
- [hprob-solution-skipped-or-judged-broadly](../../critical_thinking/SPECS.md#hprob-solution-skipped-or-judged-broadly) (Solution skipped or judged broadly)

**Ideal ids:**
- [hideal-each-solution-considered-on-its-own-records](../../critical_thinking/SPECS.md#hideal-each-solution-considered-on-its-own-records) (Each solution considered on its own records)

**Metric ids:**
- [metric-relevant-solutions](#metric-for-find-relevant-solutions)

**Implementations:**
- [records_index](#find-relevant-solutionsrecords_index) (Records Index)
- [records_then_model](#find-relevant-solutionsrecords_then_model) (Records Index, Then a Cheap Model)

**Interface name:** SolutionRelevance

**Selected:** [records_index](#find-relevant-solutionsrecords_index) (Records Index)

**Authoritative metric id:** [metric-relevant-solutions](#metric-for-find-relevant-solutions)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Tags:** text` to fill one): Tags.

## Implementations

### find-relevant-solutions:records_index

<!-- esoi-base: name=ec56322d description=04b060a5 advantages=bd062554 disadvantages=b28a6c58 artifacts=0fa33195 solution_id=fa4f0808 -->

**Name:** Records Index

**Description:** The esoi library's classifier over the consumer's specification index (lexical hits plus the records each hit links to), each solution with its chain of parents and its dependents from the records' own edges.

**Advantages:** No model call; the records' own index and edges, so a new record is found the moment it is written.

**Disadvantages:** Misses a request that shares no word with any record; the arm the library selects is the one used.

**Artifacts:**
- [hubofhubs/intelligence/subconscious/relevant_solutions/records_index.py](records_index.py)

**Solution id:** [find-relevant-solutions](#find-relevant-solutions) (Find relevant solutions)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### find-relevant-solutions:records_then_model

<!-- esoi-base: name=21a19213 description=60e41e7b advantages=ed2648aa disadvantages=cb040d29 artifacts=f549993e solution_id=fa4f0808 uses_solution_ids=b6c95c58 -->

**Name:** Records Index, Then a Cheap Model

**Description:** The library's lexical arm gives three times as many candidate solutions as asked for, and one cheap model call through Model Plumbing picks among them from each candidate's name and purpose; each pick then gets its chain of parents and its dependents.

**Advantages:** Finds a solution a request names in other words, as long as the wider lexical list holds it; one cheap call.

**Disadvantages:** One model call per request; picks fewer solutions, so precision can rise while a solution the model judges unrelated is missed.

**Artifacts:**
- [hubofhubs/intelligence/subconscious/relevant_solutions/records_then_model.py](records_then_model.py)

**Solution id:** [find-relevant-solutions](#find-relevant-solutions) (Find relevant solutions)

**Uses solution ids:**
- [send-model-calls-through-one-path](../../../world/SPECS.md#send-model-calls-through-one-path) (Send model calls through one path)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

## Metrics

### Metric for Find relevant solutions

<!-- esoi-base: purpose=2ea63b8d limitations=13fd8892 cascading_conditionals=14b40b05 formula=9d49b0e4 cascading_conditionals_when=a8a00845 solution_ids=fa4f0808 measuring_solution_ids=b3bcafd0 ideal_ids=46e4c6e7 command=74c831e5 parent_metric_ids=013f242c -->

**Metric id:** metric-relevant-solutions · **Measures:** [find-relevant-solutions](#find-relevant-solutions)

**Formula:** [(measurement-harness, 0.25), (reference-set-check, 0.25), (resource-metering, 0.25), (when-metrics-are-run, 0.25)]

> **Measured by:**
>
> - **measurement-harness** ([measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness))
> - **reference-set-check** ([reference-set-check](../../../self/integrity/measuring_methods/SPECS.md#reference-set-check))
> - **resource-metering** ([resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering))
> - **when-metrics-are-run** ([when-metrics-are-run](../../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run))

**Purpose:** Per arm, cases passed (every gold solution named and at least a quarter of the named ones gold) out of cases run, with mean recall and mean precision, on the hub's relevance cases (evaluation/relevant_solutions: mined from the hub's history and hand-labelled requests). Cannot see: A commit subject is shorter and more technical than a request; a commit that touched a file for an unrelated reason labels a solution that did not need consideration.

**Limitations:** Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:**
- free [sample=full | real=no | gate=competitive | tier=2]
  - **When:** a change to the arm or the records index
- one [sample=sample:1 | real=yes | gate=competitive | tier=3]
  - **When:** a cheap model classifier arm exists
- sample [sample=sample:10 | real=yes | gate=competitive | tier=4]
  - **When:** the model arm passed its one case

**Solution ids:**
- [find-relevant-solutions](#find-relevant-solutions) (Find relevant solutions)

**Measuring solution ids:**
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [reference-set-check](../../../self/integrity/measuring_methods/SPECS.md#reference-set-check)
- [resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)
- [when-metrics-are-run](../../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)

**Ideal ids:**
- [hideal-each-solution-considered-on-its-own-records](../../critical_thinking/SPECS.md#hideal-each-solution-considered-on-its-own-records) (Each solution considered on its own records)

**Command:** esoi run relevant_solutions --impl records_index; esoi run relevant_solutions --impl records_then_model

**Parent metric ids:**
- [metric-the-subconscious](../../SPECS.md#metric-for-prepare-information-for-the-mind)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters.
