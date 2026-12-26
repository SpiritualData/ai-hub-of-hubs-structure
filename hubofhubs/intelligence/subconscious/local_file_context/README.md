# Provide local file context

**Purpose:** Make the files a piece of work sits in available as context, as cards and as the files to show first, without reading what is risky or useless.

Breadcrumb: [Top](../../../../esoi/README.md) > [Intelligence](../../README.md) > [The Subconscious](../README.md) > Provide local file context

Part of [The Subconscious](../README.md)

## [Provide local file context](README.md) ([`provide-local-file-context`](SPECS.md#provide-local-file-context))

**Approach:** Treat a folder of files as one source with two needs: group its files into cards for recall, and choose which files and folders the work sees first, each measured on its own.

**Out of scope:** Ranking text for an answer within a token budget from a corpus already read (Context Retriever), keeping cards (Card Store) and reading or writing files in general (Read Files and File Editing).

- **Problems:**
  - **[Local files are not yet context](SPECS.md#hprob-local-files-are-not-yet-context):** A piece of work in a local folder has files but no cards for them and no view of which files matter, so it reads too much, reads what is risky, or misses what it needs.
- **Ideals:**
  - **[A working folder is ready as context](SPECS.md#hideal-a-working-folder-is-ready-as-context):** A folder of local files is ready to be used as context: its cards are proportionate and current and the work starts on the files it needs.
- **Uses:** [Propose cards from files](cards_from_files/README.md), [Choose folder files to show first](folder_view/README.md)
- **Used by:** [Prepare information for the Mind](../../SPECS.md#prepare-information-for-the-mind)
- **Entry call:** `hubofhubs.run("provide-local-file-context", ...)`
- **Selected implementation:** **[Folder View and Card Builder, Called as They are Selected](SPECS.md#provide-local-file-contextcomposition):** Prepares a working folder by calling the selected Folder View for the files to show first and the folders left out, and hands card building to the selected Cards From Files.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-provide-local-file-context):** Draft: no cases or runs of its own yet. It is read from the authoritative metrics of its two parts (metric-cards-from-files and metric-folder-view), each on its own cases. Cannot see: It has no measure of the two parts together, such as a folder both indexed and viewed for one piece of work.
  - **Formula:** [(measurement-harness, 0.5), (reference-set-check, 0.5)]
  - **Measured by:**
    - **[measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[reference-set-check](../../../self/integrity/measuring_methods/SPECS.md#reference-set-check)**
- Implemented by: [`hubofhubs/intelligence/subconscious/local_file_context/__init__.py`](__init__.py), [`hubofhubs/intelligence/subconscious/local_file_context/cards_from_files/__init__.py`](cards_from_files/__init__.py), [`hubofhubs/intelligence/subconscious/local_file_context/cards_from_files/cards_dataset.py`](cards_from_files/cards_dataset.py), [`hubofhubs/intelligence/subconscious/local_file_context/cards_from_files/cards_from_files.py`](cards_from_files/cards_from_files.py), [`hubofhubs/intelligence/subconscious/local_file_context/cards_from_files/cards_from_graphify.py`](cards_from_files/cards_from_graphify.py), [`hubofhubs/intelligence/subconscious/local_file_context/cards_from_files/cards_from_topics.py`](cards_from_files/cards_from_topics.py), [`hubofhubs/intelligence/subconscious/local_file_context/cards_from_files/context_card_dedup.py`](cards_from_files/context_card_dedup.py), [`hubofhubs/intelligence/subconscious/local_file_context/cards_from_files/conversation_card_builder.py`](cards_from_files/conversation_card_builder.py) and 418 more

### Top implementations of Provide local file context

| Implementation | Result | In use |
|---|---|---|
| Folder View and Card Builder, Called as They are Selected (`composition`) | not measured | selected |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-provide-local-file-context)**. Draft: no cases or runs of its own yet.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## One level below

- **[Propose cards from files](cards_from_files/README.md)** (solution with implementations): Propose the cards a folder of files needs, in the card store record shape, for the Subconscious to keep and recall.
- **[Group overlapping topic cards](cards_from_files/README.md)** (solution with implementations): Decide which topic cards of a candidate cluster describe one concept, so they can be merged into one card.
- **[Choose folder files to show first](folder_view/README.md)** (solution with implementations): Choose the files of a working folder a piece of work should be shown first, and never read what is risky or unlikely to help, for any programming language and tool.

## Diagram

Each arrow points to a solution that uses the outputs of the one it comes from, and its label names those outputs.

```mermaid
flowchart LR
    accTitle: How the solutions of subconscious connect
    accDescr: 3 solutions and 2 arrows. Each arrow runs from a solution to one that uses what it gives. The list below the diagram says the same in words.
    s0["Provide local file context<br/>(provide-local-file-context)"]
    s1["Propose cards from files<br/>(propose-cards-from-files)"]
    s2["Choose folder files to show first<br/>(choose-folder-files-to-show-first)"]
    s1 -->|"cards, changed_card_ids"| s0
    s2 -->|"picks, left_out, pass_over_counts"| s0
```

The same in words:

- Propose cards from files gives cards, changed card ids to Provide local file context
- Choose folder files to show first gives picks, left out, pass over counts to Provide local file context

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Folder View and Card Builder, Called as They are Selected](SPECS.md#provide-local-file-contextcomposition)** | `provide-local-file-context:composition` | Prepares a working folder by calling the selected Folder View for the files to show first and the folders left out, and hands card building to the selected Cards From Files. | [`flow.py`](flow.py) | selected | [Propose cards from files](cards_from_files/README.md), [Choose folder files to show first](folder_view/README.md) |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-provide-local-file-context):** Draft: no cases or runs of its own yet. It is read from the authoritative metrics of its two parts (metric-cards-from-files and metric-folder-view), each on its own cases. Cannot see: It has no measure of the two parts together, such as a folder both indexed and viewed for one piece of work.

## Problems

- **[Local files are not yet context](SPECS.md#hprob-local-files-are-not-yet-context):** A piece of work in a local folder has files but no cards for them and no view of which files matter, so it reads too much, reads what is risky, or misses what it needs.

## Ideals

- **[A working folder is ready as context](SPECS.md#hideal-a-working-folder-is-ready-as-context):** A folder of local files is ready to be used as context: its cards are proportionate and current and the work starts on the files it needs.
- **[Proportionate, current cards](SPECS.md#hideal-cards-proportionate-and-current):** A folder's cards cover what is in it, about one card per thing people ask about, and change when the files change.

## Where to go next

- Up: [hubofhubs](../../../README.md)
- Intent: [The Subconscious](../README.md)
- Repository: [top README](../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
