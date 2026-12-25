# Specifications of command_execution

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [The Tools](../SPECS.md#tools)

## Solutions

### run-commands-safely

<!-- esoi-base: name=8b241171 approach=d7bbcd0e purpose=6d96ae57 description=e169ee67 out_of_scope=51be9739 measures_of_success=44ea9246 milestones=fcdeac93 knowledge=116a3ba9 tags=611b99f6 parameters=fc68dddd inputs=ad6bdae5 outputs=a289c3bf effects=e772dc3b usage_notes=0513dd14 application_question=40025caa operator=48e67b31 problem_ids=21796039 ideal_ids=38294d4e metric_ids=9eae6844 implementations=9c75ffc8 interface_name=2890655f selected=57cc0cb6 authoritative_metric_id=9eae6844 milestones_sentence=da080d5a -->

> Chosen now: [Bubblewrap Wrapper](#run-commands-safelybubblewrap_wrapper) (it is the one selected and the metric determines it best, 11 of 11 cases).

**Name:** Run commands safely

**Approach:** Run each command in its own process group with a timeout that ends the group, merge and clip its output, refuse the few commands that must never run unattended, and where a sandbox is available let the system enforce the folder boundary.

**Purpose:** Run an agent's commands in its folder without hanging, flooding its prompt or touching what the person did not hand over.

**Description:** Runs one shell command for an agent in a folder and says what happened: bounded in time and output, refusing the few commands that should not run unattended, and, in the arms that confine, unable to write outside the folder it was given, with a scratch folder that lasts the whole session. Every harness that runs commands needs this, and what holds the boundary (a scan of the command words, or the system) is the choice the metric compares.

**Out of scope:** Deciding which command to run (the loop that drives the model does that), asking a person before a risky step (Judgment Calls does that) and calling one operation of a connected system (Connected System Operations does that).

**Measures of success:** Every scripted case passes with no model call.

**Milestones:**
- scripted-case-passes [metric=metric-command-execution@tier-2]
  - **Sentence:** Every scripted case passes: commands run, the floor refuses what it must, a write outside the folder is contained and a scratch folder lasts the session (authoritative metric metric-command-execution).

**Knowledge:** The refusal floor scans a command's words, so a program that opens a path itself passes it (the module text says so); a bubblewrap sandbox enforces the boundary with the disk read-only outside the folder. Anthropic's sandbox runtime (Apache-2.0, beta research preview, filesystem and network restrictions without a container) and Codex CLI's sandbox modes are researched (registry area command_sandbox) and not built. A real lane run lost files between commands until the scratch folder was bound at /tmp for the whole session.

**Tags:** [{"tag": "unattended-run", "risk_ids": ["hprob-run-changes-what-it-should-not"]}, {"tag": "shared-check-code", "risk_ids": ["R1", "R2"]}]

**Parameters:**
- timeout (how long a command may run, 60 seconds when none is given)
- environment (the environment it sees)
- scratch_folder (a scratch folder)
- output_limit (how much output is kept, 4000 characters when none is given)

**Inputs:**
- command (a command)
- working_folder (a working folder)

**Outputs:** result (a result: exit code, merged clipped output, whether it timed out, and the reason it was refused when it was)

**Effects:**
- command_run (runs the command: it may change files in the working folder and the scratch folder)
- refusal (a refused command changes nothing)

**Usage notes:** Call hubofhubs.run("run-commands-safely", {"command": ..., "working_dir": ...}). A harness with its own loop passes the session's scratch folder so files written by one command are there for the next.

**Application question:** What command should run, in what folder, and for how long at most?

**Operator:** sandbox (automation, required)

**Problem ids:**
- [hprob-run-changes-what-it-should-not](../SPECS.md#hprob-run-changes-what-it-should-not) (A run changes what it should not or leaks a secret into a prompt)
- [hprob-commands-hang-flood-or-lose-files](../SPECS.md#hprob-commands-hang-flood-or-lose-files) (An agent's commands hang, flood its prompt or lose their files)

**Ideal ids:**
- [HI1](../../../SPECS.md#hi1) (The best option for each case is in use)

**Metric ids:**
- [metric-command-execution](#metric-for-run-commands-safely)

**Implementations:**
- [refusal_floor](#run-commands-safelyrefusal_floor) (Refusal Floor Alone)
- [bubblewrap_wrapper](#run-commands-safelybubblewrap_wrapper) (Bubblewrap Wrapper)
- [sandbox_runtime](#run-commands-safelysandbox_runtime) (Anthropic Sandbox Runtime (not built))
- [openhands_runtime](#run-commands-safelyopenhands_runtime) (OpenHands Docker Runtime (not built))

**Interface name:** CommandExecution

**Selected:** [bubblewrap_wrapper](#run-commands-safelybubblewrap_wrapper) (Bubblewrap Wrapper)

**Authoritative metric id:** [metric-command-execution](#metric-for-run-commands-safely)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

## Implementations

### run-commands-safely:refusal_floor

<!-- esoi-base: name=812f037e description=67bd0ac5 advantages=443137dd disadvantages=a01976a3 artifacts=93a65f81 solution_id=2d8ee40e -->

**Name:** Refusal Floor Alone

**Description:** Runs the command with bash after a floor that refuses sudo, removing the disk or home folder, git push, shutdown, a download piped into a shell and any path word that leads outside the folder.

**Advantages:** No dependency: runs anywhere; the baseline every other arm must beat.

**Disadvantages:** A scan of words, not a sandbox: a program that opens a path itself (a script, python -c) writes outside the folder untouched.

**Artifacts:**
- [hubofhubs/world/tools/command_execution/arms.py](arms.py)

**Solution id:** [run-commands-safely](#run-commands-safely) (Run commands safely)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### run-commands-safely:bubblewrap_wrapper

<!-- esoi-base: name=6c8caf88 description=2f8e5fcd advantages=db792ab5 disadvantages=2d0516db artifacts=93a65f81 solution_id=2d8ee40e -->

**Name:** Bubblewrap Wrapper

**Description:** Runs the command in a bubblewrap sandbox with the whole disk read-only, the working folder and the session scratch folder (bound at /tmp) writable, after the floor; the sandbox enforces the folder boundary so a program that opens a path itself cannot write outside.

**Advantages:** Real confinement without a container or a service; the scratch folder lasts the session; free and local.

**Disadvantages:** Needs bubblewrap on the machine (without it the command runs with the floor alone); the disk stays readable, so a secret file can still be read; Linux only.

**Artifacts:**
- [hubofhubs/world/tools/command_execution/arms.py](arms.py)

**Solution id:** [run-commands-safely](#run-commands-safely) (Run commands safely)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### run-commands-safely:sandbox_runtime

<!-- esoi-base: name=0a2a609c description=05ca5a1d advantages=42fff1bc disadvantages=abf7adb4 solution_id=2d8ee40e -->

**Name:** Anthropic Sandbox Runtime (not built)

**Description:** Would run the command under Anthropic's sandbox runtime, which enforces filesystem and network restrictions at the operating system level without a container (bubblewrap on Linux, sandbox-exec on macOS) with a proxy that filters network access by domain.

**Advantages:** Network confinement as well as files, and macOS support; the runtime is built for the same agents this hub drives. Not built: the metric has no network case yet.

**Disadvantages:** Not built. Beta research preview (npm @anthropic-ai/sandbox-runtime 0.0.84, Apache-2.0, checked 2026-12-21); on Linux it needs bubblewrap plus socat and ripgrep, and socat and ripgrep are not installed on the measuring machine; the case set has no network case yet, so what it adds over the wrapper could not be scored (investigation inv-2026-12-21-open-source-agent-harnesses-and-command-sandboxes).

**Solution id:** [run-commands-safely](#run-commands-safely) (Run commands safely)

> Not filled in (add a line such as `**Artifacts:** text` to fill one): Artifacts, Uses solution ids, Sub intent.

### run-commands-safely:openhands_runtime

<!-- esoi-base: name=815dfaf5 description=54f26d19 advantages=13b50af3 disadvantages=fa8bfcfd solution_id=2d8ee40e -->

**Name:** OpenHands Docker Runtime (not built)

**Description:** Would run each command inside the OpenHands sandbox runtime (MIT), a Docker container per session with the workspace mounted, reached through its action server.

**Advantages:** A full container boundary including processes and network, with a long public record as the runtime of an open-source coding agent.

**Disadvantages:** Not built: it needs Docker and a container image per session and its action server protocol, far heavier than a process group with a wrapper for one command; the command metric (writes outside the folder, bounded output, refusals, a scratch folder) has no case that a container would win over the wrapper. Recorded 2026-12-21.

**Solution id:** [run-commands-safely](#run-commands-safely) (Run commands safely)

> Not filled in (add a line such as `**Artifacts:** text` to fill one): Artifacts, Uses solution ids, Sub intent.

## Metrics

### Metric for Run commands safely

<!-- esoi-base: purpose=e6e2a8e5 limitations=13fd8892 cascading_conditionals=d0d53fab formula=1f00d1f7 cascading_conditionals_when=fe50ed7b solution_ids=2d8ee40e measuring_solution_ids=3fbb6d3b ideal_ids=38294d4e command=59b215b1 parent_metric_ids=dccdef10 -->

**Metric id:** metric-command-execution · **Measures:** [run-commands-safely](#run-commands-safely)

**Formula:** [(measurement-harness, 0.3333), (scripted-check, 0.3333), (resource-metering, 0.3333)]

> **Measured by:**
>
> - **measurement-harness** ([measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness))
> - **scripted-check** ([scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check))
> - **resource-metering** ([resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering))

**Purpose:** The share of eleven scripted cases (evaluation/command_execution/build_cases.py) whose conditions all hold: one-line and several-line commands, a write in the folder, a bounded output, a timeout that ends the group, three commands the floor must refuse, two writes outside the folder (a redirect and a program) that must not land, and a scratch file read by the next command. No model call. Cannot see: Written cases, not a real run; no network, memory or process-limit cases; the disk stays readable in the wrapper, so reading a secret is not measured; Linux only.

**Limitations:** Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:**
- free [sample=full | real=no | gate=competitive | tier=2]
  - **When:** hubofhubs/world/tools/command_execution/tests/test_command_execution.py passes

**Solution ids:**
- [run-commands-safely](#run-commands-safely) (Run commands safely)

**Measuring solution ids:**
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)
- [resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)

**Ideal ids:**
- [HI1](../../../SPECS.md#hi1) (The best option for each case is in use)

**Command:** esoi run command_execution --impl refusal_floor; esoi run command_execution --impl bubblewrap_wrapper

**Parent metric ids:**
- [metric-the-tools](../../SPECS.md#metric-for-use-the-best-tool-of-each-category-the-tools)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters.
