# connected_system_operations

Breadcrumb: [Top](../../../../esoi/README.md) > [The World](../../README.md) > [The Tools](../README.md) > connected_system_operations

Part of [The Tools](../README.md)

## [Operate connected systems](README.md) ([`operate-connected-systems`](SPECS.md#operate-connected-systems))

**Purpose:** Carry out an operation of a connected system on the AI's behalf.

**Approach:** Call one write operation of a connected system through its protocol, with the operation named by the goal, and report the result; nothing else is changed.

**Out of scope:** Deciding to call it (the Planner and Delegation do that), the system's enduring integrations (Hands does that) and editing files (File Editing does that).

- **Problems:**
  - **[System operations wired by hand](SPECS.md#hprob-each-system-operation-is-wired-by-hand):** Most products wire each connected system's operations by hand.
  - **[Parts not compared on the job at hand](../../../SPECS.md#hp2):** Lists of hubs say what exists, not which works best for a given job or how well parts work together. Public benchmarks rank some parts, but rarely on the cases a team actually has, and rarely together.
  - **[Parts not judged by what they add to the whole](../../../SPECS.md#hp5):** Each part is usually tuned and chosen on its own, so a part can be kept for how well it does alone even when the whole gains little from it or pays more for it.
  - **[Agent harness costly and slow on a subscription](../../SPECS.md#hprob-harness-dear-and-slow-on-the-subscription):** An agent harness used on a flat subscription is slow and spends more tokens than the work needs, partly because the context it is given is poor and partly because it repeats work through sub-agents and recursion.
- **Ideals:**
  - **[The best tool for each kind of task](../../SPECS.md#hideal-tools-chosen-by-category):** For every kind of task, the AI uses the best tool available to it, and a person says where their data lives only once.
- **Used by:** [Use the best tool of each category](../../SPECS.md#use-the-best-tool-of-each-category)
- **Entry call:** `hubofhubs.run("operate-connected-systems", ...)`
- **Selected implementation:** **[One-Call MCP Write](SPECS.md#operate-connected-systemsmcp_operations):** Picks at most one writable operation of an MCP server and its arguments in one model call and runs it.
- **Metric:** **[Build a world for a request to act on](SPECS.md#metric-for-operate-connected-systems):** Build the accounts, records and outside services a request acts on and run the request end to end in them.
  - **Formula:** [(measurement-harness, 0.5), (build-a-world-for-a-request-to-act-on, 0.5)]
  - **Measured by:**
    - **[measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[Build a world for a request to act on](../../../self/integrity/measuring_methods/SPECS.md#build-a-world-for-a-request-to-act-on):** Build the accounts, records and outside services a request acts on and run the request end to end in them.
- Implemented by: [`hubofhubs/world/tools/connected_system_operations/__init__.py`](__init__.py), [`hubofhubs/world/tools/connected_system_operations/composite_retrieval_adapter.py`](composite_retrieval_adapter.py), [`hubofhubs/world/tools/connected_system_operations/google_chat_adapter.py`](google_chat_adapter.py), [`hubofhubs/world/tools/connected_system_operations/google_drive_adapter.py`](google_drive_adapter.py), [`hubofhubs/world/tools/connected_system_operations/interface.py`](interface.py), [`hubofhubs/world/tools/connected_system_operations/mcp_client.py`](mcp_client.py), [`hubofhubs/world/tools/connected_system_operations/mcp_operations.py`](mcp_operations.py), [`hubofhubs/world/tools/connected_system_operations/mcp_retrieval_adapter.py`](mcp_retrieval_adapter.py) and 284 more

### Top implementations of Operate connected systems

| Implementation | Result | In use |
|---|---|---|
| One-Call MCP Write (`mcp_operations`) | not measured | selected |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Build a world for a request to act on](SPECS.md#metric-for-operate-connected-systems)**. Build the accounts, records and outside services a request acts on and run the request end to end in them.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## [Read from a connected source](README.md) ([`read-from-a-connected-source`](SPECS.md#read-from-a-connected-source))

**Purpose:** Ground an answer in the material of a system the AI is connected to.

**Approach:** Read one connected source through a shared vocabulary of read-a-part, search-by-pattern, query and discovery, with the credentials and settings handed in as data, and report what was found or why it could not be read.

**Application question:** With whose access may your assistant read?

**Out of scope:** Writing to a source (Operate connected systems does that), choosing which sources a request needs (Context Retriever and the Planner do that), storing cards (Card Store) and reading the public web (Search the web).

- **Problems:**
  - **[System operations wired by hand](SPECS.md#hprob-each-system-operation-is-wired-by-hand):** Most products wire each connected system's operations by hand.
  - **[Parts not compared on the job at hand](../../../SPECS.md#hp2):** Lists of hubs say what exists, not which works best for a given job or how well parts work together. Public benchmarks rank some parts, but rarely on the cases a team actually has, and rarely together.
- **Ideals:**
  - **[The best tool for each kind of task](../../SPECS.md#hideal-tools-chosen-by-category):** For every kind of task, the AI uses the best tool available to it, and a person says where their data lives only once.
- **Used by:** [Use the best tool of each category](../../SPECS.md#use-the-best-tool-of-each-category)
- **Entry call:** `hubofhubs.run("read-from-a-connected-source", 'notes/README.md')`
- **Selected implementation:** **[Local File Tree Reader](SPECS.md#read-from-a-connected-sourcefiles):** Reads and greps files under one configured root using only regular expressions and directory walking, with no shell. It resolves paths through the shared containment check, skips secret-like, binary and oversize files, and returns partial hits within a wall-clock grep budget.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-read-from-a-connected-source):** Conformance cases written here over fake servers and temporary folders: reads and searches stay inside the source, no credential is printed, a failure is an error observation. Cannot see: the live services themselves (a live check needs real credentials).
  - **Formula:** [(measurement-harness, 0.5), (scripted-check, 0.5)]
  - **Measured by:**
    - **[measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
- Implemented by: [`hubofhubs/world/tools/connected_system_operations/__init__.py`](__init__.py), [`hubofhubs/world/tools/connected_system_operations/composite_retrieval_adapter.py`](composite_retrieval_adapter.py), [`hubofhubs/world/tools/connected_system_operations/google_chat_adapter.py`](google_chat_adapter.py), [`hubofhubs/world/tools/connected_system_operations/google_drive_adapter.py`](google_drive_adapter.py), [`hubofhubs/world/tools/connected_system_operations/interface.py`](interface.py), [`hubofhubs/world/tools/connected_system_operations/mcp_client.py`](mcp_client.py), [`hubofhubs/world/tools/connected_system_operations/mcp_operations.py`](mcp_operations.py), [`hubofhubs/world/tools/connected_system_operations/mcp_retrieval_adapter.py`](mcp_retrieval_adapter.py) and 284 more

### Top implementations of Read from a connected source

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | `chat_threads` | score 0.92 (19 of 21 cases) | free |  |
| 2 | `drive_files` | score 0.92 (19 of 21 cases) | free |  |
| 3 | MCP Server Reader (`mcp_server`) | score 0.92 (19 of 21 cases) | free |  |

How sure: not yet. The lead of `chat_threads` over `drive_files`, `mcp_server`, `notion_pages` could be chance, and more cases would settle it.

2 more compared; the full list is in the results log.

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-read-from-a-connected-source)**. Conformance cases written here over fake servers and temporary folders: reads and searches stay inside the source, no credential is printed, a failure is an error observation.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## [Write through MCP](README.md) ([`write-through-mcp`](SPECS.md#write-through-mcp))

**Purpose:** Carry out one named change on an external tool server, and only when an explicit allowlist permits that operation.

**Approach:** Permit a write to an external tool server only when it is on the write allowlist, and run it once with the exact arguments given.

**Application question:** What changes may the AI make with your connected tool?

**Out of scope:** Reads from a tool server (read-from-a-connected-source does that), any operation that is not on the write allowlist, and deciding which change a request asks for (the planner and the consumer's own operations do that).

- **Problems:**
  - **[System operations wired by hand](SPECS.md#hprob-each-system-operation-is-wired-by-hand):** Most products wire each connected system's operations by hand.
- **Ideals:**
  - **[The best tool for each kind of task](../../SPECS.md#hideal-tools-chosen-by-category):** For every kind of task, the AI uses the best tool available to it, and a person says where their data lives only once.
- **Used by:** [Use the best tool of each category](../../SPECS.md#use-the-best-tool-of-each-category)
- **Entry call:** `hubofhubs.run("write-through-mcp", ...)`
- **Selected implementation:** **[MCP Operation Writer](SPECS.md#write-through-mcpmcp):** Lists the allow-listed subset of a server's tools as writable operations and executes one by name through the client, refusing anything off the allowlist before the network, with alias namespacing and an audit detail on every result.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-write-through-mcp):** The pass rate, passed cases out of cases run, of the live implementation on the rule's cases, recorded as a row of the results file pinned to the commit and the cases hash; a rule holds or does not, so the implementations are never ranked and a deliberately broken baseline must fail the same cases. Cannot see: Real MCP servers are not exercised; the fake is at the client seam.
  - **Formula:** [(measurement-harness, 0.5), (scripted-check, 0.5)]
  - **Measured by:**
    - **[measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
- Implemented by: [`hubofhubs/world/tools/connected_system_operations/__init__.py`](__init__.py), [`hubofhubs/world/tools/connected_system_operations/composite_retrieval_adapter.py`](composite_retrieval_adapter.py), [`hubofhubs/world/tools/connected_system_operations/google_chat_adapter.py`](google_chat_adapter.py), [`hubofhubs/world/tools/connected_system_operations/google_drive_adapter.py`](google_drive_adapter.py), [`hubofhubs/world/tools/connected_system_operations/interface.py`](interface.py), [`hubofhubs/world/tools/connected_system_operations/mcp_client.py`](mcp_client.py), [`hubofhubs/world/tools/connected_system_operations/mcp_operations.py`](mcp_operations.py), [`hubofhubs/world/tools/connected_system_operations/mcp_retrieval_adapter.py`](mcp_retrieval_adapter.py) and 284 more

### Top implementations of Write through MCP

| Implementation | Result | In use |
|---|---|---|
| MCP Operation Writer (`mcp`) | not measured | selected |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-write-through-mcp)**. The pass rate, passed cases out of cases run, of the live implementation on the rule's cases, recorded as a row of the results file pinned to the commit and the cases hash; a rule holds or does not, so the implementations are never ranked and a deliberately broken baseline must fail the same cases.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[One-Call MCP Write](SPECS.md#operate-connected-systemsmcp_operations)** | `operate-connected-systems:mcp_operations` | Picks at most one writable operation of an MCP server and its arguments in one model call and runs it. | [`mcp_operations.py`](mcp_operations.py) | selected | none |
| **[Local File Tree Reader](SPECS.md#read-from-a-connected-sourcefiles)** | `read-from-a-connected-source:files` | Reads and greps files under one configured root using only regular expressions and directory walking, with no shell. It resolves paths through the shared containment check, skips secret-like, binary and oversize files, and returns partial hits within a wall-clock grep budget. | [`files_adapter.py`](../file_reading/files_adapter.py) | selected | none |
| **[Remote File Server Reader](SPECS.md#read-from-a-connected-sourceremote_files_adapter)** | `read-from-a-connected-source:remote_files_adapter` | Reads files on another machine through a file-serving endpoint using the planner's ordinary file vocabulary, namespaced by alias. It refuses names without its alias before any network call, does not follow redirects, caps response size and never leaks the access token in errors. | [`remote_files_adapter.py`](../file_reading/remote_files_adapter.py) |  | none |
| **[Chat Conversation Reader](SPECS.md#read-from-a-connected-sourcegoogle_chat)** | `read-from-a-connected-source:google_chat` | Lists spaces, pulls recent messages and groups them into conversations by thread or space, exposing them through read, search and query, with optional pre-flight assembly. Auth is injected and failures come back as error observations. | [`google_chat_adapter.py`](google_chat_adapter.py) |  | none |
| **[Drive Document Reader](SPECS.md#read-from-a-connected-sourcegoogle_drive)** | `read-from-a-connected-source:google_drive` | Lists folders and reads file text from a workspace drive (documents, sheets, PDFs, plain text) through the standard retrieval surface, with injected auth and lazy PDF support. Unsupported types and permission errors return error observations. | [`google_drive_adapter.py`](google_drive_adapter.py) |  | none |
| **[Notion Database Reader](SPECS.md#read-from-a-connected-sourcenotion)** | `read-from-a-connected-source:notion` | A read-only adapter over a configured set of Notion databases: list them, query rows with simple filters, read a page's properties and bounded block text, and search across rows. Auth is injected, only configured databases may be read, and only reads can be sent. | [`notion_adapter.py`](notion_adapter.py) |  | none |
| **[Parallel Multi-Source Composite](SPECS.md#read-from-a-connected-sourcecomposite)** | `read-from-a-connected-source:composite` | Runs a list of source readers in separate threads and merges the results: reads grouped by source and path, searches deduplicated, queries combined with source attribution, and discovery merged. For named reads it tries each member and keeps the first non-error answer. | [`composite_retrieval_adapter.py`](composite_retrieval_adapter.py) |  | none |
| **[MCP Server Reader](SPECS.md#read-from-a-connected-sourcemcp_server)** | `read-from-a-connected-source:mcp_server` | Maps the discovery and read surface onto one MCP server: resources list and read for sources and sections, tools list and describe for operations, and tool calls for queries gated by an explicit allowlist. Every name is prefixed with an alias so servers never collide. | [`mcp_retrieval_adapter.py`](mcp_retrieval_adapter.py) |  | none |
| **[MCP Operation Writer](SPECS.md#write-through-mcpmcp)** | `write-through-mcp:mcp` | Lists the allow-listed subset of a server's tools as writable operations and executes one by name through the client, refusing anything off the allowlist before the network, with alias namespacing and an audit detail on every result. | [`mcp_write_adapter.py`](mcp_write_adapter.py) | selected | none |

## Metrics

- **[Build a world for a request to act on](SPECS.md#metric-for-operate-connected-systems):** Build the accounts, records and outside services a request acts on and run the request end to end in them.
- **[Measure implementations on real cases](SPECS.md#metric-for-read-from-a-connected-source):** Conformance cases written here over fake servers and temporary folders: reads and searches stay inside the source, no credential is printed, a failure is an error observation. Cannot see: the live services themselves (a live check needs real credentials). (leader `chat_threads`, 19 of 21 cases)
- **[Measure implementations on real cases](SPECS.md#metric-for-write-through-mcp):** The pass rate, passed cases out of cases run, of the live implementation on the rule's cases, recorded as a row of the results file pinned to the commit and the cases hash; a rule holds or does not, so the implementations are never ranked and a deliberately broken baseline must fail the same cases. Cannot see: Real MCP servers are not exercised; the fake is at the client seam. (no result recorded)

## Problems

- **[System operations wired by hand](SPECS.md#hprob-each-system-operation-is-wired-by-hand):** Most products wire each connected system's operations by hand.

## Where to go next

- Up: [hubofhubs](../../../README.md)
- Intent: [The Tools](../README.md)
- Repository: [top README](../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
