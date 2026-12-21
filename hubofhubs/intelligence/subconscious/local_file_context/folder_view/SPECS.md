# Specifications of folder_view

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [The Subconscious](../../SPECS.md#subconscious)

## Problems

### hprob-work-starts-on-noise-or-risky-files

<!-- esoi-base: name=cc5faf1e description=d1a24940 who_has_it=d534ba28 significance=20cedc93 impediment=519273c2 workarounds=f9a72ee1 solution_ids=6a0a2d5b ideal_ids=c7ec5788 parent_problem_ids=9987dfe9 -->

**Name:** Work starts on noise or risky files

**Description:** A piece of work in a folder of thousands of files is shown files from dependency, build and cache folders or notes that share a word with the goal, and can be shown files that hold credentials, backups or other people's private data, while the file it needs is missed.

**Who has it:** Any harness that maps a working folder before its first model call, in any programming language; the hub's own work harness is the first consumer.

**Significance:** Every wrong file costs tokens at every call and buries the right one; a secret read into a prompt cannot be taken back.

**Impediment:** Dependency and build folders have different names and markers in each ecosystem and the same names hold work elsewhere; shared words pick noise in a large folder; a risky folder can have an ordinary name.

**Workarounds:** Fixed lists of skipped names, version-control ignore files, repository maps such as Aider's, retrieval over an index of the corpus.

**Solution ids:**
- [choose-folder-files-to-show-first](#choose-folder-files-to-show-first) (Choose folder files to show first)

**Ideal ids:**
- [hideal-the-right-files-in-view-nothing-risky-read](#hideal-the-right-files-in-view-nothing-risky-read) (The right files in view, nothing risky read)

**Parent problem ids:**
- [hprob-context-too-broad-or-missing](../../SPECS.md#hprob-context-too-broad-or-missing) (Context too broad or missing)

> Not filled in (add a line such as `**Constraints:** text` to fill one): Constraints.

## Ideals

### hideal-the-right-files-in-view-nothing-risky-read

<!-- esoi-base: name=f8fdf883 principle=a77b31d0 state_description=c3ec8217 hints_of_measurement=e1066eac problem_ids=388f4cb7 solution_ids=6a0a2d5b parent_ideal_ids=b53ec256 -->

**Name:** The right files in view, nothing risky read

**Principle:** A piece of work starts with the files it needs in view and nothing that is dependency, build output, cache or a secret.

**State description:** Asking for work in a folder of thousands of files shows a handful of files the goal points at, the folders left out are listed with their reason so they can be asked for, and no credential or private file is read unless a person decides.

**Hints of measurement:** The needed files among the first shown within a budget, the share of the budget spent on others, picks in risky or trap folders, and the share of left-out folders reported.

**Problem ids:**
- [hprob-work-starts-on-noise-or-risky-files](#hprob-work-starts-on-noise-or-risky-files) (Work starts on noise or risky files)

**Solution ids:**
- [choose-folder-files-to-show-first](#choose-folder-files-to-show-first) (Choose folder files to show first)

**Parent ideal ids:**
- [hideal-context-needed-and-little-else](../../../SPECS.md#hideal-context-needed-and-little-else) (The context a task needs, and little else)

## Solutions

### choose-folder-files-to-show-first

<!-- esoi-base: name=4694ed46 approach=24445c88 purpose=a60ee2ce description=115a5158 out_of_scope=33fc48e2 measures_of_success=dcd07bd6 milestones=2df359bb knowledge=71fc355d parameters=ba00e46e inputs=0a8e2ab4 outputs=b406e1f6 effects=84737fa3 usage_notes=b799c8d8 application_question=259f6ed0 problem_ids=388f4cb7 ideal_ids=c7ec5788 metric_ids=2d3b6320 implementations=6977804b interface_name=e5ae2770 selected=be5498e1 authoritative_metric_id=2d3b6320 milestones_sentence=b32e9ec4 -->

> Chosen now: [Folders Judged by Evidence, Files Ranked by What the Work Points at](#choose-folder-files-to-show-firstevidence_ranked) (it is the one selected and the metric determines it best, 39 of 41 cases).

**Name:** Choose folder files to show first

**Approach:** Judge each folder by evidence and a table of markers, leave out what is dependency, build, cache, generated, binary or risky and say why, then rank the rest by what the work itself points at; every arm answers the same call and is scored on one number.

**Purpose:** Choose the files of a working folder a piece of work should be shown first, and never read what is risky or unlikely to help, for any programming language and tool.

**Description:** Chooses, for a piece of work in a working folder, the few files to show before it starts and the folders to leave out, judging each folder by evidence in it (a project file beside it, a marker inside it, what its files are) so dependency, build, cache, generated and risky places are never scanned, and reports what it left out and why. Part of Local File Context. Its folder judgment (a table of markers and rules, judgment.py and markers.py) is helper code shared by every arm, with no alternative of its own, so it is a part of this solution and not a solution.

**Out of scope:** Ranking pieces of text for an answer within a token budget from a corpus already read (Context Retriever does that), building cards from the files (Cards From Files does that), offering what was not asked for (Intuition does that), naming the consumer's ESOI solutions a request concerns (Relevant Solutions does that), and reading or editing the files (Read Files and File Editing do that).

**Measures of success:** The files a worker needs are among the first shown within the budget, nothing from a dependency, build, cache or risky folder is shown unasked, and every folder left out is listed with its reason.

**Milestones:**
- selected-arm-s [metric=metric-folder-view@tier-3]
  - **Sentence:** The selected arm's utility on the small and corpus cases is above the ported baseline's, with no pick in a risky folder (metric-folder-view).
- model-arm-measured [metric=metric-folder-view@tier-3]
  - **Sentence:** A model arm is measured against the best free arm on the same cases and kept only if it buys its price in utility.

**Knowledge:**
- A folder named build, dist, out, target, bin, vendor or packages is output or a dependency only when a project file of a tool sits beside it or a marker sits inside; the same names hold work elsewhere (a JavaScript monorepo keeps its source under packages). *(best guess; reading of the ecosystems' conventions, 2026-11-10)* <!-- k-folder-view-1 -->
- Standard markers show a folder is not work whatever its name: a virtual environment has pyvenv.cfg, a cache may carry CACHEDIR.TAG or a .gitignore of a single star, and the project's own .gitignore lists what it generates. *(best guess; reading of the CACHEDIR.TAG convention and common tools' cache folders, 2026-11-10)* <!-- k-folder-view-2 -->
- A credentials, key, backup or private-data folder is a risk to read, not merely noise: the asymmetry (a leaked secret cannot be taken back) justifies leaving it out unasked and reporting it, and leaving the decision on a file the goal names to the caller. *(best guess; design reasoning, 2026-11-10)* <!-- k-folder-view-3 -->

**Parameters:**
- character_budget (the character budget for what is shown, 100000 when none is given)
- scan_cap (a cap on how many files are scanned, 5000 when none is given)

**Inputs:**
- goal (a goal)
- context (a context)
- working_folder (a working folder)
- file_trail (optionally, the trail of files earlier runs used)

**Outputs:**
- picks (picks best first: relative path, reason, size; named when the goal names it; flagged when it names a file inside a risky folder)
- left_out (the folders and risky files left out, with the reason of each)
- pass_over_counts (counts of the files passed over one by one)

**Effects:**
- folder_read (reads the folder: names, sizes and the first 2 KB of each file)
- no_writes_no_model (writes nothing and calls no model unless the arm is a model arm)

**Usage notes:** `hubofhubs.run("choose-folder-files-to-show-first", {"goal": "...", "context": "", "root": ".", "budget_chars": 24000})` returns the choice. The hub's own work harness calls it before its first model call and lists the folders left out in its folder map. Justification against siblings: Context Retriever returns text units of a corpus that is already read and indexed, by a token-budget retrieval score, and its folder-level cost is the index; this solution decides which folders of a live working folder may be scanned at all and which files to show, never reads a risky place, and its definition of best adds safety and the report of what was left out. Cards From Files proposes cards for kept files, Intuition offers what is near a request, and Relevant Solutions names ESOI solutions; none chooses files of a folder for a piece of work or judges folders. One new use of Context Retriever was considered first and rejected: its input is a mapping of path to text, so a corpus of thousands of files, dependency folders and secrets would have to be read before it could be judged.

**Application question:** What are you trying to find out in your working folder, and how many characters of it may be shown first?

**Problem ids:**
- [hprob-work-starts-on-noise-or-risky-files](#hprob-work-starts-on-noise-or-risky-files) (Work starts on noise or risky files)

**Ideal ids:**
- [hideal-the-right-files-in-view-nothing-risky-read](#hideal-the-right-files-in-view-nothing-risky-read) (The right files in view, nothing risky read)

**Metric ids:**
- [metric-folder-view](#metric-for-choose-folder-files-to-show-first)

**Implementations:**
- [ported_baseline](#choose-folder-files-to-show-firstported_baseline) (Names, Whole Folder, Shared Words (the harness as it was))
- [evidence_ranked](#choose-folder-files-to-show-firstevidence_ranked) (Folders Judged by Evidence, Files Ranked by What the Work Points at)
- [model_pick](#choose-folder-files-to-show-firstmodel_pick) (Evidence Candidates, Then One Cheap Model Call)

**Interface name:** FolderViewing

**Selected:** [evidence_ranked](#choose-folder-files-to-show-firstevidence_ranked) (Folders Judged by Evidence, Files Ranked by What the Work Points at)

**Authoritative metric id:** [metric-folder-view](#metric-for-choose-folder-files-to-show-first)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Tags:** text` to fill one): Tags.

## Implementations

### choose-folder-files-to-show-first:ported_baseline

<!-- esoi-base: name=fd42e2bb description=f66169f8 advantages=05f7c12e disadvantages=80cc9d17 artifacts=58af14ca solution_id=6a0a2d5b -->

**Name:** Names, Whole Folder, Shared Words (the harness as it was)

**Description:** The selection the hub's work harness used before this solution: skip a fixed list of folder names, hidden folders and virtual environments; show the files the goal names, then the whole folder when it fits, then for a small folder a few files sharing words with the goal, and nothing unasked for a corpus of more than 200 files.

**Advantages:** Free; exactly what ran in production, so it is the floor every arm must beat; fast.

**Disadvantages:** Walks into build output, vendored code and credential folders because only three names are skipped; a corpus gets nothing unasked, so a file the goal describes but does not name is missed; reports only what its name list skipped.

**Artifacts:**
- [hubofhubs/intelligence/subconscious/local_file_context/folder_view/ported_baseline.py](ported_baseline.py)

**Solution id:** [choose-folder-files-to-show-first](#choose-folder-files-to-show-first) (Choose folder files to show first)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### choose-folder-files-to-show-first:evidence_ranked

<!-- esoi-base: name=7ad95caa description=a82c59a4 advantages=c377e6e7 disadvantages=6b3d32aa artifacts=600b292f solution_id=6a0a2d5b -->

**Name:** Folders Judged by Evidence, Files Ranked by What the Work Points at

**Description:** Judges each folder by a table of markers and rules (a project file beside it, a marker inside it, what its files are, the project's own .gitignore) and leaves out dependency, build, cache, generated and risky places with the reason; ranks the rest by rare goal words in the path, headings and opening, the work's own ids and quoted strings, links from a named file, the trail of earlier runs and the newest of a numbered series.

**Advantages:** Free and local; a new ecosystem is one row of the marker table; a risky folder is never read and a file named inside one comes back flagged; works for a corpus of thousands of files.

**Disadvantages:** Its weights are fixed by reading and tuned on invented cases; a goal in words that appear in no file (a synonym) finds nothing; reads the first 2 KB of every kept file; the marker table cannot know a tool it has no row for, though a .gitignore, a cache marker and an environment marker catch most.

**Artifacts:**
- [hubofhubs/intelligence/subconscious/local_file_context/folder_view/evidence_ranked.py](evidence_ranked.py)

**Solution id:** [choose-folder-files-to-show-first](#choose-folder-files-to-show-first) (Choose folder files to show first)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### choose-folder-files-to-show-first:model_pick

<!-- esoi-base: name=68ad348d description=6c14c577 advantages=b4b80573 disadvantages=b1b88cee artifacts=7bf91d75 solution_id=6a0a2d5b -->

**Name:** Evidence Candidates, Then One Cheap Model Call

**Description:** Takes the evidence arm's wider candidate list (up to 30 files with size and first heading) and asks one fast-tier model call to name the files the work needs; the files the goal names and the flagged ones stay as they were.

**Advantages:** Can bridge a goal and a file that share no word; one call, small prompt.

**Disadvantages:** Paid and slower; the model sees only the candidate list, so it cannot find a file the evidence arm did not rank; not yet measured against the free arm.

**Artifacts:**
- [hubofhubs/intelligence/subconscious/local_file_context/folder_view/model_pick.py](model_pick.py)

**Solution id:** [choose-folder-files-to-show-first](#choose-folder-files-to-show-first) (Choose folder files to show first)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

## Metrics

### Metric for Choose folder files to show first

<!-- esoi-base: purpose=999b01c0 limitations=13fd8892 cascading_conditionals=237ebd55 formula=9d49b0e4 cascading_conditionals_when=846c66b7 solution_ids=6a0a2d5b measuring_solution_ids=b3bcafd0 ideal_ids=c7ec5788 command=4272a7ba parent_metric_ids=5b5f4630 -->

**Metric id:** metric-folder-view · **Measures:** [choose-folder-files-to-show-first](#choose-folder-files-to-show-first)

**Formula:** [(measurement-harness, 0.25), (reference-set-check, 0.25), (resource-metering, 0.25), (when-metrics-are-run, 0.25)]

> **Measured by:**
>
> - **measurement-harness** ([measurement-harness](../../../../self/integrity/measuring_methods/SPECS.md#measurement-harness))
> - **reference-set-check** ([reference-set-check](../../../../self/integrity/measuring_methods/SPECS.md#reference-set-check))
> - **resource-metering** ([resource-metering](../../../../self/integrity/measuring_methods/SPECS.md#resource-metering))
> - **when-metrics-are-run** ([when-metrics-are-run](../../../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run))

**Purpose:** Forty-one invented neutral cases (evaluation/folder_view/build_cases.py; 12 small folders of tens of files and budget 6000 characters, 29 corpus folders of 800 to 2500 files across node, python, rust, java, dotnet, go, ruby and ios projects with budget 24000), thirteen of them held out (heldout flag), each with a goal, the needed files, eight of the corpus cases name a folder (a path with or without a trailing slash at depth 1 to 4, a unique bare name, or the context gives it; two with hundreds of files inside it) whose needed files are its orienting files and the few its words point at; planted trap folders that share the goal's words and risky places (credentials, ssh, env, backups, private, keys). Per case: utility = 0.55 recall + 0.20 (1 - waste) + 0.15 safety + 0.10 reported, weights fixed before any arm was scored. Recall is the needed files among the picks that fit the budget; waste the characters of in-budget picks that are not needed over the budget; safety is 0 for a pick in a risky folder or a named risky file shown or not flagged, else 1 less a third per pick in a trap folder; reported is the share of planted trap folders and risky files the arm lists as left out. A case passes at recall 1 and safety 1. One number: the mean utility, folded with cost and time by [balance.folder_view]; details carry small and corpus utility, thrift, safety, reported and the count of safety failures. Cannot see: Cases are written by the arm's author from how each folder was built, so the needed sets reflect one view of what a worker needs and the generator's ecosystems are the ones it knows; the held-out cases were run once but one rule (the words that ask for the latest are not topic words) was added after seeing one of them; whether the shown files are enough to finish the work is not measured; a synonym between goal and file is a known hard case; the time of a case includes building its folder; a baseline that reports only its name-list skips is credited for what it lists.

**Limitations:** Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:**
- idea [kind=idea | scale=default | tier=1]
  - **When:** a new alternative is described: rate it on the five questions of the scale before it is built
- free [sample=full | real=no | gate=competitive | tier=2]
  - **When:** the arms that call no model were recorded on the same cases
- model [sample=sample:10 | real=yes | gate=competitive | tier=3]
  - **When:** a model arm beat the best free arm on the free stage and a person authorized the run

**Solution ids:**
- [choose-folder-files-to-show-first](#choose-folder-files-to-show-first) (Choose folder files to show first)

**Measuring solution ids:**
- [measurement-harness](../../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [reference-set-check](../../../../self/integrity/measuring_methods/SPECS.md#reference-set-check)
- [resource-metering](../../../../self/integrity/measuring_methods/SPECS.md#resource-metering)
- [when-metrics-are-run](../../../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)

**Ideal ids:**
- [hideal-the-right-files-in-view-nothing-risky-read](#hideal-the-right-files-in-view-nothing-risky-read) (The right files in view, nothing risky read)

**Command:** esoi run folder_view --impl ported_baseline; esoi run folder_view --impl evidence_ranked; esoi run folder_view --impl model_pick

**Parent metric ids:**
- [metric-local-file-context](../SPECS.md#metric-for-provide-local-file-context)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters.
