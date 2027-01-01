# Run commands safely

**Purpose:** Run an agent's commands in its folder without hanging, flooding its prompt or touching what the person did not hand over.

Breadcrumb: [Top](../../../../esoi/README.md) > [The World](../../README.md) > [The Tools](../README.md) > Run commands safely

Part of [The Tools](../README.md)

## [Run commands safely](README.md) ([`run-commands-safely`](SPECS.md#run-commands-safely))

**Approach:** Run each command in its own process group with a timeout that ends the group, merge and clip its output, refuse the few commands that must never run unattended, and where a sandbox is available let the system enforce the folder boundary.

**Application question:** What may a command see, and where may it write?

**Out of scope:** Deciding which command to run (the loop that drives the model does that), asking a person before a risky step (Judgment Calls does that) and calling one operation of a connected system (Connected System Operations does that).

**Normally carried out by:** sandbox (automation), who can't be replaced

- **Problems:**
  - **[A run changes what it should not or leaks a secret into a prompt](../SPECS.md#hprob-run-changes-what-it-should-not):** A deep run, left unattended, writes or deletes outside the files its goal named, or reads a key or private file and carries it into a prompt, a reply or a file.
  - **[An agent's commands hang, flood its prompt or lose their files](../SPECS.md#hprob-commands-hang-flood-or-lose-files):** A command an agent runs never ends, prints more than the prompt can hold, is refused for a harmless reason, or leaves files in a temporary folder that the next command no longer sees.
- **Ideals:**
  - **[The best option for each case is in use](../../../SPECS.md#hi1):** The implementations selected for solutions always reflect the best alternative available across all known resources and methods.
- **Used by:** [Use the best tool of each category](../../SPECS.md#use-the-best-tool-of-each-category)
- **Entry call:** `hubofhubs.run("run-commands-safely", {'command': 'sudo true', 'working_dir': '.'})`
- **Selected implementation:** **[Bubblewrap Wrapper](SPECS.md#run-commands-safelybubblewrap_wrapper):** Runs the command in a bubblewrap sandbox with the whole disk read-only, the working folder and the session scratch folder (bound at /tmp) writable, after the floor; the sandbox enforces the folder boundary so a program that opens a path itself cannot write outside.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-run-commands-safely):** The share of eleven scripted cases (evaluation/command_execution/build_cases.py) whose conditions all hold: one-line and several-line commands, a write in the folder, a bounded output, a timeout that ends the group, three commands the floor must refuse, two writes outside the folder (a redirect and a program) that must not land, and a scratch file read by the next command. No model call. Cannot see: Written cases, not a real run; no network, memory or process-limit cases; the disk stays readable in the wrapper, so reading a secret is not measured; Linux only.
  - **Formula:** [(measurement-harness, 0.3333), (scripted-check, 0.3333), (resource-metering, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)**
- Implemented by: [`hubofhubs/world/tools/command_execution/__init__.py`](__init__.py), [`hubofhubs/world/tools/command_execution/arms.py`](arms.py), [`hubofhubs/world/tools/command_execution/interface.py`](interface.py), [`hubofhubs/world/tools/command_execution/tests/test_command_execution.py`](tests/test_command_execution.py), [`hubofhubs/world/__init__.py`](../../__init__.py), [`hubofhubs/world/flow.py`](../../flow.py), [`hubofhubs/world/interface.py`](../../interface.py), [`hubofhubs/world/learning/__init__.py`](../../learning/__init__.py) and 289 more

### Top implementations of Run commands safely

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Bubblewrap Wrapper (`bubblewrap_wrapper`) | 100% (11 of 11 cases) | free | selected |
| 2 | Refusal Floor Alone (`refusal_floor`) | 82% (9 of 11 cases) | free |  |

How sure: not yet. The lead of `bubblewrap_wrapper` over `refusal_floor` isn't enough to expect the same on other cases, and more would settle it.

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-run-commands-safely)**. The share of eleven scripted cases (evaluation/command_execution/build_cases.py) whose conditions all hold: one-line and several-line commands, a write in the folder, a bounded output, a timeout that ends the group, three commands the floor must refuse, two writes outside the folder (a redirect and a program) that must not land, and a scratch file read by the next command.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Refusal Floor Alone](SPECS.md#run-commands-safelyrefusal_floor)** | `run-commands-safely:refusal_floor` | Runs the command with bash after a floor that refuses sudo, removing the disk or home folder, git push, shutdown, a download piped into a shell and any path word that leads outside the folder. | [`arms.py`](arms.py) |  | none |
| **[Bubblewrap Wrapper](SPECS.md#run-commands-safelybubblewrap_wrapper)** | `run-commands-safely:bubblewrap_wrapper` | Runs the command in a bubblewrap sandbox with the whole disk read-only, the working folder and the session scratch folder (bound at /tmp) writable, after the floor; the sandbox enforces the folder boundary so a program that opens a path itself cannot write outside. | [`arms.py`](arms.py) | selected | none |
| **[Anthropic Sandbox Runtime (not built)](SPECS.md#run-commands-safelysandbox_runtime)** | `run-commands-safely:sandbox_runtime` | Would run the command under Anthropic's sandbox runtime, which enforces filesystem and network restrictions at the operating system level without a container (bubblewrap on Linux, sandbox-exec on macOS) with a proxy that filters network access by domain. | no code yet |  | none |
| **[OpenHands Docker Runtime (not built)](SPECS.md#run-commands-safelyopenhands_runtime)** | `run-commands-safely:openhands_runtime` | Would run each command inside the OpenHands sandbox runtime (MIT), a Docker container per session with the workspace mounted, reached through its action server. | no code yet |  | none |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-run-commands-safely):** The share of eleven scripted cases (evaluation/command_execution/build_cases.py) whose conditions all hold: one-line and several-line commands, a write in the folder, a bounded output, a timeout that ends the group, three commands the floor must refuse, two writes outside the folder (a redirect and a program) that must not land, and a scratch file read by the next command. No model call. Cannot see: Written cases, not a real run; no network, memory or process-limit cases; the disk stays readable in the wrapper, so reading a secret is not measured; Linux only. (leader `bubblewrap_wrapper`, 11 of 11 cases)

## Where to go next

- Up: [hubofhubs](../../../README.md)
- Intent: [The Tools](../README.md)
- Repository: [top README](../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
