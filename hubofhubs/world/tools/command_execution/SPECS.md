# Specifications of command_execution

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Using the tools of the outside world](../SPECS.md#tools)

## Solutions

### command-execution

<!-- esoi-base: name=6d8352f8 description=e169ee67 purpose=6d96ae57 approach=d7bbcd0e out_of_scope=51be9739 measures_of_success=44ea9246 milestones=fcdeac93 knowledge=116a3ba9 tags=611b99f6 parameters=eebf6e88 inputs=1fff298a outputs=f9c514ec effects=d9d298f1 usage_notes=94bf542a application_question=40025caa problem_ids=21796039 ideal_ids=38294d4e metric_ids=9eae6844 implementations=71336d5b interface_name=2890655f selected=57cc0cb6 authoritative_metric_id=9eae6844 milestones_sentence=da080d5a -->

> Chosen now: [Bubblewrap wrapper](#command-executionbubblewrap_wrapper) (it is the one selected and the metric determines it best, 11 of 11 cases).

**Name**: Command Execution

**Description**: Runs one shell command for an agent in a folder and says what happened: bounded in time and output, refusing the few commands that should not run unattended, and, in the arms that confine, unable to write outside the folder it was given, with a scratch folder that lasts the whole session. Every harness that runs commands needs this, and what holds the boundary (a scan of the command words, or the system) is the choice the metric compares.

**Purpose**: Run an agent's commands in its folder without hanging, flooding its prompt or touching what the person did not hand over.

**Approach**: Run each command in its own process group with a timeout that ends the group, merge and clip its output, refuse the few commands that must never run unattended, and where a sandbox is available let the system enforce the folder boundary.

**Out of scope**: Deciding which command to run (the loop that drives the model does that), asking a person before a risky step (Judgment Calls does that) and calling one operation of a connected system (Connected System Operations does that).

**Measures of success**: Every scripted case passes with no model call.

**Milestones**:
- scripted-case-passes [metric=metric-command-execution@tier-2]
  - **Sentence**: Every scripted case passes: commands run, the floor refuses what it must, a write outside the folder is contained and a scratch folder lasts the session (authoritative metric metric-command-execution).

**Knowledge**: The refusal floor scans a command's words, so a program that opens a path itself passes it (the module text says so); a bubblewrap sandbox enforces the boundary with the disk read-only outside the folder. Anthropic's sandbox runtime (Apache-2.0, beta research preview, filesystem and network restrictions without a container) and Codex CLI's sandbox modes are researched (registry area command_sandbox) and not built. A real lane run lost files between commands until the scratch folder was bound at /tmp for the whole session.

**Tags**: [{"tag": "unattended-run", "risk_ids": ["hprob-run-changes-what-it-should-not"]}, {"tag": "shared-check-code", "risk_ids": ["R1", "R2"]}]

**Parameters**: How long a command may run (60 seconds when none is given), the environment it sees, a scratch folder, and how much output is kept (4000 characters when none is given).

**Inputs**: A command and a working folder.

**Outputs**: A result: exit code, merged clipped output, whether it timed out, and the reason it was refused when it was.

**Effects**: Runs the command: it may change files in the working folder (and the scratch folder); a refused command changes nothing.

**Usage notes**: Call hubofhubs.run("command-execution", {"command": ..., "working_dir": ...}). A harness with its own loop passes the session's scratch folder so files written by one command are there for the next.

**Application question**: What command should run, in what folder, and for how long at most?

**Problem ids**:
- [hprob-run-changes-what-it-should-not](../SPECS.md#hprob-run-changes-what-it-should-not) (A run changes what it should not or leaks a secret into a prompt)
- [hprob-commands-hang-flood-or-lose-files](../SPECS.md#hprob-commands-hang-flood-or-lose-files) (An agent's commands hang, flood its prompt or lose their files)

**Ideal ids**:
- [HI1](../../../SPECS.md#hi1) (The best option for each case is in use)

**Metric ids**:
- [metric-command-execution](#metric-command-execution)

**Implementations**:
- [refusal_floor](#command-executionrefusal_floor) (Refusal floor alone)
- [bubblewrap_wrapper](#command-executionbubblewrap_wrapper) (Bubblewrap wrapper)
- [sandbox_runtime](#command-executionsandbox_runtime) (Anthropic sandbox runtime (not built))

**Interface name**: CommandExecution

**Selected**: [bubblewrap_wrapper](#command-executionbubblewrap_wrapper) (Bubblewrap wrapper)

**Authoritative metric id**: [metric-command-execution](#metric-command-execution)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Change driver**: text` to fill one): Change driver, Delegates to.

## Implementations

### command-execution:refusal_floor

<!-- esoi-base: solution_id=979b10b3 name=2557e81a description=67bd0ac5 advantages=443137dd disadvantages=a01976a3 artifacts=93a65f81 -->

**Solution id**: [command-execution](#command-execution) (Command Execution)

**Name**: Refusal floor alone

**Description**: Runs the command with bash after a floor that refuses sudo, removing the disk or home folder, git push, shutdown, a download piped into a shell and any path word that leads outside the folder.

**Advantages**: No dependency: runs anywhere; the baseline every other arm must beat.

**Disadvantages**: A scan of words, not a sandbox: a program that opens a path itself (a script, python -c) writes outside the folder untouched.

**Artifacts**:
- [hubofhubs/world/tools/command_execution/arms.py](arms.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### command-execution:bubblewrap_wrapper

<!-- esoi-base: solution_id=979b10b3 name=0eb5922a description=2f8e5fcd advantages=db792ab5 disadvantages=2d0516db artifacts=93a65f81 -->

**Solution id**: [command-execution](#command-execution) (Command Execution)

**Name**: Bubblewrap wrapper

**Description**: Runs the command in a bubblewrap sandbox with the whole disk read-only, the working folder and the session scratch folder (bound at /tmp) writable, after the floor; the sandbox enforces the folder boundary so a program that opens a path itself cannot write outside.

**Advantages**: Real confinement without a container or a service; the scratch folder lasts the session; free and local.

**Disadvantages**: Needs bubblewrap on the machine (without it the command runs with the floor alone); the disk stays readable, so a secret file can still be read; Linux only.

**Artifacts**:
- [hubofhubs/world/tools/command_execution/arms.py](arms.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### command-execution:sandbox_runtime

<!-- esoi-base: solution_id=979b10b3 name=26433599 description=05ca5a1d advantages=42fff1bc disadvantages=c738af78 -->

**Solution id**: [command-execution](#command-execution) (Command Execution)

**Name**: Anthropic sandbox runtime (not built)

**Description**: Would run the command under Anthropic's sandbox runtime, which enforces filesystem and network restrictions at the operating system level without a container (bubblewrap on Linux, sandbox-exec on macOS) with a proxy that filters network access by domain.

**Advantages**: Network confinement as well as files, and macOS support; the runtime is built for the same agents this hub drives. Not built: the metric has no network case yet.

**Disadvantages**: Not built. Beta research preview; a Node program to install; the case set does not yet measure what it adds over the wrapper.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Uses solution ids, Sub intent.

## Metrics

### metric-command-execution

<!-- esoi-base: record=e6e2a8e5 cascading_conditionals=d0d53fab cascading_conditionals_when=fe50ed7b solution_ids=979b10b3 measuring_solution_ids=3fbb6d3b parameters=89f28b4a ideal_ids=38294d4e command=59b215b1 parent_metric_ids=dccdef10 -->

**Name**:

**Purpose**:

**Record**: The share of eleven scripted cases (evaluation/command_execution/build_cases.py) whose conditions all hold: one-line and several-line commands, a write in the folder, a bounded output, a timeout that ends the group, three commands the floor must refuse, two writes outside the folder (a redirect and a program) that must not land, and a scratch file read by the next command. No model call. Cannot see: Written cases, not a real run; no network, memory or process-limit cases; the disk stays readable in the wrapper, so reading a secret is not measured; Linux only.

**Cascading conditionals**:
- free [sample=full | real=no | gate=competitive | tier=2]
  - **When**: hubofhubs/world/tools/command_execution/tests/test_command_execution.py passes

**Solution ids**:
- [command-execution](#command-execution) (Command Execution)

**Measuring solution ids**:
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)
- [resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)

**Parameters**: {"measurement-harness": "The share of eleven scripted cases whose conditions all hold: one-line and several-line commands, a write in the folder, a bounded output, a timeout that ends the group, three commands the floor must refuse, two writes outside the folder (a redirect and a program) that must not land, and a scratch file read by the next command. An arm runs the commands that must run, refuses the ones that must never run unattended, contains a write outside its folder and keeps a scratch folder for the whole session. No model call.", "scripted-check": "Promises: run what must run, refuse what must never run unattended, contain writes outside the folder. One script per case. No network, memory or process-limit cases; the disk stays readable in the wrapper, so reading a secret is not measured; Linux only. Held-out scripts, written after the implementation last changed by someone other than its implementer: none recorded yet. A script that involves timing, injected failure or concurrency is repeated and fails if its runs disagree. A clause with no script is reported.", "resource-metering": "Per case at most $0.001 and 1 seconds ([balance.command_execution] in esoi.toml); an arm that spends the whole of either gets zero for it."}

**Ideal ids**:
- [HI1](../../../SPECS.md#hi1) (The best option for each case is in use)

**Command**: esoi run command_execution --impl refusal_floor; esoi run command_execution --impl bubblewrap_wrapper

**Parent metric ids**:
- [metric-the-tools](../../SPECS.md#metric-the-tools)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration.
