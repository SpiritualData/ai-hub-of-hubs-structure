# Specifications of cards_from_files

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Finding and preparing information for the Mind](../../SPECS.md#subconscious)

## Problems

### hprob-files-without-cards

<!-- esoi-base: name=3c26e91d description=25d54adf who_has_it=74f646ef significance=d5ac1724 impediment=2489d812 workarounds=94665a50 solution_ids=4871c0da ideal_ids=3b2d9513 parent_problem_ids=64e5f6f4 -->

**Name**: Files without cards

**Description**: A consumer whose knowledge lives in files has no cards for it until something writes them, and cards written once go stale as the files change.

**Who has it**: Any team that points an AI at a repository or a folder of documents; Quest AI's lanes are the first consumer.

**Significance**: Recall can only return what the store holds: a store that is empty, bloated or stale sends the AI to read whole folders or to act on old facts.

**Impediment**: Good grouping needs to know what belongs together. A model can judge that but costs money on every build; structure-only tools are free but group by calls and imports, which may not match how people ask.

**Workarounds**: Quest AI's model-written topic cards; one card per source file in its evaluation; code graphs such as Graphify; repository maps such as Aider's.

**Solution ids**:
- [cards-from-files](#cards-from-files) (Cards From Files)

**Ideal ids**:
- [hideal-cards-proportionate-and-current](../SPECS.md#hideal-cards-proportionate-and-current) (Proportionate, current cards)

**Parent problem ids**:
- [HP2](../../../../SPECS.md#hp2) (Parts not compared on the job at hand)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints.

## Solutions

### cards-from-files

<!-- esoi-base: name=933c1d5a description=0063a6fd purpose=78107884 approach=f3162d44 out_of_scope=a53d2fb9 measures_of_success=5a0ffc30 milestones=e3e6f113 knowledge=a6febe79 parameters=a2e3c319 inputs=7366cfd3 outputs=5c5e50b2 effects=2b6961be usage_notes=f97ce4a9 application_question=5dab39c8 problem_ids=1b94ac86 ideal_ids=3b2d9513 metric_ids=85efedc6 implementations=91c66dd1 interface_name=1e02ad9b selected=a855843d authoritative_metric_id=85efedc6 delegates_to=4c1f88ec milestones_sentence=062187c9 -->

> Chosen now: [Import graph topic cards](#cards-from-filesimport_graph_topic_cards) (it is the one selected and the metric determines it best, 112 of 252 cases).

**Name**: Cards From Files

**Description**: Proposes a proportionate, current set of cards for material a consumer already keeps in files, without writing them.

**Purpose**: Propose the cards a folder of files needs, in the card store record shape, for the Subconscious to keep and recall.

**Approach**: Group the files that belong together, describe each group, and report which cards an edit has made stale.

**Out of scope**: Keeping the cards (Card Store does that) and reading or writing files in general (Read Files and File Editing do that).

**Measures of success**: The files a piece of work needed are inside the first cards the fixed selector picks, with little noise and with files of more than one folder bundled when the task spans them, from a store of at most 0.25 cards per file, at a price per build a team would pay.

**Milestones**:
- selected-builder-s [metric=metric-cards-from-files@tier-5]
  - **Sentence**: The selected builder's balanced score on the mixed pinned cases is at least that of every free topic builder, with a store far below one card per file (metric-cards-from-files).

**Knowledge**:
- Code graphs and repository maps group code by its call and import structure without a model; topic cards a model writes add the names a person would search for. *(best guess; the solution's knowledge field of cards-from-files, migrated 2026-11-08)* <!-- k-cards-from-files-1 -->
- A card groups information on one topic from many files and sources; a card per file is an index of files, so per_file_symbols and the degenerate groupings are baselines for file finding and never builders to ship. *(best guess; the solution's knowledge field of cards-from-files, migrated 2026-11-08)* <!-- k-cards-from-files-2 -->
- The earlier selection of per_file_symbols came from the file-finding metric, whose cases have one needed file each and so favour a card per file by construction; that metric alone was ill-posed for this solution. *(best guess; the solution's knowledge field of cards-from-files, migrated 2026-11-08)* <!-- k-cards-from-files-3 -->
- Its cases are now one kind of a mixed set with topic cases and a store-size term, and the selection is back on llm_topic_cards until that one number decides. *(best guess; the solution's knowledge field of cards-from-files, migrated 2026-11-08)* <!-- k-cards-from-files-4 -->

**Parameters**: The model provider, for a builder that calls one.

**Inputs**: A folder root, the list of files to read, and the cards already kept for it.

**Outputs**: Cards in the card-store record shape (grouping, summary, keywords, files with their hashes), and the ids of kept cards whose files changed.

**Effects**: Reads files; writes nothing (the caller writes through card-store).

**Usage notes**: Run it for a first index and after edits, passing the cards already kept so a builder skips covered files. The per-file builder is the free floor; a builder that calls a model has to buy its price in accuracy on the balanced score. The per-file builder is a baseline for finding one file, not a card builder. The free topic builders (cochange_topic_cards, import_graph_topic_cards, the replay of the saved paid build) are scored for free; docs/how-to/iterate-on-card-builders-without-repeating-model-calls.md says how to iterate before any paid run.

**Application question**: What folder do you want turned into cards, and what files in it should be read?

**Problem ids**:
- [hprob-files-without-cards](#hprob-files-without-cards) (Files without cards)

**Ideal ids**:
- [hideal-cards-proportionate-and-current](../SPECS.md#hideal-cards-proportionate-and-current) (Proportionate, current cards)

**Metric ids**:
- [metric-cards-from-files](#metric-cards-from-files)

**Implementations**:
- [llm_topic_cards](#cards-from-filesllm_topic_cards) (Model-written topic cards)
- [per_file_symbols](#cards-from-filesper_file_symbols) (One card per file)
- [graphify_files](#cards-from-filesgraphify_files) (Graphify file groups)
- [file_plus_topic_cards](#cards-from-filesfile_plus_topic_cards) (File plus topic cards)
- [topic_cards_replay](#cards-from-filestopic_cards_replay) (Topic cards replay)
- [cochange_topic_cards](#cards-from-filescochange_topic_cards) (Cochange topic cards)
- [import_graph_topic_cards](#cards-from-filesimport_graph_topic_cards) (Import graph topic cards)

**Interface name**: CardsFromFiles

**Selected**: [import_graph_topic_cards](#cards-from-filesimport_graph_topic_cards) (Import graph topic cards)

**Authoritative metric id**: [metric-cards-from-files](#metric-cards-from-files)

**Delegates to**:
- [card-store](../../../../body/internal_context/card_store/SPECS.md#card-store) (Card Store)
- [read-files](../../../../world/tools/file_reading/SPECS.md#read-files) (File Reading)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Tags**: text` to fill one): Tags, Change driver.

## Implementations

### cards-from-files:llm_topic_cards

<!-- esoi-base: solution_id=4871c0da name=9f177e13 description=ebfe8b49 advantages=45391036 disadvantages=6a0de34d artifacts=99099f60 uses_solution_ids=9f13165c -->

**Solution id**: [cards-from-files](#cards-from-files) (Cards From Files)

**Name**: Model-written topic cards

**Description**: Walks the folder, picks representative files per area and asks a model to propose topic cards that name what people ask about, then removes duplicates.

**Advantages**: Cards carry the words a person would search for, which no structure-only tool can know.

**Disadvantages**: Costs model calls on every build, and its grouping depends on the model and the sampled files.

**Artifacts**:
- [hubofhubs/intelligence/subconscious/local_file_context/cards_from_files/cards_from_files.py](cards_from_files.py)

**Uses solution ids**:
- [vendor-model-caller](../../../../world/model_plumbing/vendor_model_caller/SPECS.md#vendor-model-caller) (Vendor Model Caller)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent.

### cards-from-files:per_file_symbols

<!-- esoi-base: solution_id=4871c0da name=dd7050ad description=13382940 advantages=37631d10 disadvantages=9e87c451 artifacts=99099f60 -->

**Solution id**: [cards-from-files](#cards-from-files) (Cards From Files)

**Name**: One card per file

**Description**: BASELINE for finding a file: one card per source file, described by its docstrings and symbols. A floor to beat on file finding, not a card builder: a card per file is an index of files and is not what a card store keeps.

**Advantages**: Free, deterministic and fast; a file is never hidden behind a group.

**Disadvantages**: As many cards as files (above the cap of the topic-needs metric), and no grouping, so a question about a topic has to hit the right file's own words.

**Artifacts**:
- [hubofhubs/intelligence/subconscious/local_file_context/cards_from_files/cards_from_files.py](cards_from_files.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### cards-from-files:graphify_files

<!-- esoi-base: solution_id=4871c0da name=adbcb0ed description=6c1c3dc4 advantages=f4f78165 disadvantages=8477d49b artifacts=6651d9d4 -->

**Solution id**: [cards-from-files](#cards-from-files) (Cards From Files)

**Name**: Graphify file groups

**Description**: Runs Graphify's code-only extraction, collapses its symbol graph to a graph of files, and makes one card per community of files.

**Advantages**: Free and offline (tree-sitter, no model); groups files by real calls, imports and inheritance.

**Disadvantages**: Groups by structure, not by how people ask; group sizes are uneven, and it adds a pinned third-party dependency.

**Artifacts**:
- [hubofhubs/intelligence/subconscious/local_file_context/cards_from_files/cards_from_graphify.py](cards_from_graphify.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### cards-from-files:file_plus_topic_cards

<!-- esoi-base: solution_id=4871c0da name=f41c500b description=b48445c8 advantages=8f26d0e3 disadvantages=5c39326a artifacts=99099f60 -->

**Solution id**: [cards-from-files](#cards-from-files) (Cards From Files)

**Name**: File plus topic cards

**Description**: The one-card-per-file floor plus the persisted topic cards (their ids prefixed ``topic-``): the selector can pick a file's own card or a topic card, whichever ranks higher for the task. No model is called.

**Advantages**: Free; keeps every file reachable through its own card and adds the topic names a model wrote, which a file card lacks.

**Disadvantages**: The topic cards are one recorded build of the pinned corpus, so it runs only on that corpus; a new corpus needs a new paid build of llm_topic_cards first. It keeps a card per file, so its store is above the cap of the topic-needs metric.

**Artifacts**:
- [hubofhubs/intelligence/subconscious/local_file_context/cards_from_files/cards_from_files.py](cards_from_files.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### cards-from-files:topic_cards_replay

<!-- esoi-base: solution_id=4871c0da name=c3288ce3 description=5be052e9 advantages=e2278d7b disadvantages=5a46d9cf artifacts=99099f60 -->

**Solution id**: [cards-from-files](#cards-from-files) (Cards From Files)

**Name**: Topic cards replay

**Description**: The topic cards of one recorded paid build of ``llm_topic_cards``, returned as recorded: a replay, not a new build. It calls no model.

**Advantages**: Free and exact: it reproduces the recorded result of the paid build, so the number can be checked without paying again.

**Disadvantages**: Not a builder for any other corpus: it refuses one, and its cards cover only 102 of the 892 files, so it is a record of what the paid build scored and not a builder to ship.

**Artifacts**:
- [hubofhubs/intelligence/subconscious/local_file_context/cards_from_files/cards_from_files.py](cards_from_files.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### cards-from-files:cochange_topic_cards

<!-- esoi-base: solution_id=4871c0da name=e1182d56 description=dcfffc70 advantages=3b4d0cc3 disadvantages=c06a6ade artifacts=31ba6571 -->

**Solution id**: [cards-from-files](#cards-from-files) (Cards From Files)

**Name**: Cochange topic cards

**Description**: Topic cards from co-change: files changed together in at least ``min_support`` commits of a recorded history are one card (at most ``cap`` files, a file in one card); the commit subjects that changed them together are the card's topic words; files with no co-change get folder cards when ``backfill`` is true.

**Advantages**: Free, deterministic and fast; groups files by the work people really did on them together and names each card in the words of the commits that changed them; every card is within a size cap and a file is in one card, so the store stays far under a card per file.

**Disadvantages**: Needs a history of changes to learn from and knows nothing of a file that never changed with another; files with no co-change fall back to folder cards.

**Artifacts**:
- [hubofhubs/intelligence/subconscious/local_file_context/cards_from_files/cards_from_topics.py](cards_from_topics.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### cards-from-files:import_graph_topic_cards

<!-- esoi-base: solution_id=4871c0da name=240fc6fa description=95c465a4 advantages=21734e11 disadvantages=43b832d6 artifacts=31ba6571 -->

**Solution id**: [cards-from-files](#cards-from-files) (Cards From Files)

**Name**: Import graph topic cards

**Description**: Topic cards from the import graph: files that import each other are one card (at most ``cap`` files, a file in one card), the most connected pairs first; files that import nothing in the corpus get folder cards when ``backfill`` is true.

**Advantages**: Free, deterministic and needs only the source it is handed (no history, no model); groups files that import each other, which is how code is wired into a topic.

**Disadvantages**: Groups by structure and not by how people ask, so a card carries no topic words beyond its files' own; files that import nothing in the corpus fall back to folder cards.

**Artifacts**:
- [hubofhubs/intelligence/subconscious/local_file_context/cards_from_files/cards_from_topics.py](cards_from_topics.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

## Metrics

### metric-cards-from-files

<!-- esoi-base: record=21b33b40 cascading_conditionals=b7e9d1e2 cascading_conditionals_when=2a28385d solution_ids=4871c0da measuring_solution_ids=b3bcafd0 parameters=881708e8 ideal_ids=3b2d9513 command=e272d93e parent_metric_ids=5c0b922b -->

**Name**:

**Purpose**:

**Record**: Per builder, the balanced score (accuracy, cost and time; [balance.cards_from_files]), one number per arm per stage. The case set mixes three kinds with the weights of evaluation/cards_from_files/mix.py: the file-finding tasks (right when the needed file is among the first three files of the view), topic tasks taken from the git history of the consumer whose subject names no file or identifier (right when half of the files the commit changed are inside the first three cards; a builder learns only from older commits), and the orientation proxy (right when a file of the target's folder is among the first three files). Store size is a term of the number: a store near one card per file, or over the card limit of the store, gives up that share of every case, so a card per file scores nothing and is a baseline, never promoted. The view is the picked cards in rank order, each card's files in the builder's own order. In the details: each kind's raw result and counted cases, the store penalty and cards per file, the topic coverage of the first card and of the first three, their noise and bundling across folders, cards built, the build's id, its model calls, tokens, cost and seconds (charged to the first scored case), and the cost of bootstrapping from the sources, which belongs to the builder and not to a retrieval arm: the files and megabytes the build read under the corpus root, the reads per file ingested, and for a builder that calls no model the reads and seconds of a refresh over the unchanged corpus and their share of the full build's (1.0 is a full rescan, a small share is an incremental refresh). Cannot see: The cases ask about one Python repository, so a builder good at prose folders is not measured; subjects are developer language written for a commit, some files were renamed later, and the corpus is the pinned state while the topic tasks are earlier; the selector is keyword IDF, not production's hybrid, because the vector half needs an authorized embedding run; coverage is the right files in front of the reader, not an answer found; the mix and the store penalty are set by value and a later set of real inputs should calibrate them; the build's source reads are reported and not yet priced into the number (the corpus is a local folder, so a read is cheap here), and the staleness lag of a changed source is not measured because the corpus is pinned; the library's balanced score has three terms, so the store term is applied to the accuracy inside the scorer.

**Cascading conditionals**:
- idea [kind=idea | scale=default | tier=1]
  - **When**: a new builder is described: rate it on the five questions of the scale before it is built
- free [sample=full | real=no | gate=competitive | tier=2]
  - **When**: the builders that call no model, and the replay of the saved paid build, build cards for the pinned corpus and the fixed selector ranks every case of the mix: seconds, and the stage to iterate in
- one [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **When**: a builder that calls a model beat the best free arm on the free stage: it builds cards for the pinned corpus, with a cassette of its model calls where the harness offers one, and the cards and the ranking of one case are read by hand
- sample [sample=sample:10 | real=yes | gate=competitive | tier=4]
  - **When**: the one-case stage passed: the same build ranks a sample of cases spread over the areas of the code
- whole [sample=full | real=yes | gate=competitive | tier=5]
  - **When**: one full paid run, only for a variant that beat the best free arm on the sample, compared on the same number with every other builder

**Solution ids**:
- [cards-from-files](#cards-from-files) (Cards From Files)

**Measuring solution ids**:
- [measurement-harness](../../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [reference-set-check](../../../../self/integrity/measuring_methods/SPECS.md#reference-set-check)
- [resource-metering](../../../../self/integrity/measuring_methods/SPECS.md#resource-metering)
- [when-metrics-are-run](../../../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)

**Parameters**: {"measurement-harness": "One number per builder per stage, the balanced score of accuracy, cost and time, with the store's size a term of the number: a store near one card per file, or over the store's card limit, gives up that share of every case. Three kinds of case in the weights of evaluation/cards_from_files/mix.py: file-finding (right when the needed file is among the first three files of the view), topic tasks from the git history whose subject names no file (right when half of the files the commit changed are inside the first three cards), and the orientation proxy (right when a file of the target's folder is among the first three files).", "reference-set-check": "Needed items: the file, the changed files of the commit, or a file of the target's folder, each among the first three. The cap is the first three files or cards of the view and the store's card limit. A builder learns only from older commits.", "resource-metering": "A case is worth at most $0.02 and 12 seconds ([balance.cards_from_files]); one build serves every case of a run, so a build is worth at most the file-finding cases' budget.", "when-metrics-are-run": "The paid arm llm_topic_cards is listed in paid_arms of esoi.toml and never run by `esoi run --stale` without `--include-paid`; the spend bound for one run is not set."}

**Ideal ids**:
- [hideal-cards-proportionate-and-current](../SPECS.md#hideal-cards-proportionate-and-current) (Proportionate, current cards)

**Command**: esoi run cards_from_files --impl llm_topic_cards; esoi run cards_from_files --impl topic_cards_replay; esoi run cards_from_files --impl cochange_topic_cards; esoi run cards_from_files --impl import_graph_topic_cards; esoi run cards_from_files --impl file_plus_topic_cards; esoi run cards_from_files --impl per_file_symbols; esoi run cards_from_files --impl graphify_files

**Parent metric ids**:
- [metric-internal-context](../../../../body/internal_context/SPECS.md#metric-internal-context)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration.
