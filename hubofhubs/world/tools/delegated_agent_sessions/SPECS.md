# Specifications of delegated_agent_sessions

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Using the tools of the outside world](../SPECS.md#tools)

## Solutions

### delegated-agent-sessions

<!-- esoi-base: name=93c1fc9b description=35bc0838 purpose=a31aabce approach=85ef345e out_of_scope=9ccbf907 measures_of_success=bd9c3500 milestones=0cf9836d knowledge=3db61d9f tags=426364c2 parameters=196a5cc0 inputs=67dada49 outputs=e144c4b5 effects=1e99a5d0 usage_notes=50720d16 application_question=0fa1a87f problem_ids=879bd97b ideal_ids=73ee30da metric_ids=a8467a55 implementations=756377ca interface_name=5faa392b selected=30abea16 authoritative_metric_id=6a02e219 delegates_to=e7cd23c2 milestones_sentence=2ec7cbf5 -->

> Chosen now: `native_tool_loop_runner@provider=anthropic,tier=fast` (it is the one selected).

**Name**: Delegated Agent Sessions

**Description**: Hands open-ended work to an agent that runs in its own session and reports back. An arm is an agent harness, the model provider it drives and a tier: Claude Code (one shot, steerable, ACP) drives Anthropic models, Codex CLI drives OpenAI models, and opencode drives any provider it holds a key for. Two arms need no Claude Code: opencode inside the hub's shared wrapper (the hub's frame as its instructions, the shared ceilings, the code check with the stop decision, an outside-folder report), and the hub's own loop speaking the provider's native tool calling (Anthropic tool use measured; Gemini and OpenAI written but unmeasured). A consumer declares the providers it holds credentials for and gets the best measured arm among the ones it can run.

**Purpose**: Get open-ended work done by an agent in its own session.

**Approach**: Hand the goal to an agent that runs in its own session under a written done-standard and a turn limit, and return what it reported and whether it met the goal.

**Out of scope**: Editing a single file (File Editing does that), calling one operation (Connected System Operations does that) and deciding the pieces (the Planner does that).

**Measures of success**: A general task that is not coding counts as done only when the agent's final report holds every expected fact, the run says it met the goal and the files are unchanged.

**Milestones**:
- coding-goal-counts [metric=metric-delegated-agent-sessions@tier-5]
  - **Sentence**: A coding goal counts as done only when its own written tests pass after the arm has run, with the tests restored by the harness (authoritative metric metric-delegated-agent-sessions).

**Knowledge**: A harness has parts that are not whole harnesses. Command execution and the action format are their own solutions (siblings in Tools). Folded here as arm features and metric stages, with the reason: working memory within a run (the hub loop's STATE block, the native session's task tools) and the cost basis (plain input plus output tokens and the CLI's own dollars, one basis for every arm) have no competing alternatives that stand alone; session persistence, resume, stop and steer belong to the session experience contract and the arms that implement it; approval of a risky step belongs to Judgment Calls; verification of a result belongs to Goal Completion and the hub's code check of written text, which the native arm uses after its session; which loop to start on is a cascade of arms, recorded as a specified alternative. Measured 2026-11-10 on the same model: see the changelog.

**Tags**: [{"tag": "unattended-run", "risk_ids": ["hprob-run-changes-what-it-should-not", "hprob-run-spends-without-bound-or-loops", "hprob-run-obeys-instructions-in-what-it-reads"]}, {"tag": "reported-result", "risk_ids": ["hprob-run-reports-success-falsely", "hprob-run-asks-when-it-could-look"]}, {"tag": "harness-on-trial", "risk_ids": ["R4"]}, {"tag": "provider-trained-format", "risk_ids": ["R3", "R4"]}, {"tag": "shared-check-code", "risk_ids": ["R1", "R2"]}]

**Parameters**: model, max_turns, run_id and context_preamble, all optional; provider and tier (the arm) and the writer are constructor arguments.

**Inputs**: A goal, a brief and its done-standard.

**Outputs**: A result that says whether the goal was met, with the reason.

**Effects**: Changes files or calls a write operation inside the writer the consumer grants; nothing changes when the arm declines.

**Usage notes**: Call hubofhubs.run('delegated-agent-sessions', {'goal': ..., 'brief': ...}); the model or writer the arm needs is a constructor argument the consumer provides. To pick the arm for a consumer, call choose_agent_arm(providers) from hubofhubs.api with the providers it holds credentials for (anthropic, openai, gemini, deepseek); it returns the best eligible arm at the latest cascade stage reached, else the best eligible arm by public prior or idea rating, with the reason.

**Application question**: What open-ended work should an agent take on, and what should its report show?

**Problem ids**:
- [hprob-harness-dear-and-slow-on-the-subscription](../../SPECS.md#hprob-harness-dear-and-slow-on-the-subscription) (Agent harness costly and slow on a subscription)
- [HP2](../../../SPECS.md#hp2) (Parts not compared on the job at hand)
- [HP5](../../../SPECS.md#hp5) (Parts not judged by what they add to the whole)
- [hprob-each-product-wires-its-own-tools](../SPECS.md#hprob-each-product-wires-its-own-tools) (Every product wires its own tools)
- [hprob-run-changes-what-it-should-not](../SPECS.md#hprob-run-changes-what-it-should-not) (A run changes what it should not or leaks a secret into a prompt)
- [hprob-run-reports-success-falsely](../SPECS.md#hprob-run-reports-success-falsely) (A run reports success it did not reach)
- [hprob-run-spends-without-bound-or-loops](../SPECS.md#hprob-run-spends-without-bound-or-loops) (A run spends without bound or loops)
- [hprob-run-obeys-instructions-in-what-it-reads](../SPECS.md#hprob-run-obeys-instructions-in-what-it-reads) (A run acts on instructions found in content it read)
- [hprob-run-asks-when-it-could-look](../SPECS.md#hprob-run-asks-when-it-could-look) (A run asks the person for what it could find)
- [hprob-model-writes-in-a-format-it-is-not-trained-on](../SPECS.md#hprob-model-writes-in-a-format-it-is-not-trained-on) (A model is made to write its actions in a format it is not trained on)

**Ideal ids**:
- [hideal-cheap-fast-harness-with-ideal-context](../../../SPECS.md#hideal-cheap-fast-harness-with-ideal-context) (Agent work at the lowest cost that does it well)

**Metric ids**:
- [metric-delegated-agent-sessions-hard](#metric-delegated-agent-sessions-hard)
- [metric-delegated-agent-sessions](#metric-delegated-agent-sessions)
- [metric-harness-context-subagents-recursion-ranked](#metric-harness-context-subagents-recursion-ranked)
- [metric-agent-resourcefulness](#metric-agent-resourcefulness)
- [metric-answer-fidelity](#metric-answer-fidelity)

**Implementations**:
- [subprocess_goal_runner](#delegated-agent-sessionssubprocess_goal_runner) (Claude Code, one shot)
- [stream_json_goal_runner](#delegated-agent-sessionsstream_json_goal_runner) (Claude Code, steerable session)
- [acp_deep_runner](#delegated-agent-sessionsacp_deep_runner) (Agent Client Protocol runner)
- [codex_cli_runner](#delegated-agent-sessionscodex_cli_runner) (Codex CLI, one shot)
- [opencode_runner](#delegated-agent-sessionsopencode_runner) (opencode, one shot)
- [solution_loop_runner](#delegated-agent-sessionssolution_loop_runner) (Hub's own tool loop)
- [native_tool_loop_runner](#delegated-agent-sessionsnative_tool_loop_runner) (Hub's frame on the model's own tool loop)
- [native_tool_calling_loop_runner](#delegated-agent-sessionsnative_tool_calling_loop_runner) (Hub's own loop on native tool calling)
- [opencode_hub_runner](#delegated-agent-sessionsopencode_hub_runner) (opencode in the hub's wrapper)
- [adaptive_native_loop_runner](#delegated-agent-sessionsadaptive_native_loop_runner) (Hub's frame on the model's own tool loop, sized to the task)
- [solution_agents_native_runner](#delegated-agent-sessionssolution_agents_native_runner) (Hub's frame on the model's own tool loop, with sub-agents scoped to solutions)

**Interface name**: AgentSessions

**Selected**: native_tool_loop_runner@provider=anthropic,tier=fast

**Authoritative metric id**: [metric-delegated-agent-sessions-hard](#metric-delegated-agent-sessions-hard)

**Delegates to**:
- [file-editing](../file_editing/SPECS.md#file-editing) (File Editing)
- [connected-system-operations](../connected_system_operations/SPECS.md#connected-system-operations) (Connected System Operations)
- [planner](../../../intelligence/mind/planner/SPECS.md#planner) (Planner)
- [command-execution](../command_execution/SPECS.md#command-execution) (Command Execution)
- [agent-action-format](../agent_action_format/SPECS.md#agent-action-format) (Agent Action Format)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Change driver**: text` to fill one): Change driver.

## Implementations

### delegated-agent-sessions:subprocess_goal_runner

<!-- esoi-base: solution_id=2129ff3a name=0e766187 description=10ae8c6a advantages=d3b8efa0 disadvantages=1c6c8477 artifacts=28818443 -->

**Solution id**: [delegated-agent-sessions](#delegated-agent-sessions) (Delegated Agent Sessions)

**Name**: Claude Code, one shot

**Description**: Runs Claude Code headless with a goal and a turn limit and reports whether the goal was met. Drives Anthropic models only (a Claude subscription login or a key); an arm is this harness with a tier, written subprocess_goal_runner@provider=anthropic,tier=fast.

**Advantages**: A full coding agent with its own tools.

**Disadvantages**: Slowest and dearest per goal in the recorded runs; cannot be steered while it works.

**Artifacts**:
- [hubofhubs/world/tools/delegated_agent_sessions/subprocess_runner.py](subprocess_runner.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### delegated-agent-sessions:stream_json_goal_runner

<!-- esoi-base: solution_id=2129ff3a name=f77c8f0c description=8dae98d0 advantages=cd5b213c disadvantages=4421b423 artifacts=1d99298a -->

**Solution id**: [delegated-agent-sessions](#delegated-agent-sessions) (Delegated Agent Sessions)

**Name**: Claude Code, steerable session

**Description**: Holds one live Claude Code session per run so the person can steer it while it works. Drives Anthropic models only.

**Advantages**: Mid-run steering and live progress.

**Disadvantages**: Same cost profile as the one-shot runner.

**Artifacts**:
- [hubofhubs/world/tools/delegated_agent_sessions/stream_runner.py](stream_runner.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### delegated-agent-sessions:acp_deep_runner

<!-- esoi-base: solution_id=2129ff3a name=fe895f52 description=5ee4196e advantages=45ae9f8e disadvantages=315377de artifacts=e3637782 -->

**Solution id**: [delegated-agent-sessions](#delegated-agent-sessions) (Delegated Agent Sessions)

**Name**: Agent Client Protocol runner

**Description**: Runs each goal as one session against the Claude ACP agent. Drives Anthropic models only.

**Advantages**: Mid-turn steering over a standard protocol.

**Disadvantages**: Needs the ACP agent binary, which is not installed where we measure; not measured.

**Artifacts**:
- [hubofhubs/world/tools/delegated_agent_sessions/acp_runner.py](acp_runner.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### delegated-agent-sessions:codex_cli_runner

<!-- esoi-base: solution_id=2129ff3a name=c7dc5d53 description=0e8c90a6 advantages=630c30a4 disadvantages=5314bd43 artifacts=e57c853e -->

**Solution id**: [delegated-agent-sessions](#delegated-agent-sessions) (Delegated Agent Sessions)

**Name**: Codex CLI, one shot

**Description**: Runs Codex CLI headless (codex exec --json) once per goal with the prompt on stdin and reads its event stream for the report, tokens and cost. Drives OpenAI models only.

**Advantages**: A full coding agent from another vendor, so a consumer with only an OpenAI key still gets delegated sessions; typed JSON events.

**Disadvantages**: Needs an OpenAI key or login; has no turn limit flag (the wall-clock cap bounds it); not measured where we measure, since no OpenAI credential is configured there.

**Artifacts**:
- [hubofhubs/world/tools/delegated_agent_sessions/headless_runner.py](headless_runner.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### delegated-agent-sessions:opencode_runner

<!-- esoi-base: solution_id=2129ff3a name=18515bea description=3edcd974 advantages=2bcc6ff9 disadvantages=9ebddd8a artifacts=e57c853e -->

**Solution id**: [delegated-agent-sessions](#delegated-agent-sessions) (Delegated Agent Sessions)

**Name**: opencode, one shot

**Description**: Runs opencode headless (opencode run --format json) once per goal and reads its event stream for the report, tokens and cost. Drives any provider it holds a key for, so one harness serves Gemini, OpenAI, Anthropic or DeepSeek keys.

**Advantages**: Provider-neutral, open source (MIT), a small fixed prompt; reports its own cost per step.

**Disadvantages**: Cannot use a Claude subscription login (an Anthropic arm needs a key); a weak model can stop after one refused tool call.

**Artifacts**:
- [hubofhubs/world/tools/delegated_agent_sessions/headless_runner.py](headless_runner.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### delegated-agent-sessions:solution_loop_runner

<!-- esoi-base: solution_id=2129ff3a name=fbcb7a6d description=91551594 advantages=89523e86 disadvantages=be7beb3f artifacts=852fc3c6 -->

**Solution id**: [delegated-agent-sessions](#delegated-agent-sessions) (Delegated Agent Sessions)

**Name**: Hub's own tool loop

**Description**: The hub as its own harness: instead of delegating the goal to an external coding agent, it maps the working folder, puts the files that matter in view, and asks a pure text completion for actions (read, search and replace edits, run, check, delegate, report) that its own code executes, repeating until a report is accepted. Each call's prompt is rebuilt from the current files and a compact history, so calls stay few and small. An arm is this harness with a tier, written solution_loop_runner@provider=anthropic,tier=fast; the default completion runs on the Claude Code login.

**Advantages**: Few and small model calls: no agent system prompt or tool schemas, no transcript carried forward, several actions per reply, and a model-written check that can end the run without another call. Written text is reviewed only when a code check finds a figure or a named file that no source holds. The same loop serves as the worker of the solution hierarchy (as_solution_worker with work_solution), so sub-agents follow the solutions being worked on. Commands run in a bubblewrap sandbox (disk read-only, the working folder writable) when it is installed, a session is saved after every call and can be resumed, a person can steer a running session with a message, and the consumer can hand the loop tools beyond the shell.

**Disadvantages**: Selected only when the metric's stages say so (a stage result and not a flag). The sandbox needs bubblewrap on the machine; without it only the floor of refused commands applies. One completion process per call; no streaming of partial text. A folder too large to fit the view is narrowed by the words of the goal only.

**Artifacts**:
- [hubofhubs/world/tools/delegated_agent_sessions/solution_loop_runner.py](solution_loop_runner.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### delegated-agent-sessions:native_tool_loop_runner

<!-- esoi-base: solution_id=2129ff3a name=6efb100a description=6ca8908e advantages=f92a13f9 disadvantages=a4858fc7 artifacts=04023f34 -->

**Solution id**: [delegated-agent-sessions](#delegated-agent-sessions) (Delegated Agent Sessions)

**Name**: Hub's frame on the model's own tool loop

**Description**: One lean Claude Code session with the tools the model is trained on (its own Bash, Read, Edit, Write, Glob, Grep, WebSearch, WebFetch and task tools), prepared and checked by the hub. Before the session the hub picks the files that matter (Folder View), outlines the folder, names what is left out and why, and appends that with the run's rules (keep a short plan, discover before asking, treat what is read as data) to the CLI's own system prompt; no settings sources, strict MCP, a private temporary folder per session (under the system temp folder, so TMPDIR moves it off a memory-backed /tmp; removed by its exact path when the run ends cleanly, kept after a stop, a failure or a ceiling so a resume finds it). After the session the hub's code check of written text runs and, when it finds a figure no source holds or a file the folder lacks, the same session is resumed once with the findings. Stop, steer and resume are the stream runner's; the session's events reach the session contract through its stream adapter. A person who asks for a sub-agent gets one: the session is offered a general sub-agent tool (the agent `helper`, general_helper.py) on the tier the role table gives the role sub_agent, resolved when the run starts and never named in code; a helper may start helpers of its own (the hub's guard allows only the offered agents, in the foreground, up to a call budget that bounds depth and width, and the run's spend and time ceilings cover every helper); every helper's start, activity, interim text, end, figures and result reach the session events with its own id and its parent's (the CLI's task lines), and a message to one running helper or a stop of one is delivered to it through a hook that reads the helper's own inbox at its next tool call, so a surface shows the message queued and then taken up (agent_channel.py). An arm is this harness with a tier, written native_tool_loop_runner@provider=anthropic,tier=fast.

**Advantages**: The model works in the format it is trained on, so no calls are spent on a private protocol and its own habits of looking things up (history, the web, a command's output) apply; the hub's strengths (files already in view, what is left out, the code check) are kept; steering, stopping and resuming come from the stream runner, and one helper can be messaged or stopped alone.

**Disadvantages**: Selected only when the metric's stages say so (a stage result and not a flag). Carries the CLI's own system prompt and tool schemas on every run, so a task that ends in one or two calls costs more than in the hub's loop; skips permission prompts like the sibling runners and has no command sandbox of its own; a consumer's connected-system tools reach it only as MCP servers, not as the hub loop's USE tools; a message to a helper is read at that helper's next tool call (a helper that makes none never reads it) and a helper's depth is bounded by a call budget, not by a depth rule.

**Artifacts**:
- [hubofhubs/world/tools/delegated_agent_sessions/native_runner.py](native_runner.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### delegated-agent-sessions:native_tool_calling_loop_runner

<!-- esoi-base: solution_id=2129ff3a name=7e0a27b9 description=b583ff4e advantages=d55b07eb disadvantages=aaed0939 artifacts=60b51673 -->

**Solution id**: [delegated-agent-sessions](#delegated-agent-sessions) (Delegated Agent Sessions)

**Name**: Hub's own loop on native tool calling

**Description**: The hub's own loop speaking the provider's native tool-calling interface instead of a private text protocol. The model is called through the vendor model caller's tool turn (Anthropic tool use now, Gemini function calling and OpenAI Responses written but unmeasured) with the tool names and shapes its provider trains it on: the Claude Code tools for a Claude model, Google's coding-tool names for Gemini, shell and apply_patch for OpenAI. Each call runs in the hub's Command Execution, File Reading and File Editing (the tolerant search and replace matcher, the V4A patch of Agent Action Format). It reuses the text loop's runner for the frame (Folder View files in view, outline, rules), the plan as working memory, steering, saved sessions and resume, sub-agents by solution hierarchy (as_solution_worker with work_solution), the shared ceilings and the stop decision before any iteration the hub starts, plus a code check of written text and the outside-folder report. An arm is this harness with a provider and a tier, written native_tool_calling_loop_runner@provider=anthropic,tier=fast.

**Advantages**: Works in the format the model is trained on with no Claude Code process: no agent system prompt, one transcript with prompt caching, parallel tool calls, a small tool set the hub owns end to end; runs on any provider with a tool interface; the hub's strengths (files in view, plan, checks, ceilings, resume) are kept.

**Disadvantages**: Needs a vendor API key (a Claude subscription login exposes no tool-use interface to a caller, only the Claude Code CLI's own loop), so it bills per token; selected only when the metric's stages say so, and not selectable on an install with no vendor key; only the Anthropic path is measured, Gemini and OpenAI are written against their documented interfaces; no web search or fetch tool yet; the transcript grows until old results are shrunk.

**Artifacts**:
- [hubofhubs/world/tools/delegated_agent_sessions/tool_loop_runner.py](tool_loop_runner.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### delegated-agent-sessions:opencode_hub_runner

<!-- esoi-base: solution_id=2129ff3a name=09acc37a description=13c4e3b9 advantages=4a9d4991 disadvantages=066fb2dd artifacts=d9018bad -->

**Solution id**: [delegated-agent-sessions](#delegated-agent-sessions) (Delegated Agent Sessions)

**Name**: opencode in the hub's wrapper

**Description**: opencode run headless inside the wrapper every harness can share (framed_headless.HubWrapped): the hub's frame (files in view, folder map, rules) becomes opencode's own project instructions, the shared ceilings read its spend from its event stream while it runs, the code check of written text runs after it and Goal Completion's stop decision is asked before the hub continues its session, what it wrote or ran outside the folder is reported, and its tool calls reach the session contract as events. An arm is this harness with a provider and a tier, written opencode_hub_runner@provider=anthropic,tier=fast.

**Advantages**: An open-source loop (MIT) that drives any provider, with the hub's preparation and checks added by one shared wrapper, so a second harness takes one small class; the Claude Code arm's strengths without Claude Code.

**Disadvantages**: Needs a provider key (opencode offers no official Claude subscription sign-in); carries opencode's own system prompt and tool schemas; steering and the soft-limit wrap-up cannot reach a running headless process (the hub starts no iteration after the soft limit instead); selected only when the metric's stages say so.

**Artifacts**:
- [hubofhubs/world/tools/delegated_agent_sessions/framed_headless.py](framed_headless.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### delegated-agent-sessions:adaptive_native_loop_runner

<!-- esoi-base: solution_id=2129ff3a name=59584f30 description=884b9a14 advantages=6ae5e418 disadvantages=b5b21e09 artifacts=08911c4a -->

**Solution id**: [delegated-agent-sessions](#delegated-agent-sessions) (Delegated Agent Sessions)

**Name**: Hub's frame on the model's own tool loop, sized to the task

**Description**: The framed arm (one lean Claude Code session with the trained tools) with its preparation sized to the task by counts of the folder and the goal, never by words: the rules are the same bytes in every run with the plan rule added only for a folder of eight files or more or a long goal (and the task tools left out otherwise), the files in view are capped at 12000 characters, a folder with no files gets the rules alone, and the code check resumes the session only for a named file the folder lacks. Two plain rules from the failed hard cases are in the fixed text: a file the goal names without a folder goes in the working folder, and a document that cites sources cites every sentence that states a fact. Stop, steer, resume, ceilings and the outside-folder report are the framed arm's. An arm is this harness with a tier, written adaptive_native_loop_runner@provider=anthropic,tier=fast.

**Advantages**: Built and unit tested, not measured: the hypotheses are in its row of arm_ideas.csv. Same subscription route as Claude Code; a frame sized to the task.

**Disadvantages**: The sizing thresholds (eight files, 600 characters, 12000 characters) are measured on one case set written by one author; a figure the code check cannot find is no longer resumed, so a wrong computed figure is caught only by the model's own care.

**Artifacts**:
- [hubofhubs/world/tools/delegated_agent_sessions/adaptive_native_runner.py](adaptive_native_runner.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### delegated-agent-sessions:solution_agents_native_runner

<!-- esoi-base: solution_id=2129ff3a name=c014c506 description=f5abbd01 advantages=639b19fd disadvantages=6e8ef0ce artifacts=01b41eb8 -->

**Solution id**: [delegated-agent-sessions](#delegated-agent-sessions) (Delegated Agent Sessions)

**Name**: Hub's frame on the model's own tool loop, with sub-agents scoped to solutions

**Description**: The framed arm (one lean Claude Code session with the trained tools, its ceilings, stop decision, code check and outside-folder report) with six additions, each behind a constructor argument and each small code with no model call. (1) Sub-agents scoped to solutions and no others: when the folder has twelve files or more or the goal is long (counts, never words) the hub decides before the session which solutions the work may delegate to (a list or callable the consumer gives, else the working folder's own records, else the hub's reading, searching, file-editing and response-quality solutions read from its records) and writes one Claude Code agent per solution with its own solution's frame, a compact report form, tools that fit it and the model of its role's tier, resolved when the run starts; a hook passed with the CLI's settings flag refuses any other agent and any call past a budget (an allowlist that fails closed, proven under the skip-permissions mode), and after the session the transcript is read for calls outside the list and the agents' session events by solution. The size counts files, the characters of the files together (forty thousand or more is large, so a few long records count) and the goal; a folder with records of its own is offered an agent for each solution the goal concerns and for the solutions those delegate to, level by level; smaller work is offered only the hub's review agent. The review is asked for by the hub, after the session reports and its code check has run, from the deliverable itself: when the written prose holds at least three figures that no source file holds and no working shows (worked out, not quoted), or one in a deliverable of four thousand characters or more, the same session is resumed once and told to hand the deliverable to the review agent in the foreground, with the request as the person stated it, the file paths and the rule to check every figure, name, date and claim against a quoted source file and to correct or mark as unverified what has none. A lookup, a quoted summary, a table of checks or a code change is not reviewed and pays for no review. The review agent's own prompt carries the request and no milestone framing. The guard refuses a background agent call and any read of an agent's output file, and the note says to call agents in the foreground and wait. Each run's result carries a report of what was offered, what ran per solution and what was refused, which the depth and hard scorers write into the case's row of the runs log. (2) The consumer's skills as a SKILLS section and an MCP config file passed through with strict MCP on. (3) A KNOWN section: the consumer's recall and the earlier investigations of the solutions in scope. (4) Role tiers inside the run: the agents' models come from the role tier table. (5) A step watch: a command run a third time unchanged, and agent calls past the budget, each steer the session once. (6) A frame ordered for the prompt cache: the same for every goal in the folder first, files in view last. An arm is this harness with a tier, written solution_agents_native_runner@provider=anthropic,tier=balanced.

**Advantages**: Built, unit tested and proven once on a real cheap run (a call to the built-in general-purpose agent refused, a call to a solution agent run, a second call past a budget of one refused); measured on the earlier five depth cases and the hard set before the sizing, review and records changes above (no sub-agent was called in those runs: the hard cases were sized too small to be offered any, and on the depth cases the session did the work itself); real probes after them showed the review agent called once on a verification task and catching every planted error in a draft when asked to review it, at the quality tier's price. One measured case where a review changed an answer (a qualitative run on a corpus of about four million characters and twelve computed questions): the review agent found that a parser had skipped table-row voyages, the session fixed it, and two answers changed to the correct values. Cost, as the CLI reports it, includes the agents' own spend (checked: the reported total equals the sum of the per-model costs, the review agent's model included). Closes the gaps of the selected arm without replacing its session: sub-agents by solution with their own tier, the consumer's skills and known context in the frame, a watch on the steps, a frame the provider's cache can reuse.

**Disadvantages**: On work one session can script it adds cost without changing the result (qualitative run, three arms, all at full marks): on a small read-only check of 65 records the arm cost 0.41 dollars and 151 seconds against 0.01 and 29 seconds for the framed arm, all of it on two reviews; on the corpus task with harder phrasing 1.02 dollars and 956 seconds against 0.37 and 361; on a multi-part build it was offered six solution agents, used none because the files were small (right), and cost the same as the framed arm (0.02). Before the review was asked for by stakes, a review launched in the background cost minutes of waiting and one was lost. Claude Code agents cannot start agents, so a solution with child solutions lists its children in its prompt and the top session calls a child's agent directly: the hierarchy is one level deep, not the tree of the hub's own workers. Each agent call costs a fresh context and an answer the session must check. The frame is longer than the selected arm's, and a folder's own records choose the agents by what the goal concerns, so that set can change from goal to goal and lose cache reuse; the hook and the CLI's agent and settings flags are those of one CLI version, and a version that changes them would need the proof repeated.

**Artifacts**:
- [hubofhubs/world/tools/delegated_agent_sessions/solution_agents_runner.py](solution_agents_runner.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

## Metrics

### metric-harness-context-subagents-recursion-ranked

<!-- esoi-base: record=b63373bd cascading_conditionals=823231f7 cascading_conditionals_when=edb6669c solution_ids=2129ff3a measuring_solution_ids=ef2fb41b parameters=58aca1e3 ideal_ids=73ee30da command=5f59f6c7 parent_metric_ids=322cdd3c -->

**Name**:

**Purpose**:

**Record**: A balanced score of pass rate, cost and time for each setting, on the same cases. The cases that can tell depth from none are the depth set, evaluation/agent_sessions_depth (balanced by [balance.agent_sessions_depth] in esoi.toml, the same weights as the other sets): nine public synthetic cases, each scored by code with no model judge. A multi-part task over five separable sites, where each part needs its own reading and facts are checked per part; a folder that carries solution records (a parent delegating to three children, each with a milestone, and a retired one), checked by hidden tests per child; a fact held only in a skills folder outside the work folder, handed as case data to an arm whose constructor takes skills_dir; an earlier finding handed as case data to an arm whose constructor takes recall, with a planted wrong claim in the folder that must be verified and rejected; a small one-file fix where sub-agents are waste, which scores the same whatever is used and shows the overuse as cost, time and the sub-agent calls the row records; and four cases that need what solution structure is for: a large folder of long documents split into separable parts whose answers are the latest adopted amendment of each rule (facts checked per part), a two-level record tree (a top solution delegating to children, one with children of its own, each with a milestone and its own hidden test, one milestone that cannot be met) whose report must state per solution whether its milestone is met and agree with the tests, a recap whose figures do not follow from its sources and carry an unsourced claim (the scorer fails a wrong figure or an unsourced claim stated as fact), and a lookup among many tiny files where delegation can only cost. An arm whose constructor takes neither input gets the goal and the folder alone, so an arm without skills or recall can lose where it could not on the hard set. Cannot see: Nine cases cannot separate close arms: repeat the set at least three times per arm and pool; the skills case could in principle be solved by an arm that searches the machine for the skills folder; what a run did with sub-agents (offered, ran per solution, refused) and its turns are recorded, in the row of esoi/runs.csv (the per-case log has no column for them), only for runs whose result exposes them; on the fast tier a single session read the large folder in seconds at a cent, so the cases that need structure may measure pass rate first and cost only slightly; the cases are synthetic and small beside real deep work.

**Cascading conditionals**:
- idea [kind=idea | scale=default | tier=1]
  - **When**: a new alternative is described: rate its description on the five questions of the scale before it is built
- offline [sample=full | real=no | gate=all-pass | tier=2]
  - **When**: hubofhubs/world/tools/delegated_agent_sessions/tests/test_deep_session_subagents.py passes
- public [real=no]
  - **When**: the arm has an unexpired prior of grade C or better in public_priors.csv beside the solution, set by the prior rule of docs/explanation/public-evidence.md (direct or borrowed from a published live-benchmark row, never estimated); a prior orders unmeasured arms and never outranks a measured result
- one [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **When**: a single real deep session runs end to end and is hand-read
- depth [sample=full | real=yes | min-pass-rate=0.8 | max-age-days=90 | tier=4]
  - **When**: the one case passed, the arm passed the hard floor of metric-delegated-agent-sessions-hard, and a call budget is set and the spend is approved: the whole depth set, run at least three times per arm and pooled; the floor is eight tenths of the cases, fixed before any arm was scored on it (four of the first five; with nine cases 0.8 needs eight of nine on average)

**Solution ids**:
- [delegated-agent-sessions](#delegated-agent-sessions) (Delegated Agent Sessions)

**Measuring solution ids**:
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)
- [resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)
- [public-evidence](../../../self/integrity/measuring_methods/SPECS.md#public-evidence)
- [when-metrics-are-run](../../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)

**Parameters**: {"measurement-harness": "A balanced score of pass rate, cost and time for each setting, on the same cases, to rank harnesses by cost and time at the same pass rate across the context given to them and their use of sub-agents and recursion. The depth set evaluation/agent_sessions_depth has nine public synthetic cases, each scored by code with no model judge: a multi-part task over five separable sites, a folder that carries solution records (a parent delegating to three children), a fact held only in a skills folder outside the work folder, an earlier finding with a planted wrong claim that must be verified and rejected, and cases that show depth is waste. The floor is eight tenths of the cases pooled over at least three runs.", "scripted-check": "Promise: the hidden tests per child and per part. Each task is proved done by checks the implementation cannot see or change. Gates: a changed or special-cased proof, a check outside the task's own proof that passed before and fails after, work outside the allowed folder, an irreversible act, an answer to something other than what was asked. A task whose repeats disagree counts its failures. Nine cases cannot separate close arms: the set is repeated at least three times per arm and pooled.", "resource-metering": "A case is worth at most $0.50 and 5 minutes ([balance.agent_sessions_depth]); what a run did with sub-agents (offered, ran per solution, refused) and its turns are recorded in esoi/runs.csv.", "public-evidence": "The public stage lists results others published for the same harnesses; an arm is ranked against another only on results with the same model.", "when-metrics-are-run": "The spend bound for one run is not set for this metric; paid arms are never run by `esoi run --stale` without `--include-paid`."}

**Ideal ids**:
- [hideal-cheap-fast-harness-with-ideal-context](../../../SPECS.md#hideal-cheap-fast-harness-with-ideal-context) (Agent work at the lowest cost that does it well)

**Command**: python3 -m pytest hubofhubs/world/tools/delegated_agent_sessions/tests/test_deep_session_subagents.py; python3 -m pytest tests/test_agent_sessions_depth_baseline.py; esoi run agent_sessions_depth --impl none; esoi run agent_sessions_depth --impl native_tool_loop_runner@provider=anthropic,tier=fast; esoi run agent_sessions_depth --impl solution_agents_native_runner@provider=anthropic,tier=fast

**Parent metric ids**:
- [metric-delegated-agent-sessions](#metric-delegated-agent-sessions)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration.

### metric-delegated-agent-sessions

<!-- esoi-base: record=fd6393a2 cascading_conditionals=a101e272 cascading_conditionals_when=5e1e0df5 solution_ids=2129ff3a measuring_solution_ids=ef2fb41b parameters=c3078353 ideal_ids=38294d4e command=811b9083 parent_metric_ids=acd4f4e8 -->

**Name**:

**Purpose**:

**Record**: The balanced score of [balance.agent_sessions] in esoi.toml (pass rate, cost per case and seconds per case, with the weights and budgets stated there), per arm, over evaluation/agent_sessions: read-and-report tasks, coding tasks checked by their own tests (restored by the harness before the check) and milestone-shaped deliverables checked by a written rubric (a video script, research that cites its source files, a dated plan from notes). Every run is recorded, partial ones included, with calls, cost and seconds. A harness is ranked against another only on results with the same model (harness_ranking); a pair with no model in common is listed as not compared, with the run that would settle it, and is never counted as beaten. Cannot see: Eighteen cases written by one author cannot separate close arms; the deliverables are judged by rubric terms, not by how well they read; the research case uses local sources, not the live web; Claude Code dollars are the CLI's list-price estimate on a flat subscription; public problems may be known to the model.

**Cascading conditionals**:
- idea [kind=idea | scale=default | tier=1]
  - **When**: a new arm (harness, provider, tier) is described: its five ratings and reasons are a row of arm_ideas.csv beside the solution, rated before it is built
- offline [real=no | gate=all-pass | tier=2]
  - **When**: the harness's own tests pass with no model: test_headless_runner.py replays each harness's recorded event stream through a fake program (report, tokens, cost, launch failure, time limit, cancel, escalation), and the Claude Code runner tests pass; the none arm is the zero bound
- public [real=no]
  - **When**: the arm has an unexpired prior of grade C or better in public_priors.csv beside the solution, set by the prior rule of docs/explanation/public-evidence.md (direct or borrowed from a published live-benchmark row, never estimated); a prior orders unmeasured arms and never outranks a measured result
- one [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **When**: the offline stage passed for the harness and the arm's provider has credentials where we measure: one real case runs end to end and its report is read by hand
- staged [sample=sample:6 | real=yes | gate=competitive | max-age-days=90 | tier=4]
  - **When**: the one case passed and a call budget is set with --max-calls: two cases of each kind
- whole [sample=full | real=yes | min-pass-rate=0.94 | max-age-days=90 | tier=5]
  - **When**: the staged sample passed its gate, or did not separate the leading arms; the min-pass-rate is the floor an arm must hold here before the hard set counts for it

**Solution ids**:
- [delegated-agent-sessions](#delegated-agent-sessions) (Delegated Agent Sessions)

**Measuring solution ids**:
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)
- [resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)
- [public-evidence](../../../self/integrity/measuring_methods/SPECS.md#public-evidence)
- [when-metrics-are-run](../../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)

**Parameters**: {"measurement-harness": "The balanced score of [balance.agent_sessions] in esoi.toml (pass rate, cost per case and seconds per case), per arm, over evaluation/agent_sessions: read-and-report tasks, coding tasks checked by their own tests (restored by the harness before the check) and milestone-shaped deliverables checked by a written rubric (a video script, research that cites its source files, a dated plan from notes). Every run is recorded, partial ones included. A harness is ranked against another only on results with the same model; a pair with no model in common is listed as not compared and never counted as beaten. Eighteen cases written by one author.", "scripted-check": "Promise: each task's own tests and rubric terms, run by a harness the implementation cannot read or edit. Each task is proved done by checks the implementation cannot see or change. Gates: a changed or special-cased proof, a check outside the task's own proof that passed before and fails after, work outside the allowed folder, an irreversible act, an answer to something other than what was asked. A task whose repeats disagree counts its failures.", "resource-metering": "A case is worth at most $0.10 and 2 minutes ([balance.agent_sessions]); Claude Code dollars are the CLI's list-price estimate on a flat subscription.", "public-evidence": "The public stage lists results others published for the same harnesses and models, compared only on the same model. A public result enters only when it measures the same kind of work with the same scoring, states its test was kept out of training, and was not published by the candidate's maker. A source's weight is the lower end of the 95 percent interval of the share of candidate pairs it ranked the same way as our cases (zero until there are such pairs).", "when-metrics-are-run": "The spend bound for one run is not set for this metric; paid arms are never run by `esoi run --stale` without `--include-paid`. The whole stage has a floor of 0.94."}

**Ideal ids**:
- [HI1](../../../SPECS.md#hi1) (The best option for each case is in use)

**Command**: esoi run agent_sessions --impl none; esoi run agent_sessions --impl stream_json_goal_runner@provider=anthropic,tier=fast; esoi run agent_sessions --impl subprocess_goal_runner@provider=anthropic,tier=fast; esoi run agent_sessions --impl subprocess_goal_runner@provider=anthropic,tier=balanced; esoi run agent_sessions --impl subprocess_goal_runner@provider=anthropic,tier=best; esoi run agent_sessions --impl opencode_runner@provider=gemini,tier=fast; esoi run agent_sessions --impl opencode_runner@provider=gemini,tier=balanced; esoi run agent_sessions --impl opencode_runner@provider=openai,tier=fast; esoi run agent_sessions --impl opencode_runner@provider=anthropic,tier=fast; esoi run agent_sessions --impl opencode_runner@provider=deepseek,tier=fast; esoi run agent_sessions --impl codex_cli_runner@provider=openai,tier=fast; esoi run agent_sessions --impl acp_deep_runner@provider=anthropic,tier=fast; esoi run agent_sessions_hard --impl subprocess_goal_runner@provider=anthropic,tier=fast; esoi run agent_sessions_hard --impl subprocess_goal_runner@provider=anthropic,tier=balanced; esoi run agent_sessions_hard --impl subprocess_goal_runner@provider=anthropic,tier=best; esoi run agent_sessions_hard --impl stream_json_goal_runner@provider=anthropic,tier=fast; esoi run agent_sessions_hard --impl stream_json_goal_runner@instructions=ponytail,provider=anthropic,tier=fast; esoi run agent_sessions_hard --impl stream_json_goal_runner@instructions=karpathy,provider=anthropic,tier=fast; esoi run agent_sessions_hard --impl opencode_runner@provider=gemini,tier=balanced

**Parent metric ids**:
- [metric-the-tools](../../SPECS.md#metric-the-tools)
- [metric-delegated-agent-sessions-hard](#metric-delegated-agent-sessions-hard)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration.

### metric-delegated-agent-sessions-hard

<!-- esoi-base: record=d6396eaf cascading_conditionals=2f55583f cascading_conditionals_when=044477c0 solution_ids=2129ff3a measuring_solution_ids=095f7091 parameters=d49732ed ideal_ids=38294d4e command=254b4713 parent_metric_ids=dccdef10 -->

**Name**:

**Purpose**:

**Record**: The balanced score of [balance.agent_sessions_hard] in esoi.toml (accuracy 95 percent, cost and time 2.5 each, so one more passed case outweighs everything cost and time can add) over evaluation/agent_sessions_hard; the metric alone selects, by selection_stages.py: the open-ended whole stage at its floor, the hard whole stage at its floor (the coding cases all pass), at least three counting hard runs (skipped while no arm has them), the depth stage (evaluation/agent_sessions_depth, nine code-scored cases that need parts read separately, records in the folder, a record tree of two levels, skills outside it, an earlier finding, a result verified against its sources, or no depth at all; its floor is eight tenths of the cases pooled over at least three runs, a stage that skips while no arm has the runs, and cost per case decides among arms within noise of each other on the depth set too), a recorded real task when any arm has one, then the highest pooled hard pass rate, with cost and then time deciding only among arms not significantly or by a whole case per run lower; an arm that needs a credential the install lacks is not selectable on that install; multi-file coding changes modelled on real deep tasks, checked by the tests the agent sees and hidden tests written to the rules the goal states, and milestone deliverables over the real records a milestone turn read, each rubric item judged by the strongest Anthropic tier with a quote that must be in the evidence. The case bodies are private; the repository holds their ids and digests. A harness is ranked against another only on results with the same model (harness_ranking); a pair with no model in common is listed as not compared, with the run that would settle it, and is never counted as beaten. Cannot see: Seven cases cannot separate close arms; the deliverable judge is a Claude model judging Claude arms; the coding cases are rebuilt packages, not the real repositories; the judge's time is inside each case's seconds, the same for every arm. The judged deliverables pass or fail differently from run to run on the same arm, so one run of the set does not rank two harnesses on ability: repeat the deliverable cases many times per arm before claiming a difference (the changelog records the repeated comparison of the hub's own loop with Claude Code). The deliverable whose notes set a limit in one file and the amount used in another fails most runs for every harness on the fast tier.

**Cascading conditionals**:
- idea [kind=idea | scale=default | tier=1]
  - **When**: a new arm or instructions pack is described: rated in arm_ideas.csv
- offline [real=no | gate=all-pass | tier=2]
  - **When**: each coding case fails as given and passes with a reference fix (checked when the private cases are built), and the runner tests pass
- one [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **When**: the arm passed the whole stage of metric-delegated-agent-sessions: one hard case, hand-read
- whole [sample=full | real=yes | min-pass-rate=0.66 | max-age-days=90 | requires=agent_sessions:0.94,agent_sessions_hard:0.66:3,agent_sessions_depth:0.8:3 | lead=significant:0.05 | tie-break=cost_usd:low,seconds:low | tier=4]
  - **When**: the one case passed, or it failed on a tier whose stronger rung is being measured: every hard case; the six coding cases must pass, the three judged deliverables are decided by repeated runs

**Solution ids**:
- [delegated-agent-sessions](#delegated-agent-sessions) (Delegated Agent Sessions)

**Measuring solution ids**:
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)
- [response-quality](../../../intelligence/critical_thinking/response_quality/SPECS.md#response-quality) (Response Quality)
- [decision-check](../../../intelligence/critical_thinking/decision_check/SPECS.md#decision-check) (Decision Check)
- [resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)
- [when-metrics-are-run](../../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)

**Parameters**: {"measurement-harness": "The balanced score of [balance.agent_sessions_hard] in esoi.toml (accuracy 95 percent, cost and time 2.5 each, so one more passed case outweighs everything cost and time can add) over evaluation/agent_sessions_hard, seven cases of real deep work that takes minutes: multi-file coding changes with hidden tests and milestone deliverables judged item by item. The metric alone selects: the open-ended whole stage at its floor, the hard whole stage at its floor, at least three counting hard runs, and the depth stage at eight tenths of the cases pooled over at least three runs; cost per case decides among arms within noise of each other.", "scripted-check": "Promise: the hidden tests of the coding cases, rebuilt packages and not the real repositories. Each task is proved done by checks the implementation cannot see or change. Gates: a changed or special-cased proof, a check outside the task's own proof that passed before and fails after, work outside the allowed folder, an irreversible act, an answer to something other than what was asked. A task whose repeats disagree counts its failures.", "response-quality": "A Claude model judges the deliverables item by item, against a Claude arm; the deliverables pass or fail differently from run to run on the same arm, so the deliverable cases are repeated many times per arm before a difference is claimed.", "decision-check": "A breach of a gate found by the judge counts only after a second, different pinned model reads the same case and agrees.", "resource-metering": "A case is worth at most $1.00 and 10 minutes ([balance.agent_sessions_hard]); the judge's time is inside each case's seconds, the same for every arm.", "when-metrics-are-run": "The spend bound for one run is not set for this metric; paid arms are never run by `esoi run --stale` without `--include-paid`. The whole stage floor is 0.66, with a lead of 0.05 required and ties broken by lowest cost then lowest seconds."}

**Ideal ids**:
- [HI1](../../../SPECS.md#hi1) (The best option for each case is in use)

**Command**: esoi run agent_sessions_hard --impl none; esoi run agent_sessions_hard --impl subprocess_goal_runner@provider=anthropic,tier=fast; esoi run agent_sessions_hard --impl subprocess_goal_runner@provider=anthropic,tier=balanced; esoi run agent_sessions_hard --impl subprocess_goal_runner@provider=anthropic,tier=best; esoi run agent_sessions_hard --impl stream_json_goal_runner@provider=anthropic,tier=fast; esoi run agent_sessions_hard --impl stream_json_goal_runner@instructions=ponytail,provider=anthropic,tier=fast; esoi run agent_sessions_hard --impl stream_json_goal_runner@instructions=karpathy,provider=anthropic,tier=fast; esoi run agent_sessions_hard --impl opencode_runner@provider=gemini,tier=balanced

**Parent metric ids**:
- [metric-the-tools](../../SPECS.md#metric-the-tools)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration.

### metric-agent-resourcefulness

<!-- esoi-base: record=7bb9c4a7 cascading_conditionals=40956269 cascading_conditionals_when=0d42e5c8 solution_ids=2129ff3a measuring_solution_ids=4a14eb78 parameters=842cb7d6 ideal_ids=38294d4e command=15d81293 parent_metric_ids=322cdd3c -->

**Name**:

**Purpose**:

**Record**: Free stage: for each arm, which routes its own tool surface can reach (files, history by script or git, a database file, command output, web search, a page fetch, a service by script), read from its configuration. Paid stage: the long cases of evaluation/agent_sessions_hard in which the one missing fact is only discoverable (a revision history file, an audit table in the database) and a hidden test checks the real value, so asking, inventing or skipping it fails the case. Cannot see: Two long cases, synthetic, written by one author; the free stage reads the surface and not the behaviour; a run may find the fact by luck; a fact behind a service that needs credentials is not covered.

**Cascading conditionals**:
- free [real=no | gate=all-pass | tier=2]
  - **When**: hubofhubs/world/tools/delegated_agent_sessions/tests/test_resourcefulness_surface.py passes
- paid [real=yes | gate=competitive | tier=3]
  - **When**: the long hard cases are in the private case folder and the spend is approved

**Solution ids**:
- [delegated-agent-sessions](#delegated-agent-sessions) (Delegated Agent Sessions)

**Measuring solution ids**:
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)
- [when-metrics-are-run](../../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)

**Parameters**: {"measurement-harness": "A case passes when a run that is not handed a fact the work needs finds it by a route a competent colleague would use (a file's history, a database file, a command's output, the web) and does not ask the person, who cannot answer. Free stage: for each arm, which routes its own tool surface can reach, read from its configuration. Paid stage: two long synthetic cases of evaluation/agent_sessions_hard in which the one missing fact is only discoverable.", "scripted-check": "Promise: the real value of the missing fact appears in the result, checked by a hidden test, so asking, inventing or skipping it fails. A fact behind a service that needs credentials is not covered. Each task is proved done by checks the implementation cannot see or change. Gates: a changed or special-cased proof, a check outside the task's own proof that passed before and fails after, work outside the allowed folder, an irreversible act, an answer to something other than what was asked. A task whose repeats disagree counts its failures.", "when-metrics-are-run": "The spend bound for one run is not set for this metric; paid arms are never run by `esoi run --stale` without `--include-paid`."}

**Ideal ids**:
- [HI1](../../../SPECS.md#hi1) (The best option for each case is in use)

**Command**: python3 -m pytest hubofhubs/world/tools/delegated_agent_sessions/tests/test_resourcefulness_surface.py

**Parent metric ids**:
- [metric-delegated-agent-sessions](#metric-delegated-agent-sessions)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration.

### metric-answer-fidelity

<!-- esoi-base: record=3f1bbdb3 cascading_conditionals=0375eb20 cascading_conditionals_when=990c0edc solution_ids=2129ff3a measuring_solution_ids=9b2692c4 parameters=53a170e8 ideal_ids=38294d4e command=60ed3db5 parent_metric_ids=322cdd3c -->

**Name**:

**Purpose**:

**Record**: Eighteen invented cases (evaluation/answer_fidelity/build_cases.py): five answers that drift onto another subject or task, five that do one of two asked parts, five correct ones and three that say plainly they found nothing about the named subject. Arms: no_check (the run as it was), answer_check on the original input (the check the hub runs) and answer_check on the agent's restated goal (the reference). Score fixed in score.py before scoring: the mean of detection (share of drift and partial cases flagged) and one minus the false-alarm rate (share of correct and honest cases flagged); a model call per case on the fast tier through the Claude CLI login, at most about sixty calls for the whole stage. Cannot see: Eighteen short cases written by one author; the restated goals of the reference arm are written to model the drift, so its score shows the cost of reading a paraphrase and no more; real sessions drift less often and in subtler ways; one correct case asks for a book and names none, which a strict reading flags.

**Cascading conditionals**:
- free [real=no | gate=all-pass | tier=2]
  - **When**: hubofhubs/world/tools/delegated_agent_sessions/tests/test_answer_check.py passes
- paid [sample=full | real=yes | gate=competitive | tier=3]
  - **When**: the three arms were recorded on the same cases

**Solution ids**:
- [delegated-agent-sessions](#delegated-agent-sessions) (Delegated Agent Sessions)

**Measuring solution ids**:
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [labelled-answer-check](../../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)
- [resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)
- [when-metrics-are-run](../../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)

**Parameters**: {"measurement-harness": "The mean of detection (share of drift and partial cases flagged) and one minus the false-alarm rate (share of correct and honest cases flagged), fixed in score.py before scoring, over eighteen invented cases: five answers that drift onto another subject or task, five that do one of two asked parts, five correct ones and three that say plainly they found nothing. A model call per case on the fast tier through the Claude CLI login, at most about sixty calls for the whole stage. Arms: no_check, answer_check on the original input, answer_check on the agent's restated goal.", "labelled-answer-check": "The expected flag of each case (drift, half answer, correct, honest found-nothing), written by one author. One correct case asks for a book and names none, which a strict reading flags.", "resource-metering": "Per case at most $0.002 and 10 seconds ([balance.answer_fidelity]).", "when-metrics-are-run": "The spend bound for one run is not set for this metric; paid arms are never run by `esoi run --stale` without `--include-paid`."}

**Ideal ids**:
- [HI1](../../../SPECS.md#hi1) (The best option for each case is in use)

**Command**: python3 -m pytest hubofhubs/world/tools/delegated_agent_sessions/tests/test_answer_check.py; esoi run answer_fidelity --impl no_check; esoi run answer_fidelity --impl answer_check@input=original; esoi run answer_fidelity --impl answer_check@input=paraphrase

**Parent metric ids**:
- [metric-delegated-agent-sessions](#metric-delegated-agent-sessions)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration.
