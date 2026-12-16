# Specifications of file_reading

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Using the tools of the outside world](../SPECS.md#tools)

## Solutions

### read-files

<!-- esoi-base: name=0aa7047e description=29f0c03a purpose=ae7880f7 approach=1113c411 out_of_scope=47d73d32 measures_of_success=ae7880f7 milestones=02b4af19 parameters=903ea500 inputs=37188192 outputs=5c9aa054 effects=f44ec15e usage_notes=35a1090b application_question=e4ead3a3 problem_ids=38f6a005 ideal_ids=f52f1be1 metric_ids=ad368e95 implementations=4f13e637 interface_name=ce36a9ab selected=4f13e637 authoritative_metric_id=ad368e95 delegates_to=4fe70674 milestones_sentence=a43a464f -->

> Chosen now: [Folder reader](#read-filesfolder_reader) (it is the one selected).

**Name**: File Reading

**Description**: Lists and reads the text files of a folder, never outside it: the world-facing half of working with files that Cards From Files builds on.

**Purpose**: Read the files a task or a card builder needs, without leaving the folder it was given.

**Approach**: List the text files of one folder and read the ones asked for, never outside the folder and never more than a size cap, so one read cannot flood a context.

**Out of scope**: Writing files (File Editing does that) and deciding which files matter (Cards From Files and the Context Retriever do that).

**Measures of success**: Read the files a task or a card builder needs, without leaving the folder it was given.

**Milestones**:
- read-files-task [metric=metric-read-files@tier-2]
  - **Sentence**: Read the files a task or a card builder needs, without leaving the folder it was given. (authoritative metric metric-read-files).

**Parameters**: None.

**Inputs**: A folder, optionally paths and suffixes.

**Outputs**: The file paths of a folder, and the text of the files asked for.

**Effects**: Reads the folder; writes nothing.

**Usage notes**: `hubofhubs.run("read-files", {"root": ".", "paths": []})` reads the text files of a folder.

**Application question**: What folder should be read, and what kinds of files in it?

**Problem ids**:
- [hprob-each-product-wires-its-own-tools](../SPECS.md#hprob-each-product-wires-its-own-tools) (Every product wires its own tools)

**Ideal ids**:
- [HI4](../../../SPECS.md#hi4) (Swappable parts)

**Metric ids**:
- [metric-read-files](#metric-read-files)

**Implementations**:
- [folder_reader](#read-filesfolder_reader) (Folder reader)

**Interface name**: FileReading

**Selected**: [folder_reader](#read-filesfolder_reader) (Folder reader)

**Authoritative metric id**: [metric-read-files](#metric-read-files)

**Delegates to**:
- [internal-context](../../../body/internal_context/SPECS.md#internal-context) (Internal Context)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Knowledge**: text` to fill one): Knowledge, Tags, Change driver.

## Implementations

### read-files:folder_reader

<!-- esoi-base: solution_id=60168b97 name=8dd171e9 description=57232df9 advantages=03b9f1b8 disadvantages=706e9005 artifacts=a956bb9f -->

**Solution id**: [read-files](#read-files) (File Reading)

**Name**: Folder reader

**Description**: Lists and reads the text files of one folder, never outside it, skipping what is not text or too large.

**Advantages**: Local, free and safe by construction.

**Disadvantages**: Local files only.

**Artifacts**:
- [hubofhubs/world/tools/file_reading/read_files.py](read_files.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

## Metrics

### metric-read-files

<!-- esoi-base: record=58a5d403 cascading_conditionals=4a64665a cascading_conditionals_when=bd1cb5e1 solution_ids=60168b97 measuring_solution_ids=ef3edf3e parameters=dc34c01f ideal_ids=f52f1be1 command=1bb1cce8 parent_metric_ids=dccdef10 -->

**Name**:

**Purpose**:

**Record**: Conformance cases written here over a temporary folder. Cannot see: Local files only; a remote file system is a researched candidate with no arm yet.

**Cascading conditionals**:
- offline [sample=full | real=no | gate=all-pass | tier=2]
  - **When**: hubofhubs/world/tools/file_reading/tests/test_act_read_files.py passes

**Solution ids**:
- [read-files](#read-files) (File Reading)

**Measuring solution ids**:
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)

**Parameters**: {"measurement-harness": "A case passes when files of a folder are listed and read, a path outside the folder is refused, and what is not text or too large is skipped, over a temporary folder.", "scripted-check": "Promises: list and read inside the folder; refuse a path outside it; skip non-text and too-large files. The script is hubofhubs/world/tools/file_reading/tests/test_act_read_files.py. Held-out scripts, written after the implementation last changed by someone other than its implementer: none recorded yet. A script that involves timing, injected failure or concurrency is repeated and fails if its runs disagree. A clause with no script is reported."}

**Ideal ids**:
- [HI4](../../../SPECS.md#hi4) (Swappable parts)

**Command**: python3 -m pytest hubofhubs/world/tools/file_reading/tests/test_act_read_files.py

**Parent metric ids**:
- [metric-the-tools](../../SPECS.md#metric-the-tools)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration.
