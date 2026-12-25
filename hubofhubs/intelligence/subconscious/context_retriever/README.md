# context_retriever

Breadcrumb: [Top](../../../../esoi/README.md) > [Intelligence](../../README.md) > [The Subconscious](../README.md) > context_retriever

Part of [The Subconscious](../README.md)

## [Retrieve context within a token budget](README.md) ([`retrieve-context-within-a-token-budget`](SPECS.md#retrieve-context-within-a-token-budget))

**Purpose:** Pick, from a corpus of files, cards or memory, the pieces of text a task needs within a token budget.

**Approach:** Cut the corpus Internal Context returns into units, rank the units for the request and return the best within a token budget, or nothing when the request needs no context; every arm answers the same call and is scored on one balanced number.

**Application question:** What are you trying to find, where should it look, and how much text can be read?

**Out of scope:** Formatting the picked text (the renderer where the picks are used does that) and offering what is not asked for (Intuition does that).

- **Problems:**
  - **[Context too broad or missing](../SPECS.md#hprob-context-too-broad-or-missing):** A task is shown too much of a codebase, the wrong part of it, or context it never needed, so the model pays for noise or misses the file that matters.
- **Ideals:**
  - **[The context a task needs, and little else](../../SPECS.md#hideal-context-needed-and-little-else):** A task is shown the pieces it needs, in order of need, within a budget, and nothing when it needs nothing.
- **Uses:** [Call a vendor's model](../../../world/model_plumbing/vendor_model_caller/README.md), [Write search queries for a task](README.md), [Choose relevant candidates for a task](README.md), [Describe what a task touches](README.md), [Write keyword queries for a task](README.md)
- **Used by:** [Select knowledge for a slot](../../../world/model_plumbing/solution_prompts/README.md), [Prepare information for the Mind](../../SPECS.md#prepare-information-for-the-mind)
- **Entry call:** `hubofhubs.run("retrieve-context-within-a-token-budget", ...)`
- **Selected implementation:** **[Rare Named File Floor Search with a Mean Units per File Cap Where No Cap Can Be Learned](SPECS.md#retrieve-context-within-a-token-budgetbm25_capped_outline_floorpathrare_memcap):** The rare named file floor outline search with the same ranking, floor, named files and outline fill; a corpus with too little labelled history to learn a cap (memory sessions, a new folder) caps each file at its own mean units per file, so one long file no longer fills the whole budget.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-retrieve-context-within-a-token-budget):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.25), (reference-set-check, 0.25), (resource-metering, 0.25), (when-metrics-are-run, 0.25)]
  - **Measured by:**
    - **[measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[reference-set-check](../../../self/integrity/measuring_methods/SPECS.md#reference-set-check)**
    - **[resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)**
    - **[when-metrics-are-run](../../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)**
- Implemented by: [`hubofhubs/intelligence/subconscious/context_retriever/__init__.py`](__init__.py), [`hubofhubs/intelligence/subconscious/context_retriever/abstain.py`](abstain.py), [`hubofhubs/intelligence/subconscious/context_retriever/assemblers/__init__.py`](assemblers/__init__.py), [`hubofhubs/intelligence/subconscious/context_retriever/assemblers/bm25_store.py`](assemblers/bm25_store.py), [`hubofhubs/intelligence/subconscious/context_retriever/assemblers/composite_assembler.py`](assemblers/composite_assembler.py), [`hubofhubs/intelligence/subconscious/context_retriever/assemblers/digest_by_need.py`](assemblers/digest_by_need.py), [`hubofhubs/intelligence/subconscious/context_retriever/assemblers/file_retrieval_assembler.py`](assemblers/file_retrieval_assembler.py), [`hubofhubs/intelligence/subconscious/context_retriever/assemblers/hybrid_assembler.py`](assemblers/hybrid_assembler.py) and 411 more

### Top implementations of Retrieve context within a token budget

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Rare Named File Floor Search with a Mean Units per File Cap Where No Cap Can Be Learned (`bm25_capped_outline_floorpathrare_memcap`) | score 0.72 (235 of 395 cases) | free | selected |
| 2 | Fallback Outline Search with a Floor per File Kind (`bm25_capped_outline_floorkind`) | score 0.71 (235 of 395 cases) | free |  |
| 3 | Fallback Outline Search with a Floor and Rare Named Files (`bm25_capped_outline_floorpathrare`) | score 0.71 (235 of 395 cases) | free |  |

44 more compared; the full list is in the results log.

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-retrieve-context-within-a-token-budget)**. Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## [Write search queries for a task](README.md) ([`write-search-queries-for-a-task`](SPECS.md#write-search-queries-for-a-task))

**Purpose:** Turn a task into a few short, different search queries, so a search by meaning reaches context the task's own words would miss.

**Approach:** Give the model the task as data and the number of queries, and have it fill one input: the queries, each short and different from the others.

**Application question:** Which short, diverse search queries would help retrieve the context this task needs?

**Out of scope:** Searching (the vector store does that) and deciding which hits are kept (Choose relevant candidates for a task and the confidence gate do that).

**Inherited:** knowledge from form-a-prompt-from-its-solution

- **Problems:**
  - **[Context too broad or missing](../SPECS.md#hprob-context-too-broad-or-missing):** A task is shown too much of a codebase, the wrong part of it, or context it never needed, so the model pays for noise or misses the file that matters.
  - **[Prompts written by hand at each call site](../../../world/model_plumbing/SPECS.md#hprob-prompts-written-by-hand):** When each call site writes its own prompt text, the same parts (the question, what each value means, how sure the model is, the reply shape) are written again in each, in different words, and none of them can be rated or improved with the others.
- **Ideals:**
  - **[Every prompt is a solution](../../../world/model_plumbing/SPECS.md#hideal-every-prompt-is-a-solution):** A prompt is the application of a solution, so it has the solution's purpose, interface, risks and metric, and nothing about it is written twice.
  - **[The context a task needs, and little else](../../SPECS.md#hideal-context-needed-and-little-else):** A task is shown the pieces it needs, in order of need, within a budget, and nothing when it needs nothing.
- **Uses:** [Form a prompt from its solution](../../../world/model_plumbing/solution_prompts/README.md)
- **Used by:** [Retrieve context within a token budget](README.md), [Prepare information for the Mind](../../SPECS.md#prepare-information-for-the-mind)
- **Entry call:** `hubofhubs.run("write-search-queries-for-a-task", ...)`
- **Selected implementation:** **[Formed Prompt](SPECS.md#write-search-queries-for-a-taskformed_prompt):** The prompt is formed from this solution's own row and knowledge by the core, with the data given and the asked slot read in the standard reply.
- **Metric:** **[Check promises with scripts](SPECS.md#metric-for-write-search-queries-for-a-task):** Give builders and reviewers trustworthy evidence on whether each written promise (a contract, or the proof a task requires) holds in the situations where people rely on it.
  - **Formula:** [(scripted-check, 0.5), (measurement-harness, 0.5)]
  - **Measured by:**
    - **[scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
- Implemented by: [`hubofhubs/intelligence/subconscious/context_retriever/__init__.py`](__init__.py), [`hubofhubs/intelligence/subconscious/context_retriever/abstain.py`](abstain.py), [`hubofhubs/intelligence/subconscious/context_retriever/assemblers/__init__.py`](assemblers/__init__.py), [`hubofhubs/intelligence/subconscious/context_retriever/assemblers/bm25_store.py`](assemblers/bm25_store.py), [`hubofhubs/intelligence/subconscious/context_retriever/assemblers/composite_assembler.py`](assemblers/composite_assembler.py), [`hubofhubs/intelligence/subconscious/context_retriever/assemblers/digest_by_need.py`](assemblers/digest_by_need.py), [`hubofhubs/intelligence/subconscious/context_retriever/assemblers/file_retrieval_assembler.py`](assemblers/file_retrieval_assembler.py), [`hubofhubs/intelligence/subconscious/context_retriever/assemblers/hybrid_assembler.py`](assemblers/hybrid_assembler.py) and 411 more

### Top implementations of Write search queries for a task

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Formed Prompt (`formed_prompt`) | score 1.00 (30 of 30 cases) | free | selected |

**How it is scored:** **[Check promises with scripts](SPECS.md#metric-for-write-search-queries-for-a-task)**. Give builders and reviewers trustworthy evidence on whether each written promise (a contract, or the proof a task requires) holds in the situations where people rely on it.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## [Write keyword queries for a task](README.md) ([`write-keyword-queries-for-a-task`](SPECS.md#write-keyword-queries-for-a-task))

**Purpose:** Turn a task into a few keyword or phrase queries, so a full-text search finds the files that hold the exact words the task needs.

**Approach:** Give the model the task as data and the number of queries, and have it fill one input: keyword or phrase queries for a full-text search over source files.

**Application question:** Which keyword or phrase queries would a full-text search over source files need to find the files relevant to this task?

**Out of scope:** Indexing and searching files (the BM25 content store does that).

**Inherited:** knowledge from form-a-prompt-from-its-solution

- **Problems:**
  - **[Context too broad or missing](../SPECS.md#hprob-context-too-broad-or-missing):** A task is shown too much of a codebase, the wrong part of it, or context it never needed, so the model pays for noise or misses the file that matters.
  - **[Prompts written by hand at each call site](../../../world/model_plumbing/SPECS.md#hprob-prompts-written-by-hand):** When each call site writes its own prompt text, the same parts (the question, what each value means, how sure the model is, the reply shape) are written again in each, in different words, and none of them can be rated or improved with the others.
- **Ideals:**
  - **[Every prompt is a solution](../../../world/model_plumbing/SPECS.md#hideal-every-prompt-is-a-solution):** A prompt is the application of a solution, so it has the solution's purpose, interface, risks and metric, and nothing about it is written twice.
  - **[The context a task needs, and little else](../../SPECS.md#hideal-context-needed-and-little-else):** A task is shown the pieces it needs, in order of need, within a budget, and nothing when it needs nothing.
- **Uses:** [Form a prompt from its solution](../../../world/model_plumbing/solution_prompts/README.md)
- **Used by:** [Retrieve context within a token budget](README.md), [Prepare information for the Mind](../../SPECS.md#prepare-information-for-the-mind)
- **Entry call:** `hubofhubs.run("write-keyword-queries-for-a-task", ...)`
- **Selected implementation:** **[Formed Prompt](SPECS.md#write-keyword-queries-for-a-taskformed_prompt):** The prompt is formed from this solution's own row and knowledge by the core, with the data given and the asked slot read in the standard reply.
- **Metric:** **[Check promises with scripts](SPECS.md#metric-for-write-search-queries-for-a-task):** Give builders and reviewers trustworthy evidence on whether each written promise (a contract, or the proof a task requires) holds in the situations where people rely on it.
  - **Formula:** [(scripted-check, 0.5), (measurement-harness, 0.5)]
  - **Measured by:**
    - **[scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
- Implemented by: [`hubofhubs/intelligence/subconscious/context_retriever/__init__.py`](__init__.py), [`hubofhubs/intelligence/subconscious/context_retriever/abstain.py`](abstain.py), [`hubofhubs/intelligence/subconscious/context_retriever/assemblers/__init__.py`](assemblers/__init__.py), [`hubofhubs/intelligence/subconscious/context_retriever/assemblers/bm25_store.py`](assemblers/bm25_store.py), [`hubofhubs/intelligence/subconscious/context_retriever/assemblers/composite_assembler.py`](assemblers/composite_assembler.py), [`hubofhubs/intelligence/subconscious/context_retriever/assemblers/digest_by_need.py`](assemblers/digest_by_need.py), [`hubofhubs/intelligence/subconscious/context_retriever/assemblers/file_retrieval_assembler.py`](assemblers/file_retrieval_assembler.py), [`hubofhubs/intelligence/subconscious/context_retriever/assemblers/hybrid_assembler.py`](assemblers/hybrid_assembler.py) and 411 more

### Top implementations of Write keyword queries for a task

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Formed Prompt (`formed_prompt`) | score 1.00 (30 of 30 cases) | free | selected |

**How it is scored:** **[Check promises with scripts](SPECS.md#metric-for-write-search-queries-for-a-task)**. Give builders and reviewers trustworthy evidence on whether each written promise (a contract, or the proof a task requires) holds in the situations where people rely on it.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## [Choose relevant candidates for a task](README.md) ([`choose-relevant-candidates-for-a-task`](SPECS.md#choose-relevant-candidates-for-a-task))

**Purpose:** Keep only the candidate context items that genuinely bear on a task, so irrelevant hits never reach the context view.

**Approach:** Give the model the task and the numbered candidates as data, and have it fill one input: the numbers of the candidates that are genuinely relevant, or none.

**Application question:** Which of these candidates are genuinely relevant to the task?

**Out of scope:** Finding the candidates (the searches do that) and the similarity floor (the confidence gate does that).

**Inherited:** knowledge from form-a-prompt-from-its-solution

- **Problems:**
  - **[Context too broad or missing](../SPECS.md#hprob-context-too-broad-or-missing):** A task is shown too much of a codebase, the wrong part of it, or context it never needed, so the model pays for noise or misses the file that matters.
  - **[Prompts written by hand at each call site](../../../world/model_plumbing/SPECS.md#hprob-prompts-written-by-hand):** When each call site writes its own prompt text, the same parts (the question, what each value means, how sure the model is, the reply shape) are written again in each, in different words, and none of them can be rated or improved with the others.
- **Ideals:**
  - **[Every prompt is a solution](../../../world/model_plumbing/SPECS.md#hideal-every-prompt-is-a-solution):** A prompt is the application of a solution, so it has the solution's purpose, interface, risks and metric, and nothing about it is written twice.
  - **[The context a task needs, and little else](../../SPECS.md#hideal-context-needed-and-little-else):** A task is shown the pieces it needs, in order of need, within a budget, and nothing when it needs nothing.
- **Uses:** [Form a prompt from its solution](../../../world/model_plumbing/solution_prompts/README.md)
- **Used by:** [Retrieve context within a token budget](README.md), [Prepare information for the Mind](../../SPECS.md#prepare-information-for-the-mind)
- **Entry call:** `hubofhubs.run("choose-relevant-candidates-for-a-task", ...)`
- **Selected implementation:** **[Formed Prompt](SPECS.md#choose-relevant-candidates-for-a-taskformed_prompt):** The prompt is formed from this solution's own row and knowledge by the core, with the data given and the asked slot read in the standard reply.
- **Metric:** **[Check promises with scripts](SPECS.md#metric-for-write-search-queries-for-a-task):** Give builders and reviewers trustworthy evidence on whether each written promise (a contract, or the proof a task requires) holds in the situations where people rely on it.
  - **Formula:** [(scripted-check, 0.5), (measurement-harness, 0.5)]
  - **Measured by:**
    - **[scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
- Implemented by: [`hubofhubs/intelligence/subconscious/context_retriever/__init__.py`](__init__.py), [`hubofhubs/intelligence/subconscious/context_retriever/abstain.py`](abstain.py), [`hubofhubs/intelligence/subconscious/context_retriever/assemblers/__init__.py`](assemblers/__init__.py), [`hubofhubs/intelligence/subconscious/context_retriever/assemblers/bm25_store.py`](assemblers/bm25_store.py), [`hubofhubs/intelligence/subconscious/context_retriever/assemblers/composite_assembler.py`](assemblers/composite_assembler.py), [`hubofhubs/intelligence/subconscious/context_retriever/assemblers/digest_by_need.py`](assemblers/digest_by_need.py), [`hubofhubs/intelligence/subconscious/context_retriever/assemblers/file_retrieval_assembler.py`](assemblers/file_retrieval_assembler.py), [`hubofhubs/intelligence/subconscious/context_retriever/assemblers/hybrid_assembler.py`](assemblers/hybrid_assembler.py) and 411 more

### Top implementations of Choose relevant candidates for a task

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Formed Prompt (`formed_prompt`) | score 1.00 (30 of 30 cases) | free | selected |

**How it is scored:** **[Check promises with scripts](SPECS.md#metric-for-write-search-queries-for-a-task)**. Give builders and reviewers trustworthy evidence on whether each written promise (a contract, or the proof a task requires) holds in the situations where people rely on it.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## [Describe what a task touches](README.md) ([`describe-what-a-task-touches`](SPECS.md#describe-what-a-task-touches))

**Purpose:** Write one short sentence saying what a finished task did and which region it touched, so the association recorded for it is found by meaning later.

**Approach:** Give the model the task and the region it touched (files and symbols) as data, and have it fill one input: one short sentence.

**Application question:** What does this task do, and which region does it touch?

**Out of scope:** Recording the association (the vector assembler's record does that).

**Inherited:** knowledge from form-a-prompt-from-its-solution

- **Problems:**
  - **[Context too broad or missing](../SPECS.md#hprob-context-too-broad-or-missing):** A task is shown too much of a codebase, the wrong part of it, or context it never needed, so the model pays for noise or misses the file that matters.
  - **[Prompts written by hand at each call site](../../../world/model_plumbing/SPECS.md#hprob-prompts-written-by-hand):** When each call site writes its own prompt text, the same parts (the question, what each value means, how sure the model is, the reply shape) are written again in each, in different words, and none of them can be rated or improved with the others.
- **Ideals:**
  - **[Every prompt is a solution](../../../world/model_plumbing/SPECS.md#hideal-every-prompt-is-a-solution):** A prompt is the application of a solution, so it has the solution's purpose, interface, risks and metric, and nothing about it is written twice.
  - **[The context a task needs, and little else](../../SPECS.md#hideal-context-needed-and-little-else):** A task is shown the pieces it needs, in order of need, within a budget, and nothing when it needs nothing.
- **Uses:** [Form a prompt from its solution](../../../world/model_plumbing/solution_prompts/README.md)
- **Used by:** [Retrieve context within a token budget](README.md), [Prepare information for the Mind](../../SPECS.md#prepare-information-for-the-mind)
- **Entry call:** `hubofhubs.run("describe-what-a-task-touches", ...)`
- **Selected implementation:** **[Formed Prompt](SPECS.md#describe-what-a-task-touchesformed_prompt):** The prompt is formed from this solution's own row and knowledge by the core, with the data given and the asked slot read in the standard reply.
- **Metric:** **[Check promises with scripts](SPECS.md#metric-for-write-search-queries-for-a-task):** Give builders and reviewers trustworthy evidence on whether each written promise (a contract, or the proof a task requires) holds in the situations where people rely on it.
  - **Formula:** [(scripted-check, 0.5), (measurement-harness, 0.5)]
  - **Measured by:**
    - **[scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
- Implemented by: [`hubofhubs/intelligence/subconscious/context_retriever/__init__.py`](__init__.py), [`hubofhubs/intelligence/subconscious/context_retriever/abstain.py`](abstain.py), [`hubofhubs/intelligence/subconscious/context_retriever/assemblers/__init__.py`](assemblers/__init__.py), [`hubofhubs/intelligence/subconscious/context_retriever/assemblers/bm25_store.py`](assemblers/bm25_store.py), [`hubofhubs/intelligence/subconscious/context_retriever/assemblers/composite_assembler.py`](assemblers/composite_assembler.py), [`hubofhubs/intelligence/subconscious/context_retriever/assemblers/digest_by_need.py`](assemblers/digest_by_need.py), [`hubofhubs/intelligence/subconscious/context_retriever/assemblers/file_retrieval_assembler.py`](assemblers/file_retrieval_assembler.py), [`hubofhubs/intelligence/subconscious/context_retriever/assemblers/hybrid_assembler.py`](assemblers/hybrid_assembler.py) and 411 more

### Top implementations of Describe what a task touches

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Formed Prompt (`formed_prompt`) | score 1.00 (30 of 30 cases) | free | selected |

**How it is scored:** **[Check promises with scripts](SPECS.md#metric-for-write-search-queries-for-a-task)**. Give builders and reviewers trustworthy evidence on whether each written promise (a contract, or the proof a task requires) holds in the situations where people rely on it.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## [Find what records say about a need](README.md) ([`find-what-records-say-about-a-need`](SPECS.md#find-what-records-say-about-a-need))

**Purpose:** Read one group of a person's records for one need and report only what bears on it, with the record ids each finding rests on, so a large body reaches a prompt as a few cited lines.

**Approach:** Give the model one need, the background it is asked in and one group of a person's records under their source ids as data, and have it fill the findings that bear on the need, each citing the ids it rests on.

**Application question:** What in this group of records bears on the need?

**Out of scope:** Cutting the records into windows, caching digests and merging the findings of groups (Digest by need does that in code).

**Inherited:** knowledge from form-a-prompt-from-its-solution

- **Problems:**
  - **[Context too broad or missing](../SPECS.md#hprob-context-too-broad-or-missing):** A task is shown too much of a codebase, the wrong part of it, or context it never needed, so the model pays for noise or misses the file that matters.
  - **[Prompts written by hand at each call site](../../../world/model_plumbing/SPECS.md#hprob-prompts-written-by-hand):** When each call site writes its own prompt text, the same parts (the question, what each value means, how sure the model is, the reply shape) are written again in each, in different words, and none of them can be rated or improved with the others.
- **Ideals:**
  - **[Every prompt is a solution](../../../world/model_plumbing/SPECS.md#hideal-every-prompt-is-a-solution):** A prompt is the application of a solution, so it has the solution's purpose, interface, risks and metric, and nothing about it is written twice.
  - **[The context a task needs, and little else](../../SPECS.md#hideal-context-needed-and-little-else):** A task is shown the pieces it needs, in order of need, within a budget, and nothing when it needs nothing.
- **Uses:** [Form a prompt from its solution](../../../world/model_plumbing/solution_prompts/README.md)
- **Used by:** [Prepare information for the Mind](../../SPECS.md#prepare-information-for-the-mind)
- **Entry call:** `hubofhubs.run("find-what-records-say-about-a-need", ...)`
- **Selected implementation:** **[Formed Prompt](SPECS.md#find-what-records-say-about-a-needformed_prompt):** The prompt is formed from this solution's own row and knowledge by the core, with the data given and the asked slot read in the standard reply.
- **Metric:** **[Check promises with scripts](SPECS.md#metric-for-write-search-queries-for-a-task):** Give builders and reviewers trustworthy evidence on whether each written promise (a contract, or the proof a task requires) holds in the situations where people rely on it.
  - **Formula:** [(scripted-check, 0.5), (measurement-harness, 0.5)]
  - **Measured by:**
    - **[scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
- Implemented by: [`hubofhubs/intelligence/subconscious/context_retriever/__init__.py`](__init__.py), [`hubofhubs/intelligence/subconscious/context_retriever/abstain.py`](abstain.py), [`hubofhubs/intelligence/subconscious/context_retriever/assemblers/__init__.py`](assemblers/__init__.py), [`hubofhubs/intelligence/subconscious/context_retriever/assemblers/bm25_store.py`](assemblers/bm25_store.py), [`hubofhubs/intelligence/subconscious/context_retriever/assemblers/composite_assembler.py`](assemblers/composite_assembler.py), [`hubofhubs/intelligence/subconscious/context_retriever/assemblers/digest_by_need.py`](assemblers/digest_by_need.py), [`hubofhubs/intelligence/subconscious/context_retriever/assemblers/file_retrieval_assembler.py`](assemblers/file_retrieval_assembler.py), [`hubofhubs/intelligence/subconscious/context_retriever/assemblers/hybrid_assembler.py`](assemblers/hybrid_assembler.py) and 411 more

### Top implementations of Find what records say about a need

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Formed Prompt (`formed_prompt`) | score 1.00 (30 of 30 cases) | free | selected |

**How it is scored:** **[Check promises with scripts](SPECS.md#metric-for-write-search-queries-for-a-task)**. Give builders and reviewers trustworthy evidence on whether each written promise (a contract, or the proof a task requires) holds in the situations where people rely on it.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Diagram

Each arrow points to a solution that uses the outputs of the one it comes from, and its label names those outputs.

```mermaid
flowchart LR
    accTitle: How the solutions of subconscious connect
    accDescr: 5 solutions and 4 arrows. Each arrow runs from a solution to one that uses what it gives. The list below the diagram says the same in words.
    s0["Retrieve context within a token budget<br/>(retrieve-context-within-a-token-budget)"]
    s1["Write search queries for a task<br/>(write-search-queries-for-a-task)"]
    s2["Write keyword queries for a task<br/>(write-keyword-queries-for-a-task)"]
    s3["Choose relevant candidates for a task<br/>(choose-relevant-candidates-for-a-task)"]
    s4["Describe what a task touches<br/>(describe-what-a-task-touches)"]
    s1 -->|"hits"| s0
    s2 -->|"hits"| s0
    s3 -->|"kept"| s0
    s4 -->|"association"| s0
```

The same in words:

- Write search queries for a task gives hits to Retrieve context within a token budget
- Write keyword queries for a task gives hits to Retrieve context within a token budget
- Choose relevant candidates for a task gives kept to Retrieve context within a token budget
- Describe what a task touches gives association to Retrieve context within a token budget

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[BM25 over Chunk Text](SPECS.md#retrieve-context-within-a-token-budgetbm25_body)** | `retrieve-context-within-a-token-budget:bm25_body` | Okapi BM25 over each chunk's text alone: the plain keyword search every other arm is compared with. | [`lexical.py`](lexical.py) |  | none |
| **[BM25F over Path, Title and Body](SPECS.md#retrieve-context-within-a-token-budgetbm25_fielded)** | `retrieve-context-within-a-token-budget:bm25_fielded` | BM25 over three fields of each chunk (the file path and a generated descriptor, the chunk's names and docstring, its text) weighted 2, 3 and 1. | [`lexical.py`](lexical.py) |  | none |
| **[BM25F over Whole Files](SPECS.md#retrieve-context-within-a-token-budgetbm25_whole_files)** | `retrieve-context-within-a-token-budget:bm25_whole_files` | The same fielded index with a whole file as the unit, so a file costs all its tokens. | [`lexical.py`](lexical.py) |  | none |
| **[Latent Semantic Index](SPECS.md#retrieve-context-within-a-token-budgetlsi)** | `retrieve-context-within-a-token-budget:lsi` | TF-IDF over chunks projected to 128 dimensions by a truncated SVD, cosine in that space. | [`dense.py`](dense.py) |  | none |
| **[Dense BGE-Small Vectors](SPECS.md#retrieve-context-within-a-token-budgetdense_bge_small)** | `retrieve-context-within-a-token-budget:dense_bge_small` | Cosine over local bge-small vectors of each chunk's first 900 characters, cached on disk by text. | [`dense.py`](dense.py) |  | none |
| **[BM25F and Dense by Rank Fusion](SPECS.md#retrieve-context-within-a-token-budgethybrid_rrf)** | `retrieve-context-within-a-token-budget:hybrid_rrf` | The fielded keyword ranking and the dense ranking fused by reciprocal rank (k = 60). | [`fusion.py`](fusion.py) |  | none |
| **[Local Feature Reranker](SPECS.md#retrieve-context-within-a-token-budgetfeature_rerank)** | `retrieve-context-within-a-token-budget:feature_rerank` | The top 100 of the hybrid plus the neighbours of its best hits, reranked by a fixed linear mix of eleven features (fused rank, BM25, cosine, term cover, name and path matches, import and co-change neighbours, recency, length). | [`fusion.py`](fusion.py) |  | none |
| **[Feature Reranker Without Priors](SPECS.md#retrieve-context-within-a-token-budgetfeature_rerank_no_priors)** | `retrieve-context-within-a-token-budget:feature_rerank_no_priors` | The same reranker with the link, co-change and recency features off. | [`fusion.py`](fusion.py) |  | none |
| **[Learned Reranker](SPECS.md#retrieve-context-within-a-token-budgetlearned_rerank)** | `retrieve-context-within-a-token-budget:learned_rerank` | Logistic regression over the same features, trained on the corpus's own history (past commit subjects as queries, the files they changed as relevant), split in time from the test cases. | [`learned.py`](learned.py) |  | none |
| **[Hybrid That Can Say Nothing](SPECS.md#retrieve-context-within-a-token-budgetabstaining_hybrid)** | `retrieve-context-within-a-token-budget:abstaining_hybrid` | The plain hybrid returning an empty list when its confidence (best cosine and term cover) is under a floor set on validation requests. | [`abstain.py`](abstain.py) |  | none |
| **[Learned Reranker That Can Say Nothing](SPECS.md#retrieve-context-within-a-token-budgetabstaining_learned)** | `retrieve-context-within-a-token-budget:abstaining_learned` | The learned reranker behind the same confidence floor. | [`abstain.py`](abstain.py) |  | none |
| **[Model Reranker](SPECS.md#retrieve-context-within-a-token-budgetllm_rerank)** | `retrieve-context-within-a-token-budget:llm_rerank` | A model names the needed ones among the top 30 of the learned reranker (path and 240 characters each). Paid: one call per request; recorded and replayed through a cassette, not run in this repository. | [`abstain.py`](abstain.py) |  | [Call a vendor's model](../../../world/model_plumbing/vendor_model_caller/README.md) |
| **[Hybrid That Prefers Newer Items](SPECS.md#retrieve-context-within-a-token-budgetabstaining_recency)** | `retrieve-context-within-a-token-budget:abstaining_recency` | The abstaining hybrid with a recency factor: an item loses up to a fifth of its score by its age relative to the request (half-life 180 days). Reads the item timestamps and the request time; items without them rank as before. | [`aware.py`](aware.py) |  | none |
| **[Hybrid with Soft Affinity to the Request's Focus](SPECS.md#retrieve-context-within-a-token-budgetabstaining_affinity)** | `retrieve-context-within-a-token-budget:abstaining_affinity` | The abstaining hybrid with soft affinity (hubofhubs.intelligence.subconscious.context_retriever.context_cards.affinity_tags): an item at home in the request's focus times 1.3, an item from elsewhere times 0.8, never hidden. | [`aware.py`](aware.py) |  | none |
| **[Hybrid with Recency, Affinity and Supersession](SPECS.md#retrieve-context-within-a-token-budgetabstaining_aware)** | `retrieve-context-within-a-token-budget:abstaining_aware` | Recency and soft affinity together, and of two near-identical items from different times the older one is halved (a fact updated since). | [`aware.py`](aware.py) |  | none |
| **[Hybrid Behind a Hard Focus Fence](SPECS.md#retrieve-context-within-a-token-budgetabstaining_fenced)** | `retrieve-context-within-a-token-budget:abstaining_fenced` | The hard-fence comparison: items outside the request's focus are removed from the candidates, as a scope fence would. | [`aware.py`](aware.py) |  | none |
| **[Scan of the Live Sources](SPECS.md#retrieve-context-within-a-token-budgetlive_scan)** | `retrieve-context-within-a-token-budget:live_scan` | The diagnostic bound for source access: no index, every request reads every source and ranks whole files by how often the request's terms occur. | [`aware.py`](aware.py) |  | none |
| **[Whole-Item BM25F with the Request's Focus First](SPECS.md#retrieve-context-within-a-token-budgetfocus_first)** | `retrieve-context-within-a-token-budget:focus_first` | BM25F over whole items with the request's focus ranked first (soft affinity, ranking only), the scope fence kept, an item flagged as the focus's overview always offered, and the newest items of the focus added when the request touches it; an item from another home appears only when it matches about as well as the best item. Measured through Focus Context. | [`focus_first.py`](focus_first.py) |  | none |
| **[Body BM25 and Dense by Convex Combination](SPECS.md#retrieve-context-within-a-token-budgethybrid_convex)** | `retrieve-context-within-a-token-budget:hybrid_convex` | The body keyword scores and the dense scores each scaled to 0..1, then mixed 0.7 and 0.3 (weight fixed before scoring). | [`fusion.py`](fusion.py) |  | none |
| **[BM25 over Chunk Text That Can Say Nothing](SPECS.md#retrieve-context-within-a-token-budgetbm25_body_silent)** | `retrieve-context-within-a-token-budget:bm25_body_silent` | The plain keyword search with a silence floor learned per corpus from its own past changes: a request whose best score a generic request would also reach gets an empty list. | [`silent.py`](silent.py) |  | none |
| **[Silent BM25 with a Cap of Units per File](SPECS.md#retrieve-context-within-a-token-budgetbm25_body_silent_capped)** | `retrieve-context-within-a-token-budget:bm25_body_silent_capped` | The silent keyword search showing at most a few units of one file, the cap learned per corpus on the same past changes as the floor, so the budget a long file would fill goes to the next files. | [`capped.py`](capped.py) |  | none |
| **[Capped Silent BM25 over Contextual Units](SPECS.md#retrieve-context-within-a-token-budgetbm25_contextual_capped)** | `retrieve-context-within-a-token-budget:bm25_contextual_capped` | The capped silent keyword search with each unit indexed together with its file path and its own names and docstring, so a passage that never repeats where it sits can still be found by those words. | [`contextual.py`](contextual.py) |  | none |
| **[Capped Silent BM25 That Stops at a Share of the Best Score](SPECS.md#retrieve-context-within-a-token-budgetbm25_body_silent_trimmed)** | `retrieve-context-within-a-token-budget:bm25_body_silent_trimmed` | The capped silent keyword search showing only units that score at least a learned share of the request's best score, the share learned per corpus on the same past changes as the floor and the cap, so tokens are cut only where the history shows the needed files are kept. | [`trimmed.py`](trimmed.py) |  | none |
| **[Capped Silent BM25 Shown Without Blank and Comment Lines](SPECS.md#retrieve-context-within-a-token-budgetbm25_body_silent_compact)** | `retrieve-context-within-a-token-budget:bm25_body_silent_compact` | The selected capped silent keyword search with the same ranking, floor and cap, whose shown units drop blank lines and, in Python, comment-only lines, so the same token budget carries more of what was found. | [`compact.py`](compact.py) |  | none |
| **[Capped Silent BM25 Trimmed at a Learned Score Share and Shown Compacted](SPECS.md#retrieve-context-within-a-token-budgetbm25_compact_trimmed)** | `retrieve-context-within-a-token-budget:bm25_compact_trimmed` | The capped silent keyword search showing only units that reach a learned share of the best score, each shown without blank lines and, in Python, comment-only lines; the share is learned under that compacted display. | [`compact_trimmed.py`](compact_trimmed.py) |  | none |
| **[Capped Silent BM25 Shown Compacted and Dedented](SPECS.md#retrieve-context-within-a-token-budgetbm25_compact_dedent)** | `retrieve-context-within-a-token-budget:bm25_compact_dedent` | The compact capped silent keyword search with the same ranking, floor and cap, whose shown units also drop the indentation all their lines share, so a method is shown from its own margin and the same token budget carries more of what was found. | [`compact_dedent.py`](compact_dedent.py) |  | none |
| **[Capped Silent BM25 Trimmed at a Learned Score Share and Shown Dedented](SPECS.md#retrieve-context-within-a-token-budgetbm25_dedent_trimmed)** | `retrieve-context-within-a-token-budget:bm25_dedent_trimmed` | The capped silent keyword search showing only units that reach a learned share of the best score, each shown without blank lines, Python comment-only lines and the indentation all its lines share; the share is learned under that display. | [`dedent_trimmed.py`](dedent_trimmed.py) |  | none |
| **[Compact Dedented Capped Silent BM25 with an Outline Tail](SPECS.md#retrieve-context-within-a-token-budgetbm25_outline_tail)** | `retrieve-context-within-a-token-budget:bm25_outline_tail` | The compact dedented capped silent keyword search that shows its first four units in full and every later code unit only by its signature lines and the first line of its docstring. | [`outline_tail.py`](outline_tail.py) |  | none |
| **[Capped Silent BM25 with Files Ordered by Summed Evidence](SPECS.md#retrieve-context-within-a-token-budgetbm25_file_evidence)** | `retrieve-context-within-a-token-budget:bm25_file_evidence` | The selected capped silent search with files ordered by the sum of their kept units' scores instead of their best unit, so a file the request touches in several places comes first. | [`file_evidence.py`](file_evidence.py) |  | none |
| **[Capped Silent BM25 That Shows the Unit Covering Most Request Words](SPECS.md#retrieve-context-within-a-token-budgetbm25_unit_coverage)** | `retrieve-context-within-a-token-budget:bm25_unit_coverage` | The selected capped silent search with the same floor, cap and file order, whose kept units of a file are the ones holding the most distinct request words, so the part of a file the whole request is about is shown rather than one strong name match. | [`unit_coverage.py`](unit_coverage.py) |  | none |
| **[Capped Silent BM25 with an Outline Tail on Its Own Units](SPECS.md#retrieve-context-within-a-token-budgetbm25_capped_outline)** | `retrieve-context-within-a-token-budget:bm25_capped_outline` | The selected capped silent search with the same units, ranking, floor and cap, whose units past the first four are shown only by their signature lines and the first line of their docstring. | [`capped_outline.py`](capped_outline.py) |  | none |
| **[Capped Outline Search That Keeps the Rarest Request Word's Units in Full](SPECS.md#retrieve-context-within-a-token-budgetbm25_capped_outline_rare)** | `retrieve-context-within-a-token-budget:bm25_capped_outline_rare` | The capped outline search with the same units, ranking, floor, cap and outline tail, except that a tail unit holding the request's rarest word (highest inverse document frequency) is shown in full. | [`capped_outline_rare.py`](capped_outline_rare.py) |  | none |
| **[Capped Outline Search That Keeps Each Request Word's First Tail Unit in Full](SPECS.md#retrieve-context-within-a-token-budgetbm25_capped_outline_novel)** | `retrieve-context-within-a-token-budget:bm25_capped_outline_novel` | The capped outline search with the same units, ranking, floor, cap and outline tail, except that a tail unit holding a request word that no unit shown in full holds yet is shown in full. | [`capped_outline_novel.py`](capped_outline_novel.py) |  | none |
| **[Capped Search That Fills the Room Left with Outlines](SPECS.md#retrieve-context-within-a-token-budgetbm25_capped_outline_fallback)** | `retrieve-context-within-a-token-budget:bm25_capped_outline_fallback` | The selected capped silent search with the same units, ranking, floor and cap, then the room the cap leaves filled with the outlines of the code units it passed over, in rank order. | [`capped_outline_fallback.py`](capped_outline_fallback.py) |  | none |
| **[Capped Search That Outlines Only Files Not Yet Shown](SPECS.md#retrieve-context-within-a-token-budgetbm25_capped_outline_newfile)** | `retrieve-context-within-a-token-budget:bm25_capped_outline_newfile` | The selected capped silent search with the same units, ranking, floor and cap, then the room the cap leaves filled with the outline of the best passed-over code unit of each file nothing shown names yet, in rank order. | [`capped_outline_newfile.py`](capped_outline_newfile.py) |  | none |
| **[Fallback Outline Search with a Per-Unit Floor](SPECS.md#retrieve-context-within-a-token-budgetbm25_capped_outline_floor)** | `retrieve-context-within-a-token-budget:bm25_capped_outline_floor` | The fallback outline search (the selected cap's pick in full, then outlines in the room it leaves) walked only over units that score at least the silence floor the arm learned for the whole request. | [`capped_outline_floor.py`](capped_outline_floor.py) |  | none |
| **[Fallback Outline Search with a Per-File Floor](SPECS.md#retrieve-context-within-a-token-budgetbm25_capped_outline_floorfile)** | `retrieve-context-within-a-token-budget:bm25_capped_outline_floorfile` | The floor outline search walked over the units at or over the learned silence floor plus every unit of a file that holds one: the floor picks files, not single units. | [`capped_outline_floorfile.py`](capped_outline_floorfile.py) |  | none |
| **[Fallback Outline Search with a Floor and Named Files](SPECS.md#retrieve-context-within-a-token-budgetbm25_capped_outline_floorpath)** | `retrieve-context-within-a-token-budget:bm25_capped_outline_floorpath` | The floor outline search walked over the units at or over the learned silence floor plus every unit of a file whose path shares a word with the request: the request's own words admit a file the floor would drop. | [`capped_outline_floorpath.py`](capped_outline_floorpath.py) |  | none |
| **[Fallback Outline Search with a Floor and Rare Named Files](SPECS.md#retrieve-context-within-a-token-budgetbm25_capped_outline_floorpathrare)** | `retrieve-context-within-a-token-budget:bm25_capped_outline_floorpathrare` | The floor outline search walked over the units at or over the learned silence floor plus every unit of a file whose path shares a rare word with the request (fewer paths hold the word than the mean path word), so a request naming a specific file still sees it. | [`capped_outline_floorpathrare.py`](capped_outline_floorpathrare.py) |  | none |
| **[Fallback Outline Search with a Floor per File Kind](SPECS.md#retrieve-context-within-a-token-budgetbm25_capped_outline_floorkind)** | `retrieve-context-within-a-token-budget:bm25_capped_outline_floorkind` | The rare named file floor outline search with the floor a unit must reach to be shown learned per file kind (its extension), by the silence floor rule applied to that kind alone, so code and notes each get the floor their own past changes justify. | [`capped_outline_floorkind.py`](capped_outline_floorkind.py) |  | none |
| **[Floor Outline Search That Stays Silent in a Corpus with No History](SPECS.md#retrieve-context-within-a-token-budgetbm25_capped_outline_floorgeneric)** | `retrieve-context-within-a-token-budget:bm25_capped_outline_floorgeneric` | The per-kind floor outline search where a corpus with too few labelled past changes gets the floor just over the best score any generic request reaches in it, so a request matched no better than a request that needs nothing gets nothing. | [`capped_outline_floorgeneric.py`](capped_outline_floorgeneric.py) |  | none |
| **[Floor Outline Search That Learns a Silence Floor from the Corpus's Own Files](SPECS.md#retrieve-context-within-a-token-budgetbm25_capped_outline_floorself)** | `retrieve-context-within-a-token-budget:bm25_capped_outline_floorself` | The per-kind floor outline search where a corpus with too few labelled past changes learns its floor by the silence rule, with the opening line of each of its files as a request that must show that file and the generic requests as requests that need nothing. | [`capped_outline_floorself.py`](capped_outline_floorself.py) |  | none |
| **[Floor Outline Search That Learns a Silence Floor from Each File Asking for the Next](SPECS.md#retrieve-context-within-a-token-budgetbm25_capped_outline_floorturn)** | `retrieve-context-within-a-token-budget:bm25_capped_outline_floorturn` | The per-kind floor outline search where a corpus with too few labelled past changes learns its floor by the silence rule, with the opening line of each file as a request whose answer is the next file in its folder (a turn and the reply after it), scored with the asking file left out, and the generic requests as requests that need nothing. | [`capped_outline_floorturn.py`](capped_outline_floorturn.py) |  | none |
| **[Rare Named File Floor Search Shown Without Blank and Comment Lines](SPECS.md#retrieve-context-within-a-token-budgetbm25_capped_outline_floorpathrare_compact)** | `retrieve-context-within-a-token-budget:bm25_capped_outline_floorpathrare_compact` | The rare named file floor outline search with the same ranking, floor, named files, cap and outline fill, whose full units are shown and charged without blank lines and Python comment-only lines, so the same pick costs fewer tokens and the room freed goes to more outlines. | [`capped_outline_floorpathrare_compact.py`](capped_outline_floorpathrare_compact.py) |  | none |
| **[Rare Named File Floor Search Whose Outline Fill Stops Once the Request Words are Shown](SPECS.md#retrieve-context-within-a-token-budgetbm25_capped_outline_floorpathrare_stop)** | `retrieve-context-within-a-token-budget:bm25_capped_outline_floorpathrare_stop` | The rare named file floor outline search with the same ranking, floor, named files, cap and full units, whose outline fill stops as soon as the shown units hold every word of the request, so room the answer never uses is not spent. | [`capped_outline_floorpathrare_stop.py`](capped_outline_floorpathrare_stop.py) |  | none |
| **[Rare Named File Floor Search with a Mean Units per File Cap Where No Cap Can Be Learned](SPECS.md#retrieve-context-within-a-token-budgetbm25_capped_outline_floorpathrare_memcap)** | `retrieve-context-within-a-token-budget:bm25_capped_outline_floorpathrare_memcap` | The rare named file floor outline search with the same ranking, floor, named files and outline fill; a corpus with too little labelled history to learn a cap (memory sessions, a new folder) caps each file at its own mean units per file, so one long file no longer fills the whole budget. | [`capped_outline_floorpathrare_memcap.py`](capped_outline_floorpathrare_memcap.py) | selected | none |
| **[Rare Named File Floor Search That Stops at the Largest Score Drop Where No Floor Can Be Learned](SPECS.md#retrieve-context-within-a-token-budgetbm25_capped_outline_floorpathrare_gap)** | `retrieve-context-within-a-token-budget:bm25_capped_outline_floorpathrare_gap` | The rare named file floor outline search with the same ranking, floor, cap, named files and outline fill; a corpus with too little labelled history to learn a silence floor (memory sessions, a new folder) is walked only down to the largest fall in score between neighbouring ranked units, so weak matches no longer fill the budget. | [`capped_outline_floorpathrare_gap.py`](capped_outline_floorpathrare_gap.py) |  | none |
| **[Rare Named File Floor Search That Keeps the Files Above the Largest Drop Between File Scores Where No Floor Can Be Learned](SPECS.md#retrieve-context-within-a-token-budgetbm25_capped_outline_floorpathrare_filegap)** | `retrieve-context-within-a-token-budget:bm25_capped_outline_floorpathrare_filegap` | The rare named file floor outline search with the same ranking, floor, cap, named files and outline fill; a corpus with too little labelled history to learn a silence floor (memory sessions, a new folder) ranks each file by its best unit and walks only the files above the largest fall between neighbouring file scores, so a second session the answer needs is kept with the first. | [`capped_outline_floorpathrare_filegap.py`](capped_outline_floorpathrare_filegap.py) |  | none |
| **[Outline Search with Full Units Only Near the Leading File](SPECS.md#retrieve-context-within-a-token-budgetbm25_capped_outline_floorpathrare_focus)** | `retrieve-context-within-a-token-budget:bm25_capped_outline_floorpathrare_focus` | The rare named file floor outline search whose full units belong to the leading file, the files it imports or is imported by, and the files the request names by a rare path word; every other file the cap would show in full is outlined, so the room goes to naming more files. | [`capped_outline_floorpathrare_focus.py`](capped_outline_floorpathrare_focus.py) |  | none |
| **[Semantic Card Retrieval](SPECS.md#retrieve-context-within-a-token-budgetvector)** | `retrieve-context-within-a-token-budget:vector` | Searches a vector store with the task text and optionally several model-generated queries in parallel, optionally has a model review the hits, applies a raw-similarity confidence floor so an unrelated query returns nothing, resolves card references fresh, and renders survivors in a stable order by card id so prompt caches stay valid. | [`vector_assembler.py`](assemblers/vector_assembler.py) |  | [Write search queries for a task](README.md), [Choose relevant candidates for a task](README.md), [Describe what a task touches](README.md) |
| **[Exact-Content BM25 Arm](SPECS.md#retrieve-context-within-a-token-budgetbm25)** | `retrieve-context-within-a-token-budget:bm25` | Indexes the actual text of files in a corpus with BM25, refreshing only files whose hash changed, and optionally has a model generate several keyword queries that are searched in parallel and merged by best score per path. | [`bm25_store.py`](assemblers/bm25_store.py) |  | [Write keyword queries for a task](README.md) |
| **[Formed Prompt](SPECS.md#write-search-queries-for-a-taskformed_prompt)** | `write-search-queries-for-a-task:formed_prompt` | The prompt is formed from this solution's own row and knowledge by the core, with the data given and the asked slot read in the standard reply. | [`vector_assembler.py`](assemblers/vector_assembler.py) | selected | [Form a prompt from its solution](../../../world/model_plumbing/solution_prompts/README.md) |
| **[Formed Prompt](SPECS.md#write-keyword-queries-for-a-taskformed_prompt)** | `write-keyword-queries-for-a-task:formed_prompt` | The prompt is formed from this solution's own row and knowledge by the core, with the data given and the asked slot read in the standard reply. | [`bm25_store.py`](assemblers/bm25_store.py) | selected | [Form a prompt from its solution](../../../world/model_plumbing/solution_prompts/README.md) |
| **[Formed Prompt](SPECS.md#choose-relevant-candidates-for-a-taskformed_prompt)** | `choose-relevant-candidates-for-a-task:formed_prompt` | The prompt is formed from this solution's own row and knowledge by the core, with the data given and the asked slot read in the standard reply. | [`vector_assembler.py`](assemblers/vector_assembler.py) | selected | [Form a prompt from its solution](../../../world/model_plumbing/solution_prompts/README.md) |
| **[Formed Prompt](SPECS.md#describe-what-a-task-touchesformed_prompt)** | `describe-what-a-task-touches:formed_prompt` | The prompt is formed from this solution's own row and knowledge by the core, with the data given and the asked slot read in the standard reply. | [`vector_assembler.py`](assemblers/vector_assembler.py) | selected | [Form a prompt from its solution](../../../world/model_plumbing/solution_prompts/README.md) |
| **[Formed Prompt](SPECS.md#find-what-records-say-about-a-needformed_prompt)** | `find-what-records-say-about-a-need:formed_prompt` | The prompt is formed from this solution's own row and knowledge by the core, with the data given and the asked slot read in the standard reply. | [`digest_by_need.py`](assemblers/digest_by_need.py) | selected | [Form a prompt from its solution](../../../world/model_plumbing/solution_prompts/README.md) |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-retrieve-context-within-a-token-budget):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use. (leader `bm25_capped_outline_floorpathrare_memcap`, 235 of 395 cases)
- **[Check promises with scripts](SPECS.md#metric-for-write-search-queries-for-a-task):** Give builders and reviewers trustworthy evidence on whether each written promise (a contract, or the proof a task requires) holds in the situations where people rely on it. (leader `formed_prompt`, 30 of 30 cases)

## Where to go next

- Up: [hubofhubs](../../../README.md)
- Intent: [The Subconscious](../README.md)
- Repository: [top README](../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
