# Specifications of agent_action_format

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [The Tools](../SPECS.md#tools)

## Solutions

### execute-actions-in-the-models-format

<!-- esoi-base: name=c7d3c2ce approach=5c02c246 purpose=a3e90e41 description=80b5f17f out_of_scope=2ae6a3ed measures_of_success=334e103e milestones=ba0e25a1 knowledge=79ebdb53 tags=5a941c38 parameters=7f00fd3b inputs=084433ef outputs=e78118c7 effects=b5b5578b usage_notes=7301e905 application_question=db931c66 problem_ids=a306c817 ideal_ids=38294d4e metric_ids=930f202a implementations=b859dc40 interface_name=f82aca05 selected=09526e20 authoritative_metric_id=930f202a milestones_sentence=07d7b346 -->

> Chosen now: [Either Format](#execute-actions-in-the-models-formatany_format) (it is the one selected and the metric determines it best, 15 of 15 cases).

**Name:** Execute actions in the model's format

**Approach:** Read a reply as the format its model family emits, run each action inside the folder it was given, and return one outcome per action in the order they were written.

**Purpose:** Execute a model's actions in the format that model is trained on, so no call is spent on a protocol it must be taught.

**Description:** Turns what a model wrote as its actions into effects in a folder. The words of an action are a format, and a model does best in the format it was trained on: a provider's native tool calls, an edit format per model family, or a private text protocol. A harness that drives several model families reads each in its own format instead of choosing one by habit.

**Out of scope:** Choosing which model or which loop drives the work (Delegated Agent Sessions does that), running a command safely (Command Execution does that) and editing a single file by instruction (File Editing does that).

**Measures of success:** Every scripted reply, in every format, leaves the effect it states.

**Milestones:**
- scripted-reply-executed [metric=metric-agent-action-format@tier-3]
  - **Sentence:** Every scripted reply is executed with its intended effect in each format a model of a supported family emits (authoritative metric metric-agent-action-format).

**Knowledge:** Anthropic documents its bash and text editor tools as client tools whose schema is built into the model, and says models tend to perform better with formats that match their training data (2025-09-11). Aider's own benchmark moved GPT-4 Turbo from 20 to 61 percent by changing only the edit format. A real lane run of the hub loop failed four times in part because the model wrote function-call markup instead of the text protocol, which the parser then ignored. OpenAI apply_patch (V4A) and Gemini CLI tools are researched and not built (registry area agent_action_format).

**Tags:** [{"tag": "provider-trained-format", "risk_ids": ["R3", "R4"]}, {"tag": "shared-check-code", "risk_ids": ["R1", "R2"]}]

**Parameters:** environment (optional environment)

**Inputs:**
- model_reply (a model reply)
- working_folder (a working folder)

**Outputs:** action_outcomes (one outcome per action: its kind, whether it succeeded and its text)

**Effects:** folder_actions (runs the actions in the working folder; a path outside it is refused)

**Usage notes:** Call hubofhubs.run("execute-actions-in-the-models-format", {"reply": ..., "working_dir": ...}). A paid stage (tasks completed per arm on the same model) is the metric of Delegated Agent Sessions; the native loop of a provider's own agent executes its own calls and cannot be scripted offline.

**Application question:** What is the model's reply to carry out, and in what folder should it work?

**Problem ids:**
- [hprob-model-writes-in-a-format-it-is-not-trained-on](../SPECS.md#hprob-model-writes-in-a-format-it-is-not-trained-on) (A model is made to write its actions in a format it is not trained on)

**Ideal ids:**
- [HI1](../../../SPECS.md#hi1) (The best option for each case is in use)

**Metric ids:**
- [metric-agent-action-format](#metric-for-execute-actions-in-the-models-format)

**Implementations:**
- [text_protocol](#execute-actions-in-the-models-formattext_protocol) (Hub Text Protocol)
- [native_tool_calls](#execute-actions-in-the-models-formatnative_tool_calls) (Native Tool Calls)
- [any_format](#execute-actions-in-the-models-formatany_format) (Either Format)
- [apply_patch_v4a](#execute-actions-in-the-models-formatapply_patch_v4a) (OpenAI Apply_patch and Shell)

**Interface name:** ActionFormat

**Selected:** [any_format](#execute-actions-in-the-models-formatany_format) (Either Format)

**Authoritative metric id:** [metric-agent-action-format](#metric-for-execute-actions-in-the-models-format)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

## Implementations

### execute-actions-in-the-models-format:text_protocol

<!-- esoi-base: name=940377de description=333c49b7 advantages=d8c450ce disadvantages=1f7ceff4 artifacts=7b5ac8f1 solution_id=ddeae3da -->

**Name:** Hub Text Protocol

**Description:** Reads the hub loop's protocol (RUN, READ, CHECK, search and replace edit blocks) and the function-call markup a model writes when it forgets the protocol, including markup that wraps protocol lines.

**Advantages:** Works with any model that can follow a prompt; several actions in one reply; a fixed small prompt.

**Disadvantages:** Off distribution for a model trained on native tool calls: the prompt must teach it, and a model that drifts into its own markup needs lenient parsing; it does not read tool calls in JSON.

**Artifacts:**
- [hubofhubs/world/tools/agent_action_format/arms.py](arms.py)

**Solution id:** [execute-actions-in-the-models-format](#execute-actions-in-the-models-format) (Execute actions in the model's format)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### execute-actions-in-the-models-format:native_tool_calls

<!-- esoi-base: name=19c71f4a description=df5cecfe advantages=92f10bf6 disadvantages=ba19d86a artifacts=7b5ac8f1 solution_id=ddeae3da -->

**Name:** Native Tool Calls

**Description:** Reads tool calls in the shape of Claude Code's tools (Bash, Read, Write, Edit, Glob) as a JSON list and runs each in the folder, refusing an edit whose old text is not unique and a path outside the folder.

**Advantages:** The format a Claude model is trained on: its tool names and fields need no teaching.

**Disadvantages:** Reads only that shape; a reply in the text protocol gives no action; only the Claude Code names are mapped.

**Artifacts:**
- [hubofhubs/world/tools/agent_action_format/arms.py](arms.py)

**Solution id:** [execute-actions-in-the-models-format](#execute-actions-in-the-models-format) (Execute actions in the model's format)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### execute-actions-in-the-models-format:any_format

<!-- esoi-base: name=867d4695 description=d83e9c77 advantages=eab1cc5a disadvantages=a676e7bb artifacts=7b5ac8f1 solution_id=ddeae3da -->

**Name:** Either Format

**Description:** Takes native tool calls when the reply is a JSON list of them and the text protocol otherwise, so a harness that drives several model families reads each in the format it emits.

**Advantages:** One reader for every family the hub drives; no format chosen by habit.

**Disadvantages:** Two readers to keep in step with their providers' formats; a reply that is both is read as native.

**Artifacts:**
- [hubofhubs/world/tools/agent_action_format/arms.py](arms.py)

**Solution id:** [execute-actions-in-the-models-format](#execute-actions-in-the-models-format) (Execute actions in the model's format)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### execute-actions-in-the-models-format:apply_patch_v4a

<!-- esoi-base: name=28de176a description=86db7f28 advantages=0dff6813 disadvantages=bc80f297 artifacts=7b5ac8f1 solution_id=ddeae3da -->

**Name:** OpenAI Apply_patch and Shell

**Description:** Reads the tool calls of OpenAI's coding agents: apply_patch (an operation with a V4A diff: create_file, update_file or delete_file; hunks located by their context, exactly and then ignoring white space) and shell (the command as an argument list), as a JSON list of calls, and runs each in the folder.

**Advantages:** The documented format of the other large provider, so an OpenAI model is not taught a private protocol; also the executor of the apply_patch tool of the hub's native tool-calling loop.

**Disadvantages:** Reads only that shape. The page does not say the models were trained on the format; the V4A grammar is only partly specified on the page, so hunks without context are located by their removed lines alone; unmeasured against a live OpenAI model (no key here), only scripted cases.

**Artifacts:**
- [hubofhubs/world/tools/agent_action_format/arms.py](arms.py)

**Solution id:** [execute-actions-in-the-models-format](#execute-actions-in-the-models-format) (Execute actions in the model's format)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

## Metrics

### Metric for Execute actions in the model's format

<!-- esoi-base: purpose=e12696a3 limitations=13fd8892 cascading_conditionals=0f0629c6 formula=1f00d1f7 cascading_conditionals_when=d6ff3761 solution_ids=ddeae3da measuring_solution_ids=3fbb6d3b ideal_ids=38294d4e command=aadcb1f2 parent_metric_ids=dccdef10 -->

**Metric id:** metric-agent-action-format · **Measures:** [execute-actions-in-the-models-format](#execute-actions-in-the-models-format)

**Formula:** [(measurement-harness, 0.3333), (scripted-check, 0.3333), (resource-metering, 0.3333)]

> **Measured by:**
>
> - **measurement-harness** ([measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness))
> - **scripted-check** ([scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check))
> - **resource-metering** ([resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering))

**Purpose:** The share of fifteen replies, each run through the real reader over a real folder, (evaluation/agent_action_format/build_cases.py) whose effect holds, reported per format: the text protocol, function-call markup (a real defect), a fenced JSON action and native tool calls (Bash, Read, Write, Edit, Glob, several calls, an ambiguous edit, a path outside the folder). No model call: the replies are written from real failure shapes. Cannot see: The replies are written from real failure shapes, not sampled from a model; it measures the reader, not whether the model emits the format; a provider's own agent loop executes its own calls and cannot be scripted, so its share is the paid measure of Delegated Agent Sessions.

**Limitations:** Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:**
- free [sample=full | real=no | gate=competitive | tier=2]
  - **When:** hubofhubs/world/tools/agent_action_format/tests/test_agent_action_format.py passes
- paid [real=yes | tier=3]
  - **When:** tasks completed per arm on the same model are recorded in metric-delegated-agent-sessions and the format is the only difference between two arms

**Solution ids:**
- [execute-actions-in-the-models-format](#execute-actions-in-the-models-format) (Execute actions in the model's format)

**Measuring solution ids:**
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)
- [resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)

**Ideal ids:**
- [HI1](../../../SPECS.md#hi1) (The best option for each case is in use)

**Command:** esoi run agent_action_format --impl text_protocol; esoi run agent_action_format --impl native_tool_calls; esoi run agent_action_format --impl any_format

**Parent metric ids:**
- [metric-the-tools](../../SPECS.md#metric-for-use-the-best-tool-of-each-category-the-tools)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters.
