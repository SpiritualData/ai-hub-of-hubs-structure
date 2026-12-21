# Specifications of local_file_context

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [The Subconscious](../SPECS.md#subconscious)

## Problems

### hprob-local-files-are-not-yet-context

<!-- esoi-base: name=19d6b253 description=92150573 who_has_it=d91a8a0c significance=20cedc93 impediment=bad56953 workarounds=36f1f80e solution_ids=345e2376 ideal_ids=b2746e11 parent_problem_ids=9987dfe9 -->

**Name:** Local files are not yet context

**Description:** A piece of work in a local folder has files but no cards for them and no view of which files matter, so it reads too much, reads what is risky, or misses what it needs.

**Who has it:** Any assistant that works in a folder of files on a person's computer or server.

**Significance:** Every wrong file costs tokens at every call and buries the right one; a secret read into a prompt cannot be taken back.

**Impediment:** Folders differ by ecosystem and by person; grouping and choosing are different jobs that fail differently and need different measures.

**Workarounds:** Cards written by hand or by a model, one card per file, repository maps, fixed lists of skipped names.

**Solution ids:**
- [provide-local-file-context](#provide-local-file-context) (Provide local file context)

**Ideal ids:**
- [hideal-a-working-folder-is-ready-as-context](#hideal-a-working-folder-is-ready-as-context) (A working folder is ready as context)

**Parent problem ids:**
- [hprob-context-too-broad-or-missing](../SPECS.md#hprob-context-too-broad-or-missing) (Context too broad or missing)

> Not filled in (add a line such as `**Constraints:** text` to fill one): Constraints.

## Ideals

### hideal-a-working-folder-is-ready-as-context

<!-- esoi-base: name=d5c47d86 principle=f68cccca state_description=d10af5af hints_of_measurement=90789b34 problem_ids=f3a7aadf solution_ids=345e2376 parent_ideal_ids=b53ec256 -->

**Name:** A working folder is ready as context

**Principle:** A folder of local files is ready to be used as context: its cards are proportionate and current and the work starts on the files it needs.

**State description:** Asking for work in a folder shows a handful of files the goal points at, the folders left out are listed with their reason, and recall finds the folder's topics in a small, current set of cards.

**Hints of measurement:** The measures of its two parts: file finding and topic cases for the cards; needed files shown within the budget with nothing risky read.

**Problem ids:**
- [hprob-local-files-are-not-yet-context](#hprob-local-files-are-not-yet-context) (Local files are not yet context)

**Solution ids:**
- [provide-local-file-context](#provide-local-file-context) (Provide local file context)

**Parent ideal ids:**
- [hideal-context-needed-and-little-else](../../SPECS.md#hideal-context-needed-and-little-else) (The context a task needs, and little else)

### hideal-cards-proportionate-and-current

<!-- esoi-base: name=ca0dac76 principle=9afd488b state_description=d82138fb hints_of_measurement=311b7ef6 problem_ids=1b94ac86 solution_ids=23515b21 parent_ideal_ids=38294d4e -->

**Name:** Proportionate, current cards

**Principle:** A folder's cards cover what is in it, about one card per thing people ask about, and change when the files change.

**State description:** Asking about any part of a folder finds a card that names the right files, the store stays about the size of the folder's topics, and no card describes code that is gone.

**Hints of measurement:** The file a task needs is among the first files of the cards a fixed selector picks; cards per folder stay level across rebuilds; an edited file's cards are reported stale.

**Problem ids:**
- [hprob-files-without-cards](cards_from_files/SPECS.md#hprob-files-without-cards) (Files without cards)

**Solution ids:**
- [propose-cards-from-files](cards_from_files/SPECS.md#propose-cards-from-files) (Propose cards from files)

**Parent ideal ids:**
- [HI1](../../../SPECS.md#hi1) (The best option for each case is in use)

## Solutions

### provide-local-file-context

<!-- esoi-base: name=e3753824 approach=408fdbda purpose=b6efa194 description=038ef96a out_of_scope=f6b70327 measures_of_success=f0f15d76 milestones=b6afafa3 knowledge=a8671876 tags=f0e4caf3 parameters=6d4e0e29 inputs=3fa079cc outputs=3cfba608 effects=f6c56c02 usage_notes=678f6499 application_question=c5270392 problem_ids=f3a7aadf ideal_ids=b2746e11 metric_ids=5b5f4630 implementations=730d725c interface_name=c6b86126 selected=730d725c authoritative_metric_id=5b5f4630 milestones_sentence=642bc85e -->

> Chosen now: [Folder View and Card Builder, Called as They are Selected](#provide-local-file-contextcomposition) (it is the one selected).

**Name:** Provide local file context

**Approach:** Treat a folder of files as one source with two needs: group its files into cards for recall, and choose which files and folders the work sees first, each measured on its own.

**Purpose:** Make the files a piece of work sits in available as context, as cards and as the files to show first, without reading what is risky or useless.

**Description:** Makes the files of a local working folder usable as context for a piece of work: the cards its files need, and the few files to show first with the folders left out. Cards From Files builds the cards; Folder View chooses what the work sees, judging each folder by evidence (its table of markers is a part of Folder View, not a solution of its own).

**Out of scope:** Ranking text for an answer within a token budget from a corpus already read (Context Retriever), keeping cards (Card Store) and reading or writing files in general (Read Files and File Editing).

**Measures of success:** The metrics of its parts: the balanced score of the card builders and the utility of the folder view.

**Milestones:**
- part-reaches-its [metric=metric-local-file-context@tier-2]
  - **Sentence:** Each part reaches its own milestone: the selected builder of Cards From Files and the selected arm of Folder View are the ones their metrics choose (authoritative metric metric-local-file-context, read from the metrics of its two parts).

**Knowledge:** Placement against siblings: Context Retriever picks from material already read and cards already kept, Intuition offers what occurs unasked, Relevant Solutions names ESOI solutions; only these two parts start from a folder of files. Cards From Files and Folder View are separate solutions with their own arms and metrics, so they stay children and are not merged. Folder Judgment (the marker table and its rules, judgment.py and markers.py) has no alternative of its own: all three Folder View arms use it as helper code, so it stays a part of Folder View. Knowledge rows: knowledge.csv: k-local-file-context-1.

**Tags:** [{"tag": "shared-folder-reading", "risk_ids": ["R1", "R2"]}]

**Parameters:** character_budget (the character budget, 100000 when none is given)

**Inputs:**
- goal (a goal)
- working_folder (a working folder)

**Outputs:**
- files_to_show (the files to show first, with the folders left out, from Folder View)
- folder_cards (the cards for the folder, from Cards From Files)

**Effects:** read_only (reads the folder; writes nothing)

**Usage notes:** `hubofhubs.run("provide-local-file-context", {"goal": "...", "root": "."})` returns the files to show first and the folders left out; `build` proposes cards. The Subconscious calls it with a working folder.

**Application question:** What work are you doing, and where do its files sit?

**Problem ids:**
- [hprob-local-files-are-not-yet-context](#hprob-local-files-are-not-yet-context) (Local files are not yet context)

**Ideal ids:**
- [hideal-a-working-folder-is-ready-as-context](#hideal-a-working-folder-is-ready-as-context) (A working folder is ready as context)

**Metric ids:**
- [metric-local-file-context](#metric-for-provide-local-file-context)

**Implementations:**
- [composition](#provide-local-file-contextcomposition) (Folder View and Card Builder, Called as They are Selected)

**Interface name:** LocalFileContexting

**Selected:** [composition](#provide-local-file-contextcomposition) (Folder View and Card Builder, Called as They are Selected)

**Authoritative metric id:** [metric-local-file-context](#metric-for-provide-local-file-context)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

## Implementations

### provide-local-file-context:composition

<!-- esoi-base: name=e123dd6d description=987a4740 advantages=79c11409 disadvantages=966788ad artifacts=21b2986f solution_id=345e2376 uses_solution_ids=bcc7ba8c -->

**Name:** Folder View and Card Builder, Called as They are Selected

**Description:** Prepares a working folder by calling the selected Folder View for the files to show first and the folders left out, and hands card building to the selected Cards From Files.

**Advantages:** Each part keeps its own arms and metric; the Subconscious asks one solution for a folder.

**Disadvantages:** A level between the caller and the parts; it adds no judgment of its own.

**Artifacts:**
- [hubofhubs/intelligence/subconscious/local_file_context/flow.py](flow.py)

**Solution id:** [provide-local-file-context](#provide-local-file-context) (Provide local file context)

**Uses solution ids:**
- [propose-cards-from-files](cards_from_files/SPECS.md#propose-cards-from-files) (Propose cards from files)
- [choose-folder-files-to-show-first](folder_view/SPECS.md#choose-folder-files-to-show-first) (Choose folder files to show first)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

## Metrics

### Metric for Provide local file context

<!-- esoi-base: purpose=4c01e076 limitations=13fd8892 cascading_conditionals=69f2fa45 formula=898aec96 cascading_conditionals_when=d8bbdfa7 solution_ids=345e2376 measuring_solution_ids=54af77c5 ideal_ids=b2746e11 parent_metric_ids=013f242c -->

**Metric id:** metric-local-file-context · **Measures:** [provide-local-file-context](#provide-local-file-context)

**Formula:** [(measurement-harness, 0.5), (reference-set-check, 0.5)]

> **Measured by:**
>
> - **measurement-harness** ([measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness))
> - **reference-set-check** ([reference-set-check](../../../self/integrity/measuring_methods/SPECS.md#reference-set-check))

**Purpose:** Draft: no cases or runs of its own yet. It is read from the authoritative metrics of its two parts (metric-cards-from-files and metric-folder-view), each on its own cases. Cannot see: It has no measure of the two parts together, such as a folder both indexed and viewed for one piece of work.

**Limitations:** Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:**
- idea [kind=idea | scale=default | tier=1]
  - **When:** a new way to use a folder as context is described: rate it on the five questions of the scale before it is built
- offline [real=no | gate=all-pass | tier=2]
  - **When:** the offline cases of both parts pass

**Solution ids:**
- [provide-local-file-context](#provide-local-file-context) (Provide local file context)

**Measuring solution ids:**
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [reference-set-check](../../../self/integrity/measuring_methods/SPECS.md#reference-set-check)

**Ideal ids:**
- [hideal-a-working-folder-is-ready-as-context](#hideal-a-working-folder-is-ready-as-context) (A working folder is ready as context)

**Parent metric ids:**
- [metric-the-subconscious](../../SPECS.md#metric-for-prepare-information-for-the-mind)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters, Command.
