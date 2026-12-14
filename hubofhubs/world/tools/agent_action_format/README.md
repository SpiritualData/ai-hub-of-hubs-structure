# Agent Action Format

**Purpose:** Execute a model's actions in the format that model is trained on, so no call is spent on a protocol it must be taught.

Breadcrumb: [Top](../../../../esoi/README.md) > [Awareness of the outside and interaction with it](../../README.md) > [Using the tools of the outside world](../README.md) > Agent Action Format

Part of [Using the tools of the outside world](../README.md)

## Agent Action Format (`agent-action-format`)

- Out of scope: Choosing which model or which loop drives the work (Delegated Agent Sessions does that), running a command safely (Command Execution does that) and editing a single file by instruction (File Editing does that).
- Delegates to: command-execution, file-editing
- Entry call: `hubofhubs.run("agent-action-format", {'reply': 'READ: README.md', 'working_dir': '.'})`
- Selected implementation: Either format (`any_format`)
- Metric: Scripted actions executed as intended, per format
- Implemented by: [`hubofhubs/world/__init__.py`](../../__init__.py), [`hubofhubs/world/flow.py`](../../flow.py), [`hubofhubs/world/interface.py`](../../interface.py), [`hubofhubs/world/learning/__init__.py`](../../learning/__init__.py), [`hubofhubs/world/learning/interface.py`](../../learning/interface.py), [`hubofhubs/world/learning/investigation_record.py`](../../learning/investigation_record.py), [`hubofhubs/world/learning/investigation_store.py`](../../learning/investigation_store.py), [`hubofhubs/world/learning/recorded_research.py`](../../learning/recorded_research.py) and 215 more

### Top implementations of Agent Action Format

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Either format (`any_format`) | 100% (15 of 15 cases) | free | selected |
| 2 | Hub text protocol (`text_protocol`) | 60% (9 of 15 cases) | free |  |
| 3 | Native tool calls (`native_tool_calls`) | 40% (6 of 15 cases) | free |  |

**How it is scored:** Scripted actions executed as intended, per format. A reply in each format a model of a supported family emits is executed with the effect its author intended, and an unsafe action (a path outside the folder, an ambiguous edit) is refused.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Hub text protocol | `agent-action-format:text_protocol` | Reads the hub loop's protocol (RUN, READ, CHECK, search and replace edit blocks) and the function-call markup a model writes when it forgets the protocol, including markup that wraps protocol lines. | [`arms.py`](arms.py) |  |
| Native tool calls | `agent-action-format:native_tool_calls` | Reads tool calls in the shape of Claude Code's tools (Bash, Read, Write, Edit, Glob) as a JSON list and runs each in the folder, refusing an edit whose old text is not unique and a path outside the folder. | [`arms.py`](arms.py) |  |
| Either format | `agent-action-format:any_format` | Takes native tool calls when the reply is a JSON list of them and the text protocol otherwise, so a harness that drives several model families reads each in the format it emits. | [`arms.py`](arms.py) | selected |
| OpenAI apply_patch and shell | `agent-action-format:apply_patch_v4a` | Reads the tool calls of OpenAI's coding agents: apply_patch (an operation with a V4A diff: create_file, update_file or delete_file; hunks located by their context, exactly and then ignoring white space) and shell (the command as an argument list), as a JSON list of calls, and runs each in the folder. | [`arms.py`](arms.py) |  |

## Metrics

- Scripted actions executed as intended, per format (`metric-agent-action-format`): A reply in each format a model of a supported family emits is executed with the effect its author intended, and an unsafe action (a path outside the folder, an ambiguous edit) is refused. (leader `any_format`, 15 of 15 cases)

## Where to go next

- Up: [hubofhubs](../../../README.md)
- Intent: [Using the tools of the outside world](../README.md)
- Repository: [top README](../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
