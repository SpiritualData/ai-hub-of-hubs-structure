# Propose cards from files

**Purpose:** Propose the cards a folder of files needs, in the card store record shape, for the Subconscious to keep and recall.

Breadcrumb: [Top](../../../../../esoi/README.md) > [Intelligence](../../../README.md) > [The Subconscious](../../README.md) > [Provide local file context](../README.md) > Propose cards from files

Part of [Provide local file context](../README.md)

## [Propose cards from files](README.md) (`propose-cards-from-files`)

**Approach:** Group the files that belong together, describe each group, and report which cards an edit has made stale.

**Application question:** What folder do you want turned into cards, and what files in it should be read?

**Out of scope:** Keeping the cards (Card Store does that) and reading or writing files in general (Read Files and File Editing do that).

- **Problems:**
  - **[Files without cards](SPECS.md#hprob-files-without-cards):** A consumer whose knowledge lives in files has no cards for it until something writes them, and cards written once go stale as the files change.
- **Ideals:**
  - **[Proportionate, current cards](../SPECS.md#hideal-cards-proportionate-and-current):** A folder's cards cover what is in it, about one card per thing people ask about, and change when the files change.
- **Uses:** [Call a vendor's model](../../../../world/model_plumbing/vendor_model_caller/README.md)
- **Used by:** [Provide local file context](../README.md), [Prepare information for the Mind](../../../SPECS.md#prepare-information-for-the-mind)
- **Entry call:** `hubofhubs.run("propose-cards-from-files", {'root': '.', 'files': [], 'existing': {}})`
- **Selected implementation:** **[Import Graph Topic Cards](SPECS.md#propose-cards-from-filesimport_graph_topic_cards):** Topic cards from the import graph: files that import each other are one card (at most ``cap`` files, a file in one card), the most connected pairs first; files that import nothing in the corpus get folder cards when ``backfill`` is true.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-propose-cards-from-files):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.25), (reference-set-check, 0.25), (resource-metering, 0.25), (when-metrics-are-run, 0.25)]
  - **Measured by:**
    - **[measurement-harness](../../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[reference-set-check](../../../../self/integrity/measuring_methods/SPECS.md#reference-set-check)**
    - **[resource-metering](../../../../self/integrity/measuring_methods/SPECS.md#resource-metering)**
    - **[when-metrics-are-run](../../../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)**
- Implemented by: [`hubofhubs/intelligence/__init__.py`](../../../__init__.py), [`hubofhubs/intelligence/critical_thinking/__init__.py`](../../../critical_thinking/__init__.py), [`hubofhubs/intelligence/critical_thinking/context_sufficiency/__init__.py`](../../../critical_thinking/context_sufficiency/__init__.py), [`hubofhubs/intelligence/critical_thinking/context_sufficiency/interface.py`](../../../critical_thinking/context_sufficiency/interface.py), [`hubofhubs/intelligence/critical_thinking/context_sufficiency/judge.py`](../../../critical_thinking/context_sufficiency/judge.py), [`hubofhubs/intelligence/critical_thinking/context_sufficiency/tests/test_judge.py`](../../../critical_thinking/context_sufficiency/tests/test_judge.py), [`hubofhubs/intelligence/critical_thinking/decision_check/__init__.py`](../../../critical_thinking/decision_check/__init__.py), [`hubofhubs/intelligence/critical_thinking/decision_check/agreement.py`](../../../critical_thinking/decision_check/agreement.py) and 356 more

### Top implementations of Propose cards from files

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Import Graph Topic Cards (`import_graph_topic_cards`) | score 0.61 (112 of 252 cases) | free | selected |
| 2 | Cochange Topic Cards (`cochange_topic_cards`) | score 0.58 (102 of 252 cases) | free |  |
| 3 | Topic Cards Replay (`topic_cards_replay`) | score 0.42 (42 of 252 cases) | free |  |

7 more compared; the full list is in the results log.

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-propose-cards-from-files)**. Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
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

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-propose-cards-from-files):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use. (leader `import_graph_topic_cards`, 112 of 252 cases)

## Problems

- **[Files without cards](SPECS.md#hprob-files-without-cards):** A consumer whose knowledge lives in files has no cards for it until something writes them, and cards written once go stale as the files change.

## Where to go next

- Up: [hubofhubs/intelligence/subconscious/local_file_context](../README.md)
- Intent: [The Subconscious](../../README.md)
- Repository: [top README](../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
