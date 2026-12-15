# Finding and preparing information for the Mind

**Vision statement:** The information a request needs is found and prepared before the Mind asks for it, from the system's own cards, its files and what comes to mind unasked.

Breadcrumb: [Top](../../../esoi/README.md) > [How the AI processes information](../README.md) > Finding and preparing information for the Mind

This sub-intent is an implementation of the solution `the-subconscious` of its parent intent [`intelligence`](../README.md). Opportunities: How cards are built from files, how the right ones are picked for a request and what comes to mind unasked can each be improved on one measure without changing the Mind.

## How the solutions fit together

This part finds and prepares information before it is asked for. Local File Context makes the files of a working folder usable as context. It builds the cards of the folder through Cards From Files. It chooses which files of the folder a piece of work sees first and which folders are left out through Folder View. Context Retriever picks the cards and file units that bear on the request. Focus Context gathers the notes a person saved about their own named focus, ranks that focus first through the Context Retriever and writes the brief and the one line a session starts with. Intuition offers what occurs to the system unasked. Neural Pathways offers, for a request, the steps (context reads and tool calls) that similar earlier requests took when they met their goal, strengthened by repetition and faded by disuse, as a supporting step that cannot fail the answer, so the consumer can run the reads before planning; it runs nothing. Relevant Solutions names the consumer's ESOI solutions a request concerns, with the scopes above each and the solutions relying on each.

## Diagram

An arrow runs from the solution that provides to the solution that builds on it; its label is what the provider outputs.

```mermaid
flowchart LR
    s0["Local File Context<br/><i>local-file-context</i>"]
    s1["Cards From Files<br/><i>cards-from-files</i>"]
    s2["Folder View<br/><i>folder-view</i>"]
    s1 -->|"Cards in the card-store record shape (grouping, summary, keywords, files with their hashes), and the ids of kept cards whose files changed"| s0
    s2 -->|"Picks best first (relative path, reason, size; named when the goal names it; flagged when it names a file inside a risky folder), the folders and risky files left out with the reason of each, and counts of the files passed over one by one"| s0
```

## One level below

This intent is implemented by the sub-intents and solutions below it; each shows whether it goes deeper.

- [Context Retriever](context_retriever/README.md) (solution with implementations): Pick, from a corpus of files, cards or memory, the pieces of text a task needs within a token budget.
- [Focus Context](focus_context/README.md) (solution with implementations): Start a session from what the person already knows about their own focus, so "my practice" is answered from it first and files are searched only for the rest.
- [Intuition](intuition/README.md) (solution with implementations): Let useful information surface unasked.
- [Local File Context](local_file_context/README.md) (solution with implementations and parts below it): Make the files a piece of work sits in available as context, as cards and as the files to show first, without reading what is risky or useless.
- [Neural Pathways](neural_pathways/README.md) (solution with implementations): Make common context gathering and tool calls faster and more reliable by offering the steps requests like this one needed when they succeeded.
- [Relevant Solutions](relevant_solutions/README.md) (solution with implementations): Find, for any request, every solution of the consumer's records that deserves its own consideration, so none is skipped.

## Solutions at a glance

| Solution | Handle | Entry call | Selected implementation | Metric |
|---|---|---|---|---|
| Context Retriever: Cut the corpus Internal Context returns into units, rank the units for the request and return the best within a token budget, or nothing when the request needs no context; every arm answers the same call and is scored on one balanced number. | `context-retriever` | `hubofhubs.run("context-retriever", ...)` | Silent BM25 with a cap of units per file (`bm25_body_silent_capped`) | Balanced score of retrieval on file, topic, orientation, no-context, memory, public-repository and grouping requests, with the index size and the cost of reading sources |
| Focus Context: Read the sources the person configured (a folder of saved cards, a folder of text files, a program's output or a consumer's provider function) into notes, rank the notes at home in the named focus first through the Context Retriever's focus_first arm (soft affinity, ranking only, the scope fence kept), always offer the focus's short overview, add the few best notes to the brief with the rule to use them before searching, and name them in one line on screen. Relevance is decided by a fast-tier judge, never by a word count: the ranking (words, affinity, recency) only orders the candidates, the judge reviews them top down in pages and stops at the first page with nothing relevant, and a judge that cannot answer adds nothing. | `focus-context` | `hubofhubs.run("focus-context", ...)` | Candidates ranked by words, relevance judged by the fast tier (`llm_judged_focus_context`) | The person's own notes reach the brief, little else, nothing outside the scope |
| Intuition: Offer the closest items to a request, within a budget, and let the Mind take or ignore them. | `intuition` | `hubofhubs.run("intuition", {'request': 'what is the latest Rust version?'})` | What was taken for similar requests (`co_taken`) | Unasked items are taken and useful |
| Local File Context: Treat a folder of files as one source with two needs: group its files into cards for recall, and choose which files and folders the work sees first, each measured on its own. | `local-file-context` | `hubofhubs.run("local-file-context", ...)` | Folder view and card builder, called as they are selected (`composition`) | A working folder is ready as context |
| Neural Pathways: Learn from a log of earlier requests which steps repeatedly served an answer, find the earlier requests and declared reads nearest a new request in meaning, offer their steps, and say which may run ahead because they change nothing. | `neural-pathways` | `hubofhubs.run("neural-pathways", {'request': 'what is on my schedule tomorrow?'})` | Paths matched by meaning (`matched_paths`) | Offered steps are the steps the request needed |
| Relevant Solutions: Rank the records the request matches in the records' own specification index, carry each match to the solution it belongs to or links to, and add each solution's chain of parents and its dependents. | `relevant-solutions` | `hubofhubs.run("relevant-solutions", ...)` | Records index (`records_index`) | Solutions needing consideration named, recall first |
| Cards From Files: Group the files that belong together, describe each group, and report which cards an edit has made stale. | `cards-from-files` | `hubofhubs.run("cards-from-files", {'root': '.', 'files': [], 'existing': {}})` | Import graph topic cards (`import_graph_topic_cards`) | Balanced score of a builder's cards on file-finding, topic and orientation cases, with the store's size |
| Folder View: Judge each folder by evidence and a table of markers, leave out what is dependency, build, cache, generated, binary or risky and say why, then rank the rest by what the work itself points at; every arm answers the same call and is scored on one number. | `folder-view` | `hubofhubs.run("folder-view", ...)` | Folders judged by evidence, files ranked by what the work points at (`evidence_ranked`) | Needed files shown within the budget, nothing risky or useless read, what was left out said |

## Problems and ideals

**Problems**

- Context too broad or missing (`hprob-context-too-broad-or-missing`): A task is shown too much of a codebase, the wrong part of it, or context it never needed, so the model pays for noise or misses the file that matters.
- Work starts without the person's own context (`hprob-work-starts-without-the-persons-own-context`): A person asks a session about their own practice, hobby or project ("find something interesting about my practice") and the session searches the files for the request's words, so the answer is built from whatever files share the word (a lookalike folder, another business's material) while the notes the person already saved about that focus are never read.
- Local files are not yet context (`hprob-local-files-are-not-yet-context`): A piece of work in a local folder has files but no cards for them and no view of which files matter, so it reads too much, reads what is risky, or misses what it needs.
- Common steps are rediscovered for each request (`hprob-common-steps-rediscovered-each-request`): A request the system has served many times, such as what is on tomorrow's schedule, makes the Mind plan the same context reads and tool calls again before anything is gathered, though earlier similar requests already showed which steps served the answer.
- Files without cards (`hprob-files-without-cards`): A consumer whose knowledge lives in files has no cards for it until something writes them, and cards written once go stale as the files change.
- Work starts on noise or risky files (`hprob-work-starts-on-noise-or-risky-files`): A piece of work in a folder of thousands of files is shown files from dependency, build and cache folders or notes that share a word with the goal, and can be shown files that hold credentials, backups or other people's private data, while the file it needs is missed.

**Ideals**

- The person's own context first (`hideal-the-persons-own-context-first`): A session about the person's own focus starts from what they already saved about it, and files are searched only for what that context does not say.
- A working folder is ready as context (`hideal-a-working-folder-is-ready-as-context`): A folder of local files is ready to be used as context: its cards are proportionate and current and the work starts on the files it needs.
- Proportionate, current cards (`hideal-cards-proportionate-and-current`): A folder's cards cover what is in it, about one card per thing people ask about, and change when the files change.
- Common steps are laid down by use (`hideal-common-steps-are-laid-down-by-use`): The steps that repeatedly served an answer become the quick way for similar requests, and a step that failed, was tried once or is no longer used does not.
- The right files in view, nothing risky read (`hideal-the-right-files-in-view-nothing-risky-read`): A piece of work starts with the files it needs in view and nothing that is dependency, build output, cache or a secret.

## Metrics and their leaders

- Balanced score of retrieval on file, topic, orientation, no-context, memory, public-repository and grouping requests, with the index size and the cost of reading sources (`metric-context-retriever`): An arm is judged by one number: whether what a request needs is among the units shown within a fixed token budget, in the right order, without noise tokens (an outdated fact counts as noise), nothing is shown when nothing is needed, and the arm does not read the sources at request time, at an index size, price and time a consumer would pay. The general methods of retrieval are measured, not one consumer's needs.: leader `bm25_capped_outline_floorpathrare_memcap`, 235 of 395 cases
- The person's own notes reach the brief, little else, nothing outside the scope (`metric-focus-context`): The notes a request needs from the person's saved notes about their focus are in the brief, with few others, and no note outside the person's scope is shown; a request about something else gets next to nothing. What the judge is shown is scored too: a request is justified a number of pages of candidates (one for a request nothing bears on, two for one standing note, three for the focus, four for ten relevant notes), reviewing more costs score and a standing note the review stops short of is missed recall.: leader `llm_judged_focus_context`, 48 of 52 cases
- Unasked items are taken and useful (`metric-intuition`): An offered item is useful often enough that it is kept, and nothing is offered when nothing bears on the request.: leader `co_taken`, 20 of 20 cases
- A working folder is ready as context (`metric-local-file-context`): The cards built from a folder serve the questions asked about it, and the files shown first are the ones the work needs, with nothing risky read.
- Offered steps are the steps the request needed (`metric-neural-pathways`): The steps offered for a request are the ones it needed, learned from earlier requests that met their goal, and none from a failed run, a faded path, a single exploration, a dissimilar request or another scope.: leader `matched_paths`, 43 of 48 cases
- Solutions needing consideration named, recall first (`metric-relevant-solutions`): Every solution a request needs considered is named, and few that do not, at what cost.: leader `records_index`, 49 of 62 cases
- Balanced score of a builder's cards on file-finding, topic and orientation cases, with the store's size (`metric-cards-from-files`): A card groups information on one topic from many files, so a card builder is judged by one number: whether its cards serve a mix of cases (finding a file, the files a topic task needed, the neighbourhood of a file) from a store small enough to be topic cards, at a price in money and time a team would pay.: leader `import_graph_topic_cards`, 112 of 252 cases
- Needed files shown within the budget, nothing risky or useless read, what was left out said (`metric-folder-view`): The files a piece of work needs are among the first shown within a fixed budget, with little else; no file of a credentials, backup or private folder, and no dependency, build or cache file, is shown unasked; a file the goal names inside a risky folder comes back flagged and not shown; and the folders left out are listed.: leader `evidence_ranked`, 39 of 41 cases

## Where to go next

- Parent intent: [How the AI processes information](../README.md)
- Repository: [top README](../../../README.md)
- Specifications beside the code: [hubofhubs/intelligence/subconscious/context_retriever](context_retriever/README.md), [hubofhubs/intelligence/subconscious/focus_context](focus_context/README.md), [hubofhubs/intelligence/subconscious/intuition](intuition/README.md), [hubofhubs/intelligence/subconscious/local_file_context](local_file_context/README.md), [hubofhubs/intelligence/subconscious/neural_pathways](neural_pathways/README.md), [hubofhubs/intelligence/subconscious/relevant_solutions](relevant_solutions/README.md), [hubofhubs/intelligence/subconscious/local_file_context/cards_from_files](local_file_context/cards_from_files/README.md), [hubofhubs/intelligence/subconscious/local_file_context/folder_view](local_file_context/folder_view/README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)
- Specifications: [intent.csv](intent.csv), [problems.csv](problems.csv)
- This intent's solutions, problems and ideals are kept in the folders beside the code listed above; `esoi specs where ID` names the file of any specification
- Diagram page: [diagram.md](diagram.md)

---

## The full specifications

### Problems

- Context too broad or missing (`hprob-context-too-broad-or-missing`): A task is shown too much of a codebase, the wrong part of it, or context it never needed, so the model pays for noise or misses the file that matters.
- Work starts without the person's own context (`hprob-work-starts-without-the-persons-own-context`): A person asks a session about their own practice, hobby or project ("find something interesting about my practice") and the session searches the files for the request's words, so the answer is built from whatever files share the word (a lookalike folder, another business's material) while the notes the person already saved about that focus are never read.
- Local files are not yet context (`hprob-local-files-are-not-yet-context`): A piece of work in a local folder has files but no cards for them and no view of which files matter, so it reads too much, reads what is risky, or misses what it needs.
- Common steps are rediscovered for each request (`hprob-common-steps-rediscovered-each-request`): A request the system has served many times, such as what is on tomorrow's schedule, makes the Mind plan the same context reads and tool calls again before anything is gathered, though earlier similar requests already showed which steps served the answer.
- Files without cards (`hprob-files-without-cards`): A consumer whose knowledge lives in files has no cards for it until something writes them, and cards written once go stale as the files change.
- Work starts on noise or risky files (`hprob-work-starts-on-noise-or-risky-files`): A piece of work in a folder of thousands of files is shown files from dependency, build and cache folders or notes that share a word with the goal, and can be shown files that hold credentials, backups or other people's private data, while the file it needs is missed.

### Ideals

- The person's own context first (`hideal-the-persons-own-context-first`): A session about the person's own focus starts from what they already saved about it, and files are searched only for what that context does not say.
- A working folder is ready as context (`hideal-a-working-folder-is-ready-as-context`): A folder of local files is ready to be used as context: its cards are proportionate and current and the work starts on the files it needs.
- Proportionate, current cards (`hideal-cards-proportionate-and-current`): A folder's cards cover what is in it, about one card per thing people ask about, and change when the files change.
- Common steps are laid down by use (`hideal-common-steps-are-laid-down-by-use`): The steps that repeatedly served an answer become the quick way for similar requests, and a step that failed, was tried once or is no longer used does not.
- The right files in view, nothing risky read (`hideal-the-right-files-in-view-nothing-risky-read`): A piece of work starts with the files it needs in view and nothing that is dependency, build output, cache or a secret.

### Solutions

| Solution | Handle | Selected | Metric |
|---|---|---|---|
| Context Retriever: Cut the corpus Internal Context returns into units, rank the units for the request and return the best within a token budget, or nothing when the request needs no context; every arm answers the same call and is scored on one balanced number. | `context-retriever` | Silent BM25 with a cap of units per file (`bm25_body_silent_capped`) | Balanced score of retrieval on file, topic, orientation, no-context, memory, public-repository and grouping requests, with the index size and the cost of reading sources |
| Focus Context: Read the sources the person configured (a folder of saved cards, a folder of text files, a program's output or a consumer's provider function) into notes, rank the notes at home in the named focus first through the Context Retriever's focus_first arm (soft affinity, ranking only, the scope fence kept), always offer the focus's short overview, add the few best notes to the brief with the rule to use them before searching, and name them in one line on screen. Relevance is decided by a fast-tier judge, never by a word count: the ranking (words, affinity, recency) only orders the candidates, the judge reviews them top down in pages and stops at the first page with nothing relevant, and a judge that cannot answer adds nothing. | `focus-context` | Candidates ranked by words, relevance judged by the fast tier (`llm_judged_focus_context`) | The person's own notes reach the brief, little else, nothing outside the scope |
| Intuition: Offer the closest items to a request, within a budget, and let the Mind take or ignore them. | `intuition` | What was taken for similar requests (`co_taken`) | Unasked items are taken and useful |
| Local File Context: Treat a folder of files as one source with two needs: group its files into cards for recall, and choose which files and folders the work sees first, each measured on its own. | `local-file-context` | Folder view and card builder, called as they are selected (`composition`) | A working folder is ready as context |
| Neural Pathways: Learn from a log of earlier requests which steps repeatedly served an answer, find the earlier requests and declared reads nearest a new request in meaning, offer their steps, and say which may run ahead because they change nothing. | `neural-pathways` | Paths matched by meaning (`matched_paths`) | Offered steps are the steps the request needed |
| Relevant Solutions: Rank the records the request matches in the records' own specification index, carry each match to the solution it belongs to or links to, and add each solution's chain of parents and its dependents. | `relevant-solutions` | Records index (`records_index`) | Solutions needing consideration named, recall first |
| Cards From Files: Group the files that belong together, describe each group, and report which cards an edit has made stale. | `cards-from-files` | Import graph topic cards (`import_graph_topic_cards`) | Balanced score of a builder's cards on file-finding, topic and orientation cases, with the store's size |
| Folder View: Judge each folder by evidence and a table of markers, leave out what is dependency, build, cache, generated, binary or risky and say why, then rank the rest by what the work itself points at; every arm answers the same call and is scored on one number. | `folder-view` | Folders judged by evidence, files ranked by what the work points at (`evidence_ranked`) | Needed files shown within the budget, nothing risky or useless read, what was left out said |

### Implementations

| Implementation | Handle | Where | Sub-intent |
|---|---|---|---|
| BM25 over chunk text | `context-retriever:bm25_body` | [hubofhubs/intelligence/subconscious/context_retriever/lexical.py](context_retriever/lexical.py) |  |
| BM25F over path, title and body | `context-retriever:bm25_fielded` | [hubofhubs/intelligence/subconscious/context_retriever/lexical.py](context_retriever/lexical.py) |  |
| BM25F over whole files | `context-retriever:bm25_whole_files` | [hubofhubs/intelligence/subconscious/context_retriever/lexical.py](context_retriever/lexical.py) |  |
| Latent semantic index | `context-retriever:lsi` | [hubofhubs/intelligence/subconscious/context_retriever/dense.py](context_retriever/dense.py) |  |
| Dense bge-small vectors | `context-retriever:dense_bge_small` | [hubofhubs/intelligence/subconscious/context_retriever/dense.py](context_retriever/dense.py) |  |
| BM25F and dense by rank fusion | `context-retriever:hybrid_rrf` | [hubofhubs/intelligence/subconscious/context_retriever/fusion.py](context_retriever/fusion.py) |  |
| Local feature reranker | `context-retriever:feature_rerank` | [hubofhubs/intelligence/subconscious/context_retriever/fusion.py](context_retriever/fusion.py) |  |
| Feature reranker without priors | `context-retriever:feature_rerank_no_priors` | [hubofhubs/intelligence/subconscious/context_retriever/fusion.py](context_retriever/fusion.py) |  |
| Learned reranker | `context-retriever:learned_rerank` | [hubofhubs/intelligence/subconscious/context_retriever/learned.py](context_retriever/learned.py) |  |
| Hybrid that can say nothing | `context-retriever:abstaining_hybrid` | [hubofhubs/intelligence/subconscious/context_retriever/abstain.py](context_retriever/abstain.py) |  |
| Learned reranker that can say nothing | `context-retriever:abstaining_learned` | [hubofhubs/intelligence/subconscious/context_retriever/abstain.py](context_retriever/abstain.py) |  |
| Model reranker | `context-retriever:llm_rerank` | [hubofhubs/intelligence/subconscious/context_retriever/abstain.py](context_retriever/abstain.py) |  |
| Hybrid that prefers newer items | `context-retriever:abstaining_recency` | [hubofhubs/intelligence/subconscious/context_retriever/aware.py](context_retriever/aware.py) |  |
| Hybrid with soft affinity to the request's focus | `context-retriever:abstaining_affinity` | [hubofhubs/intelligence/subconscious/context_retriever/aware.py](context_retriever/aware.py) |  |
| Hybrid with recency, affinity and supersession | `context-retriever:abstaining_aware` | [hubofhubs/intelligence/subconscious/context_retriever/aware.py](context_retriever/aware.py) |  |
| Hybrid behind a hard focus fence | `context-retriever:abstaining_fenced` | [hubofhubs/intelligence/subconscious/context_retriever/aware.py](context_retriever/aware.py) |  |
| Scan of the live sources | `context-retriever:live_scan` | [hubofhubs/intelligence/subconscious/context_retriever/aware.py](context_retriever/aware.py) |  |
| Whole-item BM25F with the request's focus first | `context-retriever:focus_first` | [hubofhubs/intelligence/subconscious/context_retriever/focus_first.py](context_retriever/focus_first.py) |  |
| Body BM25 and dense by convex combination | `context-retriever:hybrid_convex` | [hubofhubs/intelligence/subconscious/context_retriever/fusion.py](context_retriever/fusion.py) |  |
| BM25 over chunk text that can say nothing | `context-retriever:bm25_body_silent` | [hubofhubs/intelligence/subconscious/context_retriever/silent.py](context_retriever/silent.py) |  |
| Silent BM25 with a cap of units per file | `context-retriever:bm25_body_silent_capped` | [hubofhubs/intelligence/subconscious/context_retriever/capped.py](context_retriever/capped.py) |  |
| Capped silent BM25 over contextual units | `context-retriever:bm25_contextual_capped` | [hubofhubs/intelligence/subconscious/context_retriever/contextual.py](context_retriever/contextual.py) |  |
| Capped silent BM25 that stops at a share of the best score | `context-retriever:bm25_body_silent_trimmed` | [hubofhubs/intelligence/subconscious/context_retriever/trimmed.py](context_retriever/trimmed.py) |  |
| Capped silent BM25 shown without blank and comment lines | `context-retriever:bm25_body_silent_compact` | [hubofhubs/intelligence/subconscious/context_retriever/compact.py](context_retriever/compact.py) |  |
| Capped silent BM25 trimmed at a learned score share and shown compacted | `context-retriever:bm25_compact_trimmed` | [hubofhubs/intelligence/subconscious/context_retriever/compact_trimmed.py](context_retriever/compact_trimmed.py) |  |
| Capped silent BM25 shown compacted and dedented | `context-retriever:bm25_compact_dedent` | [hubofhubs/intelligence/subconscious/context_retriever/compact_dedent.py](context_retriever/compact_dedent.py) |  |
| Capped silent BM25 trimmed at a learned score share and shown dedented | `context-retriever:bm25_dedent_trimmed` | [hubofhubs/intelligence/subconscious/context_retriever/dedent_trimmed.py](context_retriever/dedent_trimmed.py) |  |
| Compact dedented capped silent BM25 with an outline tail | `context-retriever:bm25_outline_tail` | [hubofhubs/intelligence/subconscious/context_retriever/outline_tail.py](context_retriever/outline_tail.py) |  |
| Capped silent BM25 with files ordered by summed evidence | `context-retriever:bm25_file_evidence` | [hubofhubs/intelligence/subconscious/context_retriever/file_evidence.py](context_retriever/file_evidence.py) |  |
| Capped silent BM25 that shows the unit covering most request words | `context-retriever:bm25_unit_coverage` | [hubofhubs/intelligence/subconscious/context_retriever/unit_coverage.py](context_retriever/unit_coverage.py) |  |
| Capped silent BM25 with an outline tail on its own units | `context-retriever:bm25_capped_outline` | [hubofhubs/intelligence/subconscious/context_retriever/capped_outline.py](context_retriever/capped_outline.py) |  |
| Capped outline search that keeps the rarest request word's units in full | `context-retriever:bm25_capped_outline_rare` | [hubofhubs/intelligence/subconscious/context_retriever/capped_outline_rare.py](context_retriever/capped_outline_rare.py) |  |
| Capped outline search that keeps each request word's first tail unit in full | `context-retriever:bm25_capped_outline_novel` | [hubofhubs/intelligence/subconscious/context_retriever/capped_outline_novel.py](context_retriever/capped_outline_novel.py) |  |
| Capped search that fills the room left with outlines | `context-retriever:bm25_capped_outline_fallback` | [hubofhubs/intelligence/subconscious/context_retriever/capped_outline_fallback.py](context_retriever/capped_outline_fallback.py) |  |
| Capped search that outlines only files not yet shown | `context-retriever:bm25_capped_outline_newfile` | [hubofhubs/intelligence/subconscious/context_retriever/capped_outline_newfile.py](context_retriever/capped_outline_newfile.py) |  |
| Fallback outline search with a per-unit floor | `context-retriever:bm25_capped_outline_floor` | [hubofhubs/intelligence/subconscious/context_retriever/capped_outline_floor.py](context_retriever/capped_outline_floor.py) |  |
| Fallback outline search with a per-file floor | `context-retriever:bm25_capped_outline_floorfile` | [hubofhubs/intelligence/subconscious/context_retriever/capped_outline_floorfile.py](context_retriever/capped_outline_floorfile.py) |  |
| Fallback outline search with a floor and named files | `context-retriever:bm25_capped_outline_floorpath` | [hubofhubs/intelligence/subconscious/context_retriever/capped_outline_floorpath.py](context_retriever/capped_outline_floorpath.py) |  |
| Fallback outline search with a floor and rare named files | `context-retriever:bm25_capped_outline_floorpathrare` | [hubofhubs/intelligence/subconscious/context_retriever/capped_outline_floorpathrare.py](context_retriever/capped_outline_floorpathrare.py) |  |
| Fallback outline search with a floor per file kind | `context-retriever:bm25_capped_outline_floorkind` | [hubofhubs/intelligence/subconscious/context_retriever/capped_outline_floorkind.py](context_retriever/capped_outline_floorkind.py) |  |
| Floor outline search that stays silent in a corpus with no history | `context-retriever:bm25_capped_outline_floorgeneric` | [hubofhubs/intelligence/subconscious/context_retriever/capped_outline_floorgeneric.py](context_retriever/capped_outline_floorgeneric.py) |  |
| Floor outline search that learns a silence floor from the corpus's own files | `context-retriever:bm25_capped_outline_floorself` | [hubofhubs/intelligence/subconscious/context_retriever/capped_outline_floorself.py](context_retriever/capped_outline_floorself.py) |  |
| Floor outline search that learns a silence floor from each file asking for the next | `context-retriever:bm25_capped_outline_floorturn` | [hubofhubs/intelligence/subconscious/context_retriever/capped_outline_floorturn.py](context_retriever/capped_outline_floorturn.py) |  |
| Rare named file floor search shown without blank and comment lines | `context-retriever:bm25_capped_outline_floorpathrare_compact` | [hubofhubs/intelligence/subconscious/context_retriever/capped_outline_floorpathrare_compact.py](context_retriever/capped_outline_floorpathrare_compact.py) |  |
| Rare named file floor search whose outline fill stops once the request words are shown | `context-retriever:bm25_capped_outline_floorpathrare_stop` | [hubofhubs/intelligence/subconscious/context_retriever/capped_outline_floorpathrare_stop.py](context_retriever/capped_outline_floorpathrare_stop.py) |  |
| Rare named file floor search with a mean units per file cap where no cap can be learned | `context-retriever:bm25_capped_outline_floorpathrare_memcap` | [hubofhubs/intelligence/subconscious/context_retriever/capped_outline_floorpathrare_memcap.py](context_retriever/capped_outline_floorpathrare_memcap.py) |  |
| Rare named file floor search that stops at the largest score drop where no floor can be learned | `context-retriever:bm25_capped_outline_floorpathrare_gap` | [hubofhubs/intelligence/subconscious/context_retriever/capped_outline_floorpathrare_gap.py](context_retriever/capped_outline_floorpathrare_gap.py) |  |
| Rare named file floor search that keeps the files above the largest drop between file scores where no floor can be learned | `context-retriever:bm25_capped_outline_floorpathrare_filegap` | [hubofhubs/intelligence/subconscious/context_retriever/capped_outline_floorpathrare_filegap.py](context_retriever/capped_outline_floorpathrare_filegap.py) |  |
| Outline search with full units only near the leading file | `context-retriever:bm25_capped_outline_floorpathrare_focus` | [hubofhubs/intelligence/subconscious/context_retriever/capped_outline_floorpathrare_focus.py](context_retriever/capped_outline_floorpathrare_focus.py) |  |
| Nothing gathered | `focus-context:no_context` | [hubofhubs/intelligence/subconscious/focus_context/arms.py](focus_context/arms.py) |  |
| Notes found by the request's words | `focus-context:filesystem_search` | [hubofhubs/intelligence/subconscious/focus_context/arms.py](focus_context/arms.py) |  |
| The configured focus first | `focus-context:configured_focus_context` | [hubofhubs/intelligence/subconscious/focus_context/arms.py](focus_context/arms.py) |  |
| Candidates ranked by words, relevance judged by the fast tier | `focus-context:llm_judged_focus_context` | [hubofhubs/intelligence/subconscious/focus_context/arms.py](focus_context/arms.py) |  |
| Window and status first, rare words, then representatives | `focus-context:ranked_window_focus_context` | [hubofhubs/intelligence/subconscious/focus_context/arms.py](focus_context/arms.py) |  |
| Nearest items by wording | `intuition:nearest_cards` | [hubofhubs/intelligence/subconscious/intuition/nearest_cards.py](intuition/nearest_cards.py) |  |
| What was taken for similar requests | `intuition:co_taken` | [hubofhubs/intelligence/subconscious/intuition/co_taken.py](intuition/co_taken.py) |  |
| Folder view and card builder, called as they are selected | `local-file-context:composition` | [hubofhubs/intelligence/subconscious/local_file_context/flow.py](local_file_context/flow.py) |  |
| No pathway | `neural-pathways:no_pathway` | [hubofhubs/intelligence/subconscious/neural_pathways/no_pathway.py](neural_pathways/no_pathway.py) |  |
| Strengthened paths | `neural-pathways:strengthened_paths` | [hubofhubs/intelligence/subconscious/neural_pathways/strengthened_paths.py](neural_pathways/strengthened_paths.py) |  |
| Paths matched by meaning | `neural-pathways:matched_paths` | [hubofhubs/intelligence/subconscious/neural_pathways/matched_paths.py](neural_pathways/matched_paths.py) |  |
| Records index | `relevant-solutions:records_index` | [hubofhubs/intelligence/subconscious/relevant_solutions/records_index.py](relevant_solutions/records_index.py) |  |
| Records index, then a cheap model | `relevant-solutions:records_then_model` | [hubofhubs/intelligence/subconscious/relevant_solutions/records_then_model.py](relevant_solutions/records_then_model.py) |  |
| Model-written topic cards | `cards-from-files:llm_topic_cards` | [hubofhubs/intelligence/subconscious/local_file_context/cards_from_files/cards_from_files.py](local_file_context/cards_from_files/cards_from_files.py) |  |
| One card per file | `cards-from-files:per_file_symbols` | [hubofhubs/intelligence/subconscious/local_file_context/cards_from_files/cards_from_files.py](local_file_context/cards_from_files/cards_from_files.py) |  |
| Graphify file groups | `cards-from-files:graphify_files` | [hubofhubs/intelligence/subconscious/local_file_context/cards_from_files/cards_from_graphify.py](local_file_context/cards_from_files/cards_from_graphify.py) |  |
| File plus topic cards | `cards-from-files:file_plus_topic_cards` | [hubofhubs/intelligence/subconscious/local_file_context/cards_from_files/cards_from_files.py](local_file_context/cards_from_files/cards_from_files.py) |  |
| Topic cards replay | `cards-from-files:topic_cards_replay` | [hubofhubs/intelligence/subconscious/local_file_context/cards_from_files/cards_from_files.py](local_file_context/cards_from_files/cards_from_files.py) |  |
| Cochange topic cards | `cards-from-files:cochange_topic_cards` | [hubofhubs/intelligence/subconscious/local_file_context/cards_from_files/cards_from_topics.py](local_file_context/cards_from_files/cards_from_topics.py) |  |
| Import graph topic cards | `cards-from-files:import_graph_topic_cards` | [hubofhubs/intelligence/subconscious/local_file_context/cards_from_files/cards_from_topics.py](local_file_context/cards_from_files/cards_from_topics.py) |  |
| Names, whole folder, shared words (the harness as it was) | `folder-view:ported_baseline` | [hubofhubs/intelligence/subconscious/local_file_context/folder_view/ported_baseline.py](local_file_context/folder_view/ported_baseline.py) |  |
| Folders judged by evidence, files ranked by what the work points at | `folder-view:evidence_ranked` | [hubofhubs/intelligence/subconscious/local_file_context/folder_view/evidence_ranked.py](local_file_context/folder_view/evidence_ranked.py) |  |
| Evidence candidates, then one cheap model call | `folder-view:model_pick` | [hubofhubs/intelligence/subconscious/local_file_context/folder_view/model_pick.py](local_file_context/folder_view/model_pick.py) |  |

### Metrics

- Balanced score of retrieval on file, topic, orientation, no-context, memory, public-repository and grouping requests, with the index size and the cost of reading sources (`metric-context-retriever`): An arm is judged by one number: whether what a request needs is among the units shown within a fixed token budget, in the right order, without noise tokens (an outdated fact counts as noise), nothing is shown when nothing is needed, and the arm does not read the sources at request time, at an index size, price and time a consumer would pay. The general methods of retrieval are measured, not one consumer's needs.; `esoi run context_retrieval --impl bm25_body; esoi run context_retrieval --impl bm25_fielded; esoi run context_retrieval --impl bm25_whole_files; esoi run context_retrieval --impl lsi; esoi run context_retrieval --impl dense_bge_small; esoi run context_retrieval --impl hybrid_rrf; esoi run context_retrieval --impl feature_rerank; esoi run context_retrieval --impl feature_rerank_no_priors; esoi run context_retrieval --impl learned_rerank; esoi run context_retrieval --impl abstaining_hybrid; esoi run context_retrieval --impl abstaining_learned; esoi run context_retrieval --impl abstaining_recency; esoi run context_retrieval --impl abstaining_affinity; esoi run context_retrieval --impl abstaining_aware; esoi run context_retrieval --impl abstaining_fenced; esoi run context_retrieval --impl live_scan; esoi run context_retrieval --impl llm_rerank`
- The person's own notes reach the brief, little else, nothing outside the scope (`metric-focus-context`): The notes a request needs from the person's saved notes about their focus are in the brief, with few others, and no note outside the person's scope is shown; a request about something else gets next to nothing. What the judge is shown is scored too: a request is justified a number of pages of candidates (one for a request nothing bears on, two for one standing note, three for the focus, four for ten relevant notes), reviewing more costs score and a standing note the review stops short of is missed recall.; `esoi run focus_context --impl no_context; esoi run focus_context --impl filesystem_search; esoi run focus_context --impl configured_focus_context; esoi run focus_context --impl llm_judged_focus_context --max-calls 700 (FOCUS_CONTEXT_JUDGE=scripted for the model-free plumbing stage)`
- Unasked items are taken and useful (`metric-intuition`): An offered item is useful often enough that it is kept, and nothing is offered when nothing bears on the request.; `esoi run intuition --impl nearest_cards; esoi run intuition --impl co_taken`
- A working folder is ready as context (`metric-local-file-context`): The cards built from a folder serve the questions asked about it, and the files shown first are the ones the work needs, with nothing risky read.; `none`
- Offered steps are the steps the request needed (`metric-neural-pathways`): The steps offered for a request are the ones it needed, learned from earlier requests that met their goal, and none from a failed run, a faded path, a single exploration, a dissimilar request or another scope.; `esoi run neural_pathways --impl no_pathway; esoi run neural_pathways --impl strengthened_paths`
- Solutions needing consideration named, recall first (`metric-relevant-solutions`): Every solution a request needs considered is named, and few that do not, at what cost.; `esoi run relevant_solutions --impl records_index; esoi run relevant_solutions --impl records_then_model`
- Balanced score of a builder's cards on file-finding, topic and orientation cases, with the store's size (`metric-cards-from-files`): A card groups information on one topic from many files, so a card builder is judged by one number: whether its cards serve a mix of cases (finding a file, the files a topic task needed, the neighbourhood of a file) from a store small enough to be topic cards, at a price in money and time a team would pay.; `esoi run cards_from_files --impl llm_topic_cards; esoi run cards_from_files --impl topic_cards_replay; esoi run cards_from_files --impl cochange_topic_cards; esoi run cards_from_files --impl import_graph_topic_cards; esoi run cards_from_files --impl file_plus_topic_cards; esoi run cards_from_files --impl per_file_symbols; esoi run cards_from_files --impl graphify_files`
- Needed files shown within the budget, nothing risky or useless read, what was left out said (`metric-folder-view`): The files a piece of work needs are among the first shown within a fixed budget, with little else; no file of a credentials, backup or private folder, and no dependency, build or cache file, is shown unasked; a file the goal names inside a risky folder comes back flagged and not shown; and the folders left out are listed.; `esoi run folder_view --impl ported_baseline; esoi run folder_view --impl evidence_ranked; esoi run folder_view --impl model_pick`


*Generated from the CSV files beside this page by `esoi readmes`. Edit the CSV files, not this page.*
