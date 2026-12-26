# cards_from_files

Breadcrumb: [Top](../../../../../esoi/README.md) > [Intelligence](../../../README.md) > [The Subconscious](../../README.md) > [Provide local file context](../README.md) > cards_from_files

Part of [Provide local file context](../README.md)

## [Propose cards from files](README.md) ([`propose-cards-from-files`](SPECS.md#propose-cards-from-files))

**Purpose:** Propose the cards a folder of files needs, in the card store record shape, for the Subconscious to keep and recall.

**Approach:** Group the files that belong together, describe each group, and report which cards an edit has made stale.

**Out of scope:** Keeping the cards (Card Store does that) and reading or writing files in general (Read Files and File Editing do that).

- **Problems:**
  - **[Files without cards](SPECS.md#hprob-files-without-cards):** A consumer whose knowledge lives in files has no cards for it until something writes them, and cards written once go stale as the files change.
- **Ideals:**
  - **[Proportionate, current cards](../SPECS.md#hideal-cards-proportionate-and-current):** A folder's cards cover what is in it, about one card per thing people ask about, and change when the files change.
- **Uses:** [Call a vendor's model](../../../../world/model_plumbing/vendor_model_caller/README.md)
- **Used by:** [Provide local file context](../README.md), [Prepare information for the Mind](../../../SPECS.md#prepare-information-for-the-mind)
- **Entry call:** `hubofhubs.run("propose-cards-from-files", {'root': '.', 'files': [], 'existing': {}})`
- **Selected implementation:** **[Import Graph Topic Cards](SPECS.md#propose-cards-from-filesimport_graph_topic_cards):** Topic cards from the import graph: files that import each other are one card (at most ``cap`` files, a file in one card), the most connected pairs first; files that import nothing in the corpus get folder cards when ``backfill`` is true.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-propose-cards-from-files):** Per builder, the balanced score (accuracy, cost and time; [balance.cards_from_files]), one number per arm per stage. The case set mixes three kinds with the weights of evaluation/cards_from_files/mix.py: the file-finding tasks (right when the needed file is among the first three files of the view), topic tasks taken from the git history of the consumer whose subject names no file or identifier (right when half of the files the commit changed are inside the first three cards; a builder learns only from older commits), and the orientation proxy (right when a file of the target's folder is among the first three files). Store size is a term of the number: a store near one card per file, or over the card limit of the store, gives up that share of every case, so a card per file scores nothing and is a baseline, never promoted. The view is the picked cards in rank order, each card's files in the builder's own order. In the details: each kind's raw result and counted cases, the store penalty and cards per file, the topic coverage of the first card and of the first three, their noise and bundling across folders, cards built, the build's id, its model calls, tokens, cost and seconds (charged to the first scored case), and the cost of bootstrapping from the sources, which belongs to the builder and not to a retrieval arm: the files and megabytes the build read under the corpus root, the reads per file ingested, and for a builder that calls no model the reads and seconds of a refresh over the unchanged corpus and their share of the full build's (1.0 is a full rescan, a small share is an incremental refresh). Cannot see: The cases ask about one Python repository, so a builder good at prose folders is not measured; subjects are developer language written for a commit, some files were renamed later, and the corpus is the pinned state while the topic tasks are earlier; the selector is keyword IDF, not production's hybrid, because the vector half needs an authorized embedding run; coverage is the right files in front of the reader, not an answer found; the mix and the store penalty are set by value and a later set of real inputs should calibrate them; the build's source reads are reported and not yet priced into the number (the corpus is a local folder, so a read is cheap here), and the staleness lag of a changed source is not measured because the corpus is pinned; the library's balanced score has three terms, so the store term is applied to the accuracy inside the scorer.
  - **Formula:** [(measurement-harness, 0.25), (reference-set-check, 0.25), (resource-metering, 0.25), (when-metrics-are-run, 0.25)]
  - **Measured by:**
    - **[measurement-harness](../../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[reference-set-check](../../../../self/integrity/measuring_methods/SPECS.md#reference-set-check)**
    - **[resource-metering](../../../../self/integrity/measuring_methods/SPECS.md#resource-metering)**
    - **[when-metrics-are-run](../../../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)**
- Implemented by: [`hubofhubs/intelligence/subconscious/local_file_context/cards_from_files/__init__.py`](__init__.py), [`hubofhubs/intelligence/subconscious/local_file_context/cards_from_files/cards_dataset.py`](cards_dataset.py), [`hubofhubs/intelligence/subconscious/local_file_context/cards_from_files/cards_from_files.py`](cards_from_files.py), [`hubofhubs/intelligence/subconscious/local_file_context/cards_from_files/cards_from_graphify.py`](cards_from_graphify.py), [`hubofhubs/intelligence/subconscious/local_file_context/cards_from_files/cards_from_topics.py`](cards_from_topics.py), [`hubofhubs/intelligence/subconscious/local_file_context/cards_from_files/context_card_dedup.py`](context_card_dedup.py), [`hubofhubs/intelligence/subconscious/local_file_context/cards_from_files/conversation_card_builder.py`](conversation_card_builder.py), [`hubofhubs/intelligence/subconscious/local_file_context/cards_from_files/conversation_format.py`](conversation_format.py) and 418 more

### Top implementations of Propose cards from files

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Import Graph Topic Cards (`import_graph_topic_cards`) | score 0.61 (112 of 252 cases) | free | selected |
| 2 | Cochange Topic Cards (`cochange_topic_cards`) | score 0.58 (102 of 252 cases) | free |  |
| 3 | Topic Cards Replay (`topic_cards_replay`) | score 0.42 (42 of 252 cases) | free |  |

How sure: not yet. The lead of `import_graph_topic_cards` over `cochange_topic_cards`, `file_plus_topic_cards`, `llm_topic_cards`, `per_file_symbols`, `topic_cards_replay` could be chance, and more cases would settle it.

7 more compared; the full list is in the results log.

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-propose-cards-from-files)**. Per builder, the balanced score (accuracy, cost and time; [balance.cards_from_files]), one number per arm per stage.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## [Group overlapping topic cards](README.md) ([`group-overlapping-topic-cards`](SPECS.md#group-overlapping-topic-cards))

**Purpose:** Decide which topic cards of a candidate cluster describe one concept, so they can be merged into one card.

**Approach:** Give the model the numbered cards of one candidate cluster as data and have it fill one input: the groups of card numbers that describe the same concept, each card in exactly one group.

**Out of scope:** Finding the candidate clusters (keyword overlap does that) and merging the cards of a group (the merge helper does that).

- **Problems:**
  - **[Files without cards](SPECS.md#hprob-files-without-cards):** A consumer whose knowledge lives in files has no cards for it until something writes them, and cards written once go stale as the files change.
  - **[Prompts written by hand at each call site](../../../../world/model_plumbing/SPECS.md#hprob-prompts-written-by-hand):** When each call site writes its own prompt text, the same parts (the question, what each value means, how sure the model is, the reply shape) are written again in each, in different words, and none of them can be rated or improved with the others.
- **Ideals:**
  - **[Every prompt is a solution](../../../../world/model_plumbing/SPECS.md#hideal-every-prompt-is-a-solution):** A prompt is the application of a solution, so it has the solution's purpose, interface, risks and metric, and nothing about it is written twice.
- **Uses:** [Form a prompt from its solution](../../../../world/model_plumbing/solution_prompts/README.md)
- **Used by:** [Prepare information for the Mind](../../../SPECS.md#prepare-information-for-the-mind)
- **Entry call:** `hubofhubs.run("group-overlapping-topic-cards", {'cards': 'Card 1: a'})`
- **Selected implementation:** **[Formed Prompt](SPECS.md#group-overlapping-topic-cardsformed_prompt):** The prompt is formed from this solution's own row by the core, with the numbered cards given and the groups asked.
- **Metric:** **[Overlapping cards are grouped](SPECS.md#metric-for-group-overlapping-topic-cards):** The prompt of Group overlapping topic cards, rated by Rate a prompt solution, and the behaviour of reading groups from a scripted reply in the written cases: only a grouping that covers every card exactly once is used. Cannot see: how a real model groups real cards.
  - **Formula:** [(scripted-check, 0.5), (measurement-harness, 0.5)]
  - **Measured by:**
    - **[scripted-check](../../../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[measurement-harness](../../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
- Implemented by: [`hubofhubs/intelligence/subconscious/local_file_context/cards_from_files/__init__.py`](__init__.py), [`hubofhubs/intelligence/subconscious/local_file_context/cards_from_files/cards_dataset.py`](cards_dataset.py), [`hubofhubs/intelligence/subconscious/local_file_context/cards_from_files/cards_from_files.py`](cards_from_files.py), [`hubofhubs/intelligence/subconscious/local_file_context/cards_from_files/cards_from_graphify.py`](cards_from_graphify.py), [`hubofhubs/intelligence/subconscious/local_file_context/cards_from_files/cards_from_topics.py`](cards_from_topics.py), [`hubofhubs/intelligence/subconscious/local_file_context/cards_from_files/context_card_dedup.py`](context_card_dedup.py), [`hubofhubs/intelligence/subconscious/local_file_context/cards_from_files/conversation_card_builder.py`](conversation_card_builder.py), [`hubofhubs/intelligence/subconscious/local_file_context/cards_from_files/conversation_format.py`](conversation_format.py) and 418 more

### Top implementations of Group overlapping topic cards

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Formed Prompt (`formed_prompt`) | score 1.00 (7 of 7 cases) | free | selected |

**How it is scored:** **[Overlapping cards are grouped](SPECS.md#metric-for-group-overlapping-topic-cards)**. The prompt of Group overlapping topic cards, rated by Rate a prompt solution, and the behaviour of reading groups from a scripted reply in the written cases: only a grouping that covers every card exactly once is used.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Model-Written Topic Cards](SPECS.md#propose-cards-from-filesllm_topic_cards)** | `propose-cards-from-files:llm_topic_cards` | Walks the folder, picks representative files per area and asks a model to propose topic cards that name what people ask about, then removes duplicates. | [`cards_from_files.py`](cards_from_files.py) |  | [Call a vendor's model](../../../../world/model_plumbing/vendor_model_caller/README.md) |
| **[One Card per File](SPECS.md#propose-cards-from-filesper_file_symbols)** | `propose-cards-from-files:per_file_symbols` | BASELINE for finding a file: one card per source file, described by its docstrings and symbols. A floor to beat on file finding, not a card builder: a card per file is an index of files and is not what a card store keeps. | [`cards_from_files.py`](cards_from_files.py) |  | none |
| **[Graphify File Groups](SPECS.md#propose-cards-from-filesgraphify_files)** | `propose-cards-from-files:graphify_files` | Runs Graphify's code-only extraction, collapses its symbol graph to a graph of files, and makes one card per community of files. | [`cards_from_graphify.py`](cards_from_graphify.py) |  | none |
| **[File Plus Topic Cards](SPECS.md#propose-cards-from-filesfile_plus_topic_cards)** | `propose-cards-from-files:file_plus_topic_cards` | The one-card-per-file floor plus the persisted topic cards (their ids prefixed ``topic-``): the selector can pick a file's own card or a topic card, whichever ranks higher for the task. No model is called. | [`cards_from_files.py`](cards_from_files.py) |  | none |
| **[Topic Cards Replay](SPECS.md#propose-cards-from-filestopic_cards_replay)** | `propose-cards-from-files:topic_cards_replay` | The topic cards of one recorded paid build of ``llm_topic_cards``, returned as recorded: a replay, not a new build. It calls no model. | [`cards_from_files.py`](cards_from_files.py) |  | none |
| **[Cochange Topic Cards](SPECS.md#propose-cards-from-filescochange_topic_cards)** | `propose-cards-from-files:cochange_topic_cards` | Topic cards from co-change: files changed together in at least ``min_support`` commits of a recorded history are one card (at most ``cap`` files, a file in one card); the commit subjects that changed them together are the card's topic words; files with no co-change get folder cards when ``backfill`` is true. | [`cards_from_topics.py`](cards_from_topics.py) |  | none |
| **[Import Graph Topic Cards](SPECS.md#propose-cards-from-filesimport_graph_topic_cards)** | `propose-cards-from-files:import_graph_topic_cards` | Topic cards from the import graph: files that import each other are one card (at most ``cap`` files, a file in one card), the most connected pairs first; files that import nothing in the corpus get folder cards when ``backfill`` is true. | [`cards_from_topics.py`](cards_from_topics.py) | selected | none |
| **[Formed Prompt](SPECS.md#group-overlapping-topic-cardsformed_prompt)** | `group-overlapping-topic-cards:formed_prompt` | The prompt is formed from this solution's own row by the core, with the numbered cards given and the groups asked. | [`context_card_dedup.py`](context_card_dedup.py) | selected | [Form a prompt from its solution](../../../../world/model_plumbing/solution_prompts/README.md) |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-propose-cards-from-files):** Per builder, the balanced score (accuracy, cost and time; [balance.cards_from_files]), one number per arm per stage. The case set mixes three kinds with the weights of evaluation/cards_from_files/mix.py: the file-finding tasks (right when the needed file is among the first three files of the view), topic tasks taken from the git history of the consumer whose subject names no file or identifier (right when half of the files the commit changed are inside the first three cards; a builder learns only from older commits), and the orientation proxy (right when a file of the target's folder is among the first three files). Store size is a term of the number: a store near one card per file, or over the card limit of the store, gives up that share of every case, so a card per file scores nothing and is a baseline, never promoted. The view is the picked cards in rank order, each card's files in the builder's own order. In the details: each kind's raw result and counted cases, the store penalty and cards per file, the topic coverage of the first card and of the first three, their noise and bundling across folders, cards built, the build's id, its model calls, tokens, cost and seconds (charged to the first scored case), and the cost of bootstrapping from the sources, which belongs to the builder and not to a retrieval arm: the files and megabytes the build read under the corpus root, the reads per file ingested, and for a builder that calls no model the reads and seconds of a refresh over the unchanged corpus and their share of the full build's (1.0 is a full rescan, a small share is an incremental refresh). Cannot see: The cases ask about one Python repository, so a builder good at prose folders is not measured; subjects are developer language written for a commit, some files were renamed later, and the corpus is the pinned state while the topic tasks are earlier; the selector is keyword IDF, not production's hybrid, because the vector half needs an authorized embedding run; coverage is the right files in front of the reader, not an answer found; the mix and the store penalty are set by value and a later set of real inputs should calibrate them; the build's source reads are reported and not yet priced into the number (the corpus is a local folder, so a read is cheap here), and the staleness lag of a changed source is not measured because the corpus is pinned; the library's balanced score has three terms, so the store term is applied to the accuracy inside the scorer. (leader `import_graph_topic_cards`, 112 of 252 cases)
- **[Overlapping cards are grouped](SPECS.md#metric-for-group-overlapping-topic-cards):** The prompt of Group overlapping topic cards, rated by Rate a prompt solution, and the behaviour of reading groups from a scripted reply in the written cases: only a grouping that covers every card exactly once is used. Cannot see: how a real model groups real cards. (leader `formed_prompt`, 7 of 7 cases)

## Problems

- **[Files without cards](SPECS.md#hprob-files-without-cards):** A consumer whose knowledge lives in files has no cards for it until something writes them, and cards written once go stale as the files change.

## Where to go next

- Up: [hubofhubs/intelligence/subconscious/local_file_context](../README.md)
- Intent: [The Subconscious](../../README.md)
- Repository: [top README](../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
