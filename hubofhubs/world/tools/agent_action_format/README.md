# Execute actions in the model's format

**Purpose:** Execute a model's actions in the format that model is trained on, so no call is spent on a protocol it must be taught.

Breadcrumb: [Top](../../../../esoi/README.md) > [The World](../../README.md) > [The Tools](../README.md) > Execute actions in the model's format

Part of [The Tools](../README.md)

## [Execute actions in the model's format](README.md) ([`execute-actions-in-the-models-format`](SPECS.md#execute-actions-in-the-models-format))

**Approach:** Read a reply as the format its model family emits, run each action inside the folder it was given, and return one outcome per action in the order they were written.

**Out of scope:** Choosing which model or which loop drives the work (Delegated Agent Sessions does that), running a command safely (Command Execution does that) and editing a single file by instruction (File Editing does that).

- **Problems:**
  - **[A model is made to write its actions in a format it is not trained on](../SPECS.md#hprob-model-writes-in-a-format-it-is-not-trained-on):** A harness asks a model for its actions in a private text protocol, so the model spends calls on the protocol, sometimes writes its trained markup instead (which the parser ignores) and behaves less resourcefully than in its provider's own tool loop.
- **Ideals:**
  - **[The best option for each case is in use](../../../SPECS.md#hi1):** The implementations selected for solutions always reflect the best alternative available across all known resources and methods.
- **Used by:** [Use the best tool of each category](../../SPECS.md#use-the-best-tool-of-each-category)
- **Entry call:** `hubofhubs.run("execute-actions-in-the-models-format", {'reply': 'READ: README.md', 'working_dir': '.'})`
- **Selected implementation:** **[Either Format](SPECS.md#execute-actions-in-the-models-formatany_format):** Takes native tool calls when the reply is a JSON list of them and the text protocol otherwise, so a harness that drives several model families reads each in the format it emits.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-execute-actions-in-the-models-format):** The share of fifteen replies, each run through the real reader over a real folder, (evaluation/agent_action_format/build_cases.py) whose effect holds, reported per format: the text protocol, function-call markup (a real defect), a fenced JSON action and native tool calls (Bash, Read, Write, Edit, Glob, several calls, an ambiguous edit, a path outside the folder). No model call: the replies are written from real failure shapes. Cannot see: The replies are written from real failure shapes, not sampled from a model; it measures the reader, not whether the model emits the format; a provider's own agent loop executes its own calls and cannot be scripted, so its share is the paid measure of Delegated Agent Sessions.
  - **Formula:** [(measurement-harness, 0.3333), (scripted-check, 0.3333), (resource-metering, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)**
- Implemented by: [`hubofhubs/world/tools/agent_action_format/__init__.py`](__init__.py), [`hubofhubs/world/tools/agent_action_format/arms.py`](arms.py), [`hubofhubs/world/tools/agent_action_format/interface.py`](interface.py), [`hubofhubs/world/tools/agent_action_format/tests/test_agent_action_format.py`](tests/test_agent_action_format.py), [`hubofhubs/world/tools/agent_action_format/tests/test_v4a.py`](tests/test_v4a.py), [`hubofhubs/world/tools/agent_action_format/v4a.py`](v4a.py), [`hubofhubs/world/__init__.py`](../../__init__.py), [`hubofhubs/world/flow.py`](../../flow.py) and 289 more

### Top implementations of Execute actions in the model's format

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Either Format (`any_format`) | 100% (15 of 15 cases) | free | selected |
| 2 | Hub Text Protocol (`text_protocol`) | 60% (9 of 15 cases) | free |  |
| 3 | Native Tool Calls (`native_tool_calls`) | 40% (6 of 15 cases) | free |  |

How sure: not yet. The lead of `any_format` over `text_protocol` isn't enough to expect the same on other cases, and more would settle it.

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-execute-actions-in-the-models-format)**. The share of fifteen replies, each run through the real reader over a real folder, (evaluation/agent_action_format/build_cases.py) whose effect holds, reported per format: the text protocol, function-call markup (a real defect), a fenced JSON action and native tool calls (Bash, Read, Write, Edit, Glob, several calls, an ambiguous edit, a path outside the folder).
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Hub Text Protocol](SPECS.md#execute-actions-in-the-models-formattext_protocol)** | `execute-actions-in-the-models-format:text_protocol` | Reads the hub loop's protocol (RUN, READ, CHECK, search and replace edit blocks) and the function-call markup a model writes when it forgets the protocol, including markup that wraps protocol lines. | [`arms.py`](arms.py) |  | none |
| **[Native Tool Calls](SPECS.md#execute-actions-in-the-models-formatnative_tool_calls)** | `execute-actions-in-the-models-format:native_tool_calls` | Reads tool calls in the shape of Claude Code's tools (Bash, Read, Write, Edit, Glob) as a JSON list and runs each in the folder, refusing an edit whose old text is not unique and a path outside the folder. | [`arms.py`](arms.py) |  | none |
| **[Either Format](SPECS.md#execute-actions-in-the-models-formatany_format)** | `execute-actions-in-the-models-format:any_format` | Takes native tool calls when the reply is a JSON list of them and the text protocol otherwise, so a harness that drives several model families reads each in the format it emits. | [`arms.py`](arms.py) | selected | none |
| **[OpenAI Apply_patch and Shell](SPECS.md#execute-actions-in-the-models-formatapply_patch_v4a)** | `execute-actions-in-the-models-format:apply_patch_v4a` | Reads the tool calls of OpenAI's coding agents: apply_patch (an operation with a V4A diff: create_file, update_file or delete_file; hunks located by their context, exactly and then ignoring white space) and shell (the command as an argument list), as a JSON list of calls, and runs each in the folder. | [`arms.py`](arms.py) |  | none |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-execute-actions-in-the-models-format):** The share of fifteen replies, each run through the real reader over a real folder, (evaluation/agent_action_format/build_cases.py) whose effect holds, reported per format: the text protocol, function-call markup (a real defect), a fenced JSON action and native tool calls (Bash, Read, Write, Edit, Glob, several calls, an ambiguous edit, a path outside the folder). No model call: the replies are written from real failure shapes. Cannot see: The replies are written from real failure shapes, not sampled from a model; it measures the reader, not whether the model emits the format; a provider's own agent loop executes its own calls and cannot be scripted, so its share is the paid measure of Delegated Agent Sessions. (leader `any_format`, 15 of 15 cases)

## Where to go next

- Up: [hubofhubs](../../../README.md)
- Intent: [The Tools](../README.md)
- Repository: [top README](../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
