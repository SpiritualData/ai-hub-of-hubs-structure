# File Reading

**Purpose:** Read the files a task or a card builder needs, without leaving the folder it was given.

Breadcrumb: [Top](../../../../esoi/README.md) > [Awareness of the outside and interaction with it](../../README.md) > [Using the tools of the outside world](../README.md) > File Reading

Part of [Using the tools of the outside world](../README.md)

## File Reading (`read-files`)

- Out of scope: Writing files (File Editing does that) and deciding which files matter (Cards From Files and the Context Retriever do that).
- Delegates to: internal-context
- Entry call: `hubofhubs.run("read-files", {'root': '.', 'paths': []})`
- Selected implementation: Folder reader (`folder_reader`)
- Metric: Files read inside the folder
- Implemented by: [`hubofhubs/world/__init__.py`](../../__init__.py), [`hubofhubs/world/flow.py`](../../flow.py), [`hubofhubs/world/interface.py`](../../interface.py), [`hubofhubs/world/learning/__init__.py`](../../learning/__init__.py), [`hubofhubs/world/learning/interface.py`](../../learning/interface.py), [`hubofhubs/world/learning/investigation_record.py`](../../learning/investigation_record.py), [`hubofhubs/world/learning/investigation_store.py`](../../learning/investigation_store.py), [`hubofhubs/world/learning/recorded_research.py`](../../learning/recorded_research.py) and 215 more

### Top implementations of File Reading

No implementation has a recorded result yet, so the choice is not backed by a measurement.

**How it is scored:** Files read inside the folder. Files of a folder are listed and read, a path outside the folder is refused, and what is not text or too large is skipped.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Folder reader | `read-files:folder_reader` | Lists and reads the text files of one folder, never outside it, skipping what is not text or too large. | [`read_files.py`](read_files.py) | selected |

## Metrics

- Files read inside the folder (`metric-read-files`): Files of a folder are listed and read, a path outside the folder is refused, and what is not text or too large is skipped.

## Where to go next

- Up: [hubofhubs](../../../README.md)
- Intent: [Using the tools of the outside world](../README.md)
- Repository: [top README](../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
