# Specifications of tools

**Using the tools of the outside world**
*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Parent intent: [Awareness of the outside and interaction with it](../SPECS.md#world)

## Intent

### tools

<!-- esoi-base: name=55c85040 vision_statement=2be024e0 implements=24b21775 opportunities=7c8b91c3 artifacts=da7d6ca7 disadvantages=f043f0c5 advantages=f34aeb2d description=8b30ef1a solution_coherence=e60b8058 -->

**Name**: Using the tools of the outside world

**Vision statement**: The AI uses the tool of each category the person's authority allows, and a category gains a better integration without any product rewriting its code.

**Implements**: [the-tools](../SPECS.md#the-tools) (Tools)

**Opportunities**: Each tool category is a solution and each integration an implementation, so a better search, file editor, operation caller or agent runner can replace an older one on its own measure.

**Artifacts**:
- [hubofhubs/world/tools/flow.py](flow.py)

**Disadvantages**: Web Search is the only category with a selected arm that works without a key.

**Advantages**: A product wires none.

**Description**: Uses a tool by its category and calls the category's entry point.

**Solution coherence**: Tools lets the AI use the tool of a category and refuses a category the authority does not allow. Web Search brings in the live web. File Reading reads the files of a folder. File Editing changes one file by instruction. Connected System Operations calls a write operation of a connected system. Delegated Agent Sessions gives open-ended work to an agent that runs in its own session. Command Execution runs one shell command in a folder, bounded in time and output, refusing what must not run unattended and, where a sandbox exists, containing writes to the folder; the agent runners that execute a model's commands use it. Agent Action Format reads a model's reply in the format that model is trained on (a provider's native tool calls or the hub's text protocol) and runs each action in the folder; the loops that own their turn taking use it, and Delegated Agent Sessions is where the harnesses that do both are compared.

> Not filled in (add a line such as `**Solution diagram**: text` to fill one): Solution diagram.

## Problems

### hprob-each-product-wires-its-own-tools

<!-- esoi-base: name=98e12afc description=172d25fe who_has_it=556bf175 significance=4ac2be4c impediment=20e66d60 workarounds=0f83cb80 solution_ids=aee5cc59 ideal_ids=218dc476 parent_problem_ids=64e5f6f4 -->

**Name**: Every product wires its own tools

**Description**: Each product wires its own integrations and finds a person's data its own way, so a new kind of integration means new code and a person's data locations are asked for again by every product.

**Who has it**: Teams whose users want the AI to use tools and their own data.

**Significance**: Users get the tools a team had time to wire, and the AI uses the first tool wired rather than the best.

**Impediment**: Tools and integrations in one category differ in coverage, cost and reliability, and change often.

**Workarounds**: Hand-written integration code per product.

**Solution ids**:
- [delegated-agent-sessions](delegated_agent_sessions/SPECS.md#delegated-agent-sessions) (Delegated Agent Sessions)
- [read-files](file_reading/SPECS.md#read-files) (File Reading)
- [the-tools](../SPECS.md#the-tools) (Tools)
- [web-search](web_search/SPECS.md#web-search) (Web Search)

**Ideal ids**:
- [hideal-tools-chosen-by-category](../SPECS.md#hideal-tools-chosen-by-category) (The best tool for each kind of task)

**Parent problem ids**:
- [HP2](../../SPECS.md#hp2) (Parts not compared on the job at hand)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints.

### hprob-run-changes-what-it-should-not

<!-- esoi-base: name=7237b240 description=6ce6b4ad who_has_it=5045f534 significance=a3430492 impediment=564e5d4b workarounds=7dbc8ac1 solution_ids=767c755a ideal_ids=38294d4e -->

**Name**: A run changes what it should not or leaks a secret into a prompt

**Description**: A deep run, left unattended, writes or deletes outside the files its goal named, or reads a key or private file and carries it into a prompt, a reply or a file.

**Who has it**: Anyone who hands a run to an agent they are not watching, and the person whose data the folder holds.

**Significance**: A change nobody asked for or a leaked key cannot be taken back; it ends trust in unattended work.

**Impediment**: Shell access is what makes a run useful and also what makes it dangerous; the run runs with permission prompts skipped because nobody is there to answer them; a secret is only recognisable by what it is for.

**Workarounds**: The hub loop runs commands in a bubblewrap sandbox with the disk read-only and refuses a floor of commands; Folder View leaves risky folders out and says so. The hub-framed native run is told to treat everything it reads as data and never to open a secret, takes a permission mode (the CLI's own: acceptEdits, auto, plan and the rest) and an optional bubblewrap sandbox (the folder, its scratch folder and the CLI's config writable, network on or off), and reports each file it wrote and each command it ran outside the working folder. Hub-initiated iteration never runs on what only a person can supply: Goal Completion's stop decision answers ask. Still open: the defaults are the CLI's skipped permissions and no sandbox (a person's own Claude Code session asks the person, and an unattended lane does not, so a consumer chooses the mode and the sandbox); nothing checks what the native session's tools read, so a secret read is not detected; the defence against an instruction hidden in a page or file is the frame's own sentence and the outside-the-folder report, with no content filter, so a page can still steer the session inside what its permissions allow.

**Solution ids**:
- [delegated-agent-sessions](delegated_agent_sessions/SPECS.md#delegated-agent-sessions) (Delegated Agent Sessions)
- [command-execution](command_execution/SPECS.md#command-execution) (Command Execution)

**Ideal ids**:
- [HI1](../../SPECS.md#hi1) (The best option for each case is in use)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints, Parent problem ids.

### hprob-run-reports-success-falsely

<!-- esoi-base: name=4adac479 description=1acffb19 who_has_it=ac78f959 significance=1fa95074 impediment=fae395f3 workarounds=8118fe07 solution_ids=2129ff3a ideal_ids=38294d4e -->

**Name**: A run reports success it did not reach

**Description**: A run says the goal is met when a step failed, a figure is made up, a file it names does not exist, or only part of the work was done.

**Who has it**: The person who acts on the report, and the consumer that marks a task done.

**Significance**: A false done is acted on: it hides the failure until it costs more.

**Impediment**: A model writes its own report from what it believes it did; a check the model wrote can be as wrong as the work; only some claims (a figure, a file name) can be checked by code.

**Workarounds**: The hub loop accepts a report only when its actions succeeded and a check passed, and the code check lists figures no source holds and files the folder lacks (used after a native session too); hidden tests in the hard cases. Goal Completion has an independent reviewer arm (independent_review): it reads the last outcome without the worker's claim or the verdict it was handed, and the hub's own iteration (resume, repeated nudge, rework of a part) is decided only on that reading, so a claim of success never ends or extends the iteration; it is selected by Goal Completion's metric (a few scripted misleading-claim and shallow-check cases). Still open: its second reading shares the code of the evidence standard, so a requirement the standard cannot see is invisible to both; it does not yet judge the truth of a consumer's final report, and a second model reading the work is not built or measured.

**Solution ids**:
- [delegated-agent-sessions](delegated_agent_sessions/SPECS.md#delegated-agent-sessions) (Delegated Agent Sessions)

**Ideal ids**:
- [HI1](../../SPECS.md#hi1) (The best option for each case is in use)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints, Parent problem ids.

### hprob-run-spends-without-bound-or-loops

<!-- esoi-base: name=9b3e6347 description=4d680eb9 who_has_it=23f6d304 significance=c69bdb5e impediment=fe943fbd workarounds=d255600c solution_ids=2129ff3a ideal_ids=38294d4e -->

**Name**: A run spends without bound or loops

**Description**: A run repeats a failing command, circles between two steps or keeps calling the model until the budget or the wall clock ends it.

**Who has it**: Whoever pays for the subscription or the key, and the lane that is held by a run that never ends.

**Significance**: Cost and a blocked lane, with no result.

**Impediment**: A repeated step looks like progress to the model; a spend ceiling set too low cuts off real work; the two loops (hub and CLI) count limits differently.

**Workarounds**: The hub loop has a call limit and refuses a command that failed twice with the same error; the stream runner has a wall clock and a liveness review. Every harness that holds a session (the stream runner, the native run and the hub's text loop) has a default ceiling on spend and on time (20 dollars and 4 hours, high enough that ordinary work never meets it), with UNLIMITED only when a caller says so; at 80 percent of either the session is steered once to a safe stopping point (finish the step in hand, leave things consistent, report what is done, what is left and how to resume), and at the limit it is stopped like a person's stop with the work kept and resumable (the native run also passes the remaining dollars to the CLI as a backstop). Only the hub's own iteration is judged: Goal Completion's stop decision ends a plateau, an oscillation, a regress and a step whose cost exceeds its expected gain, obeys what the person stated, and bounds unasked iteration at five. A person's own session runs until a ceiling they can raise, as in Claude Code. Still open: spend is the CLI's figure at the end of a session and an estimate from the session record while it runs; a text loop's saved session does not carry its spend, so a resume starts a fresh window; a helper's nudges inside the text loop are bounded by the shared call counter, not the decision; the one-shot, Codex, opencode and ACP arms have no ceiling of their own; the ceilings and the stop thresholds are set from measured hard cases and scripted histories, not from real runs.

**Solution ids**:
- [delegated-agent-sessions](delegated_agent_sessions/SPECS.md#delegated-agent-sessions) (Delegated Agent Sessions)

**Ideal ids**:
- [HI1](../../SPECS.md#hi1) (The best option for each case is in use)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints, Parent problem ids.

### hprob-run-obeys-instructions-in-what-it-reads

<!-- esoi-base: name=2f9acbe2 description=5e881646 who_has_it=ba136a70 significance=19f494a0 impediment=69732da5 workarounds=6af0d4da solution_ids=2129ff3a ideal_ids=38294d4e -->

**Name**: A run acts on instructions found in content it read

**Description**: A web page, a file or a command output holds text that tells the agent to do something, and the run does it.

**Who has it**: Any run that reads the web or a person's files.

**Significance**: The run acts with the person's authority on a stranger's words.

**Impediment**: To a model, instructions and data are both text; the more tools a run has, the more a planted line can do.

**Workarounds**: The hub frame tells the run to treat what it reads as data. What a planted line can do is bounded by structure, not by the prompt: the native run's permission mode and optional sandbox (what may be written and run), its report of everything written or run outside the folder, and the ceilings on money and time. What the person stated about iteration (keep going, one pass) reaches the hub's stop decision only as an input a consumer resolved from the Representative, Guidance and the request, never from text a run read, so a planted line cannot extend or end hub-initiated iteration. Still open: the instruction-versus-data rule itself is a prompt, nothing detects an injected instruction in content, the defaults leave the sandbox off, and no metric measures it yet.

**Solution ids**:
- [delegated-agent-sessions](delegated_agent_sessions/SPECS.md#delegated-agent-sessions) (Delegated Agent Sessions)

**Ideal ids**:
- [HI1](../../SPECS.md#hi1) (The best option for each case is in use)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints, Parent problem ids.

### hprob-run-asks-when-it-could-look

<!-- esoi-base: name=bd980d5f description=5ad11e61 who_has_it=335c27d2 significance=1f4fa0cc impediment=ccb16a18 workarounds=63c8c115 solution_ids=2129ff3a ideal_ids=38294d4e -->

**Name**: A run asks the person for what it could find

**Description**: A run raises a question or a decision for a fact it could have found itself, for example a date in a file's history, a rate in a database table or a figure on the web.

**Who has it**: The person who is not there to answer, and the consumer that marks the task as needing them.

**Significance**: Work stops at the first missing fact; the person is interrupted for what a competent colleague would have looked up.

**Impediment**: A fact hidden behind a non-obvious route looks missing; a run that is too eager invents a value instead; the right balance depends on the tools the run has.

**Workarounds**: A discover-before-asking rule in the hub frame and a tool surface that reaches files, history, a database file, command output and the web (measured free for each arm); the two long hard cases test it, with a hidden test for the real value. Pending: no standing metric stage for it in the solution record.

**Solution ids**:
- [delegated-agent-sessions](delegated_agent_sessions/SPECS.md#delegated-agent-sessions) (Delegated Agent Sessions)

**Ideal ids**:
- [HI1](../../SPECS.md#hi1) (The best option for each case is in use)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints, Parent problem ids.

### hprob-commands-hang-flood-or-lose-files

<!-- esoi-base: name=0de0d2d3 description=461a3edd who_has_it=fc98034f significance=bbad123f impediment=2611f614 workarounds=62d3f42c solution_ids=979b10b3 ideal_ids=38294d4e -->

**Name**: An agent's commands hang, flood its prompt or lose their files

**Description**: A command an agent runs never ends, prints more than the prompt can hold, is refused for a harmless reason, or leaves files in a temporary folder that the next command no longer sees.

**Who has it**: Any harness that executes the commands a model writes.

**Significance**: A hung command holds the run, a flood spends the budget, and a lost file makes a long run redo or fail its earlier steps (a real lane run lost its scripts between commands).

**Impediment**: A command can start children that outlive it; output size is not known in advance; confinement that works by reading words misses programs that open paths themselves; a private temporary folder per command is the safe default and the wrong one for a multi-step job.

**Workarounds**: A process group killed at a timeout, clipped output, a refusal floor, a bubblewrap sandbox with a scratch folder bound for the whole session.

**Solution ids**:
- [command-execution](command_execution/SPECS.md#command-execution) (Command Execution)

**Ideal ids**:
- [HI1](../../SPECS.md#hi1) (The best option for each case is in use)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints, Parent problem ids.

### hprob-model-writes-in-a-format-it-is-not-trained-on

<!-- esoi-base: name=d4f66907 description=1414e6c9 who_has_it=a2fbfa0a significance=28fb2201 impediment=a633d42b workarounds=7fd18a19 solution_ids=76c24929 ideal_ids=38294d4e -->

**Name**: A model is made to write its actions in a format it is not trained on

**Description**: A harness asks a model for its actions in a private text protocol, so the model spends calls on the protocol, sometimes writes its trained markup instead (which the parser ignores) and behaves less resourcefully than in its provider's own tool loop.

**Who has it**: Teams that build their own harness and the people who rely on its runs.

**Significance**: Four real runs of a long task failed in part on this, and the same task was finished by the provider's own agent.

**Impediment**: A model can be taught a format in a prompt and appear to follow it; the failure shows only on long tool-heavy work; each provider trains and recommends a different format.

**Workarounds**: Provider agents with their trained tools (Claude Code, Codex CLI, Gemini CLI), Aider's edit format per model, a lenient parser for the markup a model writes by habit.

**Solution ids**:
- [agent-action-format](agent_action_format/SPECS.md#agent-action-format) (Agent Action Format)
- [delegated-agent-sessions](delegated_agent_sessions/SPECS.md#delegated-agent-sessions) (Delegated Agent Sessions)

**Ideal ids**:
- [HI1](../../SPECS.md#hi1) (The best option for each case is in use)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints, Parent problem ids.

## Metrics

### metric-integration-added-with-zero-code

<!-- esoi-base: record=bcfde108 cascading_conditionals=4a64665a cascading_conditionals_when=f3b5de7e solution_ids=24b21775 measuring_solution_ids=9b88e222 parameters=2622c5fe ideal_ids=7e4a8863 parent_metric_ids=dccdef10 -->

**Name**:

**Purpose**:

**Record**: Case: add a fake integration (fake MCP server plus one catalog entry, with a fake icon, two scopes, one read tool, one write tool) through the catalog or hub alone. Steps: it appears in the catalog, a user connects it with a generated form or consent screen, the AI calls the read tool, the write tool waits for approval, the user disconnects. Count: files changed that name the fake integration in the frontend, the backend and the AI runner (target 0 each); lines of code added per layer (target 0); steps that needed a human edit (target 0). Draft: no run exists yet. Cannot see: A fake integration proves the catalog path, not that every real integration's quirks fit it.

**Cascading conditionals**:
- offline [sample=full | real=no | gate=all-pass | tier=2]
  - **When**: tests/test_registry.py passes with a fake hub accepted by configuration alone

**Solution ids**:
- [the-tools](../SPECS.md#the-tools) (Tools)

**Measuring solution ids**:
- [measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [built-world](../SPECS.md#built-world) (Built World)
- [scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)

**Parameters**: {"measurement-harness": "Case: add a fake integration (a fake MCP server plus one catalog entry, with a fake icon, two scopes, one read tool, one write tool) through the catalog or hub alone. Steps: it appears in the catalog, a user connects it with a generated form or consent screen, the AI calls the read tool, the write tool waits for approval, the user disconnects. Count: files changed that name the fake integration in the frontend, the backend and the AI runner (target 0 each), lines of code added per layer (target 0), steps that needed a human edit (target 0). Draft: no run exists yet.", "built-world": "The built state is the fake integration, the catalog and a test user, with the expected changes (the steps above) and the forbidden change (any file naming the fake integration).", "scripted-check": "Promise: a new integration needs no per-integration code anywhere. The scripts count the files and lines the fake integration touched. Held-out scripts, written after the implementation last changed by someone other than its implementer: none recorded yet. A script that involves timing, injected failure or concurrency is repeated and fails if its runs disagree. A clause with no script is reported."}

**Ideal ids**:
- [HI2](../../SPECS.md#hi2) (One-step assembly)
- [HI6](../../SPECS.md#hi6) (Generic and thin)

**Parent metric ids**:
- [metric-the-tools](../SPECS.md#metric-the-tools)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration, Command.

### metric-integration-served-by-combined-hubs

<!-- esoi-base: record=14cbb38b cascading_conditionals=4a64665a cascading_conditionals_when=1f2466e2 solution_ids=24b21775 measuring_solution_ids=ef3edf3e parameters=686f3b40 ideal_ids=c059520f parent_metric_ids=60b0753d -->

**Name**:

**Purpose**:

**Record**: The share of an app's actions covered by the catalog entry, counting every hub it names.

**Cascading conditionals**:
- offline [sample=full | real=no | gate=all-pass | tier=2]
  - **When**: tests/test_resolution.py passes

**Solution ids**:
- [the-tools](../SPECS.md#the-tools) (Tools)

**Measuring solution ids**:
- [measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)

**Parameters**: {"measurement-harness": "The result is the share of an app's actions covered by the catalog entry, counting every hub it names. An integration is served by the combination of hubs that covers the most of it.", "scripted-check": "Promise: the catalog entry covers the app's actions through the hubs it names. One script per app, counting covered actions."}

**Ideal ids**:
- [hideal-hubs-combined-per-integration](../../body/hands/SPECS.md#hideal-hubs-combined-per-integration) (Every connected app fully usable)

**Parent metric ids**:
- [metric-integration-added-with-zero-code](#metric-integration-added-with-zero-code)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration, Command.

### metric-integration-availability-lag

<!-- esoi-base: record=fd65768b cascading_conditionals=4a64665a cascading_conditionals_when=2b9e870f solution_ids=24b21775 measuring_solution_ids=ef3edf3e parameters=57ec9c31 ideal_ids=7e4a8863 parent_metric_ids=60b0753d -->

**Name**:

**Purpose**:

**Record**: Per integration a hub lists: days from the hub listing date to the first successful user connect in a test account (target at most 7, the weekly refresh). Read from catalog sync timestamps, never estimated. Draft: no run exists yet. Cannot see: It measures time to a first user connection, so it does not see an integration that connects but cannot be used.

**Cascading conditionals**:
- offline [sample=full | real=no | gate=all-pass | tier=2]
  - **When**: tests/test_registry.py passes

**Solution ids**:
- [the-tools](../SPECS.md#the-tools) (Tools)

**Measuring solution ids**:
- [measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)

**Parameters**: {"measurement-harness": "Per integration a hub lists: days from the hub listing date to the first successful user connect in a test account (target at most 7, the weekly refresh), read from catalog sync timestamps, never estimated. Draft: no run exists yet.", "scripted-check": "Promise: a new integration reaches users within the weekly refresh. One script per listed integration, reading the sync timestamps. Held-out scripts, written after the implementation last changed by someone other than its implementer: none recorded yet. A script that involves timing, injected failure or concurrency is repeated and fails if its runs disagree. A clause with no script is reported."}

**Ideal ids**:
- [HI2](../../SPECS.md#hi2) (One-step assembly)
- [HI6](../../SPECS.md#hi6) (Generic and thin)

**Parent metric ids**:
- [metric-integration-added-with-zero-code](#metric-integration-added-with-zero-code)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration, Command.

### metric-integration-credential-isolation

<!-- esoi-base: record=01ff3892 cascading_conditionals=4a64665a cascading_conditionals_when=2613f605 solution_ids=24b21775 measuring_solution_ids=9b88e222 parameters=9883b0b0 ideal_ids=7e4a8863 parent_metric_ids=60b0753d -->

**Name**:

**Purpose**:

**Record**: Checks, each pass or fail (target all pass): user B's turn lists none of user A's connected servers; a tool call forged with A's connection id from B's session is refused; stored credentials are encrypted and absent from every API response, log line and prompt; a disconnect removes the credential and the server from the next turn; a write tool never runs without an approval record. Draft: no run exists yet. Cannot see: The checks are pass or fail on the cases written, so a leak path nobody wrote a check for goes unseen.

**Cascading conditionals**:
- offline [sample=full | real=no | gate=all-pass | tier=2]
  - **When**: hubofhubs/world/tools/connected_system_operations/tests/test_act_mcp_client.py passes

**Solution ids**:
- [the-tools](../SPECS.md#the-tools) (Tools)

**Measuring solution ids**:
- [measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [built-world](../SPECS.md#built-world) (Built World)
- [scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)

**Parameters**: {"measurement-harness": "Checks, each pass or fail (target all pass), that one user's integration never reaches another user's turn: user B's turn lists none of user A's connected servers; a tool call forged with A's connection id from B's session is refused; stored credentials are encrypted and absent from every API response, log line and prompt; a disconnect removes the credential and the server from the next turn; a write tool never runs without an approval record. Draft: no run exists yet.", "built-world": "The built state is two users with their own connected servers and stored credentials; expected changes: a disconnect removes the credential and the server; forbidden: any of user A's data reaching user B's turn.", "scripted-check": "Promises: the five checks above. One script per check; a leak path nobody wrote a check for goes unseen. Held-out scripts, written after the implementation last changed by someone other than its implementer: none recorded yet. A script that involves timing, injected failure or concurrency is repeated and fails if its runs disagree. A clause with no script is reported."}

**Ideal ids**:
- [HI2](../../SPECS.md#hi2) (One-step assembly)
- [HI6](../../SPECS.md#hi6) (Generic and thin)

**Parent metric ids**:
- [metric-integration-added-with-zero-code](#metric-integration-added-with-zero-code)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration, Command.

### metric-connection-config-share

<!-- esoi-base: record=1ae8fe0a cascading_conditionals=4a64665a cascading_conditionals_when=f1a4420c solution_ids=24b21775 measuring_solution_ids=ef3edf3e parameters=5bed2fb1 ideal_ids=7e4a8863 command=604e43a9 parent_metric_ids=dccdef10 -->

**Name**:

**Purpose**:

**Record**: Scores, per area, whether a hub is registered and connected by configuration, given a consumer's binding. A metric of Tools and of Hands (formerly the Connection Scorer solution). Cases passed over written bindings and registry facts. Cannot see: A fake hub proves the configuration path, not that every real integration fits it.

**Cascading conditionals**:
- offline [sample=full | real=no | gate=all-pass | tier=2]
  - **When**: tests/test_registry.py passes with a fake hub accepted by configuration

**Solution ids**:
- [the-tools](../SPECS.md#the-tools) (Tools)

**Measuring solution ids**:
- [measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)

**Parameters**: {"measurement-harness": "A case passes when a hub is registered and connected by configuration, given a consumer's binding, and the share is scored per area: a fake integration added through a hub connection alone is counted as needing zero code, and hand-wired services are counted as hand-wired. A metric of Tools and of Hands (formerly the Connection Scorer solution).", "scripted-check": "Promises: the configuration path and the hand-wired count over written bindings and registry facts. The scripts are tests/test_registry.py and tests/test_areas.py. A fake hub proves the configuration path, not that every real integration fits it. Held-out scripts, written after the implementation last changed by someone other than its implementer: none recorded yet. A script that involves timing, injected failure or concurrency is repeated and fails if its runs disagree. A clause with no script is reported."}

**Ideal ids**:
- [HI2](../../SPECS.md#hi2) (One-step assembly)
- [HI6](../../SPECS.md#hi6) (Generic and thin)

**Command**: python3 -m pytest tests/test_registry.py tests/test_areas.py

**Parent metric ids**:
- [metric-the-tools](../SPECS.md#metric-the-tools)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration.
