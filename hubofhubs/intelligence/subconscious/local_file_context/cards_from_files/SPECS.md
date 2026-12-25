# Specifications of cards_from_files

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [The Subconscious](../../SPECS.md#subconscious)

## Problems

### hprob-files-without-cards

<!-- esoi-base: name=3c26e91d description=25d54adf who_has_it=74f646ef significance=d5ac1724 impediment=2489d812 workarounds=94665a50 solution_ids=7f411430 ideal_ids=3b2d9513 parent_problem_ids=64e5f6f4 -->

**Name:** Files without cards

**Description:** A consumer whose knowledge lives in files has no cards for it until something writes them, and cards written once go stale as the files change.

**Who has it:** Any team that points an AI at a repository or a folder of documents; Quest AI's lanes are the first consumer.

**Significance:** Recall can only return what the store holds: a store that is empty, bloated or stale sends the AI to read whole folders or to act on old facts.

**Impediment:** Good grouping needs to know what belongs together. A model can judge that but costs money on every build; structure-only tools are free but group by calls and imports, which may not match how people ask.

**Workarounds:** Quest AI's model-written topic cards; one card per source file in its evaluation; code graphs such as Graphify; repository maps such as Aider's.

**Solution ids:**
- [propose-cards-from-files](#propose-cards-from-files) (Propose cards from files)
- [group-overlapping-topic-cards](#group-overlapping-topic-cards) (Group overlapping topic cards)

**Ideal ids:**
- [hideal-cards-proportionate-and-current](../SPECS.md#hideal-cards-proportionate-and-current) (Proportionate, current cards)

**Parent problem ids:**
- [HP2](../../../../SPECS.md#hp2) (Parts not compared on the job at hand)

> Not filled in (add a line such as `**Constraints:** text` to fill one): Constraints.

## Solutions

### propose-cards-from-files

<!-- esoi-base: name=f7ab021f approach=f3162d44 purpose=78107884 description=0063a6fd out_of_scope=a53d2fb9 measures_of_success=5a0ffc30 milestones=e3e6f113 knowledge=56e1ad69 parameters=4b299c53 inputs=44e0ec07 outputs=64e5c057 effects=8d34dff8 usage_notes=f97ce4a9 application_question=5dab39c8 problem_ids=1b94ac86 ideal_ids=3b2d9513 metric_ids=85efedc6 implementations=91c66dd1 interface_name=1e02ad9b selected=a855843d authoritative_metric_id=85efedc6 milestones_sentence=062187c9 -->

> Chosen now: [Import Graph Topic Cards](#propose-cards-from-filesimport_graph_topic_cards) (it is the one selected and the metric determines it best, 112 of 252 cases).

**Name:** Propose cards from files

**Approach:** Group the files that belong together, describe each group, and report which cards an edit has made stale.

**Purpose:** Propose the cards a folder of files needs, in the card store record shape, for the Subconscious to keep and recall.

**Description:** Proposes a proportionate, current set of cards for material a consumer already keeps in files, without writing them.

**Out of scope:** Keeping the cards (Card Store does that) and reading or writing files in general (Read Files and File Editing do that).

**Measures of success:** The files a piece of work needed are inside the first cards the fixed selector picks, with little noise and with files of more than one folder bundled when the task spans them, from a store of at most 0.25 cards per file, at a price per build a team would pay.

**Milestones:**
- selected-builder-s [metric=metric-cards-from-files@tier-5]
  - **Sentence:** The selected builder's balanced score on the mixed pinned cases is at least that of every free topic builder, with a store far below one card per file (metric-cards-from-files).

**Knowledge:**
- Code graphs and repository maps group code by its call and import structure without a model; topic cards a model writes add the names a person would search for. *(best guess; the solution's knowledge field of propose-cards-from-files, migrated 2026-11-08)* <!-- k-cards-from-files-1 -->
- A card groups information on one topic from many files and sources; a card per file is an index of files, so per_file_symbols and the degenerate groupings are baselines for file finding and never builders to ship. *(best guess; the solution's knowledge field of propose-cards-from-files, migrated 2026-11-08)* <!-- k-cards-from-files-2 -->
- The earlier selection of per_file_symbols came from the file-finding metric, whose cases have one needed file each and so favour a card per file by construction; that metric alone was ill-posed for this solution. *(best guess; the solution's knowledge field of propose-cards-from-files, migrated 2026-11-08)* <!-- k-cards-from-files-3 -->
- Its cases are now one kind of a mixed set with topic cases and a store-size term, and the selection is back on llm_topic_cards until that one number decides. *(best guess; the solution's knowledge field of propose-cards-from-files, migrated 2026-11-08)* <!-- k-cards-from-files-4 -->

**Parameters:** model_provider (the model provider, for a builder that calls one)

**Inputs:**
- folder_root (a folder root)
- files (the list of files to read)
- kept_cards (the cards already kept for it)

**Outputs:**
- cards (cards in the store-and-find-cards record shape: grouping, summary, keywords, files with their hashes)
- changed_card_ids (the ids of kept cards whose files changed)

**Effects:** read_only (reads files; writes nothing, the caller writes through store-and-find-cards)

**Usage notes:** Run it for a first index and after edits, passing the cards already kept so a builder skips covered files. The per-file builder is the free floor; a builder that calls a model has to buy its price in accuracy on the balanced score. The per-file builder is a baseline for finding one file, not a card builder. The free topic builders (cochange_topic_cards, import_graph_topic_cards, the replay of the saved paid build) are scored for free; docs/how-to/iterate-on-card-builders-without-repeating-model-calls.md says how to iterate before any paid run.

**Application question:** What folder do you want turned into cards, and what files in it should be read?

**Problem ids:**
- [hprob-files-without-cards](#hprob-files-without-cards) (Files without cards)

**Ideal ids:**
- [hideal-cards-proportionate-and-current](../SPECS.md#hideal-cards-proportionate-and-current) (Proportionate, current cards)

**Metric ids:**
- [metric-cards-from-files](#metric-for-propose-cards-from-files)

**Implementations:**
- [llm_topic_cards](#propose-cards-from-filesllm_topic_cards) (Model-Written Topic Cards)
- [per_file_symbols](#propose-cards-from-filesper_file_symbols) (One Card per File)
- [graphify_files](#propose-cards-from-filesgraphify_files) (Graphify File Groups)
- [file_plus_topic_cards](#propose-cards-from-filesfile_plus_topic_cards) (File Plus Topic Cards)
- [topic_cards_replay](#propose-cards-from-filestopic_cards_replay) (Topic Cards Replay)
- [cochange_topic_cards](#propose-cards-from-filescochange_topic_cards) (Cochange Topic Cards)
- [import_graph_topic_cards](#propose-cards-from-filesimport_graph_topic_cards) (Import Graph Topic Cards)

**Interface name:** CardsFromFiles

**Selected:** [import_graph_topic_cards](#propose-cards-from-filesimport_graph_topic_cards) (Import Graph Topic Cards)

**Authoritative metric id:** [metric-cards-from-files](#metric-for-propose-cards-from-files)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Tags:** text` to fill one): Tags, Specializes.

### group-overlapping-topic-cards

<!-- esoi-base: name=28d09669 approach=7eb4eab2 purpose=5aab9745 description=3518e773 out_of_scope=a8eb20c4 measures_of_success=29c8120d milestones=90f978b2 parameters=903ea500 inputs=cc43840a outputs=cf4e4499 effects=903ea500 usage_notes=4ecb77dc application_question=46831bd4 problem_ids=63e466e2 ideal_ids=d5456260 metric_ids=77d759bb implementations=1f4b9c8f interface_name=632df56e selected=1f4b9c8f authoritative_metric_id=77d759bb milestones_sentence=07b6b8bd specializes=2b58f6fd -->

> Chosen now: [Formed Prompt](#group-overlapping-topic-cardsformed_prompt) (it is the one selected and the metric determines it best, 7 of 7 cases).

> Inherited, and not written here: knowledge from form-a-prompt-from-its-solution.

**Name:** Group overlapping topic cards

**Approach:** Give the model the numbered cards of one candidate cluster as data and have it fill one input: the groups of card numbers that describe the same concept, each card in exactly one group.

**Purpose:** Decide which topic cards of a candidate cluster describe one concept, so they can be merged into one card.

**Description:** A prompt solution that specializes the core. The cards are given as numbered lines; the model supplies the groups with its own certainty; the code checks that every card is in exactly one group and merges each group, and keeps the cluster unchanged when the reply is unreadable or invalid.

**Out of scope:** Finding the candidate clusters (keyword overlap does that) and merging the cards of a group (the merge helper does that).

**Measures of success:** Cards about one concept are in one group, and cards about different concepts are never grouped.

**Milestones:**
- cards-grouped-through-the-core [metric=metric-group-overlap@tier-2]
  - **Sentence:** The groups a model names are used only when they cover every card exactly once, and the cluster stays as it was otherwise (metric-group-overlap).

**Parameters:** None.

**Inputs:**
- cards (the numbered cards of one candidate cluster, each with its name, keywords and file count, as data to read)
- groups (the 1-based card numbers to merge: a list of lists, each card in exactly one list; a card that stands alone is a list of one)

**Outputs:** merged_cards (the cluster after each group of card numbers is merged into one card)

**Effects:** None.

**Usage notes:** `dedup_topic_cards` calls it once per candidate cluster; an unreadable reply or groups that do not cover every card exactly once leave the cluster unchanged.

**Application question:** Which of these topic cards describe the same concept?

**Problem ids:**
- [hprob-files-without-cards](#hprob-files-without-cards) (Files without cards)
- [hprob-prompts-written-by-hand](../../../../world/model_plumbing/SPECS.md#hprob-prompts-written-by-hand) (Prompts written by hand at each call site)

**Ideal ids:**
- [hideal-every-prompt-is-a-solution](../../../../world/model_plumbing/SPECS.md#hideal-every-prompt-is-a-solution) (Every prompt is a solution)

**Metric ids:**
- [metric-group-overlap](#metric-for-group-overlapping-topic-cards) (Overlapping cards are grouped)

**Implementations:**
- [formed_prompt](#group-overlapping-topic-cardsformed_prompt) (Formed Prompt)

**Interface name:** CardGrouping

**Selected:** [formed_prompt](#group-overlapping-topic-cardsformed_prompt) (Formed Prompt)

**Authoritative metric id:** [metric-group-overlap](#metric-for-group-overlapping-topic-cards) (Overlapping cards are grouped)

**Specializes:** form-a-prompt-from-its-solution

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Knowledge:** text` to fill one): Knowledge, Tags.

## Implementations

### propose-cards-from-files:llm_topic_cards

<!-- esoi-base: name=c3a02b90 description=ebfe8b49 advantages=45391036 disadvantages=6a0de34d artifacts=99099f60 solution_id=23515b21 uses_solution_ids=204542ee -->

**Name:** Model-Written Topic Cards

**Description:** Walks the folder, picks representative files per area and asks a model to propose topic cards that name what people ask about, then removes duplicates.

**Advantages:** Cards carry the words a person would search for, which no structure-only tool can know.

**Disadvantages:** Costs model calls on every build, and its grouping depends on the model and the sampled files.

**Artifacts:**
- [hubofhubs/intelligence/subconscious/local_file_context/cards_from_files/cards_from_files.py](cards_from_files.py)

**Solution id:** [propose-cards-from-files](#propose-cards-from-files) (Propose cards from files)

**Uses solution ids:**
- [call-a-vendors-model](../../../../world/model_plumbing/vendor_model_caller/SPECS.md#call-a-vendors-model) (Call a vendor's model)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

### propose-cards-from-files:per_file_symbols

<!-- esoi-base: name=2828c9e0 description=13382940 advantages=37631d10 disadvantages=9e87c451 artifacts=99099f60 solution_id=23515b21 -->

**Name:** One Card per File

**Description:** BASELINE for finding a file: one card per source file, described by its docstrings and symbols. A floor to beat on file finding, not a card builder: a card per file is an index of files and is not what a card store keeps.

**Advantages:** Free, deterministic and fast; a file is never hidden behind a group.

**Disadvantages:** As many cards as files (above the cap of the topic-needs metric), and no grouping, so a question about a topic has to hit the right file's own words.

**Artifacts:**
- [hubofhubs/intelligence/subconscious/local_file_context/cards_from_files/cards_from_files.py](cards_from_files.py)

**Solution id:** [propose-cards-from-files](#propose-cards-from-files) (Propose cards from files)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### propose-cards-from-files:graphify_files

<!-- esoi-base: name=808fed6b description=6c1c3dc4 advantages=f4f78165 disadvantages=8477d49b artifacts=6651d9d4 solution_id=23515b21 -->

**Name:** Graphify File Groups

**Description:** Runs Graphify's code-only extraction, collapses its symbol graph to a graph of files, and makes one card per community of files.

**Advantages:** Free and offline (tree-sitter, no model); groups files by real calls, imports and inheritance.

**Disadvantages:** Groups by structure, not by how people ask; group sizes are uneven, and it adds a pinned third-party dependency.

**Artifacts:**
- [hubofhubs/intelligence/subconscious/local_file_context/cards_from_files/cards_from_graphify.py](cards_from_graphify.py)

**Solution id:** [propose-cards-from-files](#propose-cards-from-files) (Propose cards from files)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### propose-cards-from-files:file_plus_topic_cards

<!-- esoi-base: name=440cd741 description=b48445c8 advantages=8f26d0e3 disadvantages=5c39326a artifacts=99099f60 solution_id=23515b21 -->

**Name:** File Plus Topic Cards

**Description:** The one-card-per-file floor plus the persisted topic cards (their ids prefixed ``topic-``): the selector can pick a file's own card or a topic card, whichever ranks higher for the task. No model is called.

**Advantages:** Free; keeps every file reachable through its own card and adds the topic names a model wrote, which a file card lacks.

**Disadvantages:** The topic cards are one recorded build of the pinned corpus, so it runs only on that corpus; a new corpus needs a new paid build of llm_topic_cards first. It keeps a card per file, so its store is above the cap of the topic-needs metric.

**Artifacts:**
- [hubofhubs/intelligence/subconscious/local_file_context/cards_from_files/cards_from_files.py](cards_from_files.py)

**Solution id:** [propose-cards-from-files](#propose-cards-from-files) (Propose cards from files)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### propose-cards-from-files:topic_cards_replay

<!-- esoi-base: name=00620cee description=5be052e9 advantages=e2278d7b disadvantages=5a46d9cf artifacts=99099f60 solution_id=23515b21 -->

**Name:** Topic Cards Replay

**Description:** The topic cards of one recorded paid build of ``llm_topic_cards``, returned as recorded: a replay, not a new build. It calls no model.

**Advantages:** Free and exact: it reproduces the recorded result of the paid build, so the number can be checked without paying again.

**Disadvantages:** Not a builder for any other corpus: it refuses one, and its cards cover only 102 of the 892 files, so it is a record of what the paid build scored and not a builder to ship.

**Artifacts:**
- [hubofhubs/intelligence/subconscious/local_file_context/cards_from_files/cards_from_files.py](cards_from_files.py)

**Solution id:** [propose-cards-from-files](#propose-cards-from-files) (Propose cards from files)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### propose-cards-from-files:cochange_topic_cards

<!-- esoi-base: name=8495bf26 description=dcfffc70 advantages=3b4d0cc3 disadvantages=c06a6ade artifacts=31ba6571 solution_id=23515b21 -->

**Name:** Cochange Topic Cards

**Description:** Topic cards from co-change: files changed together in at least ``min_support`` commits of a recorded history are one card (at most ``cap`` files, a file in one card); the commit subjects that changed them together are the card's topic words; files with no co-change get folder cards when ``backfill`` is true.

**Advantages:** Free, deterministic and fast; groups files by the work people really did on them together and names each card in the words of the commits that changed them; every card is within a size cap and a file is in one card, so the store stays far under a card per file.

**Disadvantages:** Needs a history of changes to learn from and knows nothing of a file that never changed with another; files with no co-change fall back to folder cards.

**Artifacts:**
- [hubofhubs/intelligence/subconscious/local_file_context/cards_from_files/cards_from_topics.py](cards_from_topics.py)

**Solution id:** [propose-cards-from-files](#propose-cards-from-files) (Propose cards from files)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### propose-cards-from-files:import_graph_topic_cards

<!-- esoi-base: name=3468960a description=95c465a4 advantages=21734e11 disadvantages=43b832d6 artifacts=31ba6571 solution_id=23515b21 -->

**Name:** Import Graph Topic Cards

**Description:** Topic cards from the import graph: files that import each other are one card (at most ``cap`` files, a file in one card), the most connected pairs first; files that import nothing in the corpus get folder cards when ``backfill`` is true.

**Advantages:** Free, deterministic and needs only the source it is handed (no history, no model); groups files that import each other, which is how code is wired into a topic.

**Disadvantages:** Groups by structure and not by how people ask, so a card carries no topic words beyond its files' own; files that import nothing in the corpus fall back to folder cards.

**Artifacts:**
- [hubofhubs/intelligence/subconscious/local_file_context/cards_from_files/cards_from_topics.py](cards_from_topics.py)

**Solution id:** [propose-cards-from-files](#propose-cards-from-files) (Propose cards from files)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### group-overlapping-topic-cards:formed_prompt

<!-- esoi-base: name=47590202 description=855696d1 advantages=e3bbcc69 disadvantages=2e151fd7 artifacts=52c289b8 solution_id=7b8cddec uses_solution_ids=2b58f6fd -->

**Name:** Formed Prompt

**Description:** The prompt is formed from this solution's own row by the core, with the numbered cards given and the groups asked.

**Advantages:** The wording of the question lives in the record, not in code.

**Disadvantages:** The reply is read in the standard shape, so a model that answers a bare array is not read.

**Artifacts:**
- [hubofhubs/intelligence/subconscious/local_file_context/cards_from_files/context_card_dedup.py](context_card_dedup.py)

**Solution id:** [group-overlapping-topic-cards](#group-overlapping-topic-cards) (Group overlapping topic cards)

**Uses solution ids:**
- [form-a-prompt-from-its-solution](../../../../world/model_plumbing/solution_prompts/SPECS.md#form-a-prompt-from-its-solution) (Form a prompt from its solution)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

## Metrics

### Metric for Propose cards from files

<!-- esoi-base: purpose=21b33b40 limitations=13fd8892 cascading_conditionals=b7e9d1e2 formula=9d49b0e4 cascading_conditionals_when=2a28385d solution_ids=23515b21 measuring_solution_ids=b3bcafd0 ideal_ids=3b2d9513 command=e272d93e parent_metric_ids=5c0b922b -->

**Metric id:** metric-cards-from-files · **Measures:** [propose-cards-from-files](#propose-cards-from-files)

**Formula:** [(measurement-harness, 0.25), (reference-set-check, 0.25), (resource-metering, 0.25), (when-metrics-are-run, 0.25)]

> **Measured by:**
>
> - **measurement-harness** ([measurement-harness](../../../../self/integrity/measuring_methods/SPECS.md#measurement-harness))
> - **reference-set-check** ([reference-set-check](../../../../self/integrity/measuring_methods/SPECS.md#reference-set-check))
> - **resource-metering** ([resource-metering](../../../../self/integrity/measuring_methods/SPECS.md#resource-metering))
> - **when-metrics-are-run** ([when-metrics-are-run](../../../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run))

**Purpose:** Per builder, the balanced score (accuracy, cost and time; [balance.cards_from_files]), one number per arm per stage. The case set mixes three kinds with the weights of evaluation/cards_from_files/mix.py: the file-finding tasks (right when the needed file is among the first three files of the view), topic tasks taken from the git history of the consumer whose subject names no file or identifier (right when half of the files the commit changed are inside the first three cards; a builder learns only from older commits), and the orientation proxy (right when a file of the target's folder is among the first three files). Store size is a term of the number: a store near one card per file, or over the card limit of the store, gives up that share of every case, so a card per file scores nothing and is a baseline, never promoted. The view is the picked cards in rank order, each card's files in the builder's own order. In the details: each kind's raw result and counted cases, the store penalty and cards per file, the topic coverage of the first card and of the first three, their noise and bundling across folders, cards built, the build's id, its model calls, tokens, cost and seconds (charged to the first scored case), and the cost of bootstrapping from the sources, which belongs to the builder and not to a retrieval arm: the files and megabytes the build read under the corpus root, the reads per file ingested, and for a builder that calls no model the reads and seconds of a refresh over the unchanged corpus and their share of the full build's (1.0 is a full rescan, a small share is an incremental refresh). Cannot see: The cases ask about one Python repository, so a builder good at prose folders is not measured; subjects are developer language written for a commit, some files were renamed later, and the corpus is the pinned state while the topic tasks are earlier; the selector is keyword IDF, not production's hybrid, because the vector half needs an authorized embedding run; coverage is the right files in front of the reader, not an answer found; the mix and the store penalty are set by value and a later set of real inputs should calibrate them; the build's source reads are reported and not yet priced into the number (the corpus is a local folder, so a read is cheap here), and the staleness lag of a changed source is not measured because the corpus is pinned; the library's balanced score has three terms, so the store term is applied to the accuracy inside the scorer.

**Limitations:** Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:**
- idea [kind=idea | scale=default | tier=1]
  - **When:** a new builder is described: rate it on the five questions of the scale before it is built
- free [sample=full | real=no | gate=competitive | tier=2]
  - **When:** the builders that call no model, and the replay of the saved paid build, build cards for the pinned corpus and the fixed selector ranks every case of the mix: seconds, and the stage to iterate in
- one [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **When:** a builder that calls a model beat the best free arm on the free stage: it builds cards for the pinned corpus, with a cassette of its model calls where the harness offers one, and the cards and the ranking of one case are read by hand
- sample [sample=sample:10 | real=yes | gate=competitive | tier=4]
  - **When:** the one-case stage passed: the same build ranks a sample of cases spread over the areas of the code
- whole [sample=full | real=yes | gate=competitive | tier=5]
  - **When:** one full paid run, only for a variant that beat the best free arm on the sample, compared on the same number with every other builder

**Solution ids:**
- [propose-cards-from-files](#propose-cards-from-files) (Propose cards from files)

**Measuring solution ids:**
- [measurement-harness](../../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [reference-set-check](../../../../self/integrity/measuring_methods/SPECS.md#reference-set-check)
- [resource-metering](../../../../self/integrity/measuring_methods/SPECS.md#resource-metering)
- [when-metrics-are-run](../../../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)

**Ideal ids:**
- [hideal-cards-proportionate-and-current](../SPECS.md#hideal-cards-proportionate-and-current) (Proportionate, current cards)

**Command:** esoi run cards_from_files --impl llm_topic_cards; esoi run cards_from_files --impl topic_cards_replay; esoi run cards_from_files --impl cochange_topic_cards; esoi run cards_from_files --impl import_graph_topic_cards; esoi run cards_from_files --impl file_plus_topic_cards; esoi run cards_from_files --impl per_file_symbols; esoi run cards_from_files --impl graphify_files

**Parent metric ids:**
- [metric-internal-context](../../../../body/internal_context/SPECS.md#metric-for-give-the-ai-a-systems-internal-context)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters.

### Metric for Group overlapping topic cards

<!-- esoi-base: name=92ccd462 purpose=766c23a5 limitations=13fd8892 cascading_conditionals=b138bf67 formula=3c10e652 cascading_conditionals_when=ea760f39 solution_ids=7b8cddec measuring_solution_ids=bddbb7f3 ideal_ids=d5456260 command=57a07f80 parent_metric_ids=60c77db8 -->

**Metric id:** metric-group-overlap · **Measures:** [group-overlapping-topic-cards](#group-overlapping-topic-cards)

**Formula:** [(scripted-check, 0.5), (measurement-harness, 0.5)]

> **Measured by:**
>
> - **scripted-check** ([scripted-check](../../../../self/integrity/measuring_methods/SPECS.md#scripted-check))
> - **measurement-harness** ([measurement-harness](../../../../self/integrity/measuring_methods/SPECS.md#measurement-harness))

**Name:** Overlapping cards are grouped

**Purpose:** The prompt of Group overlapping topic cards, rated by Rate a prompt solution, and the behaviour of reading groups from a scripted reply in the written cases: only a grouping that covers every card exactly once is used. Cannot see: how a real model groups real cards.

**Limitations:** Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:**
- idea [kind=idea | scale=default | tier=1]
  - **When:** a new alternative is described: rate its specification before it is built
- offline [real=no | gate=all-pass | tier=2]
  - **When:** the arm exists: written cases with no model call
- one [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **When:** the offline cases pass: one real prompt runs on the subscription and the replies are read

**Solution ids:**
- [group-overlapping-topic-cards](#group-overlapping-topic-cards) (Group overlapping topic cards)

**Measuring solution ids:**
- [scripted-check](../../../../self/integrity/measuring_methods/SPECS.md#scripted-check)
- [measurement-harness](../../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)

**Ideal ids:**
- [hideal-every-prompt-is-a-solution](../../../../world/model_plumbing/SPECS.md#hideal-every-prompt-is-a-solution) (Every prompt is a solution)

**Command:** esoi run group_cards --impl formed_prompt

**Parent metric ids:**
- [metric-form-a-prompt](../../../../world/model_plumbing/solution_prompts/SPECS.md#metric-for-form-a-prompt-from-its-solution)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Expiration:** text` to fill one): Expiration, Parameters.
