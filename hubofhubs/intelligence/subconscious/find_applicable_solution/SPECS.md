# Specifications of find_applicable_solution

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [The Subconscious](../SPECS.md#subconscious)

## Solutions

### find-applicable-solution

<!-- esoi-base: name=338d6c75 metric_ids=c42e2d30 implementations=dfa2fadd selected=5356374f authoritative_metric_id=c42e2d30 adopts=331cac93 -->

> Chosen now: [Judged Top of the Fused Similarity](#find-applicable-solutionjudged_top_fused) (it is the one selected).

**Name:** Find an applicable solution

**Approach:**

**Purpose:**

**Description:**

**Measures of success:**

**Milestones:**

**Metric ids:**
- [metric-applicable-finders](#metric-for-find-an-applicable-solution)

**Implementations:**
- [fused_similarity](#find-applicable-solutionfused_similarity) (Fused Similarity)
- [judged_top_fused](#find-applicable-solutionjudged_top_fused) (Judged Top of the Fused Similarity)

**Selected:** [judged_top_fused](#find-applicable-solutionjudged_top_fused) (Judged Top of the Fused Similarity)

**Authoritative metric id:** [metric-applicable-finders](#metric-for-find-an-applicable-solution)

**Adopts:** @esoi/find-applicable-solution

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Out of scope:** text` to fill one): Out of scope, Knowledge, Tags, Parameters, Inputs, Outputs, Effects, Usage notes, Application question, Problem ids, Ideal ids, Interface name.

### measure-solution-applicability

<!-- esoi-base: name=8a3a0dc2 implementations=6ebc3937 adopts=c3568d42 -->

> Chosen now: [Model Judge of Applicability](#measure-solution-applicabilitymodel_judge) (it is the one selected).

**Name:** Measure solution applicability

**Approach:**

**Purpose:**

**Description:**

**Measures of success:**

**Milestones:**

**Implementations:**
- [model_judge](#measure-solution-applicabilitymodel_judge) (Model Judge of Applicability)

**Adopts:** @esoi/measure-solution-applicability

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Out of scope:** text` to fill one): Out of scope, Knowledge, Tags, Parameters, Inputs, Outputs, Effects, Usage notes, Application question, Problem ids, Ideal ids, Metric ids, Interface name, Selected, Authoritative metric id.

## Implementations

### find-applicable-solution:fused_similarity

<!-- esoi-base: name=4fc22eb4 description=6a27fdcc advantages=aebf26f4 disadvantages=5a529f1b artifacts=36825bca solution_id=af866d92 -->

**Name:** Fused Similarity

**Description:** Every solution is given one similarity to the purpose of the job by fusing a lexical ranking with a dense (embedding) ranking by reciprocal rank, with the Context Retriever's fusion code. When the approach, problems or ideals are given, each solution also gets its similarity to them (problems and ideals through the problems and ideals it links to), and how much each counts follows the Weighing assumptions of the library: the purpose is a node of its own with half the weight (D4) and what else is given shares the other half equally (D2, D3). No model is called and no number is chosen here. The likelihood returned is the similarity relative to the best, and the adapting parameter is empty.

**Advantages:** Free, fast and the same every time, so it is the finder Specification search and Solution consideration call by default once the hub is imported. Meaning is matched as well as words, and a hub installed without the embedding model still orders by words alone.

**Disadvantages:** It orders by how alike two texts are, not by whether one does the job, so a solution that shares the job's words ranks above one that serves its problem in other words. Its likelihood is a relative similarity and not a likelihood of applying, and it cannot say how to adapt a candidate. It needs the bge-small embedding model on the machine for meaning (about 67 MB, never downloaded by it).

**Artifacts:**
- [hubofhubs/intelligence/subconscious/find_applicable_solution/fused.py::FusedSimilarity](fused.py)
- [hubofhubs/intelligence/subconscious/find_applicable_solution/similarity.py::Similarity](similarity.py)

**Solution id:** [find-applicable-solution](#find-applicable-solution) (Find an applicable solution)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### find-applicable-solution:judged_top_fused

<!-- esoi-base: name=a16ad9df description=e048a209 advantages=3ba85f22 disadvantages=2309a625 artifacts=28e40bf4 solution_id=af866d92 uses_solution_ids=eb739b62 -->

**Name:** Judged Top of the Fused Similarity

**Description:** The fused similarity gathers a pool of candidates and the model judge of Measure solution applicability reads each one with the problems and ideals it came from and gives the likelihood that it does the job and the parameter that would adapt it. The candidates are returned in the order of that likelihood. The pool is a parameter: the evaluation records which value the metric prefers, and no value is built in.

**Advantages:** Orders by whether a candidate does the job, weighing the problems it shares with the job first and then the ideals, which a similarity of words cannot see, and says how to adapt each candidate with the parameters of its own interface.

**Disadvantages:** Calls a model for every search (the hub's fast tier on the Claude CLI login), so it costs time and, off a subscription, money; it can only reorder what the fused similarity gathered, so a fit outside the pool is missed. Its judge is the measure's own judge, so on the metric it is closer to its own standard than the plain finder is.

**Artifacts:**
- [hubofhubs/intelligence/subconscious/find_applicable_solution/judged.py::JudgedTopFused](judged.py)
- [hubofhubs/intelligence/subconscious/find_applicable_solution/applicability.py::measure](applicability.py)

**Solution id:** [find-applicable-solution](#find-applicable-solution) (Find an applicable solution)

**Uses solution ids:**
- [measure-solution-applicability](#measure-solution-applicability) (Measure solution applicability)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

### measure-solution-applicability:model_judge

<!-- esoi-base: name=8dc7574f description=249e06d9 advantages=4bc3cb55 disadvantages=da7e4b36 artifacts=51b27a69 solution_id=eb739b62 -->

**Name:** Model Judge of Applicability

**Description:** A model of the hub's fast tier reads the job (the purpose, and the approach, problems and ideals when given) and each candidate with its purpose, approach, parameters and the problems and ideals connected to it in the intent that created it, and gives each a likelihood on five equally spaced levels, a one-sentence reason and the parameters of the candidate, by name, with the values that would fit the job. With more than one judge, each reads the candidates in its own order and sees no other judge's answer, and the judges are compared by Second reading. A reply that is not the JSON asked for, a level that is not one of the five, or a parameter the candidate does not have is not accepted. The judgement is made through the library's Apply philosophy, inside the interpretive framework the call carries (the caller's, else the project's, else the author's), and the assumptions the judge applied are recorded with its result.

**Advantages:** Weighs the problems the job and the candidate share first and then the ideals, as the measurement philosophy asks, from the specifications themselves; a cheap tier makes enough samples affordable; every call is kept with its prompt and reply for spot checks.

**Disadvantages:** The judges are one model asked more than once, so they can share a blind spot, and a model reading a candidate's own words can favour the candidate that is described most fully. The five levels are coarse, and a human spot check is the confirmation tier.

**Artifacts:**
- [hubofhubs/intelligence/subconscious/find_applicable_solution/applicability.py::ModelJudge](applicability.py)

**Solution id:** [measure-solution-applicability](#measure-solution-applicability) (Measure solution applicability)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

## Metrics

### Metric for Find an applicable solution

<!-- esoi-base: limitations=f35cd7c1 cascading_conditionals=d5d3b77b formula=8d8f67bd cascading_conditionals_when=19d8b365 solution_ids=af866d92 measuring_solution_ids=eb739b62 parameters=b0d3805c command=91cb7a31 -->

**Metric id:** metric-applicable-finders · **Measures:** [find-applicable-solution](#find-applicable-solution)

**Formula:** [(measure-solution-applicability, 1)]

> **Measured by:**
>
> - **Measure solution applicability** ([measure-solution-applicability](#measure-solution-applicability))

**Limitations:** The candidates labelled are those a finder returned and the deepest plain list, so an applicable solution that no finder reaches is not seen. The judge inside the model-assisted finder is the measure's own judge, so it is closer to the standard than the plain finder is. The two labelling judges are one model asked twice.

**Cascading conditionals:**
- thirty-jobs [sample=sample:30 | real=yes | gate=competitive | tier=4]
  - **When:** a finder changes, or the specifications it searches change enough that the jobs' pools do

**Solution ids:**
- [find-applicable-solution](#find-applicable-solution) (Find an applicable solution)

**Measuring solution ids:**
- [measure-solution-applicability](#measure-solution-applicability) (Measure solution applicability)

**Parameters:**

- **Measure solution applicability** ([measure-solution-applicability](#measure-solution-applicability))
  - **Question:** What do you measure, and what counts as success?
  - **Answer:** Judges: two independent judges label every candidate any finder returned. Jobs: 30 solution purposes of ESOI, this hub and quest-ai-runner, plus function docstrings, each searched as if new against only what existed before it. Rank weights: D4 of the Weighing assumptions applied down the ranks.

**Command:** PYTHONPATH=.:../evolvable-structure/implementations/python python3 evaluation/find_applicable_solution/run.py

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Purpose, Expiration, Ideal ids, Parent metric ids.
