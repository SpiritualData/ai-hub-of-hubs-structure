# Read files within a folder

**Purpose:** Read the files a task or a card builder needs, without leaving the folder it was given.

Breadcrumb: [Top](../../../../esoi/README.md) > [The World](../../README.md) > [The Tools](../README.md) > Read files within a folder

Part of [The Tools](../README.md)

## [Read files within a folder](README.md) ([`read-files-within-a-folder`](SPECS.md#read-files-within-a-folder))

**Approach:** List the text files of one folder and read the ones asked for, never outside the folder and never more than a size cap, so one read cannot flood a context.

**Application question:** What folder should be read, and what kinds of files in it?

**Out of scope:** Writing files (File Editing does that) and deciding which files matter (Cards From Files and the Context Retriever do that).

- **Problems:**
  - **[Every product wires its own tools](../SPECS.md#hprob-each-product-wires-its-own-tools):** Each product wires its own integrations and finds a person's data its own way, so a new kind of integration means new code and a person's data locations are asked for again by every product.
- **Ideals:**
  - **[Swappable parts](../../../SPECS.md#hi4):** When a better part appears or a part fails, the system keeps working with the better or the working one, and no caller changes.
- **Used by:** [Give the AI a system's internal context](../../../body/internal_context/README.md), [Use the best tool of each category](../../SPECS.md#use-the-best-tool-of-each-category)
- **Entry call:** `hubofhubs.run("read-files-within-a-folder", {'root': '.', 'paths': []})`
- **Selected implementation:** **[Folder Reader](SPECS.md#read-files-within-a-folderfolder_reader):** Lists and reads the text files of one folder, never outside it, skipping what is not text or too large.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-read-files-within-a-folder):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.5), (scripted-check, 0.5)]
  - **Measured by:**
    - **[measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
- Implemented by: [`hubofhubs/world/tools/file_reading/__init__.py`](__init__.py), [`hubofhubs/world/tools/file_reading/date_references.py`](date_references.py), [`hubofhubs/world/tools/file_reading/document_text.py`](document_text.py), [`hubofhubs/world/tools/file_reading/files_adapter.py`](files_adapter.py), [`hubofhubs/world/tools/file_reading/files_index.py`](files_index.py), [`hubofhubs/world/tools/file_reading/files_search_worker.py`](files_search_worker.py), [`hubofhubs/world/tools/file_reading/files_server.py`](files_server.py), [`hubofhubs/world/tools/file_reading/interface.py`](interface.py) and 281 more

### Top implementations of Read files within a folder

| Implementation | Result | In use |
|---|---|---|
| Folder Reader (`folder_reader`) | not measured | selected |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-read-files-within-a-folder)**. Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Folder Reader](SPECS.md#read-files-within-a-folderfolder_reader)** | `read-files-within-a-folder:folder_reader` | Lists and reads the text files of one folder, never outside it, skipping what is not text or too large. | [`read_files.py`](read_files.py) | selected | none |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-read-files-within-a-folder):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.

## Where to go next

- Up: [hubofhubs](../../../README.md)
- Intent: [The Tools](../README.md)
- Repository: [top README](../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
