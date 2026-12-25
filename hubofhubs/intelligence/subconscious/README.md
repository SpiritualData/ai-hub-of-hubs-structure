# The Subconscious

**Vision statement:** The information a request needs is found and prepared before the Mind asks for it, from the system's own cards, its files and what comes to mind unasked.

Breadcrumb: [Top](../../../esoi/README.md) > [Intelligence](../README.md) > The Subconscious

This sub-intent is an implementation of the solution `prepare-information-for-the-mind` of its parent intent [`intelligence`](../README.md).

**Opportunities:** How cards are built from files, how the right ones are picked for a request and what comes to mind unasked can each be improved on one measure without changing the Mind.

**Description:** Finding and preparing information for the Mind. Recalls the cards the context assembler names for a query, then the cards the store finds by its words, and fills the store from a folder's files through the card builder, and, given a working folder, the files of it to show first and the folders to leave out (Folder View).

**Advantages:** One store, one assembler and one builder serve every consumer; each is measured on its own.

**Disadvantages:** Recall is only as good as the cards the store holds and the assembler's ranking.

**Artifacts:** [hubofhubs/intelligence/subconscious/card_recall.py](card_recall.py)

## How the solutions fit together

This part finds and prepares information before it is asked for. Local File Context makes the files of a working folder usable as context. It builds the cards of the folder through Cards From Files. Group overlapping topic cards decides which of the topic cards it built describe one concept, by one prompt formed from its own record. It chooses which files of the folder a piece of work sees first and which folders are left out through Folder View. Context Retriever picks the cards and file units that bear on the request. Focus Context gathers the notes a person saved about their own named focus, ranks that focus first through the Context Retriever and writes the brief and the one line a session starts with. Find the guide sections that answer a question reads a product's published guide for a person who asks how to use it, and leaves out links that do not open yet. Intuition offers what occurs to the system unasked. Neural Pathways offers, for a request, the steps (context reads and tool calls) that similar earlier requests took when they met their goal, strengthened by repetition and faded by disuse, as a supporting step that cannot fail the answer, so the consumer can run the reads before planning; it runs nothing. Relevant Solutions names the consumer's ESOI solutions a request concerns, with the scopes above each and the solutions relying on each.

## Diagram

Each arrow points to a solution that uses the outputs of the one it comes from, and its label names those outputs.

```mermaid
flowchart LR
    accTitle: How the solutions of The Subconscious connect
    accDescr: 10 solutions and 7 arrows. Each arrow runs from a solution to one that uses what it gives. The list below the diagram says the same in words.
    s0["Retrieve context within a token budget<br/>(retrieve-context-within-a-token-budget)"]
    s1["Write search queries for a task<br/>(write-search-queries-for-a-task)"]
    s2["Write keyword queries for a task<br/>(write-keyword-queries-for-a-task)"]
    s3["Choose relevant candidates for a task<br/>(choose-relevant-candidates-for-a-task)"]
    s4["Describe what a task touches<br/>(describe-what-a-task-touches)"]
    s5["Find an applicable solution<br/>(find-applicable-solution)"]
    s6["Measure solution applicability<br/>(measure-solution-applicability)"]
    s7["Provide local file context<br/>(provide-local-file-context)"]
    s8["Propose cards from files<br/>(propose-cards-from-files)"]
    s9["Choose folder files to show first<br/>(choose-folder-files-to-show-first)"]
    s1 -->|"hits"| s0
    s2 -->|"hits"| s0
    s3 -->|"kept"| s0
    s4 -->|"association"| s0
    s6 --> s5
    s8 -->|"cards, changed_card_ids"| s7
    s9 -->|"picks, left_out, pass_over_counts"| s7
```

The same in words:

- Write search queries for a task gives hits to Retrieve context within a token budget
- Write keyword queries for a task gives hits to Retrieve context within a token budget
- Choose relevant candidates for a task gives kept to Retrieve context within a token budget
- Describe what a task touches gives association to Retrieve context within a token budget
- Measure solution applicability gives its result to Find an applicable solution
- Propose cards from files gives cards, changed card ids to Provide local file context
- Choose folder files to show first gives picks, left out, pass over counts to Provide local file context

## Code view

Each solution as a function call: inputs by position, parameters by name, outputs on the left.

```python
hits = retrieve_context_within_a_token_budget(request, corpus, change_history, token_budget=token_budget, arm_settings=arm_settings)
hits = write_search_queries_for_a_task(task, count, queries)
hits = write_keyword_queries_for_a_task(task, count, queries)
kept = choose_relevant_candidates_for_a_task(task, candidates, relevant)
association = describe_what_a_task_touches(task, region, description)
digest = find_what_records_say_about_a_need(need, background, group, records, most_findings, finding_length, findings, reason)
find_applicable_solution()
measure_solution_applicability()
notes_to_show, brief_text, screen_line = start_from_the_persons_focus(request, notes, focus, scope_tags, note_limit=note_limit, brief_token_budget=brief_token_budget)
reads, screen, outside = find_the_guide_sections_that_answer_a_question(question, pages, address, settings, ask, scope, conversation, ...)
offered_items = surface_useful_information_unasked(request, limit, take_log, offer_limit=offer_limit)
files_to_show, folder_cards = provide_local_file_context(goal, working_folder, character_budget=character_budget)
steps = offer_steps_that_similar_requests_needed(request, request_log, scope_tags, declared_reads, meaning_search, offer_limit=offer_limit, ahead_limit=ahead_limit)
solutions = find_relevant_solutions(request, records_source, limit=limit, depth=depth)
cards, changed_card_ids = propose_cards_from_files(folder_root, files, kept_cards, model_provider=model_provider)
merged_cards = group_overlapping_topic_cards(cards, groups)
picks, left_out, pass_over_counts = choose_folder_files_to_show_first(goal, context, working_folder, file_trail, character_budget=character_budget, scan_cap=scan_cap)
```

## Problems and ideals

**Problems**

- **[Context too broad or missing](SPECS.md#hprob-context-too-broad-or-missing):** A task is shown too much of a codebase, the wrong part of it, or context it never needed, so the model pays for noise or misses the file that matters.
- **[How-to questions are answered without the guide](SPECS.md#hprob-how-to-answered-without-the-guide):** A person asks how to do something in a product and is told it is not there, is given steps the product does not have, or is sent to a page that is not published.
- **[Work starts without the person's own context](focus_context/SPECS.md#hprob-work-starts-without-the-persons-own-context):** A person asks a session about their own practice, hobby or project ("find something interesting about my practice") and the session searches the files for the request's words, so the answer is built from whatever files share the word (a lookalike folder, another business's material) while the notes the person already saved about that focus are never read.
- **[Local files are not yet context](local_file_context/SPECS.md#hprob-local-files-are-not-yet-context):** A piece of work in a local folder has files but no cards for them and no view of which files matter, so it reads too much, reads what is risky, or misses what it needs.
- **[Common steps are rediscovered for each request](neural_pathways/SPECS.md#hprob-common-steps-rediscovered-each-request):** A request the system has served many times, such as what is on tomorrow's schedule, makes the Mind plan the same context reads and tool calls again before anything is gathered, though earlier similar requests already showed which steps served the answer.
- **[Files without cards](local_file_context/cards_from_files/SPECS.md#hprob-files-without-cards):** A consumer whose knowledge lives in files has no cards for it until something writes them, and cards written once go stale as the files change.
- **[Work starts on noise or risky files](local_file_context/folder_view/SPECS.md#hprob-work-starts-on-noise-or-risky-files):** A piece of work in a folder of thousands of files is shown files from dependency, build and cache folders or notes that share a word with the goal, and can be shown files that hold credentials, backups or other people's private data, while the file it needs is missed.

**Ideals**

- **[A how-to answer rests on the published guide](SPECS.md#hideal-a-how-to-answer-rests-on-the-published-guide):** What a person is told about using a product comes from its guide, with links they can open.
- **[The person's own context first](focus_context/SPECS.md#hideal-the-persons-own-context-first):** A session about the person's own focus starts from what they already saved about it, and files are searched only for what that context does not say.
- **[A working folder is ready as context](local_file_context/SPECS.md#hideal-a-working-folder-is-ready-as-context):** A folder of local files is ready to be used as context: its cards are proportionate and current and the work starts on the files it needs.
- **[Proportionate, current cards](local_file_context/SPECS.md#hideal-cards-proportionate-and-current):** A folder's cards cover what is in it, about one card per thing people ask about, and change when the files change.
- **[Common steps are laid down by use](neural_pathways/SPECS.md#hideal-common-steps-are-laid-down-by-use):** The steps that repeatedly served an answer become the quick way for similar requests, and a step that failed, was tried once or is no longer used does not.
- **[The right files in view, nothing risky read](local_file_context/folder_view/SPECS.md#hideal-the-right-files-in-view-nothing-risky-read):** A piece of work starts with the files it needs in view and nothing that is dependency, build output, cache or a secret.

## Solutions

### [Retrieve context within a token budget](context_retriever/README.md) ([`retrieve-context-within-a-token-budget`](context_retriever/SPECS.md#retrieve-context-within-a-token-budget))

**Purpose:** Pick, from a corpus of files, cards or memory, the pieces of text a task needs within a token budget.

**Approach:** Cut the corpus Internal Context returns into units, rank the units for the request and return the best within a token budget, or nothing when the request needs no context; every arm answers the same call and is scored on one balanced number.

**Application question:** What are you trying to find, where should it look, and how much text can be read?

**Out of scope:** Formatting the picked text (the renderer where the picks are used does that) and offering what is not asked for (Intuition does that).

- **Problems:**
  - **[Context too broad or missing](SPECS.md#hprob-context-too-broad-or-missing):** A task is shown too much of a codebase, the wrong part of it, or context it never needed, so the model pays for noise or misses the file that matters.
- **Ideals:**
  - **[The context a task needs, and little else](../SPECS.md#hideal-context-needed-and-little-else):** A task is shown the pieces it needs, in order of need, within a budget, and nothing when it needs nothing.
- **Uses:** [Call a vendor's model](../../world/model_plumbing/vendor_model_caller/README.md), [Write search queries for a task](context_retriever/README.md), [Choose relevant candidates for a task](context_retriever/README.md), [Describe what a task touches](context_retriever/README.md), [Write keyword queries for a task](context_retriever/README.md)
- **Used by:** [Select knowledge for a slot](../../world/model_plumbing/solution_prompts/README.md), [Prepare information for the Mind](../SPECS.md#prepare-information-for-the-mind)
- **Entry call:** `hubofhubs.run("retrieve-context-within-a-token-budget", ...)`
- **Selected implementation:** **[Rare Named File Floor Search with a Mean Units per File Cap Where No Cap Can Be Learned](context_retriever/SPECS.md#retrieve-context-within-a-token-budgetbm25_capped_outline_floorpathrare_memcap):** The rare named file floor outline search with the same ranking, floor, named files and outline fill; a corpus with too little labelled history to learn a cap (memory sessions, a new folder) caps each file at its own mean units per file, so one long file no longer fills the whole budget.
- **Latest result:** Floor Outline Search That Stays Silent in a Corpus with No History (`bm25_capped_outline_floorgeneric`), score 0.70 (233 of 395 cases), 2026-12-01
- **Metric:** **[Measure implementations on real cases](context_retriever/SPECS.md#metric-for-retrieve-context-within-a-token-budget):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.25), (reference-set-check, 0.25), (resource-metering, 0.25), (when-metrics-are-run, 0.25)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[reference-set-check](../../self/integrity/measuring_methods/SPECS.md#reference-set-check)**
    - **[resource-metering](../../self/integrity/measuring_methods/SPECS.md#resource-metering)**
    - **[when-metrics-are-run](../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)**

### [Write search queries for a task](context_retriever/README.md) ([`write-search-queries-for-a-task`](context_retriever/SPECS.md#write-search-queries-for-a-task))

**Purpose:** Turn a task into a few short, different search queries, so a search by meaning reaches context the task's own words would miss.

**Approach:** Give the model the task as data and the number of queries, and have it fill one input: the queries, each short and different from the others.

**Application question:** Which short, diverse search queries would help retrieve the context this task needs?

**Out of scope:** Searching (the vector store does that) and deciding which hits are kept (Choose relevant candidates for a task and the confidence gate do that).

**Inherited:** knowledge from form-a-prompt-from-its-solution

- **Problems:**
  - **[Context too broad or missing](SPECS.md#hprob-context-too-broad-or-missing):** A task is shown too much of a codebase, the wrong part of it, or context it never needed, so the model pays for noise or misses the file that matters.
  - **[Prompts written by hand at each call site](../../world/model_plumbing/SPECS.md#hprob-prompts-written-by-hand):** When each call site writes its own prompt text, the same parts (the question, what each value means, how sure the model is, the reply shape) are written again in each, in different words, and none of them can be rated or improved with the others.
- **Ideals:**
  - **[Every prompt is a solution](../../world/model_plumbing/SPECS.md#hideal-every-prompt-is-a-solution):** A prompt is the application of a solution, so it has the solution's purpose, interface, risks and metric, and nothing about it is written twice.
  - **[The context a task needs, and little else](../SPECS.md#hideal-context-needed-and-little-else):** A task is shown the pieces it needs, in order of need, within a budget, and nothing when it needs nothing.
- **Uses:** [Form a prompt from its solution](../../world/model_plumbing/solution_prompts/README.md)
- **Used by:** [Retrieve context within a token budget](context_retriever/README.md), [Prepare information for the Mind](../SPECS.md#prepare-information-for-the-mind)
- **Entry call:** `hubofhubs.run("write-search-queries-for-a-task", ...)`
- **Selected implementation:** **[Formed Prompt](context_retriever/SPECS.md#write-search-queries-for-a-taskformed_prompt):** The prompt is formed from this solution's own row and knowledge by the core, with the data given and the asked slot read in the standard reply.
- **Latest result:** Formed Prompt (`formed_prompt`), score 1.00 (30 of 30 cases), 2026-12-21
- **Metric:** **[Check promises with scripts](context_retriever/SPECS.md#metric-for-write-search-queries-for-a-task):** Give builders and reviewers trustworthy evidence on whether each written promise (a contract, or the proof a task requires) holds in the situations where people rely on it.
  - **Formula:** [(scripted-check, 0.5), (measurement-harness, 0.5)]
  - **Measured by:**
    - **[scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**

### [Write keyword queries for a task](context_retriever/README.md) ([`write-keyword-queries-for-a-task`](context_retriever/SPECS.md#write-keyword-queries-for-a-task))

**Purpose:** Turn a task into a few keyword or phrase queries, so a full-text search finds the files that hold the exact words the task needs.

**Approach:** Give the model the task as data and the number of queries, and have it fill one input: keyword or phrase queries for a full-text search over source files.

**Application question:** Which keyword or phrase queries would a full-text search over source files need to find the files relevant to this task?

**Out of scope:** Indexing and searching files (the BM25 content store does that).

**Inherited:** knowledge from form-a-prompt-from-its-solution

- **Problems:**
  - **[Context too broad or missing](SPECS.md#hprob-context-too-broad-or-missing):** A task is shown too much of a codebase, the wrong part of it, or context it never needed, so the model pays for noise or misses the file that matters.
  - **[Prompts written by hand at each call site](../../world/model_plumbing/SPECS.md#hprob-prompts-written-by-hand):** When each call site writes its own prompt text, the same parts (the question, what each value means, how sure the model is, the reply shape) are written again in each, in different words, and none of them can be rated or improved with the others.
- **Ideals:**
  - **[Every prompt is a solution](../../world/model_plumbing/SPECS.md#hideal-every-prompt-is-a-solution):** A prompt is the application of a solution, so it has the solution's purpose, interface, risks and metric, and nothing about it is written twice.
  - **[The context a task needs, and little else](../SPECS.md#hideal-context-needed-and-little-else):** A task is shown the pieces it needs, in order of need, within a budget, and nothing when it needs nothing.
- **Uses:** [Form a prompt from its solution](../../world/model_plumbing/solution_prompts/README.md)
- **Used by:** [Retrieve context within a token budget](context_retriever/README.md), [Prepare information for the Mind](../SPECS.md#prepare-information-for-the-mind)
- **Entry call:** `hubofhubs.run("write-keyword-queries-for-a-task", ...)`
- **Selected implementation:** **[Formed Prompt](context_retriever/SPECS.md#write-keyword-queries-for-a-taskformed_prompt):** The prompt is formed from this solution's own row and knowledge by the core, with the data given and the asked slot read in the standard reply.
- **Latest result:** Formed Prompt (`formed_prompt`), score 1.00 (30 of 30 cases), 2026-12-21
- **Metric:** **[Check promises with scripts](context_retriever/SPECS.md#metric-for-write-search-queries-for-a-task):** Give builders and reviewers trustworthy evidence on whether each written promise (a contract, or the proof a task requires) holds in the situations where people rely on it.
  - **Formula:** [(scripted-check, 0.5), (measurement-harness, 0.5)]
  - **Measured by:**
    - **[scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**

### [Choose relevant candidates for a task](context_retriever/README.md) ([`choose-relevant-candidates-for-a-task`](context_retriever/SPECS.md#choose-relevant-candidates-for-a-task))

**Purpose:** Keep only the candidate context items that genuinely bear on a task, so irrelevant hits never reach the context view.

**Approach:** Give the model the task and the numbered candidates as data, and have it fill one input: the numbers of the candidates that are genuinely relevant, or none.

**Application question:** Which of these candidates are genuinely relevant to the task?

**Out of scope:** Finding the candidates (the searches do that) and the similarity floor (the confidence gate does that).

**Inherited:** knowledge from form-a-prompt-from-its-solution

- **Problems:**
  - **[Context too broad or missing](SPECS.md#hprob-context-too-broad-or-missing):** A task is shown too much of a codebase, the wrong part of it, or context it never needed, so the model pays for noise or misses the file that matters.
  - **[Prompts written by hand at each call site](../../world/model_plumbing/SPECS.md#hprob-prompts-written-by-hand):** When each call site writes its own prompt text, the same parts (the question, what each value means, how sure the model is, the reply shape) are written again in each, in different words, and none of them can be rated or improved with the others.
- **Ideals:**
  - **[Every prompt is a solution](../../world/model_plumbing/SPECS.md#hideal-every-prompt-is-a-solution):** A prompt is the application of a solution, so it has the solution's purpose, interface, risks and metric, and nothing about it is written twice.
  - **[The context a task needs, and little else](../SPECS.md#hideal-context-needed-and-little-else):** A task is shown the pieces it needs, in order of need, within a budget, and nothing when it needs nothing.
- **Uses:** [Form a prompt from its solution](../../world/model_plumbing/solution_prompts/README.md)
- **Used by:** [Retrieve context within a token budget](context_retriever/README.md), [Prepare information for the Mind](../SPECS.md#prepare-information-for-the-mind)
- **Entry call:** `hubofhubs.run("choose-relevant-candidates-for-a-task", ...)`
- **Selected implementation:** **[Formed Prompt](context_retriever/SPECS.md#choose-relevant-candidates-for-a-taskformed_prompt):** The prompt is formed from this solution's own row and knowledge by the core, with the data given and the asked slot read in the standard reply.
- **Latest result:** Formed Prompt (`formed_prompt`), score 1.00 (30 of 30 cases), 2026-12-21
- **Metric:** **[Check promises with scripts](context_retriever/SPECS.md#metric-for-write-search-queries-for-a-task):** Give builders and reviewers trustworthy evidence on whether each written promise (a contract, or the proof a task requires) holds in the situations where people rely on it.
  - **Formula:** [(scripted-check, 0.5), (measurement-harness, 0.5)]
  - **Measured by:**
    - **[scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**

### [Describe what a task touches](context_retriever/README.md) ([`describe-what-a-task-touches`](context_retriever/SPECS.md#describe-what-a-task-touches))

**Purpose:** Write one short sentence saying what a finished task did and which region it touched, so the association recorded for it is found by meaning later.

**Approach:** Give the model the task and the region it touched (files and symbols) as data, and have it fill one input: one short sentence.

**Application question:** What does this task do, and which region does it touch?

**Out of scope:** Recording the association (the vector assembler's record does that).

**Inherited:** knowledge from form-a-prompt-from-its-solution

- **Problems:**
  - **[Context too broad or missing](SPECS.md#hprob-context-too-broad-or-missing):** A task is shown too much of a codebase, the wrong part of it, or context it never needed, so the model pays for noise or misses the file that matters.
  - **[Prompts written by hand at each call site](../../world/model_plumbing/SPECS.md#hprob-prompts-written-by-hand):** When each call site writes its own prompt text, the same parts (the question, what each value means, how sure the model is, the reply shape) are written again in each, in different words, and none of them can be rated or improved with the others.
- **Ideals:**
  - **[Every prompt is a solution](../../world/model_plumbing/SPECS.md#hideal-every-prompt-is-a-solution):** A prompt is the application of a solution, so it has the solution's purpose, interface, risks and metric, and nothing about it is written twice.
  - **[The context a task needs, and little else](../SPECS.md#hideal-context-needed-and-little-else):** A task is shown the pieces it needs, in order of need, within a budget, and nothing when it needs nothing.
- **Uses:** [Form a prompt from its solution](../../world/model_plumbing/solution_prompts/README.md)
- **Used by:** [Retrieve context within a token budget](context_retriever/README.md), [Prepare information for the Mind](../SPECS.md#prepare-information-for-the-mind)
- **Entry call:** `hubofhubs.run("describe-what-a-task-touches", ...)`
- **Selected implementation:** **[Formed Prompt](context_retriever/SPECS.md#describe-what-a-task-touchesformed_prompt):** The prompt is formed from this solution's own row and knowledge by the core, with the data given and the asked slot read in the standard reply.
- **Latest result:** Formed Prompt (`formed_prompt`), score 1.00 (30 of 30 cases), 2026-12-21
- **Metric:** **[Check promises with scripts](context_retriever/SPECS.md#metric-for-write-search-queries-for-a-task):** Give builders and reviewers trustworthy evidence on whether each written promise (a contract, or the proof a task requires) holds in the situations where people rely on it.
  - **Formula:** [(scripted-check, 0.5), (measurement-harness, 0.5)]
  - **Measured by:**
    - **[scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**

### [Find what records say about a need](context_retriever/README.md) ([`find-what-records-say-about-a-need`](context_retriever/SPECS.md#find-what-records-say-about-a-need))

**Purpose:** Read one group of a person's records for one need and report only what bears on it, with the record ids each finding rests on, so a large body reaches a prompt as a few cited lines.

**Approach:** Give the model one need, the background it is asked in and one group of a person's records under their source ids as data, and have it fill the findings that bear on the need, each citing the ids it rests on.

**Application question:** What in this group of records bears on the need?

**Out of scope:** Cutting the records into windows, caching digests and merging the findings of groups (Digest by need does that in code).

**Inherited:** knowledge from form-a-prompt-from-its-solution

- **Problems:**
  - **[Context too broad or missing](SPECS.md#hprob-context-too-broad-or-missing):** A task is shown too much of a codebase, the wrong part of it, or context it never needed, so the model pays for noise or misses the file that matters.
  - **[Prompts written by hand at each call site](../../world/model_plumbing/SPECS.md#hprob-prompts-written-by-hand):** When each call site writes its own prompt text, the same parts (the question, what each value means, how sure the model is, the reply shape) are written again in each, in different words, and none of them can be rated or improved with the others.
- **Ideals:**
  - **[Every prompt is a solution](../../world/model_plumbing/SPECS.md#hideal-every-prompt-is-a-solution):** A prompt is the application of a solution, so it has the solution's purpose, interface, risks and metric, and nothing about it is written twice.
  - **[The context a task needs, and little else](../SPECS.md#hideal-context-needed-and-little-else):** A task is shown the pieces it needs, in order of need, within a budget, and nothing when it needs nothing.
- **Uses:** [Form a prompt from its solution](../../world/model_plumbing/solution_prompts/README.md)
- **Used by:** [Prepare information for the Mind](../SPECS.md#prepare-information-for-the-mind)
- **Entry call:** `hubofhubs.run("find-what-records-say-about-a-need", ...)`
- **Selected implementation:** **[Formed Prompt](context_retriever/SPECS.md#find-what-records-say-about-a-needformed_prompt):** The prompt is formed from this solution's own row and knowledge by the core, with the data given and the asked slot read in the standard reply.
- **Latest result:** Formed Prompt (`formed_prompt`), score 1.00 (30 of 30 cases), 2026-12-21
- **Metric:** **[Check promises with scripts](context_retriever/SPECS.md#metric-for-write-search-queries-for-a-task):** Give builders and reviewers trustworthy evidence on whether each written promise (a contract, or the proof a task requires) holds in the situations where people rely on it.
  - **Formula:** [(scripted-check, 0.5), (measurement-harness, 0.5)]
  - **Measured by:**
    - **[scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**

### [Find an applicable solution](find_applicable_solution/README.md) ([`find-applicable-solution`](find_applicable_solution/SPECS.md#find-applicable-solution))

- **Uses:** [Measure solution applicability](find_applicable_solution/README.md)
- **Used by:** [Prepare information for the Mind](../SPECS.md#prepare-information-for-the-mind)
- **Entry call:** No entry declared
- **Selected implementation:** None selected
- **Latest result:** not measured yet
- **Metric:** **[Measure solution applicability](find_applicable_solution/SPECS.md#metric-for-find-an-applicable-solution):** Tell those about to create something whether an existing solution could already do the job.
  - **Formula:** [(measure-solution-applicability, 1)]
  - **Measured by:**
    - **[Measure solution applicability](find_applicable_solution/README.md)**
      - **Parameters:** Judges: two independent judges label every candidate any finder returned. Jobs: 30 solution purposes of ESOI, this hub and quest-ai-runner, plus function docstrings, each searched as if new against only what existed before it. Rank weights: D4 of the Weighing assumptions applied down the ranks.

### [Measure solution applicability](find_applicable_solution/README.md) ([`measure-solution-applicability`](find_applicable_solution/SPECS.md#measure-solution-applicability))

- **Used by:** [Find an applicable solution](find_applicable_solution/README.md), [Prepare information for the Mind](../SPECS.md#prepare-information-for-the-mind)
- **Entry call:** No entry declared
- **Selected implementation:** **[Model Judge of Applicability](find_applicable_solution/SPECS.md#measure-solution-applicabilitymodel_judge):** A model of the hub's fast tier reads the job (the purpose, and the approach, problems and ideals when given) and each candidate with its purpose, approach, parameters and the problems and ideals connected to it in the intent that created it, and gives each a likelihood on five equally spaced levels, a one-sentence reason and the parameters of the candidate, by name, with the values that would fit the job. With more than one judge, each reads the candidates in its own order and sees no other judge's answer, and the judges are compared by Second reading. A reply that is not the JSON asked for, a level that is not one of the five, or a parameter the candidate does not have is not accepted. The judgement is made through the library's Apply philosophy, inside the interpretive framework the call carries (the caller's, else the project's, else the author's), and the assumptions the judge applied are recorded with its result.
- **Latest result:** not measured yet

### [Start from the person's focus](focus_context/README.md) ([`start-from-the-persons-focus`](focus_context/SPECS.md#start-from-the-persons-focus))

**Purpose:** Start a session from what the person already knows about their own focus, so "my practice" is answered from it first and files are searched only for the rest.

**Approach:** Read the sources the person configured (a folder of saved cards, a folder of text files, a program's output or a consumer's provider function) into notes, rank the notes at home in the named focus first through the Context Retriever's focus_first arm (soft affinity, ranking only, the scope fence kept), always offer the focus's short overview, add the few best notes to the brief with the rule to use them before searching, and name them in one line on screen. Relevance is decided by a fast-tier judge, never by a word count: the ranking (words, affinity, recency) only orders the candidates, the judge reviews them top down in pages and stops at the first page with nothing relevant, and a judge that cannot answer adds nothing.

**Application question:** What are you focused on, and what notes of yours may be read for it?

**Out of scope:** Ranking pieces of text for an answer within a token budget (Context Retriever does that), building cards from files (Cards From Files), choosing the files of a working folder to show (Folder View), what a consumer's data model calls a focus (the consumer maps it onto the focus tag).

- **Problems:**
  - **[Work starts without the person's own context](focus_context/SPECS.md#hprob-work-starts-without-the-persons-own-context):** A person asks a session about their own practice, hobby or project ("find something interesting about my practice") and the session searches the files for the request's words, so the answer is built from whatever files share the word (a lookalike folder, another business's material) while the notes the person already saved about that focus are never read.
- **Ideals:**
  - **[The person's own context first](focus_context/SPECS.md#hideal-the-persons-own-context-first):** A session about the person's own focus starts from what they already saved about it, and files are searched only for what that context does not say.
- **Used by:** [Prepare information for the Mind](../SPECS.md#prepare-information-for-the-mind)
- **Entry call:** `hubofhubs.run("start-from-the-persons-focus", ...)`
- **Selected implementation:** **[Candidates Ranked by Words, Relevance Judged by the Fast Tier](focus_context/SPECS.md#start-from-the-persons-focusllm_judged_focus_context):** The configured focus first, made generous (no word-count floor: every note that matches at all, the focus's notes first, then the overview and the newest), only proposes candidates. A fast-tier model judges them top down in pages of five: two independent views (does the answer need it, is the request about it) run in parallel and a note is kept only when both name it; the next page is reviewed only while the page just reviewed held a relevant note, so a request nothing bears on costs one page. Only judged notes reach the brief; with no model, an error or a timeout nothing is added and the failure is logged.
- **Latest result:** Nothing Gathered (`no_context`), 38% (24 of 64 cases), 2026-11-13
- **Metric:** **[Measure implementations on real cases](focus_context/SPECS.md#metric-for-start-from-the-persons-focus):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.25), (reference-set-check, 0.25), (resource-metering, 0.25), (when-metrics-are-run, 0.25)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[reference-set-check](../../self/integrity/measuring_methods/SPECS.md#reference-set-check)**
    - **[resource-metering](../../self/integrity/measuring_methods/SPECS.md#resource-metering)**
    - **[when-metrics-are-run](../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)**

### [Find the guide sections that answer a question](guide_search/README.md) ([`find-the-guide-sections-that-answer-a-question`](guide_search/SPECS.md#find-the-guide-sections-that-answer-a-question))

**Purpose:** Put in front of an assistant the sections of a product's published guide that answer a person's question, with only links the person can open.

**Approach:** Cut the guide at its headings, let code read it before the reply is planned, rank by the question's words and let a model choose from the shortlist by meaning, and give each section its public address only when the page opens.

**Application question:** Which sections of the product's guide answer what the person asked?

**Out of scope:** Writing the reply, publishing the guide and checking the links in a written reply (the link check of response quality does that). Picking from files, cards or memory (Retrieve context within a token budget does that).

- **Problems:**
  - **[How-to questions are answered without the guide](SPECS.md#hprob-how-to-answered-without-the-guide):** A person asks how to do something in a product and is told it is not there, is given steps the product does not have, or is sent to a page that is not published.
- **Ideals:**
  - **[A how-to answer rests on the published guide](SPECS.md#hideal-a-how-to-answer-rests-on-the-published-guide):** What a person is told about using a product comes from its guide, with links they can open.
- **Used by:** [Prepare information for the Mind](../SPECS.md#prepare-information-for-the-mind)
- **Entry call:** `hubofhubs.run("find-the-guide-sections-that-answer-a-question", ...)`
- **Selected implementation:** **[A Word Shortlist and a Model's Choice](guide_search/SPECS.md#find-the-guide-sections-that-answer-a-questionshortlist_model_choice):** The best sections by words and the opening of every how-to page are offered one line each, and one small model call chooses by meaning and says whether the message is outside the scope.
- **Latest result:** The Words Alone (`words_alone`), score 0.68 (12 of 22 cases), 2026-12-24
- **Metric:** **[Measure implementations on real cases](guide_search/SPECS.md#metric-for-find-the-guide-sections-that-answer-a-question):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.3333), (labelled-answer-check, 0.3333), (resource-metering, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[labelled-answer-check](../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)**
    - **[resource-metering](../../self/integrity/measuring_methods/SPECS.md#resource-metering)**

### [Surface useful information unasked](intuition/README.md) ([`surface-useful-information-unasked`](intuition/SPECS.md#surface-useful-information-unasked))

**Purpose:** Let useful information surface unasked.

**Approach:** Offer the closest items to a request, within a budget, and let the Mind take or ignore them.

**Application question:** What are you working on, and how many suggestions do you want unasked?

**Out of scope:** Answering a query (the Context Retriever does that).

- **Problems:**
  - **[Too much or too little context](../../SPECS.md#hprob-one-request-answered-from-too-much-or-too-little):** A request is often answered from whatever context is at hand (the recent chat, a fixed set of files), so the AI sees too much to use well or too little to answer.
  - **[Context too broad or missing](SPECS.md#hprob-context-too-broad-or-missing):** A task is shown too much of a codebase, the wrong part of it, or context it never needed, so the model pays for noise or misses the file that matters.
- **Ideals:**
  - **[The context a task needs, and little else](../SPECS.md#hideal-context-needed-and-little-else):** A task is shown the pieces it needs, in order of need, within a budget, and nothing when it needs nothing.
- **Uses:** [Give the AI a system's internal context](../../body/internal_context/README.md)
- **Used by:** [Prepare information for the Mind](../SPECS.md#prepare-information-for-the-mind)
- **Entry call:** `hubofhubs.run("surface-useful-information-unasked", {'request': 'what is the latest Rust version?'})`
- **Selected implementation:** **[What Was Taken for Similar Requests](intuition/SPECS.md#surface-useful-information-unaskedco_taken):** Nearest items by wording, plus the items the Mind took for similar earlier requests, each take fading with a 14-day half-life.
- **Latest result:** What Was Taken for Similar Requests (`co_taken`), 100% (20 of 20 cases), 2026-11-05
- **Metric:** **[Measure implementations on real cases](intuition/SPECS.md#metric-for-surface-useful-information-unasked):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.25), (reference-set-check, 0.25), (when-metrics-are-run, 0.25), (resource-metering, 0.25)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[reference-set-check](../../self/integrity/measuring_methods/SPECS.md#reference-set-check)**
    - **[when-metrics-are-run](../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)**
    - **[resource-metering](../../self/integrity/measuring_methods/SPECS.md#resource-metering)**

### [Provide local file context](local_file_context/README.md) ([`provide-local-file-context`](local_file_context/SPECS.md#provide-local-file-context))

**Purpose:** Make the files a piece of work sits in available as context, as cards and as the files to show first, without reading what is risky or useless.

**Approach:** Treat a folder of files as one source with two needs: group its files into cards for recall, and choose which files and folders the work sees first, each measured on its own.

**Application question:** What work are you doing, and where do its files sit?

**Out of scope:** Ranking text for an answer within a token budget from a corpus already read (Context Retriever), keeping cards (Card Store) and reading or writing files in general (Read Files and File Editing).

- **Problems:**
  - **[Local files are not yet context](local_file_context/SPECS.md#hprob-local-files-are-not-yet-context):** A piece of work in a local folder has files but no cards for them and no view of which files matter, so it reads too much, reads what is risky, or misses what it needs.
- **Ideals:**
  - **[A working folder is ready as context](local_file_context/SPECS.md#hideal-a-working-folder-is-ready-as-context):** A folder of local files is ready to be used as context: its cards are proportionate and current and the work starts on the files it needs.
- **Uses:** [Propose cards from files](local_file_context/cards_from_files/README.md), [Choose folder files to show first](local_file_context/folder_view/README.md)
- **Used by:** [Prepare information for the Mind](../SPECS.md#prepare-information-for-the-mind)
- **Entry call:** `hubofhubs.run("provide-local-file-context", ...)`
- **Selected implementation:** **[Folder View and Card Builder, Called as They are Selected](local_file_context/SPECS.md#provide-local-file-contextcomposition):** Prepares a working folder by calling the selected Folder View for the files to show first and the folders left out, and hands card building to the selected Cards From Files.
- **Latest result:** not measured yet
- **Metric:** **[Measure implementations on real cases](local_file_context/SPECS.md#metric-for-provide-local-file-context):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.5), (reference-set-check, 0.5)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[reference-set-check](../../self/integrity/measuring_methods/SPECS.md#reference-set-check)**

### [Offer steps that similar requests needed](neural_pathways/README.md) ([`offer-steps-that-similar-requests-needed`](neural_pathways/SPECS.md#offer-steps-that-similar-requests-needed))

**Purpose:** Make common context gathering and tool calls faster and more reliable by offering the steps requests like this one needed when they succeeded.

**Approach:** Learn from a log of earlier requests which steps repeatedly served an answer, find the earlier requests and declared reads nearest a new request in meaning, offer their steps, and say which may run ahead because they change nothing.

**Application question:** Where is the record of what earlier requests needed, and what can your system read without changing anything?

**Out of scope:** Running the steps (the consumer runs reads through its own read executor, and a mutating tool call is never run by this part, only offered), storing the log (the consumer passes it in), offering items such as cards (Intuition does that), answering a query with cards and file units (Context Retriever does that), declaring operations (Muscle Memory does that) and deciding whether to use a step (the Mind does that). Justification against each sibling: Intuition offers items for a request, this part offers steps to take; Context Retriever answers a query with cards and file units, this part says which reads and tool calls were usually made; Focus Context picks the notes of a named focus, this part has no focus; Local File Context makes the files of a working folder usable, this part reads no file; Relevant Solutions names the solutions a request concerns, this part names steps. Outside the Subconscious, Learning is the hub's own research upkeep, and Muscle Memory declares operations where this part learns them.

- **Problems:**
  - **[Common steps are rediscovered for each request](neural_pathways/SPECS.md#hprob-common-steps-rediscovered-each-request):** A request the system has served many times, such as what is on tomorrow's schedule, makes the Mind plan the same context reads and tool calls again before anything is gathered, though earlier similar requests already showed which steps served the answer.
- **Ideals:**
  - **[Common steps are laid down by use](neural_pathways/SPECS.md#hideal-common-steps-are-laid-down-by-use):** The steps that repeatedly served an answer become the quick way for similar requests, and a step that failed, was tried once or is no longer used does not.
- **Used by:** [Select knowledge for a slot](../../world/model_plumbing/solution_prompts/README.md), [Prepare information for the Mind](../SPECS.md#prepare-information-for-the-mind)
- **Entry call:** `hubofhubs.run("offer-steps-that-similar-requests-needed", {'request': 'what is on my schedule tomorrow?'})`
- **Selected implementation:** **[Paths Matched by Meaning](neural_pathways/SPECS.md#offer-steps-that-similar-requests-neededmatched_paths):** Earlier requests that met their goal are labeled examples whose labels are the steps they took, and a system's declared reads are labeled by their own example requests; a search by meaning the system supplies finds the nearest of both, and the strengthening, fading, minimum support and scope rules then decide what is offered.
- **Latest result:** No Pathway (`no_pathway`), score 0.59 (20 of 48 cases), 2026-12-14
- **Metric:** **[Measure implementations on real cases](neural_pathways/SPECS.md#metric-for-offer-steps-that-similar-requests-needed):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.25), (reference-set-check, 0.25), (when-metrics-are-run, 0.25), (resource-metering, 0.25)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[reference-set-check](../../self/integrity/measuring_methods/SPECS.md#reference-set-check)**
    - **[when-metrics-are-run](../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)**
    - **[resource-metering](../../self/integrity/measuring_methods/SPECS.md#resource-metering)**

### [Find relevant solutions](relevant_solutions/README.md) ([`find-relevant-solutions`](relevant_solutions/SPECS.md#find-relevant-solutions))

**Purpose:** Find, for any request, every solution of the consumer's records that deserves its own consideration, so none is skipped.

**Approach:** Rank the records the request matches in the records' own specification index, carry each match to the solution it belongs to or links to, and add each solution's chain of parents and its dependents.

**Application question:** What are you asking about, and where are your specification records?

**Out of scope:** Forming each solution's prompt and picking its knowledge (the Subconscious composition does that with Cards From Files and Context Retriever), judging the request against a solution (Solution Passes does that) and ranking cards for an answer (Context Retriever does that).

- **Problems:**
  - **[Context too broad or missing](SPECS.md#hprob-context-too-broad-or-missing):** A task is shown too much of a codebase, the wrong part of it, or context it never needed, so the model pays for noise or misses the file that matters.
  - **[Solution skipped or judged broadly](../critical_thinking/SPECS.md#hprob-solution-skipped-or-judged-broadly):** Work that touches several solutions is judged in one broad pass from general knowledge, or a relevant solution, a scope above it or a solution relying on it is never considered at all.
- **Ideals:**
  - **[Each solution considered on its own records](../critical_thinking/SPECS.md#hideal-each-solution-considered-on-its-own-records):** Every relevant solution, every scope above it that the change affects and every solution relying on it gets its own consideration, reading its own records first.
- **Uses:** [Send model calls through one path](../../world/SPECS.md#send-model-calls-through-one-path)
- **Used by:** [Prepare information for the Mind](../SPECS.md#prepare-information-for-the-mind)
- **Entry call:** `hubofhubs.run("find-relevant-solutions", ...)`
- **Selected implementation:** **[Records Index](relevant_solutions/SPECS.md#find-relevant-solutionsrecords_index):** The esoi library's classifier over the consumer's specification index (lexical hits plus the records each hit links to), each solution with its chain of parents and its dependents from the records' own edges.
- **Latest result:** Records Index (`records_index`), score 0.77 (49 of 62 cases), 2026-11-08
- **Metric:** **[Measure implementations on real cases](relevant_solutions/SPECS.md#metric-for-find-relevant-solutions):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.25), (reference-set-check, 0.25), (resource-metering, 0.25), (when-metrics-are-run, 0.25)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[reference-set-check](../../self/integrity/measuring_methods/SPECS.md#reference-set-check)**
    - **[resource-metering](../../self/integrity/measuring_methods/SPECS.md#resource-metering)**
    - **[when-metrics-are-run](../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)**

### [Propose cards from files](local_file_context/cards_from_files/README.md) ([`propose-cards-from-files`](local_file_context/cards_from_files/SPECS.md#propose-cards-from-files))

**Purpose:** Propose the cards a folder of files needs, in the card store record shape, for the Subconscious to keep and recall.

**Approach:** Group the files that belong together, describe each group, and report which cards an edit has made stale.

**Application question:** What folder do you want turned into cards, and what files in it should be read?

**Out of scope:** Keeping the cards (Card Store does that) and reading or writing files in general (Read Files and File Editing do that).

- **Problems:**
  - **[Files without cards](local_file_context/cards_from_files/SPECS.md#hprob-files-without-cards):** A consumer whose knowledge lives in files has no cards for it until something writes them, and cards written once go stale as the files change.
- **Ideals:**
  - **[Proportionate, current cards](local_file_context/SPECS.md#hideal-cards-proportionate-and-current):** A folder's cards cover what is in it, about one card per thing people ask about, and change when the files change.
- **Uses:** [Call a vendor's model](../../world/model_plumbing/vendor_model_caller/README.md)
- **Used by:** [Provide local file context](local_file_context/README.md), [Prepare information for the Mind](../SPECS.md#prepare-information-for-the-mind)
- **Entry call:** `hubofhubs.run("propose-cards-from-files", {'root': '.', 'files': [], 'existing': {}})`
- **Selected implementation:** **[Import Graph Topic Cards](local_file_context/cards_from_files/SPECS.md#propose-cards-from-filesimport_graph_topic_cards):** Topic cards from the import graph: files that import each other are one card (at most ``cap`` files, a file in one card), the most connected pairs first; files that import nothing in the corpus get folder cards when ``backfill`` is true.
- **Latest result:** One Card per File (`per_file_symbols`), score 0.30 (0 of 252 cases), 2026-11-04
- **Metric:** **[Measure implementations on real cases](local_file_context/cards_from_files/SPECS.md#metric-for-propose-cards-from-files):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.25), (reference-set-check, 0.25), (resource-metering, 0.25), (when-metrics-are-run, 0.25)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[reference-set-check](../../self/integrity/measuring_methods/SPECS.md#reference-set-check)**
    - **[resource-metering](../../self/integrity/measuring_methods/SPECS.md#resource-metering)**
    - **[when-metrics-are-run](../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)**

### [Group overlapping topic cards](local_file_context/cards_from_files/README.md) ([`group-overlapping-topic-cards`](local_file_context/cards_from_files/SPECS.md#group-overlapping-topic-cards))

**Purpose:** Decide which topic cards of a candidate cluster describe one concept, so they can be merged into one card.

**Approach:** Give the model the numbered cards of one candidate cluster as data and have it fill one input: the groups of card numbers that describe the same concept, each card in exactly one group.

**Application question:** Which of these topic cards describe the same concept?

**Out of scope:** Finding the candidate clusters (keyword overlap does that) and merging the cards of a group (the merge helper does that).

**Inherited:** knowledge from form-a-prompt-from-its-solution

- **Problems:**
  - **[Files without cards](local_file_context/cards_from_files/SPECS.md#hprob-files-without-cards):** A consumer whose knowledge lives in files has no cards for it until something writes them, and cards written once go stale as the files change.
  - **[Prompts written by hand at each call site](../../world/model_plumbing/SPECS.md#hprob-prompts-written-by-hand):** When each call site writes its own prompt text, the same parts (the question, what each value means, how sure the model is, the reply shape) are written again in each, in different words, and none of them can be rated or improved with the others.
- **Ideals:**
  - **[Every prompt is a solution](../../world/model_plumbing/SPECS.md#hideal-every-prompt-is-a-solution):** A prompt is the application of a solution, so it has the solution's purpose, interface, risks and metric, and nothing about it is written twice.
- **Uses:** [Form a prompt from its solution](../../world/model_plumbing/solution_prompts/README.md)
- **Used by:** [Prepare information for the Mind](../SPECS.md#prepare-information-for-the-mind)
- **Entry call:** `hubofhubs.run("group-overlapping-topic-cards", {'cards': 'Card 1: a'})`
- **Selected implementation:** **[Formed Prompt](local_file_context/cards_from_files/SPECS.md#group-overlapping-topic-cardsformed_prompt):** The prompt is formed from this solution's own row by the core, with the numbered cards given and the groups asked.
- **Latest result:** Formed Prompt (`formed_prompt`), score 1.00 (7 of 7 cases), 2026-12-21
- **Metric:** **[Check promises with scripts](local_file_context/cards_from_files/SPECS.md#metric-for-group-overlapping-topic-cards):** Give builders and reviewers trustworthy evidence on whether each written promise (a contract, or the proof a task requires) holds in the situations where people rely on it.
  - **Formula:** [(scripted-check, 0.5), (measurement-harness, 0.5)]
  - **Measured by:**
    - **[scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**

### [Choose folder files to show first](local_file_context/folder_view/README.md) ([`choose-folder-files-to-show-first`](local_file_context/folder_view/SPECS.md#choose-folder-files-to-show-first))

**Purpose:** Choose the files of a working folder a piece of work should be shown first, and never read what is risky or unlikely to help, for any programming language and tool.

**Approach:** Judge each folder by evidence and a table of markers, leave out what is dependency, build, cache, generated, binary or risky and say why, then rank the rest by what the work itself points at; every arm answers the same call and is scored on one number.

**Application question:** What are you trying to find out in your working folder, and how many characters of it may be shown first?

**Out of scope:** Ranking pieces of text for an answer within a token budget from a corpus already read (Context Retriever does that), building cards from the files (Cards From Files does that), offering what was not asked for (Intuition does that), naming the consumer's ESOI solutions a request concerns (Relevant Solutions does that), and reading or editing the files (Read Files and File Editing do that).

- **Problems:**
  - **[Work starts on noise or risky files](local_file_context/folder_view/SPECS.md#hprob-work-starts-on-noise-or-risky-files):** A piece of work in a folder of thousands of files is shown files from dependency, build and cache folders or notes that share a word with the goal, and can be shown files that hold credentials, backups or other people's private data, while the file it needs is missed.
- **Ideals:**
  - **[The right files in view, nothing risky read](local_file_context/folder_view/SPECS.md#hideal-the-right-files-in-view-nothing-risky-read):** A piece of work starts with the files it needs in view and nothing that is dependency, build output, cache or a secret.
- **Used by:** [Provide local file context](local_file_context/README.md), [Prepare information for the Mind](../SPECS.md#prepare-information-for-the-mind)
- **Entry call:** `hubofhubs.run("choose-folder-files-to-show-first", ...)`
- **Selected implementation:** **[Folders Judged by Evidence, Files Ranked by What the Work Points at](local_file_context/folder_view/SPECS.md#choose-folder-files-to-show-firstevidence_ranked):** Judges each folder by a table of markers and rules (a project file beside it, a marker inside it, what its files are, the project's own .gitignore) and leaves out dependency, build, cache, generated and risky places with the reason; ranks the rest by rare goal words in the path, headings and opening, the work's own ids and quoted strings, links from a named file, the trail of earlier runs and the newest of a numbered series.
- **Latest result:** Folders Judged by Evidence, Files Ranked by What the Work Points at (`evidence_ranked`), score 0.98 (39 of 41 cases), 2026-11-10
- **Metric:** **[Measure implementations on real cases](local_file_context/folder_view/SPECS.md#metric-for-choose-folder-files-to-show-first):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.25), (reference-set-check, 0.25), (resource-metering, 0.25), (when-metrics-are-run, 0.25)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[reference-set-check](../../self/integrity/measuring_methods/SPECS.md#reference-set-check)**
    - **[resource-metering](../../self/integrity/measuring_methods/SPECS.md#resource-metering)**
    - **[when-metrics-are-run](../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)**

## One level below

This intent is implemented by the sub-intents and solutions below it; each shows whether it goes deeper.

- **[Retrieve context within a token budget](context_retriever/README.md)** (solution with implementations): Pick, from a corpus of files, cards or memory, the pieces of text a task needs within a token budget.
- **[Write search queries for a task](context_retriever/README.md)** (solution with implementations): Turn a task into a few short, different search queries, so a search by meaning reaches context the task's own words would miss.
- **[Write keyword queries for a task](context_retriever/README.md)** (solution with implementations): Turn a task into a few keyword or phrase queries, so a full-text search finds the files that hold the exact words the task needs.
- **[Choose relevant candidates for a task](context_retriever/README.md)** (solution with implementations): Keep only the candidate context items that genuinely bear on a task, so irrelevant hits never reach the context view.
- **[Describe what a task touches](context_retriever/README.md)** (solution with implementations): Write one short sentence saying what a finished task did and which region it touched, so the association recorded for it is found by meaning later.
- **[Find what records say about a need](context_retriever/README.md)** (solution with implementations): Read one group of a person's records for one need and report only what bears on it, with the record ids each finding rests on, so a large body reaches a prompt as a few cited lines.
- **[Find an applicable solution](find_applicable_solution/README.md)** (solution with implementations)
- **[Measure solution applicability](find_applicable_solution/README.md)** (solution with implementations)
- **[Start from the person's focus](focus_context/README.md)** (solution with implementations): Start a session from what the person already knows about their own focus, so "my practice" is answered from it first and files are searched only for the rest.
- **[Find the guide sections that answer a question](guide_search/README.md)** (solution with implementations): Put in front of an assistant the sections of a product's published guide that answer a person's question, with only links the person can open.
- **[Surface useful information unasked](intuition/README.md)** (solution with implementations): Let useful information surface unasked.
- **[Provide local file context](local_file_context/README.md)** (solution with implementations and parts below it): Make the files a piece of work sits in available as context, as cards and as the files to show first, without reading what is risky or useless.
- **[Offer steps that similar requests needed](neural_pathways/README.md)** (solution with implementations): Make common context gathering and tool calls faster and more reliable by offering the steps requests like this one needed when they succeeded.
- **[Find relevant solutions](relevant_solutions/README.md)** (solution with implementations): Find, for any request, every solution of the consumer's records that deserves its own consideration, so none is skipped.

## Solutions from a library

- [Find an applicable solution](../../../../evolvable-structure/implementations/python/esoi/understanding/README.md) (`find-applicable-solution`): A metric is a solution, so the same search by purpose finds measuring solutions, foundational measures first. Adopted from the library `esoi`.
- [Measure solution applicability](../../../../evolvable-structure/implementations/python/esoi/optimization/provide_measuring_solutions/measuring/README.md) (`measure-solution-applicability`): The job is described mainly by a purpose, from the drafted fields of a new solution or from any job an implementer faces, such as a function to write, since every implementation is an intent even before it's specified as one. Adopted from the library `esoi`.

## Specification files

- Specifications beside the code: [hubofhubs/intelligence/subconscious/context_retriever](context_retriever/README.md), [hubofhubs/intelligence/subconscious/find_applicable_solution](find_applicable_solution/README.md), [hubofhubs/intelligence/subconscious/focus_context](focus_context/README.md), [hubofhubs/intelligence/subconscious/guide_search](guide_search/README.md), [hubofhubs/intelligence/subconscious/intuition](intuition/README.md), [hubofhubs/intelligence/subconscious/local_file_context](local_file_context/README.md), [hubofhubs/intelligence/subconscious/neural_pathways](neural_pathways/README.md), [hubofhubs/intelligence/subconscious/relevant_solutions](relevant_solutions/README.md), [hubofhubs/intelligence/subconscious/local_file_context/cards_from_files](local_file_context/cards_from_files/README.md), [hubofhubs/intelligence/subconscious/local_file_context/folder_view](local_file_context/folder_view/README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)
- Specifications: [intent.csv](intent.csv), [problems.csv](problems.csv), [ideals.csv](ideals.csv)
- This intent's solutions, problems and ideals are kept in the folders beside the code listed above; `esoi specs where ID` names the file of any specification
- Diagram page: [diagram.md](diagram.md)

*Generated from the CSV files beside this page by `esoi readmes`. Edit the CSV files, not this page.*
