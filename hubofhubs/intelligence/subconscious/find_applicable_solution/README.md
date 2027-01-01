# find_applicable_solution

Breadcrumb: [Top](../../../../esoi/README.md) > [Intelligence](../../README.md) > [The Subconscious](../README.md) > find_applicable_solution

Part of [The Subconscious](../README.md)

## [Find an applicable solution](README.md) ([`find-applicable-solution`](SPECS.md#find-applicable-solution))

- **Uses:** [Measure solution applicability](README.md)
- **Used by:** [Prepare information for the Mind](../../SPECS.md#prepare-information-for-the-mind)
- **Entry call:** No entry declared
- **Selected implementation:** **[Judged Top of the Fused Similarity](SPECS.md#find-applicable-solutionjudged_top_fused):** The fused similarity gathers a pool of candidates and the model judge of Measure solution applicability reads each one with the problems and ideals it came from and gives the likelihood that it does the job and the parameter that would adapt it. The candidates are returned in the order of that likelihood. The pool is a parameter: the evaluation records which value the metric prefers, and no value is built in.
- **Metric:** **[Measure solution applicability](SPECS.md#metric-for-find-an-applicable-solution):** Tell those about to create something whether an existing solution could already do the job.
  - **Formula:** [(measure-solution-applicability, 1)]
  - **Measured by:**
    - **[Measure solution applicability](README.md)**
      - **Parameters:** Judges: two independent judges label every candidate any finder returned. Jobs: 30 solution purposes of ESOI, this hub and quest-ai-runner, plus function docstrings, each searched as if new against only what existed before it. Rank weights: D4 of the Weighing assumptions applied down the ranks.
- Implemented by: [`hubofhubs/intelligence/subconscious/find_applicable_solution/applicability.py`](applicability.py), [`hubofhubs/intelligence/subconscious/find_applicable_solution/fused.py`](fused.py), [`hubofhubs/intelligence/subconscious/find_applicable_solution/judged.py`](judged.py), [`hubofhubs/intelligence/subconscious/find_applicable_solution/similarity.py`](similarity.py)

### Top implementations of Find an applicable solution

| Implementation | Result | In use |
|---|---|---|
| Judged Top of the Fused Similarity (`judged_top_fused`) | not measured | selected |
| Fused Similarity (`fused_similarity`) | not measured |  |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measure solution applicability](SPECS.md#metric-for-find-an-applicable-solution)**. Tell those about to create something whether an existing solution could already do the job.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## [Measure solution applicability](README.md) ([`measure-solution-applicability`](SPECS.md#measure-solution-applicability))

- **Used by:** [Find an applicable solution](README.md), [Prepare information for the Mind](../../SPECS.md#prepare-information-for-the-mind)
- **Entry call:** No entry declared
- **Selected implementation:** **[Model Judge of Applicability](SPECS.md#measure-solution-applicabilitymodel_judge):** A model of the hub's fast tier reads the job (the purpose, and the approach, problems and ideals when given) and each candidate with its purpose, approach, parameters and the problems and ideals connected to it in the intent that created it, and gives each a likelihood on five equally spaced levels, a one-sentence reason and the parameters of the candidate, by name, with the values that would fit the job. With more than one judge, each reads the candidates in its own order and sees no other judge's answer, and the judges are compared by Second reading. A reply that is not the JSON asked for, a level that is not one of the five, or a parameter the candidate does not have is not accepted. The judgement is made through the library's Apply philosophy, inside the interpretive framework the call carries (the caller's, else the project's, else the author's), and the assumptions the judge applied are recorded with its result.
- Implemented by: [`hubofhubs/intelligence/subconscious/find_applicable_solution/applicability.py`](applicability.py)

## Diagram

Each arrow points to a solution that uses the outputs of the one it comes from, and its label names those outputs.

```mermaid
flowchart LR
    accTitle: How the solutions of subconscious connect
    accDescr: 2 solutions and 1 arrow. Each arrow runs from a solution to one that uses what it gives. The list below the diagram says the same in words.
    s0["Find an applicable solution<br/>(find-applicable-solution)"]
    s1["Measure solution applicability<br/>(measure-solution-applicability)"]
    s1 --> s0
```

The same in words:

- Measure solution applicability gives its result to Find an applicable solution

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Fused Similarity](SPECS.md#find-applicable-solutionfused_similarity)** | `find-applicable-solution:fused_similarity` | Every solution is given one similarity to the purpose of the job by fusing a lexical ranking with a dense (embedding) ranking by reciprocal rank, with the Context Retriever's fusion code. When the approach, problems or ideals are given, each solution also gets its similarity to them (problems and ideals through the problems and ideals it links to), and how much each counts follows the Weighing assumptions of the library: the purpose is a node of its own with half the weight (D4) and what else is given shares the other half equally (D2, D3). No model is called and no number is chosen here. The likelihood returned is the similarity relative to the best, and the adapting parameter is empty. | [`fused.py`](fused.py) |  | none |
| **[Judged Top of the Fused Similarity](SPECS.md#find-applicable-solutionjudged_top_fused)** | `find-applicable-solution:judged_top_fused` | The fused similarity gathers a pool of candidates and the model judge of Measure solution applicability reads each one with the problems and ideals it came from and gives the likelihood that it does the job and the parameter that would adapt it. The candidates are returned in the order of that likelihood. The pool is a parameter: the evaluation records which value the metric prefers, and no value is built in. | [`judged.py`](judged.py) | selected | [Measure solution applicability](README.md) |
| **[Model Judge of Applicability](SPECS.md#measure-solution-applicabilitymodel_judge)** | `measure-solution-applicability:model_judge` | A model of the hub's fast tier reads the job (the purpose, and the approach, problems and ideals when given) and each candidate with its purpose, approach, parameters and the problems and ideals connected to it in the intent that created it, and gives each a likelihood on five equally spaced levels, a one-sentence reason and the parameters of the candidate, by name, with the values that would fit the job. With more than one judge, each reads the candidates in its own order and sees no other judge's answer, and the judges are compared by Second reading. A reply that is not the JSON asked for, a level that is not one of the five, or a parameter the candidate does not have is not accepted. The judgement is made through the library's Apply philosophy, inside the interpretive framework the call carries (the caller's, else the project's, else the author's), and the assumptions the judge applied are recorded with its result. | [`applicability.py`](applicability.py) | selected | none |

## Metrics

- **[Measure solution applicability](SPECS.md#metric-for-find-an-applicable-solution):** Tell those about to create something whether an existing solution could already do the job.

## Where to go next

- Up: [hubofhubs](../../../README.md)
- Intent: [The Subconscious](../README.md)
- Repository: [top README](../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
