# Specifications of file_reading

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [The Tools](../SPECS.md#tools)

## Solutions

### read-files-within-a-folder

<!-- esoi-base: name=fc6c7233 approach=1113c411 purpose=ae7880f7 description=29f0c03a out_of_scope=47d73d32 measures_of_success=ae7880f7 milestones=02b4af19 parameters=903ea500 inputs=9f6618aa outputs=5121628f effects=f6c56c02 usage_notes=453b3f91 application_question=e4ead3a3 problem_ids=38f6a005 ideal_ids=f52f1be1 metric_ids=ad368e95 implementations=4f13e637 interface_name=ce36a9ab selected=4f13e637 authoritative_metric_id=ad368e95 milestones_sentence=a43a464f -->

> Chosen now: [Folder Reader](#read-files-within-a-folderfolder_reader) (it is the one selected).

**Name:** Read files within a folder

**Approach:** List the text files of one folder and read the ones asked for, never outside the folder and never more than a size cap, so one read cannot flood a context.

**Purpose:** Read the files a task or a card builder needs, without leaving the folder it was given.

**Description:** Lists and reads the text files of a folder, never outside it: the world-facing half of working with files that Cards From Files builds on.

**Out of scope:** Writing files (File Editing does that) and deciding which files matter (Cards From Files and the Context Retriever do that).

**Measures of success:** Read the files a task or a card builder needs, without leaving the folder it was given.

**Milestones:**
- read-files-task [metric=metric-read-files@tier-2]
  - **Sentence:** Read the files a task or a card builder needs, without leaving the folder it was given. (authoritative metric metric-read-files).

**Parameters:** None.

**Inputs:**
- folder (a folder)
- paths (optionally, paths)
- suffixes (optionally, suffixes)

**Outputs:**
- file_paths (the file paths of a folder)
- file_texts (the text of the files asked for)

**Effects:** read_only (reads the folder; writes nothing)

**Usage notes:** `hubofhubs.run("read-files-within-a-folder", {"root": ".", "paths": []})` reads the text files of a folder.

**Application question:** What folder should be read, and what kinds of files in it?

**Problem ids:**
- [hprob-each-product-wires-its-own-tools](../SPECS.md#hprob-each-product-wires-its-own-tools) (Every product wires its own tools)

**Ideal ids:**
- [HI4](../../../SPECS.md#hi4) (Swappable parts)

**Metric ids:**
- [metric-read-files](#metric-for-read-files-within-a-folder)

**Implementations:**
- [folder_reader](#read-files-within-a-folderfolder_reader) (Folder Reader)

**Interface name:** FileReading

**Selected:** [folder_reader](#read-files-within-a-folderfolder_reader) (Folder Reader)

**Authoritative metric id:** [metric-read-files](#metric-for-read-files-within-a-folder)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Knowledge:** text` to fill one): Knowledge, Tags.

## Implementations

### read-files-within-a-folder:folder_reader

<!-- esoi-base: name=4e3e2b94 description=57232df9 advantages=03b9f1b8 disadvantages=706e9005 artifacts=a956bb9f solution_id=cf7c5672 -->

**Name:** Folder Reader

**Description:** Lists and reads the text files of one folder, never outside it, skipping what is not text or too large.

**Advantages:** Local, free and safe by construction.

**Disadvantages:** Local files only.

**Artifacts:**
- [hubofhubs/world/tools/file_reading/read_files.py](read_files.py)

**Solution id:** [read-files-within-a-folder](#read-files-within-a-folder) (Read files within a folder)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

## Metrics

### Metric for Read files within a folder

<!-- esoi-base: purpose=58a5d403 limitations=13fd8892 cascading_conditionals=4a64665a formula=99ce181c cascading_conditionals_when=bd1cb5e1 solution_ids=cf7c5672 measuring_solution_ids=ef3edf3e ideal_ids=f52f1be1 command=1bb1cce8 parent_metric_ids=dccdef10 -->

**Metric id:** metric-read-files · **Measures:** [read-files-within-a-folder](#read-files-within-a-folder)

**Formula:** [(measurement-harness, 0.5), (scripted-check, 0.5)]

> **Measured by:**
>
> - **measurement-harness** ([measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness))
> - **scripted-check** ([scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check))

**Purpose:** Conformance cases written here over a temporary folder. Cannot see: Local files only; a remote file system is a researched candidate with no arm yet.

**Limitations:** Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:**
- offline [sample=full | real=no | gate=all-pass | tier=2]
  - **When:** hubofhubs/world/tools/file_reading/tests/test_act_read_files.py passes

**Solution ids:**
- [read-files-within-a-folder](#read-files-within-a-folder) (Read files within a folder)

**Measuring solution ids:**
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)

**Ideal ids:**
- [HI4](../../../SPECS.md#hi4) (Swappable parts)

**Command:** python3 -m pytest hubofhubs/world/tools/file_reading/tests/test_act_read_files.py

**Parent metric ids:**
- [metric-the-tools](../../SPECS.md#metric-for-use-the-best-tool-of-each-category-the-tools)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters.
