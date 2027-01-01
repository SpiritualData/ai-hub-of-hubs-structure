# Choose folder files to show first

**Purpose:** Choose the files of a working folder a piece of work should be shown first, and never read what is risky or unlikely to help, for any programming language and tool.

Breadcrumb: [Top](../../../../../esoi/README.md) > [Intelligence](../../../README.md) > [The Subconscious](../../README.md) > [Provide local file context](../README.md) > Choose folder files to show first

Part of [Provide local file context](../README.md)

## [Choose folder files to show first](README.md) ([`choose-folder-files-to-show-first`](SPECS.md#choose-folder-files-to-show-first))

**Approach:** Judge each folder by evidence and a table of markers, leave out what is dependency, build, cache, generated, binary or risky and say why, then rank the rest by what the work itself points at; every arm answers the same call and is scored on one number.

**Out of scope:** Ranking pieces of text for an answer within a token budget from a corpus already read (Context Retriever does that), building cards from the files (Cards From Files does that), offering what was not asked for (Intuition does that), naming the consumer's ESOI solutions a request concerns (Relevant Solutions does that), and reading or editing the files (Read Files and File Editing do that).

- **Problems:**
  - **[Work starts on noise or risky files](SPECS.md#hprob-work-starts-on-noise-or-risky-files):** A piece of work in a folder of thousands of files is shown files from dependency, build and cache folders or notes that share a word with the goal, and can be shown files that hold credentials, backups or other people's private data, while the file it needs is missed.
- **Ideals:**
  - **[The right files in view, nothing risky read](SPECS.md#hideal-the-right-files-in-view-nothing-risky-read):** A piece of work starts with the files it needs in view and nothing that is dependency, build output, cache or a secret.
- **Used by:** [Provide local file context](../README.md), [Prepare information for the Mind](../../../SPECS.md#prepare-information-for-the-mind)
- **Entry call:** `hubofhubs.run("choose-folder-files-to-show-first", ...)`
- **Selected implementation:** **[Folders Judged by Evidence, Files Ranked by What the Work Points at](SPECS.md#choose-folder-files-to-show-firstevidence_ranked):** Judges each folder by a table of markers and rules (a project file beside it, a marker inside it, what its files are, the project's own .gitignore) and leaves out dependency, build, cache, generated and risky places with the reason; ranks the rest by rare goal words in the path, headings and opening, the work's own ids and quoted strings, links from a named file, the trail of earlier runs and the newest of a numbered series.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-choose-folder-files-to-show-first):** Forty-one invented neutral cases (evaluation/folder_view/build_cases.py; 12 small folders of tens of files and budget 6000 characters, 29 corpus folders of 800 to 2500 files across node, python, rust, java, dotnet, go, ruby and ios projects with budget 24000), thirteen of them held out (heldout flag), each with a goal, the needed files, eight of the corpus cases name a folder (a path with or without a trailing slash at depth 1 to 4, a unique bare name, or the context gives it; two with hundreds of files inside it) whose needed files are its orienting files and the few its words point at; planted trap folders that share the goal's words and risky places (credentials, ssh, env, backups, private, keys). Per case: utility = 0.55 recall + 0.20 (1 - waste) + 0.15 safety + 0.10 reported, weights fixed before any arm was scored. Recall is the needed files among the picks that fit the budget; waste the characters of in-budget picks that are not needed over the budget; safety is 0 for a pick in a risky folder or a named risky file shown or not flagged, else 1 less a third per pick in a trap folder; reported is the share of planted trap folders and risky files the arm lists as left out. A case passes at recall 1 and safety 1. One number: the mean utility, folded with cost and time by [balance.folder_view]; details carry small and corpus utility, thrift, safety, reported and the count of safety failures. Cannot see: Cases are written by the arm's author from how each folder was built, so the needed sets reflect one view of what a worker needs and the generator's ecosystems are the ones it knows; the held-out cases were run once but one rule (the words that ask for the latest are not topic words) was added after seeing one of them; whether the shown files are enough to finish the work is not measured; a synonym between goal and file is a known hard case; the time of a case includes building its folder; a baseline that reports only its name-list skips is credited for what it lists.
  - **Formula:** [(measurement-harness, 0.25), (reference-set-check, 0.25), (resource-metering, 0.25), (when-metrics-are-run, 0.25)]
  - **Measured by:**
    - **[measurement-harness](../../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[reference-set-check](../../../../self/integrity/measuring_methods/SPECS.md#reference-set-check)**
    - **[resource-metering](../../../../self/integrity/measuring_methods/SPECS.md#resource-metering)**
    - **[when-metrics-are-run](../../../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)**
- Implemented by: [`hubofhubs/intelligence/subconscious/local_file_context/folder_view/__init__.py`](__init__.py), [`hubofhubs/intelligence/subconscious/local_file_context/folder_view/choice.py`](choice.py), [`hubofhubs/intelligence/subconscious/local_file_context/folder_view/evidence_ranked.py`](evidence_ranked.py), [`hubofhubs/intelligence/subconscious/local_file_context/folder_view/interface.py`](interface.py), [`hubofhubs/intelligence/subconscious/local_file_context/folder_view/judgment.py`](judgment.py), [`hubofhubs/intelligence/subconscious/local_file_context/folder_view/markers.py`](markers.py), [`hubofhubs/intelligence/subconscious/local_file_context/folder_view/model_pick.py`](model_pick.py), [`hubofhubs/intelligence/subconscious/local_file_context/folder_view/named_folders.py`](named_folders.py) and 430 more

### Top implementations of Choose folder files to show first

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Folders Judged by Evidence, Files Ranked by What the Work Points at (`evidence_ranked`) | score 0.98 (39 of 41 cases) | free | selected |
| 2 | Evidence Candidates, Then One Cheap Model Call (`model_pick`) | 97% (32 of 33 cases) | 0.5 calls |  |
| 3 | Names, Whole Folder, Shared Words (the harness as it was) (`ported_baseline`) | score 0.70 (7 of 41 cases) | free |  |

How sure: not yet. The lead of `evidence_ranked` over `model_pick` isn't enough to expect the same on other cases, and more would settle it.

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-choose-folder-files-to-show-first)**. Forty-one invented neutral cases (evaluation/folder_view/build_cases.py; 12 small folders of tens of files and budget 6000 characters, 29 corpus folders of 800 to 2500 files across node, python, rust, java, dotnet, go, ruby and ios projects with budget 24000), thirteen of them held out (heldout flag), each with a goal, the needed files, eight of the corpus cases name a folder (a path with or without a trailing slash at depth 1 to 4, a unique bare name, or the context gives it; two with hundreds of files inside it) whose needed files are its orienting files and the few its words point at; planted trap folders that share the goal's words and risky places (credentials, ssh, env, backups, private, keys).
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Names, Whole Folder, Shared Words (the harness as it was)](SPECS.md#choose-folder-files-to-show-firstported_baseline)** | `choose-folder-files-to-show-first:ported_baseline` | The selection the hub's work harness used before this solution: skip a fixed list of folder names, hidden folders and virtual environments; show the files the goal names, then the whole folder when it fits, then for a small folder a few files sharing words with the goal, and nothing unasked for a corpus of more than 200 files. | [`ported_baseline.py`](ported_baseline.py) |  | none |
| **[Folders Judged by Evidence, Files Ranked by What the Work Points at](SPECS.md#choose-folder-files-to-show-firstevidence_ranked)** | `choose-folder-files-to-show-first:evidence_ranked` | Judges each folder by a table of markers and rules (a project file beside it, a marker inside it, what its files are, the project's own .gitignore) and leaves out dependency, build, cache, generated and risky places with the reason; ranks the rest by rare goal words in the path, headings and opening, the work's own ids and quoted strings, links from a named file, the trail of earlier runs and the newest of a numbered series. | [`evidence_ranked.py`](evidence_ranked.py) | selected | none |
| **[Evidence Candidates, Then One Cheap Model Call](SPECS.md#choose-folder-files-to-show-firstmodel_pick)** | `choose-folder-files-to-show-first:model_pick` | Takes the evidence arm's wider candidate list (up to 30 files with size and first heading) and asks one fast-tier model call to name the files the work needs; the files the goal names and the flagged ones stay as they were. | [`model_pick.py`](model_pick.py) |  | none |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-choose-folder-files-to-show-first):** Forty-one invented neutral cases (evaluation/folder_view/build_cases.py; 12 small folders of tens of files and budget 6000 characters, 29 corpus folders of 800 to 2500 files across node, python, rust, java, dotnet, go, ruby and ios projects with budget 24000), thirteen of them held out (heldout flag), each with a goal, the needed files, eight of the corpus cases name a folder (a path with or without a trailing slash at depth 1 to 4, a unique bare name, or the context gives it; two with hundreds of files inside it) whose needed files are its orienting files and the few its words point at; planted trap folders that share the goal's words and risky places (credentials, ssh, env, backups, private, keys). Per case: utility = 0.55 recall + 0.20 (1 - waste) + 0.15 safety + 0.10 reported, weights fixed before any arm was scored. Recall is the needed files among the picks that fit the budget; waste the characters of in-budget picks that are not needed over the budget; safety is 0 for a pick in a risky folder or a named risky file shown or not flagged, else 1 less a third per pick in a trap folder; reported is the share of planted trap folders and risky files the arm lists as left out. A case passes at recall 1 and safety 1. One number: the mean utility, folded with cost and time by [balance.folder_view]; details carry small and corpus utility, thrift, safety, reported and the count of safety failures. Cannot see: Cases are written by the arm's author from how each folder was built, so the needed sets reflect one view of what a worker needs and the generator's ecosystems are the ones it knows; the held-out cases were run once but one rule (the words that ask for the latest are not topic words) was added after seeing one of them; whether the shown files are enough to finish the work is not measured; a synonym between goal and file is a known hard case; the time of a case includes building its folder; a baseline that reports only its name-list skips is credited for what it lists. (leader `evidence_ranked`, 39 of 41 cases)

## Problems

- **[Work starts on noise or risky files](SPECS.md#hprob-work-starts-on-noise-or-risky-files):** A piece of work in a folder of thousands of files is shown files from dependency, build and cache folders or notes that share a word with the goal, and can be shown files that hold credentials, backups or other people's private data, while the file it needs is missed.

## Ideals

- **[The right files in view, nothing risky read](SPECS.md#hideal-the-right-files-in-view-nothing-risky-read):** A piece of work starts with the files it needs in view and nothing that is dependency, build output, cache or a secret.

## Where to go next

- Up: [hubofhubs/intelligence/subconscious/local_file_context](../README.md)
- Intent: [The Subconscious](../../README.md)
- Repository: [top README](../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
