# Operate connected systems

**Purpose:** Carry out an operation of a connected system on the AI's behalf.

Breadcrumb: [Top](../../../../esoi/README.md) > [Awareness of the Outside and Interaction with It](../../README.md) > [Using the Tools of the Outside World](../README.md) > Operate connected systems

Part of [Using the Tools of the Outside World](../README.md)

## [Operate connected systems](README.md) (`connected-system-operations`)

**Approach:** Call one write operation of a connected system through its protocol, with the operation named by the goal, and report the result; nothing else is changed.

**Application question:** What should be changed in your connected system, and how will you know it was?

**Out of scope:** Deciding to call it (the Planner and Delegation do that), the system's enduring integrations (Hands does that) and editing files (File Editing does that).

- **Problems:**
  - **[System operations wired by hand](SPECS.md#hprob-each-system-operation-is-wired-by-hand):** Most products wire each connected system's operations by hand.
  - **[Parts not compared on the job at hand](../../../SPECS.md#hp2):** Lists of hubs say what exists, not which works best for a given job or how well parts work together. Public benchmarks rank some parts, but rarely on the cases a team actually has, and rarely together.
  - **[Parts not judged by what they add to the whole](../../../SPECS.md#hp5):** Each part is usually tuned and chosen on its own, so a part can be kept for how well it does alone even when the whole gains little from it or pays more for it.
  - **[Agent harness costly and slow on a subscription](../../SPECS.md#hprob-harness-dear-and-slow-on-the-subscription):** An agent harness used on a flat subscription is slow and spends more tokens than the work needs, partly because the context it is given is poor and partly because it repeats work through sub-agents and recursion.
- **Ideals:**
  - **[The best tool for each kind of task](../../SPECS.md#hideal-tools-chosen-by-category):** For every kind of task, the AI uses the best tool available to it, and a person says where their data lives only once.
- **Used by:** [Use the best tool of each category](../../SPECS.md#the-tools)
- **Entry call:** `hubofhubs.run("connected-system-operations", ...)`
- **Selected implementation:** None selected
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-operate-connected-systems):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.5), (built-world, 0.5)]
  - **Measured by:**
    - **[measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[Build a world for a request to act on](../../../self/integrity/measuring_methods/SPECS.md#built-world):** Build the accounts, records and outside services a request acts on and run the request end to end in them.
- Implemented by: [`hubofhubs/world/__init__.py`](../../__init__.py), [`hubofhubs/world/flow.py`](../../flow.py), [`hubofhubs/world/interface.py`](../../interface.py), [`hubofhubs/world/learning/__init__.py`](../../learning/__init__.py), [`hubofhubs/world/learning/interface.py`](../../learning/interface.py), [`hubofhubs/world/learning/investigation_record.py`](../../learning/investigation_record.py), [`hubofhubs/world/learning/investigation_store.py`](../../learning/investigation_store.py), [`hubofhubs/world/learning/recorded_research.py`](../../learning/recorded_research.py) and 215 more

### Top implementations of Operate connected systems

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-operate-connected-systems)**. Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[One-Call MCP Write](SPECS.md#connected-system-operationsmcp_operations)** | `connected-system-operations:mcp_operations` | Picks at most one writable operation of an MCP server and its arguments in one model call and runs it. | [`mcp_operations.py`](mcp_operations.py) |  | none |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-operate-connected-systems):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.

## Problems

- **[System operations wired by hand](SPECS.md#hprob-each-system-operation-is-wired-by-hand):** Most products wire each connected system's operations by hand.

## Where to go next

- Up: [hubofhubs](../../../README.md)
- Intent: [Using the Tools of the Outside World](../README.md)
- Repository: [top README](../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
