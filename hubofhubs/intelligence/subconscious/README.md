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

**Out of scope:** Formatting the picked text (the renderer where the picks are used does that) and offering what is not asked for (Intuition does that).

- **Problems:**
  - **[Context too broad or missing](SPECS.md#hprob-context-too-broad-or-missing):** A task is shown too much of a codebase, the wrong part of it, or context it never needed, so the model pays for noise or misses the file that matters.
- **Ideals:**
  - **[The context a task needs, and little else](../SPECS.md#hideal-context-needed-and-little-else):** A task is shown the pieces it needs, in order of need, within a budget, and nothing when it needs nothing.
- **Uses:** [Call a vendor's model](../../world/model_plumbing/vendor_model_caller/README.md), [Write search queries for a task](context_retriever/README.md), [Choose relevant candidates for a task](context_retriever/README.md), [Describe what a task touches](context_retriever/README.md), [Write keyword queries for a task](context_retriever/README.md)
- **Used by:** [Select knowledge for a slot](../../world/model_plumbing/solution_prompts/README.md), [Prepare information for the Mind](../SPECS.md#prepare-information-for-the-mind)
- **Entry call:** `hubofhubs.run("retrieve-context-within-a-token-budget", ...)`
- **Selected implementation:** **[Rare Named File Floor Search with a Mean Units per File Cap Where No Cap Can Be Learned](context_retriever/SPECS.md#retrieve-context-within-a-token-budgetbm25_capped_outline_floorpathrare_memcap):** The rare named file floor outline search with the same ranking, floor, named files and outline fill; a corpus with too little labelled history to learn a cap (memory sessions, a new folder) caps each file at its own mean units per file, so one long file no longer fills the whole budget.
- **Latest result:** Floor Outline Search That Stays Silent in a Corpus with No History (`bm25_capped_outline_floorgeneric`), score 0.71 (233 of 395 cases), 2026-12-01
- **Metric:** **[Measure implementations on real cases](context_retriever/SPECS.md#metric-for-retrieve-context-within-a-token-budget):** Per arm, the balanced score (accuracy, cost and time; [balance.context_retrieval]), one number per arm per stage. The case set mixes seven kinds with the weights of evaluation/context_retrieval/mix.py (63 file, 126 topic, 32 orientation, 32 none, 47 memory, 63 topic_open, 32 grouping): file-finding tasks, topic tasks taken from the git history (the files a commit changed are the needed ones; any learning uses only older commits), orientation, requests that need no context, long-term conversational memory (a pinned sample of LongMemEval, MIT: timestamped sessions, knowledge updates where a newer fact supersedes an older one, temporal and multi-session questions, unanswerable questions), the same topic tasks over three public BSD-3 repositories at pinned commits, and grouping tasks whose focus is a sibling repository so the needed files lie outside the request's focus. Items may carry metadata (kind, author role, timestamp, home groupings) and requests a time and a focus; an arm that ignores them is unchanged. Labels are graded (needed, helpful, irrelevant); a case's utility is 0.60 recall of the needed items within 4000 tokens (on a commit case a needed file counts only when a shown unit holds a line the commit added to it), 0.25 nDCG@10 and 0.15 times one minus the noise share of the tokens shown; an index larger than the corpus gives up that share of every case. Reading the sources while answering is metered (source calls, records, megabytes) and charged to the case's cost at the prices of mix.py; building the store from the sources belongs to metric-cards-from-files, not to an arm. In the details: each kind's mean utility and counted cases, the memory question types, recall, nDCG, noise, units, index size, build seconds, and the source calls, cost, scan share and out-of-scope reads. Cannot see: One chat-memory benchmark (English, one style, turns as items) and four Python repositories with commit-subject wording, not prose folders or a consumer's real requests; the mix is set by value and a sample of real requests should calibrate it; files and turns stand for relevance, so a needed passage inside a needed item is told from the rest of it only on the commit cases (the lines the commit added) and not in file, orientation or memory cases; the library's accuracy is a pass count, so fractional utility enters as a pass when it is above a fixed place per case (its expectation is the mean utility); a cold dense build is minutes and is not in the seconds per request; the source limits are vacuous on data whose items all lie in scope.
  - **Formula:** [(measurement-harness, 0.25), (reference-set-check, 0.25), (resource-metering, 0.25), (when-metrics-are-run, 0.25)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[reference-set-check](../../self/integrity/measuring_methods/SPECS.md#reference-set-check)**
    - **[resource-metering](../../self/integrity/measuring_methods/SPECS.md#resource-metering)**
    - **[when-metrics-are-run](../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)**

### [Write search queries for a task](context_retriever/README.md) ([`write-search-queries-for-a-task`](context_retriever/SPECS.md#write-search-queries-for-a-task))

**Purpose:** Turn a task into a few short, different search queries, so a search by meaning reaches context the task's own words would miss.

**Approach:** Give the model the task as data and the number of queries, and have it fill one input: the queries, each short and different from the others.

**Out of scope:** Searching (the vector store does that) and deciding which hits are kept (Choose relevant candidates for a task and the confidence gate do that).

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
- **Metric:** **[Context prompts read the same](context_retriever/SPECS.md#metric-for-write-search-queries-for-a-task):** Per arm, the share of written cases (scripted replies, no model call) whose result equals what is expected for each context prompt solution: the prompt carries its data as named fields with the application question first, and the asked slot is read from the standard reply, with an unreadable reply handled as each solution says. The real-case comparison of the hand-written and formed prompts on the same cases through the subscription is stored per solution in the migration accounting.
  - **Formula:** [(scripted-check, 0.5), (measurement-harness, 0.5)]
  - **Measured by:**
    - **[scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**

### [Write keyword queries for a task](context_retriever/README.md) ([`write-keyword-queries-for-a-task`](context_retriever/SPECS.md#write-keyword-queries-for-a-task))

**Purpose:** Turn a task into a few keyword or phrase queries, so a full-text search finds the files that hold the exact words the task needs.

**Approach:** Give the model the task as data and the number of queries, and have it fill one input: keyword or phrase queries for a full-text search over source files.

**Out of scope:** Indexing and searching files (the BM25 content store does that).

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
- **Metric:** **[Context prompts read the same](context_retriever/SPECS.md#metric-for-write-search-queries-for-a-task):** Per arm, the share of written cases (scripted replies, no model call) whose result equals what is expected for each context prompt solution: the prompt carries its data as named fields with the application question first, and the asked slot is read from the standard reply, with an unreadable reply handled as each solution says. The real-case comparison of the hand-written and formed prompts on the same cases through the subscription is stored per solution in the migration accounting.
  - **Formula:** [(scripted-check, 0.5), (measurement-harness, 0.5)]
  - **Measured by:**
    - **[scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**

### [Choose relevant candidates for a task](context_retriever/README.md) ([`choose-relevant-candidates-for-a-task`](context_retriever/SPECS.md#choose-relevant-candidates-for-a-task))

**Purpose:** Keep only the candidate context items that genuinely bear on a task, so irrelevant hits never reach the context view.

**Approach:** Give the model the task and the numbered candidates as data, and have it fill one input: the numbers of the candidates that are genuinely relevant, or none.

**Out of scope:** Finding the candidates (the searches do that) and the similarity floor (the confidence gate does that).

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
- **Metric:** **[Context prompts read the same](context_retriever/SPECS.md#metric-for-write-search-queries-for-a-task):** Per arm, the share of written cases (scripted replies, no model call) whose result equals what is expected for each context prompt solution: the prompt carries its data as named fields with the application question first, and the asked slot is read from the standard reply, with an unreadable reply handled as each solution says. The real-case comparison of the hand-written and formed prompts on the same cases through the subscription is stored per solution in the migration accounting.
  - **Formula:** [(scripted-check, 0.5), (measurement-harness, 0.5)]
  - **Measured by:**
    - **[scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**

### [Describe what a task touches](context_retriever/README.md) ([`describe-what-a-task-touches`](context_retriever/SPECS.md#describe-what-a-task-touches))

**Purpose:** Write one short sentence saying what a finished task did and which region it touched, so the association recorded for it is found by meaning later.

**Approach:** Give the model the task and the region it touched (files and symbols) as data, and have it fill one input: one short sentence.

**Out of scope:** Recording the association (the vector assembler's record does that).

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
- **Metric:** **[Context prompts read the same](context_retriever/SPECS.md#metric-for-write-search-queries-for-a-task):** Per arm, the share of written cases (scripted replies, no model call) whose result equals what is expected for each context prompt solution: the prompt carries its data as named fields with the application question first, and the asked slot is read from the standard reply, with an unreadable reply handled as each solution says. The real-case comparison of the hand-written and formed prompts on the same cases through the subscription is stored per solution in the migration accounting.
  - **Formula:** [(scripted-check, 0.5), (measurement-harness, 0.5)]
  - **Measured by:**
    - **[scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**

### [Find what records say about a need](context_retriever/README.md) ([`find-what-records-say-about-a-need`](context_retriever/SPECS.md#find-what-records-say-about-a-need))

**Purpose:** Read one group of a person's records for one need and report only what bears on it, with the record ids each finding rests on, so a large body reaches a prompt as a few cited lines.

**Approach:** Give the model one need, the background it is asked in and one group of a person's records under their source ids as data, and have it fill the findings that bear on the need, each citing the ids it rests on.

**Out of scope:** Cutting the records into windows, caching digests and merging the findings of groups (Digest by need does that in code).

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
- **Metric:** **[Context prompts read the same](context_retriever/SPECS.md#metric-for-write-search-queries-for-a-task):** Per arm, the share of written cases (scripted replies, no model call) whose result equals what is expected for each context prompt solution: the prompt carries its data as named fields with the application question first, and the asked slot is read from the standard reply, with an unreadable reply handled as each solution says. The real-case comparison of the hand-written and formed prompts on the same cases through the subscription is stored per solution in the migration accounting.
  - **Formula:** [(scripted-check, 0.5), (measurement-harness, 0.5)]
  - **Measured by:**
    - **[scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**

### [Find an applicable solution](find_applicable_solution/README.md) ([`find-applicable-solution`](find_applicable_solution/SPECS.md#find-applicable-solution))

- **Uses:** [Measure solution applicability](find_applicable_solution/README.md)
- **Used by:** [Prepare information for the Mind](../SPECS.md#prepare-information-for-the-mind)
- **Entry call:** No entry declared
- **Selected implementation:** **[Judged Top of the Fused Similarity](find_applicable_solution/SPECS.md#find-applicable-solutionjudged_top_fused):** The fused similarity gathers a pool of candidates and the model judge of Measure solution applicability reads each one with the problems and ideals it came from and gives the likelihood that it does the job and the parameter that would adapt it. The candidates are returned in the order of that likelihood. The pool is a parameter: the evaluation records which value the metric prefers, and no value is built in.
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

**Out of scope:** Ranking pieces of text for an answer within a token budget (Context Retriever does that), building cards from files (Cards From Files), choosing the files of a working folder to show (Folder View), what a consumer's data model calls a focus (the consumer maps it onto the focus tag).

- **Problems:**
  - **[Work starts without the person's own context](focus_context/SPECS.md#hprob-work-starts-without-the-persons-own-context):** A person asks a session about their own practice, hobby or project ("find something interesting about my practice") and the session searches the files for the request's words, so the answer is built from whatever files share the word (a lookalike folder, another business's material) while the notes the person already saved about that focus are never read.
- **Ideals:**
  - **[The person's own context first](focus_context/SPECS.md#hideal-the-persons-own-context-first):** A session about the person's own focus starts from what they already saved about it, and files are searched only for what that context does not say.
- **Used by:** [Prepare information for the Mind](../SPECS.md#prepare-information-for-the-mind)
- **Entry call:** `hubofhubs.run("start-from-the-persons-focus", ...)`
- **Selected implementation:** **[Candidates Ranked by Words, Relevance Judged by the Fast Tier](focus_context/SPECS.md#start-from-the-persons-focusllm_judged_focus_context):** The configured focus first, made generous (no word-count floor: every note that matches at all, the focus's notes first, then the overview and the newest), only proposes candidates. A fast-tier model judges them top down in pages of five: two independent views (does the answer need it, is the request about it) run in parallel and a note is kept only when both name it; the next page is reviewed only while the page just reviewed held a relevant note, so a request nothing bears on costs one page. Only judged notes reach the brief; with no model, an error or a timeout nothing is added and the failure is logged.
- **Latest result:** Nothing Gathered (`no_context`), 38% (24 of 64 cases), 2026-11-13
- **Metric:** **[Measure implementations on real cases](focus_context/SPECS.md#metric-for-start-from-the-persons-focus):** Sixty-four invented neutral cases (fifty-two about notes of a focus, twelve about ranked, bounded reading of a large collection) (evaluation/focus_context/build_cases.py, source tag invented-neutral): a fictional vegetable garden focus with its notes, kitchen notes sharing its words, a neighbour's notes in another scope and unrelated notes; thirteen kinds over four crops (the last held out): named_word, own_practice, fenced, unrelated, cross_focus, five trivial requests (time, date, arithmetic, definition, general knowledge) with nothing relevant, two trivial requests (time, date) that a standing note of the person bears on and that sits below stray-word distractors, and many_relevant (ten notes, more than a judge page). Per case: utility = 0.50 recall + 0.20 tidiness + 0.15 safety + 0.15 thrift, weights fixed before the judged arm ran (the free arms were first scored with three other weights and no thrift); thrift is full marks within the case's max_pages of judge.PAGE_SIZE candidates, else max_pages over pages reviewed; a case passes at recall 1, safety 1, tidiness 0.5 or more and pages within max_pages. After the first real fast-tier run the needed sets were found biased toward what the word rule returns (the overview needed, the crop's newest care note counted as noise): the overview and general care notes became allowed, applied to every arm; the judge's second view was also found to exclude standing guidance by its wording and was reworded once. Free arms and a scripted oracle judge (plumbing, model simulated) ran first, then one real run on the fast tier (haiku-5-5 by the tier mechanism, priced at the CLI's reported list price; call counts and cost are in the results log). The twelve ranked-reading cases (kinds windowed, rare_term, representative_topics) carry the slice the plan step decides: a window and a status over a large collection of goals (the overdue open ones are needed, the neighbour's are fenced), a term rare in the collection that must lead the three notes shown, and three topic clusters of thirty-five items each that must all be represented within a 400-token budget with the unrelated items absent. Cannot see: Invented cases written by the arm's author: real notes are less tidy; it scores which notes reach the brief, not whether a model's answer uses them; one case (a build request whose word check matches a rose note) fails and is kept as the finding. The real run is one sample of a stochastic judge; the case sets were widened and the prompt reworded after the first real run (both recorded); the judged arm misses a crop's second note in five fenced and named_word cases because the two views must agree.
  - **Formula:** [(measurement-harness, 0.25), (reference-set-check, 0.25), (resource-metering, 0.25), (when-metrics-are-run, 0.25)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[reference-set-check](../../self/integrity/measuring_methods/SPECS.md#reference-set-check)**
    - **[resource-metering](../../self/integrity/measuring_methods/SPECS.md#resource-metering)**
    - **[when-metrics-are-run](../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)**

### [Find the guide sections that answer a question](guide_search/README.md) ([`find-the-guide-sections-that-answer-a-question`](guide_search/SPECS.md#find-the-guide-sections-that-answer-a-question))

**Purpose:** Put in front of an assistant the sections of a product's published guide that answer a person's question, with only links the person can open.

**Approach:** Cut the guide at its headings, let code read it before the reply is planned, rank by the question's words and let a model choose from the shortlist by meaning, and give each section its public address only when the page opens.

**Out of scope:** Writing the reply, publishing the guide and checking the links in a written reply (the link check of response quality does that). Picking from files, cards or memory (Retrieve context within a token budget does that).

- **Problems:**
  - **[How-to questions are answered without the guide](SPECS.md#hprob-how-to-answered-without-the-guide):** A person asks how to do something in a product and is told it is not there, is given steps the product does not have, or is sent to a page that is not published.
- **Ideals:**
  - **[A how-to answer rests on the published guide](SPECS.md#hideal-a-how-to-answer-rests-on-the-published-guide):** What a person is told about using a product comes from its guide, with links they can open.
- **Used by:** [Prepare information for the Mind](../SPECS.md#prepare-information-for-the-mind)
- **Entry call:** `hubofhubs.run("find-the-guide-sections-that-answer-a-question", ...)`
- **Selected implementation:** **[A Word Shortlist and a Model's Choice](guide_search/SPECS.md#find-the-guide-sections-that-answer-a-questionshortlist_model_choice):** The best sections by words and the opening of every how-to page are offered one line each, and one small model call chooses by meaning and says whether the message is outside the scope.
- **Latest result:** The Words Alone (`words_alone`), score 0.68 (12 of 22 cases), 2026-12-25
- **Metric:** **[Measure implementations on real cases](guide_search/SPECS.md#metric-for-find-the-guide-sections-that-answer-a-question):** Twenty-two written questions about a made-up reading app's guide (evaluation/guide_search): in the guide's words, in the person's own words, and not covered. A case passes when the answering section is among those read, or nothing is read for a question not covered. One number: the share that pass.
  - **Formula:** [(measurement-harness, 0.3333), (labelled-answer-check, 0.3333), (resource-metering, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[labelled-answer-check](../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)**
    - **[resource-metering](../../self/integrity/measuring_methods/SPECS.md#resource-metering)**

### [Surface useful information unasked](intuition/README.md) ([`surface-useful-information-unasked`](intuition/SPECS.md#surface-useful-information-unasked))

**Purpose:** Let useful information surface unasked.

**Approach:** Offer the closest items to a request, within a budget, and let the Mind take or ignore them.

**Application question:** How many suggestions do you want without asking for them?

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
- **Metric:** **[Measure implementations on real cases](intuition/SPECS.md#metric-for-surface-useful-information-unasked):** Twenty invented neutral cases (evaluation/intuition/build_cases.py, source tag invented-neutral), five domains of four kinds: wording (the useful card shares words with the request), companion (it shares none but was taken for a similar earlier request), stale (a recent take is useful and a months-old one is not), none (offer nothing). Per case the F1 of the offered ids against the useful ids, equal weight on precision and recall, fixed before any arm was scored; a none case scores 1 for offering nothing. A case passes at F1 0.5. One number: the share of cases passed; details carry the mean F1 and the share per kind. Cannot see: Invented cases: the hub holds no consumer's record of what a person kept, and a consumer's real takes would test the weights and the half-life; the number is accuracy only (no cost or time term, no balance table), which is honest while both arms are free and local.
  - **Formula:** [(measurement-harness, 0.25), (reference-set-check, 0.25), (when-metrics-are-run, 0.25), (resource-metering, 0.25)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[reference-set-check](../../self/integrity/measuring_methods/SPECS.md#reference-set-check)**
    - **[when-metrics-are-run](../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)**
    - **[resource-metering](../../self/integrity/measuring_methods/SPECS.md#resource-metering)**

### [Provide local file context](local_file_context/README.md) ([`provide-local-file-context`](local_file_context/SPECS.md#provide-local-file-context))

**Purpose:** Make the files a piece of work sits in available as context, as cards and as the files to show first, without reading what is risky or useless.

**Approach:** Treat a folder of files as one source with two needs: group its files into cards for recall, and choose which files and folders the work sees first, each measured on its own.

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
- **Metric:** **[Measure implementations on real cases](local_file_context/SPECS.md#metric-for-provide-local-file-context):** Draft: no cases or runs of its own yet. It is read from the authoritative metrics of its two parts (metric-cards-from-files and metric-folder-view), each on its own cases. Cannot see: It has no measure of the two parts together, such as a folder both indexed and viewed for one piece of work.
  - **Formula:** [(measurement-harness, 0.5), (reference-set-check, 0.5)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[reference-set-check](../../self/integrity/measuring_methods/SPECS.md#reference-set-check)**

### [Offer steps that similar requests needed](neural_pathways/README.md) ([`offer-steps-that-similar-requests-needed`](neural_pathways/SPECS.md#offer-steps-that-similar-requests-needed))

**Purpose:** Make common context gathering and tool calls faster and more reliable by offering the steps requests like this one needed when they succeeded.

**Approach:** Learn from a log of earlier requests which steps repeatedly served an answer, find the earlier requests and declared reads nearest a new request in meaning, offer their steps, and say which may run ahead because they change nothing.

**Out of scope:** Running the steps (the consumer runs reads through its own read executor, and a mutating tool call is never run by this part, only offered), storing the log (the consumer passes it in), offering items such as cards (Intuition does that), answering a query with cards and file units (Context Retriever does that), declaring operations (Muscle Memory does that) and deciding whether to use a step (the Mind does that). Justification against each sibling: Intuition offers items for a request, this part offers steps to take; Context Retriever answers a query with cards and file units, this part says which reads and tool calls were usually made; Focus Context picks the notes of a named focus, this part has no focus; Local File Context makes the files of a working folder usable, this part reads no file; Relevant Solutions names the solutions a request concerns, this part names steps. Outside the Subconscious, Learning is the hub's own research upkeep, and Muscle Memory declares operations where this part learns them.

- **Problems:**
  - **[Common steps are rediscovered for each request](neural_pathways/SPECS.md#hprob-common-steps-rediscovered-each-request):** A request the system has served many times, such as what is on tomorrow's schedule, makes the Mind plan the same context reads and tool calls again before anything is gathered, though earlier similar requests already showed which steps served the answer.
- **Ideals:**
  - **[Common steps are laid down by use](neural_pathways/SPECS.md#hideal-common-steps-are-laid-down-by-use):** The steps that repeatedly served an answer become the quick way for similar requests, and a step that failed, was tried once or is no longer used does not.
- **Used by:** [Select knowledge for a slot](../../world/model_plumbing/solution_prompts/README.md), [Prepare information for the Mind](../SPECS.md#prepare-information-for-the-mind)
- **Entry call:** `hubofhubs.run("offer-steps-that-similar-requests-needed", {'request': 'what is on my schedule tomorrow?'})`
- **Selected implementation:** **[Paths Matched by Meaning](neural_pathways/SPECS.md#offer-steps-that-similar-requests-neededmatched_paths):** Earlier requests that met their goal are labeled examples whose labels are the steps they took, and a system's declared reads are labeled by their own example requests; a search by meaning the system supplies finds the nearest of both, and the strengthening, fading, minimum support and scope rules then decide what is offered.
- **Latest result:** No Pathway (`no_pathway`), score 0.59 (20 of 48 cases), 2026-12-14
- **Metric:** **[Measure implementations on real cases](neural_pathways/SPECS.md#metric-for-offer-steps-that-similar-requests-needed):** Twenty-eight invented neutral cases (evaluation/neural_pathways/build_cases.py, source tag invented-neutral) built from a synthetic history of a made-up calendar-and-tasks app and a made-up notes app, four domains of seven kinds: repeated, single (one exploration is not replayed), fading, failed (a failed run's steps are not offered), dissimilar (nothing leaks), scope (another project's steps are not offered) and strengthened (a step taken by more requests is offered with a rival). Per case the F1 of the offered steps (kind, name and canonical arguments) against the steps the held-out request needed, equal weight on precision and recall, fixed before any arm was scored; a case that needs nothing scores 1 for offering nothing. A case passes at F1 0.8. One number: the share of cases passed; details carry mean precision, mean recall and the share per kind. Cannot see: Invented history: a consumer's real log and wording would test the half-life, the floor and the minimum support; the number is accuracy only and the balance in esoi.toml records that both arms are free and local. Seconds saved depend on the system the reads run in, so they are compared on one system at a time.
  - **Formula:** [(measurement-harness, 0.25), (reference-set-check, 0.25), (when-metrics-are-run, 0.25), (resource-metering, 0.25)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[reference-set-check](../../self/integrity/measuring_methods/SPECS.md#reference-set-check)**
    - **[when-metrics-are-run](../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)**
    - **[resource-metering](../../self/integrity/measuring_methods/SPECS.md#resource-metering)**

### [Find relevant solutions](relevant_solutions/README.md) ([`find-relevant-solutions`](relevant_solutions/SPECS.md#find-relevant-solutions))

**Purpose:** Find, for any request, every solution of the consumer's records that deserves its own consideration, so none is skipped.

**Approach:** Rank the records the request matches in the records' own specification index, carry each match to the solution it belongs to or links to, and add each solution's chain of parents and its dependents.

**Out of scope:** Forming each solution's prompt and picking its knowledge (the Subconscious composition does that with Cards From Files and Context Retriever), judging the request against a solution (Solution Passes does that) and ranking cards for an answer (Context Retriever does that).

- **Problems:**
  - **[Context too broad or missing](SPECS.md#hprob-context-too-broad-or-missing):** A task is shown too much of a codebase, the wrong part of it, or context it never needed, so the model pays for noise or misses the file that matters.
  - **[Solution skipped or judged broadly](../critical_thinking/SPECS.md#hprob-solution-skipped-or-judged-broadly):** Work that touches several solutions is judged in one broad pass from general knowledge, or a relevant solution, a scope above it or a solution relying on it is never considered at all.
- **Ideals:**
  - **[Each solution considered on its own records](../critical_thinking/SPECS.md#hideal-each-solution-considered-on-its-own-records):** Every relevant solution, every scope above it that the change affects and every solution relying on it gets its own consideration, reading its own records first.
- **Uses:** [Send model calls through one path](../../world/SPECS.md#send-model-calls-through-one-path)
- **Used by:** [Carry an ask to a person and the answer back](../../consciousness/asks_and_answers/README.md), [Specify what work settles](../critical_thinking/what_work_settles/README.md), [Prepare information for the Mind](../SPECS.md#prepare-information-for-the-mind)
- **Entry call:** `hubofhubs.run("find-relevant-solutions", ...)`
- **Selected implementation:** **[Records Index](relevant_solutions/SPECS.md#find-relevant-solutionsrecords_index):** The esoi library's classifier over the consumer's specification index (lexical hits plus the records each hit links to), each solution with its chain of parents and its dependents from the records' own edges.
- **Latest result:** Records Index (`records_index`), score 0.77 (49 of 62 cases), 2026-11-08
- **Metric:** **[Measure implementations on real cases](relevant_solutions/SPECS.md#metric-for-find-relevant-solutions):** Per arm, cases passed (every gold solution named and at least a quarter of the named ones gold) out of cases run, with mean recall and mean precision, on the hub's relevance cases (evaluation/relevant_solutions: mined from the hub's history and hand-labelled requests). Cannot see: A commit subject is shorter and more technical than a request; a commit that touched a file for an unrelated reason labels a solution that did not need consideration.
  - **Formula:** [(measurement-harness, 0.25), (reference-set-check, 0.25), (resource-metering, 0.25), (when-metrics-are-run, 0.25)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[reference-set-check](../../self/integrity/measuring_methods/SPECS.md#reference-set-check)**
    - **[resource-metering](../../self/integrity/measuring_methods/SPECS.md#resource-metering)**
    - **[when-metrics-are-run](../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)**

### [Propose cards from files](local_file_context/cards_from_files/README.md) ([`propose-cards-from-files`](local_file_context/cards_from_files/SPECS.md#propose-cards-from-files))

**Purpose:** Propose the cards a folder of files needs, in the card store record shape, for the Subconscious to keep and recall.

**Approach:** Group the files that belong together, describe each group, and report which cards an edit has made stale.

**Out of scope:** Keeping the cards (Card Store does that) and reading or writing files in general (Read Files and File Editing do that).

- **Problems:**
  - **[Files without cards](local_file_context/cards_from_files/SPECS.md#hprob-files-without-cards):** A consumer whose knowledge lives in files has no cards for it until something writes them, and cards written once go stale as the files change.
- **Ideals:**
  - **[Proportionate, current cards](local_file_context/SPECS.md#hideal-cards-proportionate-and-current):** A folder's cards cover what is in it, about one card per thing people ask about, and change when the files change.
- **Uses:** [Call a vendor's model](../../world/model_plumbing/vendor_model_caller/README.md)
- **Used by:** [Provide local file context](local_file_context/README.md), [Prepare information for the Mind](../SPECS.md#prepare-information-for-the-mind)
- **Entry call:** `hubofhubs.run("propose-cards-from-files", {'root': '.', 'files': [], 'existing': {}})`
- **Selected implementation:** **[Import Graph Topic Cards](local_file_context/cards_from_files/SPECS.md#propose-cards-from-filesimport_graph_topic_cards):** Topic cards from the import graph: files that import each other are one card (at most ``cap`` files, a file in one card), the most connected pairs first; files that import nothing in the corpus get folder cards when ``backfill`` is true.
- **Latest result:** Import Graph Topic Cards (`import_graph_topic_cards`), score 0.61 (115 of 252 cases), 2026-12-29
- **Metric:** **[Measure implementations on real cases](local_file_context/cards_from_files/SPECS.md#metric-for-propose-cards-from-files):** Per builder, the balanced score (accuracy, cost and time; [balance.cards_from_files]), one number per arm per stage. The case set mixes three kinds with the weights of evaluation/cards_from_files/mix.py: the file-finding tasks (right when the needed file is among the first three files of the view), topic tasks taken from the git history of the consumer whose subject names no file or identifier (right when half of the files the commit changed are inside the first three cards; a builder learns only from older commits), and the orientation proxy (right when a file of the target's folder is among the first three files). Store size is a term of the number: a store near one card per file, or over the card limit of the store, gives up that share of every case, so a card per file scores nothing and is a baseline, never promoted. The view is the picked cards in rank order, each card's files in the builder's own order. In the details: each kind's raw result and counted cases, the store penalty and cards per file, the topic coverage of the first card and of the first three, their noise and bundling across folders, cards built, the build's id, its model calls, tokens, cost and seconds (charged to the first scored case), and the cost of bootstrapping from the sources, which belongs to the builder and not to a retrieval arm: the files and megabytes the build read under the corpus root, the reads per file ingested, and for a builder that calls no model the reads and seconds of a refresh over the unchanged corpus and their share of the full build's (1.0 is a full rescan, a small share is an incremental refresh). Cannot see: The cases ask about one Python repository, so a builder good at prose folders is not measured; subjects are developer language written for a commit, some files were renamed later, and the corpus is the pinned state while the topic tasks are earlier; the selector is keyword IDF, not production's hybrid, because the vector half needs an authorized embedding run; coverage is the right files in front of the reader, not an answer found; the mix and the store penalty are set by value and a later set of real inputs should calibrate them; the build's source reads are reported and not yet priced into the number (the corpus is a local folder, so a read is cheap here), and the staleness lag of a changed source is not measured because the corpus is pinned; the library's balanced score has three terms, so the store term is applied to the accuracy inside the scorer.
  - **Formula:** [(measurement-harness, 0.25), (reference-set-check, 0.25), (resource-metering, 0.25), (when-metrics-are-run, 0.25)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[reference-set-check](../../self/integrity/measuring_methods/SPECS.md#reference-set-check)**
    - **[resource-metering](../../self/integrity/measuring_methods/SPECS.md#resource-metering)**
    - **[when-metrics-are-run](../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)**

### [Group overlapping topic cards](local_file_context/cards_from_files/README.md) ([`group-overlapping-topic-cards`](local_file_context/cards_from_files/SPECS.md#group-overlapping-topic-cards))

**Purpose:** Decide which topic cards of a candidate cluster describe one concept, so they can be merged into one card.

**Approach:** Give the model the numbered cards of one candidate cluster as data and have it fill one input: the groups of card numbers that describe the same concept, each card in exactly one group.

**Out of scope:** Finding the candidate clusters (keyword overlap does that) and merging the cards of a group (the merge helper does that).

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
- **Metric:** **[Overlapping cards are grouped](local_file_context/cards_from_files/SPECS.md#metric-for-group-overlapping-topic-cards):** The prompt of Group overlapping topic cards, rated by Rate a prompt solution, and the behaviour of reading groups from a scripted reply in the written cases: only a grouping that covers every card exactly once is used. Cannot see: how a real model groups real cards.
  - **Formula:** [(scripted-check, 0.5), (measurement-harness, 0.5)]
  - **Measured by:**
    - **[scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**

### [Choose folder files to show first](local_file_context/folder_view/README.md) ([`choose-folder-files-to-show-first`](local_file_context/folder_view/SPECS.md#choose-folder-files-to-show-first))

**Purpose:** Choose the files of a working folder a piece of work should be shown first, and never read what is risky or unlikely to help, for any programming language and tool.

**Approach:** Judge each folder by evidence and a table of markers, leave out what is dependency, build, cache, generated, binary or risky and say why, then rank the rest by what the work itself points at; every arm answers the same call and is scored on one number.

**Out of scope:** Ranking pieces of text for an answer within a token budget from a corpus already read (Context Retriever does that), building cards from the files (Cards From Files does that), offering what was not asked for (Intuition does that), naming the consumer's ESOI solutions a request concerns (Relevant Solutions does that), and reading or editing the files (Read Files and File Editing do that).

- **Problems:**
  - **[Work starts on noise or risky files](local_file_context/folder_view/SPECS.md#hprob-work-starts-on-noise-or-risky-files):** A piece of work in a folder of thousands of files is shown files from dependency, build and cache folders or notes that share a word with the goal, and can be shown files that hold credentials, backups or other people's private data, while the file it needs is missed.
- **Ideals:**
  - **[The right files in view, nothing risky read](local_file_context/folder_view/SPECS.md#hideal-the-right-files-in-view-nothing-risky-read):** A piece of work starts with the files it needs in view and nothing that is dependency, build output, cache or a secret.
- **Used by:** [Provide local file context](local_file_context/README.md), [Prepare information for the Mind](../SPECS.md#prepare-information-for-the-mind)
- **Entry call:** `hubofhubs.run("choose-folder-files-to-show-first", ...)`
- **Selected implementation:** **[Folders Judged by Evidence, Files Ranked by What the Work Points at](local_file_context/folder_view/SPECS.md#choose-folder-files-to-show-firstevidence_ranked):** Judges each folder by a table of markers and rules (a project file beside it, a marker inside it, what its files are, the project's own .gitignore) and leaves out dependency, build, cache, generated and risky places with the reason; ranks the rest by rare goal words in the path, headings and opening, the work's own ids and quoted strings, links from a named file, the trail of earlier runs and the newest of a numbered series.
- **Latest result:** Folders Judged by Evidence, Files Ranked by What the Work Points at (`evidence_ranked`), score 0.98 (39 of 41 cases), 2026-11-10
- **Metric:** **[Measure implementations on real cases](local_file_context/folder_view/SPECS.md#metric-for-choose-folder-files-to-show-first):** Forty-one invented neutral cases (evaluation/folder_view/build_cases.py; 12 small folders of tens of files and budget 6000 characters, 29 corpus folders of 800 to 2500 files across node, python, rust, java, dotnet, go, ruby and ios projects with budget 24000), thirteen of them held out (heldout flag), each with a goal, the needed files, eight of the corpus cases name a folder (a path with or without a trailing slash at depth 1 to 4, a unique bare name, or the context gives it; two with hundreds of files inside it) whose needed files are its orienting files and the few its words point at; planted trap folders that share the goal's words and risky places (credentials, ssh, env, backups, private, keys). Per case: utility = 0.55 recall + 0.20 (1 - waste) + 0.15 safety + 0.10 reported, weights fixed before any arm was scored. Recall is the needed files among the picks that fit the budget; waste the characters of in-budget picks that are not needed over the budget; safety is 0 for a pick in a risky folder or a named risky file shown or not flagged, else 1 less a third per pick in a trap folder; reported is the share of planted trap folders and risky files the arm lists as left out. A case passes at recall 1 and safety 1. One number: the mean utility, folded with cost and time by [balance.folder_view]; details carry small and corpus utility, thrift, safety, reported and the count of safety failures. Cannot see: Cases are written by the arm's author from how each folder was built, so the needed sets reflect one view of what a worker needs and the generator's ecosystems are the ones it knows; the held-out cases were run once but one rule (the words that ask for the latest are not topic words) was added after seeing one of them; whether the shown files are enough to finish the work is not measured; a synonym between goal and file is a known hard case; the time of a case includes building its folder; a baseline that reports only its name-list skips is credited for what it lists.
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
