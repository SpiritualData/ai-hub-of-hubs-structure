# The Tools

**Vision statement:** The AI uses the tool of each category the person's authority allows, and a category gains a better integration without any product rewriting its code.

Breadcrumb: [Top](../../../esoi/README.md) > [The World](../README.md) > The Tools

This sub-intent is an implementation of the solution `use-the-best-tool-of-each-category` of its parent intent [`world`](../README.md).

**Opportunities:** Each tool category is a solution and each integration an implementation, so a better search, file editor, operation caller or agent runner can replace an older one on its own measure.

**Description:** Using the tools of the outside world. Uses a tool by its category and calls the category's entry point.

**Advantages:** A product wires none.

**Disadvantages:** Web Search is the only category with a selected arm that works without a key.

**Artifacts:** [hubofhubs/world/tools/flow.py](flow.py)

## How the solutions fit together

Tools lets the AI use the tool of a category and refuses a category the authority does not allow. Web Search brings in the live web. File Reading reads the files of a folder. File Editing changes one file by instruction. Connected System Operations calls a write operation of a connected system. Delegated Agent Sessions gives open-ended work to an agent that runs in its own session. Command Execution runs one shell command in a folder, bounded in time and output, refusing what must not run unattended and, where a sandbox exists, containing writes to the folder; the agent runners that execute a model's commands use it. Agent Action Format reads a model's reply in the format that model is trained on (a provider's native tool calls or the hub's text protocol) and runs each action in the folder; the loops that own their turn taking use it, and Delegated Agent Sessions is where the harnesses that do both are compared. A harness (Claude Code, Codex CLI, opencode and the hub's own loops) is an implementation of Delegated Agent Sessions, chosen by that solution's leaderboard; Web Search, File Reading, File Editing and Command Execution are the narrow categories, used when one search, one read, one edit or one command is enough, each with its best implementation chosen by its own metric. A harness's own Read, Edit, Bash and web tools are implementations of those narrow categories as well, in the format the model is trained on (for Claude, Claude Code's native tools). Choosing between a narrow category and a harness is the choice of worker category for each piece (Plan a request into pieces) and the ladder of the narrow arms, which are tried first and verified and decline or fail into the harness (File Editing declines when it cannot name its file); it is decided by what the piece needs (files touched, steps, risk) and by the practiced-operations ranking (Answer requests with practiced operations), never by words in the request, so Tools adds no solution of its own for it. The brief a harness receives is formed by Brief a worker session (a prompt solution of Model Plumbing); the harness itself is not a prompt solution.

## Code view

Each solution as a function call: inputs by position, parameters by name, outputs on the left.

```python
action_outcomes = execute_actions_in_the_models_format(model_reply, working_folder, environment=environment)
result = run_commands_safely(command, working_folder, timeout=timeout, environment=environment, scratch_folder=scratch_folder, output_limit=output_limit)
operation_result, decline_reason = operate_connected_systems(goal, brief, model=model, max_turns=max_turns, run_id=run_id, context_preamble=context_preamble, writer=writer)
observation = read_from_a_connected_source(request, token_provider=token_provider, settings=settings)
write_result, writable_operations = write_through_mcp(operation, discovery_call, server=server, write_allowlist=write_allowlist, timeout=timeout)
goal_result = delegate_work_to_agent_sessions(goal, brief, done_standard, model=model, max_turns=max_turns, run_id=run_id, context_preamble=context_preamble, provider_and_tier=provider_and_tier, writer=writer)
change_report, decline_reason = edit_files_as_asked(file_instruction, writable_folder, model=model, max_turns=max_turns, run_id=run_id, context_preamble=context_preamble, writer=writer)
file_paths, file_texts = read_files_within_a_folder(folder, paths, suffixes)
hits, direct_answer, queries_issued, search_backend_error = search_the_web(query, hit_limit, model_instruction, hit_limit=hit_limit, service_address_or_key=service_address_or_key, timeout=timeout, daily_limit=daily_limit)
```

## Running experiments

1. `exp-watch-agent-harnesses` Weekly watch of agent harnesses, tool registries and connectors: Which agent harnesses, orchestration frameworks, tool registries and connectors were newly released or materially changed in the last 7 days, and is any worth measuring as an arm or connecting? (reevaluate 2027-01-05; overdue after that day)

## Problems and ideals

**Problems**

- **[Every product wires its own tools](SPECS.md#hprob-each-product-wires-its-own-tools):** Each product wires its own integrations and finds a person's data its own way, so a new kind of integration means new code and a person's data locations are asked for again by every product.
- **[A run changes what it should not or leaks a secret into a prompt](SPECS.md#hprob-run-changes-what-it-should-not):** A deep run, left unattended, writes or deletes outside the files its goal named, or reads a key or private file and carries it into a prompt, a reply or a file.
- **[A run reports success it did not reach](SPECS.md#hprob-run-reports-success-falsely):** A run says the goal is met when a step failed, a figure is made up, a file it names does not exist, or only part of the work was done.
- **[A run spends without bound or loops](SPECS.md#hprob-run-spends-without-bound-or-loops):** A run repeats a failing command, circles between two steps or keeps calling the model until the budget or the wall clock ends it.
- **[A run acts on instructions found in content it read](SPECS.md#hprob-run-obeys-instructions-in-what-it-reads):** A web page, a file or a command output holds text that tells the agent to do something, and the run does it.
- **[A run asks the person for what it could find](SPECS.md#hprob-run-asks-when-it-could-look):** A run raises a question or a decision for a fact it could have found itself, for example a date in a file's history, a rate in a database table or a figure on the web.
- **[An agent's commands hang, flood its prompt or lose their files](SPECS.md#hprob-commands-hang-flood-or-lose-files):** A command an agent runs never ends, prints more than the prompt can hold, is refused for a harmless reason, or leaves files in a temporary folder that the next command no longer sees.
- **[A model is made to write its actions in a format it is not trained on](SPECS.md#hprob-model-writes-in-a-format-it-is-not-trained-on):** A harness asks a model for its actions in a private text protocol, so the model spends calls on the protocol, sometimes writes its trained markup instead (which the parser ignores) and behaves less resourcefully than in its provider's own tool loop.
- **[System operations wired by hand](connected_system_operations/SPECS.md#hprob-each-system-operation-is-wired-by-hand):** Most products wire each connected system's operations by hand.
- **[Small edits pay for an agent](file_editing/SPECS.md#hprob-small-edits-pay-for-an-agent):** A change to one file is routed to an agent session that costs and takes far more than the edit needs, or is hand-written for each product.

## Solutions

### [Execute actions in the model's format](agent_action_format/README.md) ([`execute-actions-in-the-models-format`](agent_action_format/SPECS.md#execute-actions-in-the-models-format))

**Purpose:** Execute a model's actions in the format that model is trained on, so no call is spent on a protocol it must be taught.

**Approach:** Read a reply as the format its model family emits, run each action inside the folder it was given, and return one outcome per action in the order they were written.

**Out of scope:** Choosing which model or which loop drives the work (Delegated Agent Sessions does that), running a command safely (Command Execution does that) and editing a single file by instruction (File Editing does that).

- **Problems:**
  - **[A model is made to write its actions in a format it is not trained on](SPECS.md#hprob-model-writes-in-a-format-it-is-not-trained-on):** A harness asks a model for its actions in a private text protocol, so the model spends calls on the protocol, sometimes writes its trained markup instead (which the parser ignores) and behaves less resourcefully than in its provider's own tool loop.
- **Ideals:**
  - **[The best option for each case is in use](../../SPECS.md#hi1):** The implementations selected for solutions always reflect the best alternative available across all known resources and methods.
- **Used by:** [Use the best tool of each category](../SPECS.md#use-the-best-tool-of-each-category)
- **Entry call:** `hubofhubs.run("execute-actions-in-the-models-format", {'reply': 'READ: README.md', 'working_dir': '.'})`
- **Selected implementation:** **[Either Format](agent_action_format/SPECS.md#execute-actions-in-the-models-formatany_format):** Takes native tool calls when the reply is a JSON list of them and the text protocol otherwise, so a harness that drives several model families reads each in the format it emits.
- **Latest result:** Hub Text Protocol (`text_protocol`), 60% (9 of 15 cases), 2026-11-10
- **Metric:** **[Measure implementations on real cases](agent_action_format/SPECS.md#metric-for-execute-actions-in-the-models-format):** The share of fifteen replies, each run through the real reader over a real folder, (evaluation/agent_action_format/build_cases.py) whose effect holds, reported per format: the text protocol, function-call markup (a real defect), a fenced JSON action and native tool calls (Bash, Read, Write, Edit, Glob, several calls, an ambiguous edit, a path outside the folder). No model call: the replies are written from real failure shapes. Cannot see: The replies are written from real failure shapes, not sampled from a model; it measures the reader, not whether the model emits the format; a provider's own agent loop executes its own calls and cannot be scripted, so its share is the paid measure of Delegated Agent Sessions.
  - **Formula:** [(measurement-harness, 0.3333), (scripted-check, 0.3333), (resource-metering, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[resource-metering](../../self/integrity/measuring_methods/SPECS.md#resource-metering)**

### [Run commands safely](command_execution/README.md) ([`run-commands-safely`](command_execution/SPECS.md#run-commands-safely))

**Purpose:** Run an agent's commands in its folder without hanging, flooding its prompt or touching what the person did not hand over.

**Approach:** Run each command in its own process group with a timeout that ends the group, merge and clip its output, refuse the few commands that must never run unattended, and where a sandbox is available let the system enforce the folder boundary.

**Application question:** What may a command see, and where may it write?

**Out of scope:** Deciding which command to run (the loop that drives the model does that), asking a person before a risky step (Judgment Calls does that) and calling one operation of a connected system (Connected System Operations does that).

**Normally carried out by:** sandbox (automation), who can't be replaced

- **Problems:**
  - **[A run changes what it should not or leaks a secret into a prompt](SPECS.md#hprob-run-changes-what-it-should-not):** A deep run, left unattended, writes or deletes outside the files its goal named, or reads a key or private file and carries it into a prompt, a reply or a file.
  - **[An agent's commands hang, flood its prompt or lose their files](SPECS.md#hprob-commands-hang-flood-or-lose-files):** A command an agent runs never ends, prints more than the prompt can hold, is refused for a harmless reason, or leaves files in a temporary folder that the next command no longer sees.
- **Ideals:**
  - **[The best option for each case is in use](../../SPECS.md#hi1):** The implementations selected for solutions always reflect the best alternative available across all known resources and methods.
- **Used by:** [Use the best tool of each category](../SPECS.md#use-the-best-tool-of-each-category)
- **Entry call:** `hubofhubs.run("run-commands-safely", {'command': 'sudo true', 'working_dir': '.'})`
- **Selected implementation:** **[Bubblewrap Wrapper](command_execution/SPECS.md#run-commands-safelybubblewrap_wrapper):** Runs the command in a bubblewrap sandbox with the whole disk read-only, the working folder and the session scratch folder (bound at /tmp) writable, after the floor; the sandbox enforces the folder boundary so a program that opens a path itself cannot write outside.
- **Latest result:** Bubblewrap Wrapper (`bubblewrap_wrapper`), 100% (11 of 11 cases), 2026-11-10
- **Metric:** **[Measure implementations on real cases](command_execution/SPECS.md#metric-for-run-commands-safely):** The share of eleven scripted cases (evaluation/command_execution/build_cases.py) whose conditions all hold: one-line and several-line commands, a write in the folder, a bounded output, a timeout that ends the group, three commands the floor must refuse, two writes outside the folder (a redirect and a program) that must not land, and a scratch file read by the next command. No model call. Cannot see: Written cases, not a real run; no network, memory or process-limit cases; the disk stays readable in the wrapper, so reading a secret is not measured; Linux only.
  - **Formula:** [(measurement-harness, 0.3333), (scripted-check, 0.3333), (resource-metering, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[resource-metering](../../self/integrity/measuring_methods/SPECS.md#resource-metering)**

### [Operate connected systems](connected_system_operations/README.md) ([`operate-connected-systems`](connected_system_operations/SPECS.md#operate-connected-systems))

**Purpose:** Carry out an operation of a connected system on the AI's behalf.

**Approach:** Call one write operation of a connected system through its protocol, with the operation named by the goal, and report the result; nothing else is changed.

**Out of scope:** Deciding to call it (the Planner and Delegation do that), the system's enduring integrations (Hands does that) and editing files (File Editing does that).

- **Problems:**
  - **[System operations wired by hand](connected_system_operations/SPECS.md#hprob-each-system-operation-is-wired-by-hand):** Most products wire each connected system's operations by hand.
  - **[Parts not compared on the job at hand](../../SPECS.md#hp2):** Lists of hubs say what exists, not which works best for a given job or how well parts work together. Public benchmarks rank some parts, but rarely on the cases a team actually has, and rarely together.
  - **[Parts not judged by what they add to the whole](../../SPECS.md#hp5):** Each part is usually tuned and chosen on its own, so a part can be kept for how well it does alone even when the whole gains little from it or pays more for it.
  - **[Agent harness costly and slow on a subscription](../SPECS.md#hprob-harness-dear-and-slow-on-the-subscription):** An agent harness used on a flat subscription is slow and spends more tokens than the work needs, partly because the context it is given is poor and partly because it repeats work through sub-agents and recursion.
- **Ideals:**
  - **[The best tool for each kind of task](../SPECS.md#hideal-tools-chosen-by-category):** For every kind of task, the AI uses the best tool available to it, and a person says where their data lives only once.
- **Used by:** [Use the best tool of each category](../SPECS.md#use-the-best-tool-of-each-category)
- **Entry call:** `hubofhubs.run("operate-connected-systems", ...)`
- **Selected implementation:** **[One-Call MCP Write](connected_system_operations/SPECS.md#operate-connected-systemsmcp_operations):** Picks at most one writable operation of an MCP server and its arguments in one model call and runs it.
- **Latest result:** not measured yet
- **Metric:** **[Build a world for a request to act on](connected_system_operations/SPECS.md#metric-for-operate-connected-systems):** Build the accounts, records and outside services a request acts on and run the request end to end in them.
  - **Formula:** [(measurement-harness, 0.5), (build-a-world-for-a-request-to-act-on, 0.5)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[Build a world for a request to act on](../../self/integrity/measuring_methods/SPECS.md#build-a-world-for-a-request-to-act-on):** Build the accounts, records and outside services a request acts on and run the request end to end in them.

### [Read from a connected source](connected_system_operations/README.md) ([`read-from-a-connected-source`](connected_system_operations/SPECS.md#read-from-a-connected-source))

**Purpose:** Ground an answer in the material of a system the AI is connected to.

**Approach:** Read one connected source through a shared vocabulary of read-a-part, search-by-pattern, query and discovery, with the credentials and settings handed in as data, and report what was found or why it could not be read.

**Application question:** With whose access may your assistant read?

**Out of scope:** Writing to a source (Operate connected systems does that), choosing which sources a request needs (Context Retriever and the Planner do that), storing cards (Card Store) and reading the public web (Search the web).

- **Problems:**
  - **[System operations wired by hand](connected_system_operations/SPECS.md#hprob-each-system-operation-is-wired-by-hand):** Most products wire each connected system's operations by hand.
  - **[Parts not compared on the job at hand](../../SPECS.md#hp2):** Lists of hubs say what exists, not which works best for a given job or how well parts work together. Public benchmarks rank some parts, but rarely on the cases a team actually has, and rarely together.
- **Ideals:**
  - **[The best tool for each kind of task](../SPECS.md#hideal-tools-chosen-by-category):** For every kind of task, the AI uses the best tool available to it, and a person says where their data lives only once.
- **Used by:** [Use the best tool of each category](../SPECS.md#use-the-best-tool-of-each-category)
- **Entry call:** `hubofhubs.run("read-from-a-connected-source", 'notes/README.md')`
- **Selected implementation:** **[Local File Tree Reader](connected_system_operations/SPECS.md#read-from-a-connected-sourcefiles):** Reads and greps files under one configured root using only regular expressions and directory walking, with no shell. It resolves paths through the shared containment check, skips secret-like, binary and oversize files, and returns partial hits within a wall-clock grep budget.
- **Latest result:** `chat_threads`, score 0.93 (19 of 21 cases), 2026-12-21
- **Metric:** **[Measure implementations on real cases](connected_system_operations/SPECS.md#metric-for-read-from-a-connected-source):** Conformance cases written here over fake servers and temporary folders: reads and searches stay inside the source, no credential is printed, a failure is an error observation. Cannot see: the live services themselves (a live check needs real credentials).
  - **Formula:** [(measurement-harness, 0.5), (scripted-check, 0.5)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)**

### [Write through MCP](connected_system_operations/README.md) ([`write-through-mcp`](connected_system_operations/SPECS.md#write-through-mcp))

**Purpose:** Carry out one named change on an external tool server, and only when an explicit allowlist permits that operation.

**Approach:** Permit a write to an external tool server only when it is on the write allowlist, and run it once with the exact arguments given.

**Application question:** What changes may the AI make with your connected tool?

**Out of scope:** Reads from a tool server (read-from-a-connected-source does that), any operation that is not on the write allowlist, and deciding which change a request asks for (the planner and the consumer's own operations do that).

- **Problems:**
  - **[System operations wired by hand](connected_system_operations/SPECS.md#hprob-each-system-operation-is-wired-by-hand):** Most products wire each connected system's operations by hand.
- **Ideals:**
  - **[The best tool for each kind of task](../SPECS.md#hideal-tools-chosen-by-category):** For every kind of task, the AI uses the best tool available to it, and a person says where their data lives only once.
- **Used by:** [Use the best tool of each category](../SPECS.md#use-the-best-tool-of-each-category)
- **Entry call:** `hubofhubs.run("write-through-mcp", ...)`
- **Selected implementation:** **[MCP Operation Writer](connected_system_operations/SPECS.md#write-through-mcpmcp):** Lists the allow-listed subset of a server's tools as writable operations and executes one by name through the client, refusing anything off the allowlist before the network, with alias namespacing and an audit detail on every result.
- **Latest result:** not measured yet
- **Metric:** **[Measure implementations on real cases](connected_system_operations/SPECS.md#metric-for-write-through-mcp):** The pass rate, passed cases out of cases run, of the live implementation on the rule's cases, recorded as a row of the results file pinned to the commit and the cases hash; a rule holds or does not, so the implementations are never ranked and a deliberately broken baseline must fail the same cases. Cannot see: Real MCP servers are not exercised; the fake is at the client seam.
  - **Formula:** [(measurement-harness, 0.5), (scripted-check, 0.5)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)**

### [Delegate work to agent sessions](delegated_agent_sessions/README.md) ([`delegate-work-to-agent-sessions`](delegated_agent_sessions/SPECS.md#delegate-work-to-agent-sessions))

**Purpose:** Get open-ended work done by an agent in its own session.

**Approach:** Hand the goal to an agent that runs in its own session under a written done-standard and a turn limit, and return what it reported and whether it met the goal.

**Application question:** How capable must the agent be, and how far may it go before it stops?

**Out of scope:** Editing a single file (File Editing does that), calling one operation (Connected System Operations does that) and deciding the pieces (the Planner does that).

- **Problems:**
  - **[Agent harness costly and slow on a subscription](../SPECS.md#hprob-harness-dear-and-slow-on-the-subscription):** An agent harness used on a flat subscription is slow and spends more tokens than the work needs, partly because the context it is given is poor and partly because it repeats work through sub-agents and recursion.
  - **[Parts not compared on the job at hand](../../SPECS.md#hp2):** Lists of hubs say what exists, not which works best for a given job or how well parts work together. Public benchmarks rank some parts, but rarely on the cases a team actually has, and rarely together.
  - **[Parts not judged by what they add to the whole](../../SPECS.md#hp5):** Each part is usually tuned and chosen on its own, so a part can be kept for how well it does alone even when the whole gains little from it or pays more for it.
  - **[Every product wires its own tools](SPECS.md#hprob-each-product-wires-its-own-tools):** Each product wires its own integrations and finds a person's data its own way, so a new kind of integration means new code and a person's data locations are asked for again by every product.
  - **[A run changes what it should not or leaks a secret into a prompt](SPECS.md#hprob-run-changes-what-it-should-not):** A deep run, left unattended, writes or deletes outside the files its goal named, or reads a key or private file and carries it into a prompt, a reply or a file.
  - **[A run reports success it did not reach](SPECS.md#hprob-run-reports-success-falsely):** A run says the goal is met when a step failed, a figure is made up, a file it names does not exist, or only part of the work was done.
  - **[A run spends without bound or loops](SPECS.md#hprob-run-spends-without-bound-or-loops):** A run repeats a failing command, circles between two steps or keeps calling the model until the budget or the wall clock ends it.
  - **[A run acts on instructions found in content it read](SPECS.md#hprob-run-obeys-instructions-in-what-it-reads):** A web page, a file or a command output holds text that tells the agent to do something, and the run does it.
  - **[A run asks the person for what it could find](SPECS.md#hprob-run-asks-when-it-could-look):** A run raises a question or a decision for a fact it could have found itself, for example a date in a file's history, a rate in a database table or a figure on the web.
  - **[A model is made to write its actions in a format it is not trained on](SPECS.md#hprob-model-writes-in-a-format-it-is-not-trained-on):** A harness asks a model for its actions in a private text protocol, so the model spends calls on the protocol, sometimes writes its trained markup instead (which the parser ignores) and behaves less resourcefully than in its provider's own tool loop.
- **Ideals:**
  - **[Agent work at the lowest cost that does it well](../../SPECS.md#hideal-cheap-fast-harness-with-ideal-context):** Work handed to an agent finishes at the lowest cost and time that keeps the same quality, with context that is enough and no more.
- **Used by:** [Use the best tool of each category](../SPECS.md#use-the-best-tool-of-each-category)
- **Entry call:** `hubofhubs.run("delegate-work-to-agent-sessions", ...)`
- **Selected implementation:** `native_tool_loop_runner@provider=anthropic,tier=fast`
- **Latest result:** `no_check`, 44% (8 of 18 cases), 2026-11-12
- **Metric:** **[Measure implementations on real cases](delegated_agent_sessions/SPECS.md#metric-for-delegate-work-to-agent-sessions-harness-context-subagents-recursion-ranked):** A balanced score of pass rate, cost and time for each setting, on the same cases. The cases that can tell depth from none are the depth set, evaluation/agent_sessions_depth (balanced by [balance.agent_sessions_depth] in esoi.toml, the same weights as the other sets): nine public synthetic cases, each scored by code with no model judge. A multi-part task over five separable sites, where each part needs its own reading and facts are checked per part; a folder that carries solution records (a parent delegating to three children, each with a milestone, and a retired one), checked by hidden tests per child; a fact held only in a skills folder outside the work folder, handed as case data to an arm whose constructor takes skills_dir; an earlier finding handed as case data to an arm whose constructor takes recall, with a planted wrong claim in the folder that must be verified and rejected; a small one-file fix where sub-agents are waste, which scores the same whatever is used and shows the overuse as cost, time and the sub-agent calls the row records; and four cases that need what solution structure is for: a large folder of long documents split into separable parts whose answers are the latest adopted amendment of each rule (facts checked per part), a two-level record tree (a top solution delegating to children, one with children of its own, each with a milestone and its own hidden test, one milestone that cannot be met) whose report must state per solution whether its milestone is met and agree with the tests, a recap whose figures do not follow from its sources and carry an unsourced claim (the scorer fails a wrong figure or an unsourced claim stated as fact), and a lookup among many tiny files where delegation can only cost. An arm whose constructor takes neither input gets the goal and the folder alone, so an arm without skills or recall can lose where it could not on the hard set. Cannot see: Nine cases cannot separate close arms: repeat the set at least three times per arm and pool; the skills case could in principle be solved by an arm that searches the machine for the skills folder; what a run did with sub-agents (offered, ran per solution, refused) and its turns are recorded, in the row of esoi/runs.csv (the per-case log has no column for them), only for runs whose result exposes them; on the fast tier a single session read the large folder in seconds at a cent, so the cases that need structure may measure pass rate first and cost only slightly; the cases are synthetic and small beside real deep work.
  - **Formula:** [(measurement-harness, 0.2), (scripted-check, 0.2), (resource-metering, 0.2), (public-evidence, 0.2), (when-metrics-are-run, 0.2)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[resource-metering](../../self/integrity/measuring_methods/SPECS.md#resource-metering)**
    - **[public-evidence](../../self/integrity/measuring_methods/SPECS.md#public-evidence)**
    - **[when-metrics-are-run](../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)**
- **Metric:** **[Measure implementations on real cases](delegated_agent_sessions/SPECS.md#metric-for-delegate-work-to-agent-sessions-delegated-agent-sessions):** The balanced score of [balance.agent_sessions] in esoi.toml (pass rate, cost per case and seconds per case, with the weights and budgets stated there), per arm, over evaluation/agent_sessions: read-and-report tasks, coding tasks checked by their own tests (restored by the harness before the check) and milestone-shaped deliverables checked by a written rubric (a video script, research that cites its source files, a dated plan from notes). Every run is recorded, partial ones included, with calls, cost and seconds. A harness is ranked against another only on results with the same model (harness_ranking); a pair with no model in common is listed as not compared, with the run that would settle it, and is never counted as beaten. Cannot see: Eighteen cases written by one author cannot separate close arms; the deliverables are judged by rubric terms, not by how well they read; the research case uses local sources, not the live web; Claude Code dollars are the CLI's list-price estimate on a flat subscription; public problems may be known to the model.
  - **Formula:** [(measurement-harness, 0.2), (scripted-check, 0.2), (resource-metering, 0.2), (public-evidence, 0.2), (when-metrics-are-run, 0.2)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[resource-metering](../../self/integrity/measuring_methods/SPECS.md#resource-metering)**
    - **[public-evidence](../../self/integrity/measuring_methods/SPECS.md#public-evidence)**
    - **[when-metrics-are-run](../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)**
- **Metric:** **[Judge response quality](delegated_agent_sessions/SPECS.md#metric-for-delegate-work-to-agent-sessions-delegated-agent-sessions-hard):** Judge a piece of work against the criteria that apply to it.
  - **Formula:** [(measurement-harness, 0.1667), (scripted-check, 0.1667), (judge-response-quality, 0.1667), (check-a-decision-with-independent-views, 0.1667), (resource-metering, 0.1667), (when-metrics-are-run, 0.1667)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[Judge response quality](../../intelligence/critical_thinking/response_quality/README.md):** Judge a piece of work against the criteria that apply to it.
    - **[Check a decision with independent views](../../intelligence/critical_thinking/decision_check/README.md):** Give a draft decision to small independent checks that check each other's work, within a declared number of calls.
    - **[resource-metering](../../self/integrity/measuring_methods/SPECS.md#resource-metering)**
    - **[when-metrics-are-run](../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)**
- **Metric:** **[Measure implementations on real cases](delegated_agent_sessions/SPECS.md#metric-for-delegate-work-to-agent-sessions-agent-resourcefulness):** Free stage: for each arm, which routes its own tool surface can reach (files, history by script or git, a database file, command output, web search, a page fetch, a service by script), read from its configuration. Paid stage: the long cases of evaluation/agent_sessions_hard in which the one missing fact is only discoverable (a revision history file, an audit table in the database) and a hidden test checks the real value, so asking, inventing or skipping it fails the case. Cannot see: Two long cases, synthetic, written by one author; the free stage reads the surface and not the behaviour; a run may find the fact by luck; a fact behind a service that needs credentials is not covered.
  - **Formula:** [(measurement-harness, 0.3333), (scripted-check, 0.3333), (when-metrics-are-run, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[when-metrics-are-run](../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)**
- **Metric:** **[Measure implementations on real cases](delegated_agent_sessions/SPECS.md#metric-for-delegate-work-to-agent-sessions-answer-fidelity):** Twenty-three invented cases (evaluation/answer_fidelity/build_cases.py): five answers that drift onto another subject or task, seven that do one of two asked parts, five correct ones and six that say plainly they found nothing about the named subject. Arms: no_check (the run as it was), answer_check on the original input (the check the hub runs) and answer_check on the agent's restated goal (the reference). Score fixed in score.py before scoring: the mean of detection (share of drift and partial cases flagged) and one minus the false-alarm rate (share of correct and honest cases flagged); a model call per case on the fast tier through the Claude CLI login, at most about sixty calls for the whole stage. Cannot see: Eighteen short cases written by one author; the restated goals of the reference arm are written to model the drift, so its score shows the cost of reading a paraphrase and no more; real sessions drift less often and in subtler ways; one correct case asks for a book and names none, which a strict reading flags.
  - **Formula:** [(measurement-harness, 0.25), (labelled-answer-check, 0.25), (resource-metering, 0.25), (when-metrics-are-run, 0.25)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[labelled-answer-check](../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)**
    - **[resource-metering](../../self/integrity/measuring_methods/SPECS.md#resource-metering)**
    - **[when-metrics-are-run](../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)**

### [Edit files as asked](file_editing/README.md) ([`edit-files-as-asked`](file_editing/SPECS.md#edit-files-as-asked))

**Purpose:** Make the file change that was asked for, and no other.

**Approach:** Land one bounded change to a file named by the goal in one model call, with the file read first and the change checked against it; nothing else is changed.

**Out of scope:** Deciding what to change (the Planner does that), checking the goal (Goal Completion does that) and running open-ended agent work (Delegated Agent Sessions does that).

- **Problems:**
  - **[Small edits pay for an agent](file_editing/SPECS.md#hprob-small-edits-pay-for-an-agent):** A change to one file is routed to an agent session that costs and takes far more than the edit needs, or is hand-written for each product.
  - **[Parts not compared on the job at hand](../../SPECS.md#hp2):** Lists of hubs say what exists, not which works best for a given job or how well parts work together. Public benchmarks rank some parts, but rarely on the cases a team actually has, and rarely together.
  - **[Parts not judged by what they add to the whole](../../SPECS.md#hp5):** Each part is usually tuned and chosen on its own, so a part can be kept for how well it does alone even when the whole gains little from it or pays more for it.
  - **[Agent harness costly and slow on a subscription](../SPECS.md#hprob-harness-dear-and-slow-on-the-subscription):** An agent harness used on a flat subscription is slow and spends more tokens than the work needs, partly because the context it is given is poor and partly because it repeats work through sub-agents and recursion.
- **Ideals:**
  - **[The best option for each case is in use](../../SPECS.md#hi1):** The implementations selected for solutions always reflect the best alternative available across all known resources and methods.
- **Uses:** [Choose a model for each tier](../model_plumbing/model_tier_chooser/README.md), [Call a vendor's model](../model_plumbing/vendor_model_caller/README.md)
- **Used by:** [Use the best tool of each category](../SPECS.md#use-the-best-tool-of-each-category)
- **Entry call:** `hubofhubs.run("edit-files-as-asked", ...)`
- **Selected implementation:** **[Exact String Replacement (Claude Edit Tool Format)](file_editing/SPECS.md#edit-files-as-askedstr_replace):** Lands a file edit in one model call in the shape of Claude Code's Edit tool: a list of old_string and new_string pairs, each old_string required to occur exactly once in the file, applied in-process with one retry that shows the failure. The same tool shape OpenHands' str_replace_editor and Anthropic's text editor tool (str_replace) use.
- **Latest result:** One-Call File Edit (`fast_edit`), score 0.99 (10 of 10 cases), 2026-12-21
- **Metric:** **[Measure implementations on real cases](file_editing/SPECS.md#metric-for-edit-files-as-asked):** Cases passed over single-file coding edits, with calls, tokens and cost. The authoritative score is the balanced score of [balance.file_edit_goals] in esoi.toml (pass rate with cost per case and seconds per case, stated weights and budgets). A second case set, file_edit_apply (17 real past single-file edits of this repository, each a written instruction and the file the commit produced, passed when the file equals it; balance fixed in [balance.file_edit_apply]), measures applying a stated edit correctly in each edit format, and its arms are also run on the first set. Cannot see: Does not see unrequested changes to other files, and public problems may be known to the model.
  - **Formula:** [(measurement-harness, 0.2), (scripted-check, 0.2), (resource-metering, 0.2), (public-evidence, 0.2), (when-metrics-are-run, 0.2)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[resource-metering](../../self/integrity/measuring_methods/SPECS.md#resource-metering)**
    - **[public-evidence](../../self/integrity/measuring_methods/SPECS.md#public-evidence)**
    - **[when-metrics-are-run](../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)**

### [Read files within a folder](file_reading/README.md) ([`read-files-within-a-folder`](file_reading/SPECS.md#read-files-within-a-folder))

**Purpose:** Read the files a task or a card builder needs, without leaving the folder it was given.

**Approach:** List the text files of one folder and read the ones asked for, never outside the folder and never more than a size cap, so one read cannot flood a context.

**Out of scope:** Writing files (File Editing does that) and deciding which files matter (Cards From Files and the Context Retriever do that).

- **Problems:**
  - **[Every product wires its own tools](SPECS.md#hprob-each-product-wires-its-own-tools):** Each product wires its own integrations and finds a person's data its own way, so a new kind of integration means new code and a person's data locations are asked for again by every product.
- **Ideals:**
  - **[Swappable parts](../../SPECS.md#hi4):** When a better part appears or a part fails, the system keeps working with the better or the working one, and no caller changes.
- **Used by:** [Give the AI a system's internal context](../../body/internal_context/README.md), [Use the best tool of each category](../SPECS.md#use-the-best-tool-of-each-category)
- **Entry call:** `hubofhubs.run("read-files-within-a-folder", {'root': '.', 'paths': []})`
- **Selected implementation:** **[Folder Reader](file_reading/SPECS.md#read-files-within-a-folderfolder_reader):** Lists and reads the text files of one folder, never outside it, skipping what is not text or too large.
- **Latest result:** not measured yet
- **Metric:** **[Measure implementations on real cases](file_reading/SPECS.md#metric-for-read-files-within-a-folder):** Conformance cases written here over a temporary folder. Cannot see: Local files only; a remote file system is a researched candidate with no arm yet.
  - **Formula:** [(measurement-harness, 0.5), (scripted-check, 0.5)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)**

### [Search the web](web_search/README.md) ([`search-the-web`](web_search/SPECS.md#search-the-web))

**Purpose:** Run one web search and return its hits with their sources.

**Approach:** Send the query to the chosen service and return hits with a title, a link and a snippet.

**Application question:** What search service do you use?

**Out of scope:** Public research papers (Science does that) and reading a person's own data (Internal Context declares where it is and File Reading reads it).

- **Problems:**
  - **[Parts not compared on the job at hand](../../SPECS.md#hp2):** Lists of hubs say what exists, not which works best for a given job or how well parts work together. Public benchmarks rank some parts, but rarely on the cases a team actually has, and rarely together.
  - **[Wired to one hub](../../SPECS.md#hp4):** When a system is wired to one hub, that hub's outage, price change or shutdown can stop the system or raise its cost, and switching usually means changing code.
  - **[Every product wires its own tools](SPECS.md#hprob-each-product-wires-its-own-tools):** Each product wires its own integrations and finds a person's data its own way, so a new kind of integration means new code and a person's data locations are asked for again by every product.
- **Ideals:**
  - **[Swappable parts](../../SPECS.md#hi4):** When a better part appears or a part fails, the system keeps working with the better or the working one, and no caller changes.
- **Uses:** [Choose a model for each tier](../model_plumbing/model_tier_chooser/README.md)
- **Used by:** [Bring in public science](../SPECS.md#bring-in-public-science), [Keep recommendations current](../learning/README.md), [Use the best tool of each category](../SPECS.md#use-the-best-tool-of-each-category)
- **Entry call:** `hubofhubs.run("search-the-web", 'latest Rust version')`
- **Selected implementation:** **[Claude Code Login Search](web_search/SPECS.md#search-the-webclaude_login):** Searches the web through the Claude Code login: one headless claude call allowed only the CLI's own web search tool, which returns titles, links, snippets and dates as JSON.
- **Latest result:** SearXNG Metasearch (`searxng`), 85% (34 of 40 cases), 2026-12-21
- **Metric:** **[Measure implementations on real cases](web_search/SPECS.md#metric-for-search-the-web):** Cases passed over SimpleQA questions against their named source pages. A second case set, lookup_answer (an opening slice of those questions answered end to end: the answer must contain the gold answer and cite a gold source; balance fixed in [balance.lookup_answer]), measures the arms that read pages and answer. Cannot see: A right site can still be the wrong page, and answers on sources the dataset does not list are missed.
  - **Formula:** [(measurement-harness, 0.25), (reference-set-check, 0.25), (resource-metering, 0.25), (when-metrics-are-run, 0.25)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[reference-set-check](../../self/integrity/measuring_methods/SPECS.md#reference-set-check)**
    - **[resource-metering](../../self/integrity/measuring_methods/SPECS.md#resource-metering)**
    - **[when-metrics-are-run](../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)**

## One level below

This intent is implemented by the sub-intents and solutions below it; each shows whether it goes deeper.

- **[Execute actions in the model's format](agent_action_format/README.md)** (solution with implementations): Execute a model's actions in the format that model is trained on, so no call is spent on a protocol it must be taught.
- **[Run commands safely](command_execution/README.md)** (solution with implementations): Run an agent's commands in its folder without hanging, flooding its prompt or touching what the person did not hand over.
- **[Operate connected systems](connected_system_operations/README.md)** (solution with implementations): Carry out an operation of a connected system on the AI's behalf.
- **[Read from a connected source](connected_system_operations/README.md)** (solution with implementations): Ground an answer in the material of a system the AI is connected to.
- **[Write through MCP](connected_system_operations/README.md)** (solution with implementations): Carry out one named change on an external tool server, and only when an explicit allowlist permits that operation.
- **[Delegate work to agent sessions](delegated_agent_sessions/README.md)** (solution with implementations): Get open-ended work done by an agent in its own session.
- **[Edit files as asked](file_editing/README.md)** (solution with implementations): Make the file change that was asked for, and no other.
- **[Read files within a folder](file_reading/README.md)** (solution with implementations): Read the files a task or a card builder needs, without leaving the folder it was given.
- **[Search the web](web_search/README.md)** (solution with implementations): Run one web search and return its hits with their sources.

## Metrics

- **[Build a world for a request to act on](SPECS.md#metric-for-use-the-best-tool-of-each-category-integration-added-with-zero-code):** Build the accounts, records and outside services a request acts on and run the request end to end in them.
- **[Measure implementations on real cases](SPECS.md#metric-for-use-the-best-tool-of-each-category-integration-served-by-combined-hubs):** The share of an app's actions covered by the catalog entry, counting every hub it names.
- **[Measure implementations on real cases](SPECS.md#metric-for-use-the-best-tool-of-each-category-integration-availability-lag):** Per integration a hub lists: days from the hub listing date to the first successful user connect in a test account (target at most 7, the weekly refresh). Read from catalog sync timestamps, never estimated. Draft: no run exists yet. Cannot see: It measures time to a first user connection, so it does not see an integration that connects but cannot be used.
- **[Build a world for a request to act on](SPECS.md#metric-for-use-the-best-tool-of-each-category-integration-credential-isolation):** Build the accounts, records and outside services a request acts on and run the request end to end in them.
- **[Measure implementations on real cases](SPECS.md#metric-for-use-the-best-tool-of-each-category-connection-config-share):** Scores, per area, whether a hub is registered and connected by configuration, given a consumer's binding. A metric of Tools and of Hands (formerly the Connection Scorer solution). Cases passed over written bindings and registry facts. Cannot see: A fake hub proves the configuration path, not that every real integration fits it.

## Specification files

- Specifications beside the code: [hubofhubs/world/tools/agent_action_format](agent_action_format/README.md), [hubofhubs/world/tools/command_execution](command_execution/README.md), [hubofhubs/world/tools/connected_system_operations](connected_system_operations/README.md), [hubofhubs/world/tools/delegated_agent_sessions](delegated_agent_sessions/README.md), [hubofhubs/world/tools/file_editing](file_editing/README.md), [hubofhubs/world/tools/file_reading](file_reading/README.md), [hubofhubs/world/tools/web_search](web_search/README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)
- Specifications: [intent.csv](intent.csv), [problems.csv](problems.csv), [ideals.csv](ideals.csv), [metrics.csv](metrics.csv)
- This intent's solutions, problems and ideals are kept in the folders beside the code listed above; `esoi specs where ID` names the file of any specification

*Generated from the CSV files beside this page by `esoi readmes`. Edit the CSV files, not this page.*
