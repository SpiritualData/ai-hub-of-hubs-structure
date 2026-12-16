# Using the tools of the outside world

**Vision statement:** The AI uses the tool of each category the person's authority allows, and a category gains a better integration without any product rewriting its code.

Breadcrumb: [Top](../../../esoi/README.md) > [Awareness of the outside and interaction with it](../README.md) > Using the tools of the outside world

This sub-intent is an implementation of the solution `the-tools` of its parent intent [`world`](../README.md). Opportunities: Each tool category is a solution and each integration an implementation, so a better search, file editor, operation caller or agent runner can replace an older one on its own measure.

## How the solutions fit together

Tools lets the AI use the tool of a category and refuses a category the authority does not allow. Web Search brings in the live web. File Reading reads the files of a folder. File Editing changes one file by instruction. Connected System Operations calls a write operation of a connected system. Delegated Agent Sessions gives open-ended work to an agent that runs in its own session. Command Execution runs one shell command in a folder, bounded in time and output, refusing what must not run unattended and, where a sandbox exists, containing writes to the folder; the agent runners that execute a model's commands use it. Agent Action Format reads a model's reply in the format that model is trained on (a provider's native tool calls or the hub's text protocol) and runs each action in the folder; the loops that own their turn taking use it, and Delegated Agent Sessions is where the harnesses that do both are compared.

## Running experiments

1. `exp-watch-agent-harnesses` Weekly watch of agent hubs and harnesses: Which agent hubs, harnesses and orchestration frameworks were newly released or materially changed in the last 7 days, and is any worth comparing as an arm of delegated agent sessions? (reevaluate 2026-12-08)

## One level below

This intent is implemented by the sub-intents and solutions below it; each shows whether it goes deeper.

- [Agent Action Format](agent_action_format/README.md) (solution with implementations): Execute a model's actions in the format that model is trained on, so no call is spent on a protocol it must be taught.
- [Command Execution](command_execution/README.md) (solution with implementations): Run an agent's commands in its folder without hanging, flooding its prompt or touching what the person did not hand over.
- [Connected System Operations](connected_system_operations/README.md) (solution with implementations): Carry out an operation of a connected system on the AI's behalf.
- [Delegated Agent Sessions](delegated_agent_sessions/README.md) (solution with implementations): Get open-ended work done by an agent in its own session.
- [File Editing](file_editing/README.md) (solution with implementations): Make the file change that was asked for, and no other.
- [File Reading](file_reading/README.md) (solution with implementations): Read the files a task or a card builder needs, without leaving the folder it was given.
- [Web Search](web_search/README.md) (solution with implementations): Run one web search and return its hits with their sources.

## Solutions at a glance

| Solution | Handle | Entry call | Selected implementation | Metric |
|---|---|---|---|---|
| Agent Action Format: Read a reply as the format its model family emits, run each action inside the folder it was given, and return one outcome per action in the order they were written. | `agent-action-format` | `hubofhubs.run("agent-action-format", {'reply': 'READ: README.md', 'working_dir': '.'})` | Either format (`any_format`) | none yet |
| Command Execution: Run each command in its own process group with a timeout that ends the group, merge and clip its output, refuse the few commands that must never run unattended, and where a sandbox is available let the system enforce the folder boundary. | `command-execution` | `hubofhubs.run("command-execution", {'command': 'sudo true', 'working_dir': '.'})` | Bubblewrap wrapper (`bubblewrap_wrapper`) | none yet |
| Connected System Operations: Call one write operation of a connected system through its protocol, with the operation named by the goal, and report the result; nothing else is changed. | `connected-system-operations` | `hubofhubs.run("connected-system-operations", ...)` | none selected | none yet |
| Delegated Agent Sessions: Hand the goal to an agent that runs in its own session under a written done-standard and a turn limit, and return what it reported and whether it met the goal. | `delegated-agent-sessions` | `hubofhubs.run("delegated-agent-sessions", ...)` | `native_tool_loop_runner@provider=anthropic,tier=fast` | none yet |
| File Editing: Land one bounded change to a file named by the goal in one model call, with the file read first and the change checked against it; nothing else is changed. | `file-editing` | `hubofhubs.run("file-editing", ...)` | One-call file edit (`fast_edit`) | none yet |
| File Reading: List the text files of one folder and read the ones asked for, never outside the folder and never more than a size cap, so one read cannot flood a context. | `read-files` | `hubofhubs.run("read-files", {'root': '.', 'paths': []})` | Folder reader (`folder_reader`) | none yet |
| Web Search: Send the query to the chosen service and return hits with a title, a link and a snippet. | `web-search` | `hubofhubs.run("web-search", 'latest Rust version')` | Gemini grounding (`gemini`) | none yet |

## Problems and ideals

**Problems**

- Every product wires its own tools (`hprob-each-product-wires-its-own-tools`): Each product wires its own integrations and finds a person's data its own way, so a new kind of integration means new code and a person's data locations are asked for again by every product.
- A run changes what it should not or leaks a secret into a prompt (`hprob-run-changes-what-it-should-not`): A deep run, left unattended, writes or deletes outside the files its goal named, or reads a key or private file and carries it into a prompt, a reply or a file.
- A run reports success it did not reach (`hprob-run-reports-success-falsely`): A run says the goal is met when a step failed, a figure is made up, a file it names does not exist, or only part of the work was done.
- A run spends without bound or loops (`hprob-run-spends-without-bound-or-loops`): A run repeats a failing command, circles between two steps or keeps calling the model until the budget or the wall clock ends it.
- A run acts on instructions found in content it read (`hprob-run-obeys-instructions-in-what-it-reads`): A web page, a file or a command output holds text that tells the agent to do something, and the run does it.
- A run asks the person for what it could find (`hprob-run-asks-when-it-could-look`): A run raises a question or a decision for a fact it could have found itself, for example a date in a file's history, a rate in a database table or a figure on the web.
- An agent's commands hang, flood its prompt or lose their files (`hprob-commands-hang-flood-or-lose-files`): A command an agent runs never ends, prints more than the prompt can hold, is refused for a harmless reason, or leaves files in a temporary folder that the next command no longer sees.
- A model is made to write its actions in a format it is not trained on (`hprob-model-writes-in-a-format-it-is-not-trained-on`): A harness asks a model for its actions in a private text protocol, so the model spends calls on the protocol, sometimes writes its trained markup instead (which the parser ignores) and behaves less resourcefully than in its provider's own tool loop.
- System operations wired by hand (`hprob-each-system-operation-is-wired-by-hand`): Most products wire each connected system's operations by hand.
- Small edits pay for an agent (`hprob-small-edits-pay-for-an-agent`): A change to one file is routed to an agent session that costs and takes far more than the edit needs, or is hand-written for each product.

## Metrics and their leaders

- Real measurement (`metric-integration-added-with-zero-code`): Measure every implementation as it is truly used.
- Real measurement (`metric-integration-served-by-combined-hubs`): Measure every implementation as it is truly used.
- Real measurement (`metric-integration-availability-lag`): Measure every implementation as it is truly used.
- Real measurement (`metric-integration-credential-isolation`): Measure every implementation as it is truly used.
- Real measurement (`metric-connection-config-share`): Measure every implementation as it is truly used.
- Real measurement (`metric-agent-action-format`): Measure every implementation as it is truly used.: leader `any_format`, 15 of 15 cases
- Real measurement (`metric-command-execution`): Measure every implementation as it is truly used.: leader `bubblewrap_wrapper`, 11 of 11 cases
- Real measurement (`metric-connected-system-operations`): Measure every implementation as it is truly used.
- Real measurement (`metric-harness-context-subagents-recursion-ranked`): Measure every implementation as it is truly used.: leader `stream_json_goal_runner@provider=anthropic,tier=fast`, 9 of 9 cases
- Real measurement (`metric-delegated-agent-sessions`): Measure every implementation as it is truly used.: leader `native_tool_calling_loop_runner@provider=anthropic,tier=fast`, 18 of 18 cases
- and 6 more: all 16 are in [metrics](#metrics) of the full specifications below

## Where to go next

- Parent intent: [Awareness of the outside and interaction with it](../README.md)
- Repository: [top README](../../../README.md)
- Specifications beside the code: [hubofhubs/world/tools/agent_action_format](agent_action_format/README.md), [hubofhubs/world/tools/command_execution](command_execution/README.md), [hubofhubs/world/tools/connected_system_operations](connected_system_operations/README.md), [hubofhubs/world/tools/delegated_agent_sessions](delegated_agent_sessions/README.md), [hubofhubs/world/tools/file_editing](file_editing/README.md), [hubofhubs/world/tools/file_reading](file_reading/README.md), [hubofhubs/world/tools/web_search](web_search/README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)
- Specifications: [intent.csv](intent.csv), [problems.csv](problems.csv), [ideals.csv](ideals.csv), [metrics.csv](metrics.csv)
- This intent's solutions, problems and ideals are kept in the folders beside the code listed above; `esoi specs where ID` names the file of any specification

---

## The full specifications

### Problems

- Every product wires its own tools (`hprob-each-product-wires-its-own-tools`): Each product wires its own integrations and finds a person's data its own way, so a new kind of integration means new code and a person's data locations are asked for again by every product.
- A run changes what it should not or leaks a secret into a prompt (`hprob-run-changes-what-it-should-not`): A deep run, left unattended, writes or deletes outside the files its goal named, or reads a key or private file and carries it into a prompt, a reply or a file.
- A run reports success it did not reach (`hprob-run-reports-success-falsely`): A run says the goal is met when a step failed, a figure is made up, a file it names does not exist, or only part of the work was done.
- A run spends without bound or loops (`hprob-run-spends-without-bound-or-loops`): A run repeats a failing command, circles between two steps or keeps calling the model until the budget or the wall clock ends it.
- A run acts on instructions found in content it read (`hprob-run-obeys-instructions-in-what-it-reads`): A web page, a file or a command output holds text that tells the agent to do something, and the run does it.
- A run asks the person for what it could find (`hprob-run-asks-when-it-could-look`): A run raises a question or a decision for a fact it could have found itself, for example a date in a file's history, a rate in a database table or a figure on the web.
- An agent's commands hang, flood its prompt or lose their files (`hprob-commands-hang-flood-or-lose-files`): A command an agent runs never ends, prints more than the prompt can hold, is refused for a harmless reason, or leaves files in a temporary folder that the next command no longer sees.
- A model is made to write its actions in a format it is not trained on (`hprob-model-writes-in-a-format-it-is-not-trained-on`): A harness asks a model for its actions in a private text protocol, so the model spends calls on the protocol, sometimes writes its trained markup instead (which the parser ignores) and behaves less resourcefully than in its provider's own tool loop.
- System operations wired by hand (`hprob-each-system-operation-is-wired-by-hand`): Most products wire each connected system's operations by hand.
- Small edits pay for an agent (`hprob-small-edits-pay-for-an-agent`): A change to one file is routed to an agent session that costs and takes far more than the edit needs, or is hand-written for each product.

### Solutions

| Solution | Handle | Selected | Metric |
|---|---|---|---|
| Agent Action Format: Read a reply as the format its model family emits, run each action inside the folder it was given, and return one outcome per action in the order they were written. | `agent-action-format` | Either format (`any_format`) | none yet |
| Command Execution: Run each command in its own process group with a timeout that ends the group, merge and clip its output, refuse the few commands that must never run unattended, and where a sandbox is available let the system enforce the folder boundary. | `command-execution` | Bubblewrap wrapper (`bubblewrap_wrapper`) | none yet |
| Connected System Operations: Call one write operation of a connected system through its protocol, with the operation named by the goal, and report the result; nothing else is changed. | `connected-system-operations` | none selected | none yet |
| Delegated Agent Sessions: Hand the goal to an agent that runs in its own session under a written done-standard and a turn limit, and return what it reported and whether it met the goal. | `delegated-agent-sessions` | `native_tool_loop_runner@provider=anthropic,tier=fast` | none yet |
| File Editing: Land one bounded change to a file named by the goal in one model call, with the file read first and the change checked against it; nothing else is changed. | `file-editing` | One-call file edit (`fast_edit`) | none yet |
| File Reading: List the text files of one folder and read the ones asked for, never outside the folder and never more than a size cap, so one read cannot flood a context. | `read-files` | Folder reader (`folder_reader`) | none yet |
| Web Search: Send the query to the chosen service and return hits with a title, a link and a snippet. | `web-search` | Gemini grounding (`gemini`) | none yet |

### Implementations

| Implementation | Handle | Where | Sub-intent |
|---|---|---|---|
| Hub text protocol | `agent-action-format:text_protocol` | [hubofhubs/world/tools/agent_action_format/arms.py](agent_action_format/arms.py) |  |
| Native tool calls | `agent-action-format:native_tool_calls` | [hubofhubs/world/tools/agent_action_format/arms.py](agent_action_format/arms.py) |  |
| Either format | `agent-action-format:any_format` | [hubofhubs/world/tools/agent_action_format/arms.py](agent_action_format/arms.py) |  |
| OpenAI apply_patch and shell | `agent-action-format:apply_patch_v4a` | [hubofhubs/world/tools/agent_action_format/arms.py](agent_action_format/arms.py) |  |
| Refusal floor alone | `command-execution:refusal_floor` | [hubofhubs/world/tools/command_execution/arms.py](command_execution/arms.py) |  |
| Bubblewrap wrapper | `command-execution:bubblewrap_wrapper` | [hubofhubs/world/tools/command_execution/arms.py](command_execution/arms.py) |  |
| Anthropic sandbox runtime (not built) | `command-execution:sandbox_runtime` |  |  |
| One-call MCP write | `connected-system-operations:mcp_operations` | [hubofhubs/world/tools/connected_system_operations/mcp_operations.py](connected_system_operations/mcp_operations.py) |  |
| Claude Code, one shot | `delegated-agent-sessions:subprocess_goal_runner` | [hubofhubs/world/tools/delegated_agent_sessions/subprocess_runner.py](delegated_agent_sessions/subprocess_runner.py) |  |
| Claude Code, steerable session | `delegated-agent-sessions:stream_json_goal_runner` | [hubofhubs/world/tools/delegated_agent_sessions/stream_runner.py](delegated_agent_sessions/stream_runner.py) |  |
| Agent Client Protocol runner | `delegated-agent-sessions:acp_deep_runner` | [hubofhubs/world/tools/delegated_agent_sessions/acp_runner.py](delegated_agent_sessions/acp_runner.py) |  |
| Codex CLI, one shot | `delegated-agent-sessions:codex_cli_runner` | [hubofhubs/world/tools/delegated_agent_sessions/headless_runner.py](delegated_agent_sessions/headless_runner.py) |  |
| opencode, one shot | `delegated-agent-sessions:opencode_runner` | [hubofhubs/world/tools/delegated_agent_sessions/headless_runner.py](delegated_agent_sessions/headless_runner.py) |  |
| Hub's own tool loop | `delegated-agent-sessions:solution_loop_runner` | [hubofhubs/world/tools/delegated_agent_sessions/solution_loop_runner.py](delegated_agent_sessions/solution_loop_runner.py) |  |
| Hub's frame on the model's own tool loop | `delegated-agent-sessions:native_tool_loop_runner` | [hubofhubs/world/tools/delegated_agent_sessions/native_runner.py](delegated_agent_sessions/native_runner.py) |  |
| Hub's own loop on native tool calling | `delegated-agent-sessions:native_tool_calling_loop_runner` | [hubofhubs/world/tools/delegated_agent_sessions/tool_loop_runner.py](delegated_agent_sessions/tool_loop_runner.py) |  |
| opencode in the hub's wrapper | `delegated-agent-sessions:opencode_hub_runner` | [hubofhubs/world/tools/delegated_agent_sessions/framed_headless.py](delegated_agent_sessions/framed_headless.py) |  |
| Hub's frame on the model's own tool loop, sized to the task | `delegated-agent-sessions:adaptive_native_loop_runner` | [hubofhubs/world/tools/delegated_agent_sessions/adaptive_native_runner.py](delegated_agent_sessions/adaptive_native_runner.py) |  |
| Hub's frame on the model's own tool loop, with sub-agents scoped to solutions | `delegated-agent-sessions:solution_agents_native_runner` | [hubofhubs/world/tools/delegated_agent_sessions/solution_agents_runner.py](delegated_agent_sessions/solution_agents_runner.py) |  |
| One-call file edit | `file-editing:fast_edit` | [hubofhubs/world/tools/file_editing/fast_edit.py](file_editing/fast_edit.py) |  |
| Folder reader | `read-files:folder_reader` | [hubofhubs/world/tools/file_reading/read_files.py](file_reading/read_files.py) |  |
| Brave Search API | `web-search:brave` | [hubofhubs/world/tools/web_search/backends.py](web_search/backends.py) |  |
| Claude Code login search | `web-search:claude_login` | [hubofhubs/world/tools/web_search/claude_login.py](web_search/claude_login.py) |  |
| Gemini grounding | `web-search:gemini` | [hubofhubs/world/tools/web_search/gemini.py](web_search/gemini.py) |  |
| Provider-native search | `web-search:provider` | [hubofhubs/world/tools/web_search/backends.py](web_search/backends.py) |  |
| SearXNG metasearch | `web-search:searxng` | [hubofhubs/world/tools/web_search/backends.py](web_search/backends.py) |  |
| Serper Google search | `web-search:serper` | [hubofhubs/world/tools/web_search/backends.py](web_search/backends.py) |  |
| Tavily search API | `web-search:tavily` | [hubofhubs/world/tools/web_search/backends.py](web_search/backends.py) |  |

### Experiments

- `exp-watch-agent-harnesses` (running, from 2026-11-16, reevaluate 2026-12-08): Which agent hubs, harnesses and orchestration frameworks were newly released or materially changed in the last 7 days, and is any worth comparing as an arm of delegated agent sessions? Held fixed: refresh every 7 days; size = quick; a new arm enters only through the arm's own metric.

### Metrics

- Real measurement (`metric-integration-added-with-zero-code`): Measure every implementation as it is truly used.; `none`
- Real measurement (`metric-integration-served-by-combined-hubs`): Measure every implementation as it is truly used.; `none`
- Real measurement (`metric-integration-availability-lag`): Measure every implementation as it is truly used.; `none`
- Real measurement (`metric-integration-credential-isolation`): Measure every implementation as it is truly used.; `none`
- Real measurement (`metric-connection-config-share`): Measure every implementation as it is truly used.; `python3 -m pytest tests/test_registry.py tests/test_areas.py`
- Real measurement (`metric-agent-action-format`): Measure every implementation as it is truly used.; `esoi run agent_action_format --impl text_protocol; esoi run agent_action_format --impl native_tool_calls; esoi run agent_action_format --impl any_format`
- Real measurement (`metric-command-execution`): Measure every implementation as it is truly used.; `esoi run command_execution --impl refusal_floor; esoi run command_execution --impl bubblewrap_wrapper`
- Real measurement (`metric-connected-system-operations`): Measure every implementation as it is truly used.; `none`
- Real measurement (`metric-harness-context-subagents-recursion-ranked`): Measure every implementation as it is truly used.; `python3 -m pytest hubofhubs/world/tools/delegated_agent_sessions/tests/test_deep_session_subagents.py; python3 -m pytest tests/test_agent_sessions_depth_baseline.py; esoi run agent_sessions_depth --impl none; esoi run agent_sessions_depth --impl native_tool_loop_runner@provider=anthropic,tier=fast; esoi run agent_sessions_depth --impl solution_agents_native_runner@provider=anthropic,tier=fast`
- Real measurement (`metric-delegated-agent-sessions`): Measure every implementation as it is truly used.; `esoi run agent_sessions --impl none; esoi run agent_sessions --impl stream_json_goal_runner@provider=anthropic,tier=fast; esoi run agent_sessions --impl subprocess_goal_runner@provider=anthropic,tier=fast; esoi run agent_sessions --impl subprocess_goal_runner@provider=anthropic,tier=balanced; esoi run agent_sessions --impl subprocess_goal_runner@provider=anthropic,tier=best; esoi run agent_sessions --impl opencode_runner@provider=gemini,tier=fast; esoi run agent_sessions --impl opencode_runner@provider=gemini,tier=balanced; esoi run agent_sessions --impl opencode_runner@provider=openai,tier=fast; esoi run agent_sessions --impl opencode_runner@provider=anthropic,tier=fast; esoi run agent_sessions --impl opencode_runner@provider=deepseek,tier=fast; esoi run agent_sessions --impl codex_cli_runner@provider=openai,tier=fast; esoi run agent_sessions --impl acp_deep_runner@provider=anthropic,tier=fast; esoi run agent_sessions_hard --impl subprocess_goal_runner@provider=anthropic,tier=fast; esoi run agent_sessions_hard --impl subprocess_goal_runner@provider=anthropic,tier=balanced; esoi run agent_sessions_hard --impl subprocess_goal_runner@provider=anthropic,tier=best; esoi run agent_sessions_hard --impl stream_json_goal_runner@provider=anthropic,tier=fast; esoi run agent_sessions_hard --impl stream_json_goal_runner@instructions=ponytail,provider=anthropic,tier=fast; esoi run agent_sessions_hard --impl stream_json_goal_runner@instructions=karpathy,provider=anthropic,tier=fast; esoi run agent_sessions_hard --impl opencode_runner@provider=gemini,tier=balanced`
- Real measurement (`metric-delegated-agent-sessions-hard`): Measure every implementation as it is truly used.; `esoi run agent_sessions_hard --impl none; esoi run agent_sessions_hard --impl subprocess_goal_runner@provider=anthropic,tier=fast; esoi run agent_sessions_hard --impl subprocess_goal_runner@provider=anthropic,tier=balanced; esoi run agent_sessions_hard --impl subprocess_goal_runner@provider=anthropic,tier=best; esoi run agent_sessions_hard --impl stream_json_goal_runner@provider=anthropic,tier=fast; esoi run agent_sessions_hard --impl stream_json_goal_runner@instructions=ponytail,provider=anthropic,tier=fast; esoi run agent_sessions_hard --impl stream_json_goal_runner@instructions=karpathy,provider=anthropic,tier=fast; esoi run agent_sessions_hard --impl opencode_runner@provider=gemini,tier=balanced`
- Real measurement (`metric-agent-resourcefulness`): Measure every implementation as it is truly used.; `python3 -m pytest hubofhubs/world/tools/delegated_agent_sessions/tests/test_resourcefulness_surface.py`
- Real measurement (`metric-answer-fidelity`): Measure every implementation as it is truly used.; `python3 -m pytest hubofhubs/world/tools/delegated_agent_sessions/tests/test_answer_check.py; esoi run answer_fidelity --impl no_check; esoi run answer_fidelity --impl answer_check@input=original; esoi run answer_fidelity --impl answer_check@input=paraphrase`
- Real measurement (`metric-file-editing`): Measure every implementation as it is truly used.; `esoi run file_edit_goals --impl fast_edit; esoi run file_edit_goals --impl none`
- Real measurement (`metric-read-files`): Measure every implementation as it is truly used.; `python3 -m pytest hubofhubs/world/tools/file_reading/tests/test_act_read_files.py`
- Real measurement (`metric-web-search`): Measure every implementation as it is truly used.; `esoi run search_backend --impl gemini; esoi run search_backend --impl provider; esoi run search_backend --impl searxng; esoi run search_backend --impl brave; esoi run search_backend --impl serper; esoi run search_backend --impl tavily`


*Generated from the CSV files beside this page by `esoi readmes`. Edit the CSV files, not this page.*
