# Connected System Operations

**Purpose:** Carry out an operation of a connected system on the AI's behalf.

Breadcrumb: [Top](../../../../esoi/README.md) > [Awareness of the outside and interaction with it](../../README.md) > [Using the tools of the outside world](../README.md) > Connected System Operations

Part of [Using the tools of the outside world](../README.md)

## Connected System Operations (`connected-system-operations`)

- Out of scope: Deciding to call it (the Planner and Delegation do that), the system's enduring integrations (Hands does that) and editing files (File Editing does that).
- Delegates to: planner, delegation, hands, file-editing
- Entry call: `hubofhubs.run("connected-system-operations", ...)`
- Selected implementation: none selected
- Metric: The operation is carried out and nothing else
- Implemented by: [`hubofhubs/world/__init__.py`](../../__init__.py), [`hubofhubs/world/flow.py`](../../flow.py), [`hubofhubs/world/interface.py`](../../interface.py), [`hubofhubs/world/learning/__init__.py`](../../learning/__init__.py), [`hubofhubs/world/learning/interface.py`](../../learning/interface.py), [`hubofhubs/world/learning/investigation_record.py`](../../learning/investigation_record.py), [`hubofhubs/world/learning/investigation_store.py`](../../learning/investigation_store.py), [`hubofhubs/world/learning/recorded_research.py`](../../learning/recorded_research.py) and 215 more

### Top implementations of Connected System Operations

No implementation has a recorded result yet, so the choice is not backed by a measurement.

**How it is scored:** The operation is carried out and nothing else. A called operation does what was asked and nothing else.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| One-call MCP write | `connected-system-operations:mcp_operations` | Picks at most one writable operation of an MCP server and its arguments in one model call and runs it. | [`mcp_operations.py`](mcp_operations.py) |  |

## Metrics

- The operation is carried out and nothing else (`metric-connected-system-operations`): A called operation does what was asked and nothing else.

## Problems

- System operations wired by hand (`hprob-each-system-operation-is-wired-by-hand`): Most products wire each connected system's operations by hand.

## Where to go next

- Up: [hubofhubs](../../../README.md)
- Intent: [Using the tools of the outside world](../README.md)
- Repository: [top README](../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
