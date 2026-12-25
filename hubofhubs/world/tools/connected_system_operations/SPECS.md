# Specifications of connected_system_operations

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [The Tools](../SPECS.md#tools)

## Problems

### hprob-each-system-operation-is-wired-by-hand

<!-- esoi-base: name=f4ab81c4 description=c74cdb2f who_has_it=6b960c62 significance=8e9d7a1d impediment=671f31a2 workarounds=e0253512 solution_ids=b8913f9a ideal_ids=218dc476 parent_problem_ids=64e5f6f4 -->

**Name:** System operations wired by hand

**Description:** Most products wire each connected system's operations by hand.

**Who has it:** Teams that connect an AI to the systems they already use.

**Significance:** Each connection is code to write, secure and keep current.

**Impediment:** Systems expose operations in different ways.

**Workarounds:** A hand-written client per system, and MCP servers, which cover some systems but leave each product to choose and call the operations.

**Solution ids:**
- [operate-connected-systems](#operate-connected-systems) (Operate connected systems)
- [read-from-a-connected-source](#read-from-a-connected-source) (Read from a connected source)
- [write-through-mcp](#write-through-mcp) (Write through MCP)

**Ideal ids:**
- [hideal-tools-chosen-by-category](../../SPECS.md#hideal-tools-chosen-by-category) (The best tool for each kind of task)

**Parent problem ids:**
- [HP2](../../../SPECS.md#hp2) (Parts not compared on the job at hand)

> Not filled in (add a line such as `**Constraints:** text` to fill one): Constraints.

## Solutions

### operate-connected-systems

<!-- esoi-base: name=03dbee08 approach=1bbafed2 purpose=b60cf88a description=25d8bf60 out_of_scope=f9c7dd0a measures_of_success=07865934 milestones=58e82455 tags=51262688 parameters=6c7331ae inputs=3d2b316c outputs=3169f579 effects=5fcff6cc usage_notes=58d6c530 problem_ids=43a90f2f ideal_ids=218dc476 metric_ids=d1d4915a implementations=65715ea9 interface_name=d9382d5d authoritative_metric_id=d1d4915a milestones_sentence=2789a435 -->

> Chosen now: [One-Call MCP Write](#operate-connected-systemsmcp_operations) (it is the one selected).

**Name:** Operate connected systems

**Approach:** Call one write operation of a connected system through its protocol, with the operation named by the goal, and report the result; nothing else is changed.

**Purpose:** Carry out an operation of a connected system on the AI's behalf.

**Description:** Calls an operation of a connected system, such as a write through an MCP server. A consumer that declares its own system's operations (for example a product's operations tool) supplies that as another alternative of the same job. A change asked for in a request reaches it only as one of the operations that Carry out a system's operations lists, so that every change passes the same rules.

**Out of scope:** Deciding to call it (the Planner and Delegation do that), the system's enduring integrations (Hands does that) and editing files (File Editing does that).

**Measures of success:** A called operation does what was asked and nothing else.

**Milestones:**
- called-operation-does [metric=metric-connected-system-operations@tier-3]
  - **Sentence:** A called operation does what was asked and nothing else (authoritative metric metric-connected-system-operations).

**Tags:** consumer-provided

**Parameters:**
- model (optional model)
- max_turns (optional maximum turns)
- run_id (optional run id)
- context_preamble (optional context preamble)
- writer (the writer the arm may use, a constructor argument)

**Inputs:**
- goal (a goal naming the operation wanted in the connected system)
- brief (a brief that says when it is done)

**Outputs:**
- operation_result (the result of the operation)
- decline_reason (the reason it was declined)

**Effects:**
- writer_changes (changes files or calls a write operation inside the writer the consumer grants)
- decline_no_change (nothing changes when the arm declines)

**Usage notes:** Call hubofhubs.run('operate-connected-systems', {'goal': ..., 'brief': ...}); the model or writer the arm needs is a constructor argument the consumer provides.

**Problem ids:**
- [hprob-each-system-operation-is-wired-by-hand](#hprob-each-system-operation-is-wired-by-hand) (System operations wired by hand)
- [HP2](../../../SPECS.md#hp2) (Parts not compared on the job at hand)
- [HP5](../../../SPECS.md#hp5) (Parts not judged by what they add to the whole)
- [hprob-harness-dear-and-slow-on-the-subscription](../../SPECS.md#hprob-harness-dear-and-slow-on-the-subscription) (Agent harness costly and slow on a subscription)

**Ideal ids:**
- [hideal-tools-chosen-by-category](../../SPECS.md#hideal-tools-chosen-by-category) (The best tool for each kind of task)

**Metric ids:**
- [metric-connected-system-operations](#metric-for-operate-connected-systems)

**Implementations:**
- [mcp_operations](#operate-connected-systemsmcp_operations) (One-Call MCP Write)

**Interface name:** ConnectedOperating

**Authoritative metric id:** [metric-connected-system-operations](#metric-for-operate-connected-systems)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Knowledge:** text` to fill one): Knowledge, Application question, Selected.

### read-from-a-connected-source

<!-- esoi-base: name=abfdf61e approach=6da85b05 purpose=419ea7c5 description=865c6938 out_of_scope=83e47551 measures_of_success=3bc8f942 milestones=d085cf52 tags=51262688 parameters=4df89364 inputs=766ba46f outputs=0f1876bc effects=2852daab usage_notes=adb56897 application_question=6d8aa9e2 problem_ids=1b140d9f ideal_ids=218dc476 metric_ids=c32010bf implementations=afcade5e interface_name=e848439e selected=3d7db37d authoritative_metric_id=c32010bf milestones_sentence=d4e711e2 -->

> Chosen now: [Local File Tree Reader](#read-from-a-connected-sourcefiles) (it is the one selected).

**Name:** Read from a connected source

**Approach:** Read one connected source through a shared vocabulary of read-a-part, search-by-pattern, query and discovery, with the credentials and settings handed in as data, and report what was found or why it could not be read.

**Purpose:** Ground an answer in the material of a system the AI is connected to.

**Description:** One alternative per kind of source: a folder of files, a file server on another machine, a chat workspace, a notes database or a drive of documents. Each only reads, never raises, and returns observations the planner can cite.

**Out of scope:** Writing to a source (Operate connected systems does that), choosing which sources a request needs (Context Retriever and the Planner do that), storing cards (Card Store) and reading the public web (Search the web).

**Measures of success:** The offline conformance cases of each source pass: reads and searches stay inside the source, a credential is never printed, and a failure comes back as an error observation.

**Milestones:**
- reads-stay-in-the-source [metric=metric-read-connected-sources@tier-2]
  - **Sentence:** Reads and searches stay inside the source, no credential is printed and a failure comes back as an error observation (authoritative metric metric-read-connected-sources).

**Tags:** consumer-provided

**Parameters:** token_provider (how the source's access token is obtained, a constructor argument), settings (limits and skip folders, handed in as data)

**Inputs:** request (a read of a part, a pattern to find or a structured lookup)

**Outputs:** observation (what was found, with where it came from)

**Effects:** reads_only (reads of the source; no writes)

**Usage notes:** Call hubofhubs.run('read-from-a-connected-source', ...) or build the arm with its settings and credentials; a consumer merges several sources with its own composite.

**Application question:** With whose access may your assistant read?

**Problem ids:**
- [hprob-each-system-operation-is-wired-by-hand](#hprob-each-system-operation-is-wired-by-hand) (System operations wired by hand)
- [HP2](../../../SPECS.md#hp2) (Parts not compared on the job at hand)

**Ideal ids:**
- [hideal-tools-chosen-by-category](../../SPECS.md#hideal-tools-chosen-by-category) (The best tool for each kind of task)

**Metric ids:**
- [metric-read-connected-sources](#metric-for-read-from-a-connected-source)

**Implementations:**
- [files](#read-from-a-connected-sourcefiles) (Local File Tree Reader)
- [remote_files_adapter](#read-from-a-connected-sourceremote_files_adapter) (Remote File Server Reader)
- [google_chat](#read-from-a-connected-sourcegoogle_chat) (Chat Conversation Reader)
- [google_drive](#read-from-a-connected-sourcegoogle_drive) (Drive Document Reader)
- [notion](#read-from-a-connected-sourcenotion) (Notion Database Reader)
- [composite](#read-from-a-connected-sourcecomposite) (Parallel Multi-Source Composite)
- [mcp_server](#read-from-a-connected-sourcemcp_server) (MCP Server Reader)

**Interface name:** SourceReading

**Selected:** [files](#read-from-a-connected-sourcefiles) (Local File Tree Reader)

**Authoritative metric id:** [metric-read-connected-sources](#metric-for-read-from-a-connected-source)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Knowledge:** text` to fill one): Knowledge.

### write-through-mcp

<!-- esoi-base: name=1bf63a2c approach=3f8c61e5 purpose=35a767eb description=e8c0c4ed out_of_scope=58d9eda7 measures_of_success=b56ec19c milestones=9fc7012d knowledge=03e938eb parameters=866ca0f6 inputs=7ad16908 outputs=10f962cc effects=a392e512 usage_notes=f92219c3 application_question=605cd0b1 problem_ids=7eeb2140 ideal_ids=218dc476 metric_ids=dca4eb78 implementations=10182ab8 interface_name=215d282c selected=10182ab8 authoritative_metric_id=dca4eb78 milestones_sentence=88605323 -->

> Chosen now: [MCP Operation Writer](#write-through-mcpmcp) (it is the one selected).

**Name:** Write through MCP

**Approach:** Permit a write to an external tool server only when it is on the write allowlist, and run it once with the exact arguments given.

**Purpose:** Carry out one named change on an external tool server, and only when an explicit allowlist permits that operation.

**Description:** A write to an outside tool server happens only when it is allowed. A change asked for in a request reaches it only as one of the operations that Carry out a system's operations lists, so that every change passes the same rules.

**Out of scope:** Reads from a tool server (read-from-a-connected-source does that), any operation that is not on the write allowlist, and deciding which change a request asks for (the planner and the consumer's own operations do that).

**Measures of success:** An allowed call reaches the client once with exact arguments, a disallowed call makes zero server calls, and server errors and dead connections come back as failed results with details recorded. Standing conditions: Guarantee that exactly the requested mutation runs once, and that anything off the allowlist is refused with no server call. Make every attempt auditable.

**Milestones:**
- allowlist-cases-passed [met=2026-10-22 | metric=metric-write-through-mcp@tier-3]
  - **Sentence:** Allowlist cases passed by the write adapter: 15 of 15, with every refused operation making zero server calls.
- allowed-writes-run [metric=metric-write-through-mcp@tier-3]
  - **Sentence:** Allowed writes run once with exact arguments on a live MCP server, recorded on the same cases.

**Knowledge:** A write allowlist is separate from any read allowlist, so being readable grants nothing here. A refused operation must never touch the server. Names are alias-prefixed so servers do not collide, and the planner may pass the prefixed or bare form. Real servers are not exercised in the offline arm.

**Parameters:** server (server alias and connection spec), write_allowlist (the write allowlist of tool names), timeout (the timeout)

**Inputs:** operation (an operation name, prefixed or bare, and its arguments), discovery_call (a discovery call for the writable catalogue)

**Outputs:** write_result (a write result with success, error and an audit detail of the tool, arguments and whether it executed), writable_operations (a list of writable operations with schemas)

**Effects:** external_write (one mutating call on the external server when allowed; no effect when refused)

**Usage notes:** List writable operations first, pick at most one, and escalate when refused or failed. Keep the write allowlist narrower than the read one.

**Application question:** What changes may the AI make with your connected tool?

**Problem ids:**
- [hprob-each-system-operation-is-wired-by-hand](#hprob-each-system-operation-is-wired-by-hand) (System operations wired by hand)

**Ideal ids:**
- [hideal-tools-chosen-by-category](../../SPECS.md#hideal-tools-chosen-by-category) (The best tool for each kind of task)

**Metric ids:**
- [metric-write-through-mcp](#metric-for-write-through-mcp)

**Implementations:**
- [mcp](#write-through-mcpmcp) (MCP Operation Writer)

**Interface name:** OperationWriting

**Selected:** [mcp](#write-through-mcpmcp) (MCP Operation Writer)

**Authoritative metric id:** [metric-write-through-mcp](#metric-for-write-through-mcp)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Tags:** text` to fill one): Tags.

## Implementations

### operate-connected-systems:mcp_operations

<!-- esoi-base: name=6d32f001 description=bbdf3a8a advantages=70591c7f disadvantages=37d61352 artifacts=8564f3ee solution_id=dbb129a2 -->

**Name:** One-Call MCP Write

**Description:** Picks at most one writable operation of an MCP server and its arguments in one model call and runs it.

**Advantages:** One round trip for a single write.

**Disadvantages:** Writes through operations, not files, so the file-edit cases cannot test it.

**Artifacts:**
- [hubofhubs/world/tools/connected_system_operations/mcp_operations.py](mcp_operations.py)

**Solution id:** [operate-connected-systems](#operate-connected-systems) (Operate connected systems)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### read-from-a-connected-source:files

<!-- esoi-base: name=4e825896 description=49778f25 advantages=617efe8e disadvantages=b27f224e artifacts=f88aef6b solution_id=0c36fe9c -->

**Name:** Local File Tree Reader

**Description:** Reads and greps files under one configured root using only regular expressions and directory walking, with no shell. It resolves paths through the shared containment check, skips secret-like, binary and oversize files, and returns partial hits within a wall-clock grep budget.

**Advantages:** Fast, dependency-free and strictly read-only, with a hard boundary that a write side can share, so there is one implementation of containment.

**Disadvantages:** Keyword and regex only, so a paraphrase misses. Huge trees return partial hits when the time budget runs out.

**Artifacts:**
- [hubofhubs/world/tools/file_reading/files_adapter.py](../file_reading/files_adapter.py)

**Solution id:** [read-from-a-connected-source](#read-from-a-connected-source) (Read from a connected source)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### read-from-a-connected-source:remote_files_adapter

<!-- esoi-base: name=7c29fb96 description=cc9377cd advantages=010a2642 disadvantages=e5f5d1f2 artifacts=604b6fdd solution_id=0c36fe9c -->

**Name:** Remote File Server Reader

**Description:** Reads files on another machine through a file-serving endpoint using the planner's ordinary file vocabulary, namespaced by alias. It refuses names without its alias before any network call, does not follow redirects, caps response size and never leaks the access token in errors.

**Advantages:** Extends the same read vocabulary to other machines with safe failure and no credential leakage, and search results can be pasted straight into a read.

**Disadvantages:** Every search costs a network round trip and so must be scoped. It depends on the remote server being reachable and, like the local reader, matches by pattern rather than meaning.

**Artifacts:**
- [hubofhubs/world/tools/file_reading/remote_files_adapter.py](../file_reading/remote_files_adapter.py)

**Solution id:** [read-from-a-connected-source](#read-from-a-connected-source) (Read from a connected source)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### read-from-a-connected-source:google_chat

<!-- esoi-base: name=cca0e7ba description=c8d53387 advantages=7392c8dc disadvantages=a158ce3e artifacts=341bb92b solution_id=0c36fe9c -->

**Name:** Chat Conversation Reader

**Description:** Lists spaces, pulls recent messages and groups them into conversations by thread or space, exposing them through read, search and query, with optional pre-flight assembly. Auth is injected and failures come back as error observations.

**Advantages:** Lets answers draw on discussion that never reached a document, and supports incremental fetch of messages since a point in time.

**Disadvantages:** Chat is noisy, so relevance depends on good scoping, and it needs a delegated-access service identity. Reading is bounded by what the credential may see.

**Artifacts:**
- [hubofhubs/world/tools/connected_system_operations/google_chat_adapter.py](google_chat_adapter.py)

**Solution id:** [read-from-a-connected-source](#read-from-a-connected-source) (Read from a connected source)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### read-from-a-connected-source:google_drive

<!-- esoi-base: name=c1bd15fd description=b3f3cbc0 advantages=f5dc7f13 disadvantages=1aea6a74 artifacts=867cea89 solution_id=0c36fe9c -->

**Name:** Drive Document Reader

**Description:** Lists folders and reads file text from a workspace drive (documents, sheets, PDFs, plain text) through the standard retrieval surface, with injected auth and lazy PDF support. Unsupported types and permission errors return error observations.

**Advantages:** Brings shared documents into the planner's reach without copying them, and failures never break the loop.

**Disadvantages:** Drive offers no search here, so the policy is to list and read, which scales poorly on large folders. PDF text depends on an optional package.

**Artifacts:**
- [hubofhubs/world/tools/connected_system_operations/google_drive_adapter.py](google_drive_adapter.py)

**Solution id:** [read-from-a-connected-source](#read-from-a-connected-source) (Read from a connected source)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### read-from-a-connected-source:notion

<!-- esoi-base: name=6efb4e38 description=3307ea40 advantages=8f4ddf3f disadvantages=ee5b7514 artifacts=89ae36f5 solution_id=0c36fe9c -->

**Name:** Notion Database Reader

**Description:** A read-only adapter over a configured set of Notion databases: list them, query rows with simple filters, read a page's properties and bounded block text, and search across rows. Auth is injected, only configured databases may be read, and only reads can be sent.

**Advantages:** Two locks make it incapable of writing, and it grounds answers in structured team records the other sources do not hold.

**Disadvantages:** Locates rows by title and properties rather than body text, so content inside a page is hard to find. It depends on a pinned API version and the integration's access.

**Artifacts:**
- [hubofhubs/world/tools/connected_system_operations/notion_adapter.py](notion_adapter.py)

**Solution id:** [read-from-a-connected-source](#read-from-a-connected-source) (Read from a connected source)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### read-from-a-connected-source:composite

<!-- esoi-base: name=10276dd1 description=392954bf advantages=67cbe0d4 disadvantages=9f2417e5 artifacts=4a559832 solution_id=0c36fe9c -->

**Name:** Parallel Multi-Source Composite

**Description:** Runs a list of source readers in separate threads and merges the results: reads grouped by source and path, searches deduplicated, queries combined with source attribution, and discovery merged. For named reads it tries each member and keeps the first non-error answer.

**Advantages:** A single reader slot reaches every source, and one slow or failing member does not stop the others. Source attribution lets the planner cite where evidence came from.

**Disadvantages:** Unscoped searches are broadcast to every member, which costs more when a member is remote or paid. Merge rules are simple, so ranking across sources is not relevance-aware.

**Artifacts:**
- [hubofhubs/world/tools/connected_system_operations/composite_retrieval_adapter.py](composite_retrieval_adapter.py)

**Solution id:** [read-from-a-connected-source](#read-from-a-connected-source) (Read from a connected source)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### read-from-a-connected-source:mcp_server

<!-- esoi-base: name=e1440c41 description=6ac911b0 advantages=ee90ae5e disadvantages=0f80f71d artifacts=d252ca3f solution_id=0c36fe9c -->

**Name:** MCP Server Reader

**Description:** Maps the discovery and read surface onto one MCP server: resources list and read for sources and sections, tools list and describe for operations, and tool calls for queries gated by an explicit allowlist. Every name is prefixed with an alias so servers never collide.

**Advantages:** Reaches any MCP-speaking system without bespoke code, and the allowlist keeps a tool it was not granted from ever being called.

**Disadvantages:** Search is delegated to the server so its quality varies, and plain regex search is not supported. It is read-only by design, so mutations need an operation writer.

**Artifacts:**
- [hubofhubs/world/tools/connected_system_operations/mcp_retrieval_adapter.py](mcp_retrieval_adapter.py)

**Solution id:** [read-from-a-connected-source](#read-from-a-connected-source) (Read from a connected source)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### write-through-mcp:mcp

<!-- esoi-base: name=842902a6 description=af8676a9 advantages=9c75519c disadvantages=59e218dd artifacts=78368714 solution_id=8cbf8275 -->

**Name:** MCP Operation Writer

**Description:** Lists the allow-listed subset of a server's tools as writable operations and executes one by name through the client, refusing anything off the allowlist before the network, with alias namespacing and an audit detail on every result.

**Advantages:** Strong guard and full auditability for each attempt, sharing a connection with the read adapter while keeping a separate policy.

**Disadvantages:** Allowlist hygiene is on the host, and a call is not idempotent, so a retry after an ambiguous failure could repeat a mutation.

**Artifacts:**
- [hubofhubs/world/tools/connected_system_operations/mcp_write_adapter.py](mcp_write_adapter.py)

**Solution id:** [write-through-mcp](#write-through-mcp) (Write through MCP)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

## Metrics

### Metric for Operate connected systems

<!-- esoi-base: purpose=4da7edee limitations=13fd8892 cascading_conditionals=b138bf67 formula=392bb512 solution_ids=dbb129a2 measuring_solution_ids=dff9f50a ideal_ids=218dc476 parent_metric_ids=dccdef10 -->

**Metric id:** metric-connected-system-operations · **Measures:** [operate-connected-systems](#operate-connected-systems)

**Formula:** [(measurement-harness, 0.5), (build-a-world-for-a-request-to-act-on, 0.5)]

> **Measured by:**
>
> - **measurement-harness** ([measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness))
> - **Build a world for a request to act on** ([build-a-world-for-a-request-to-act-on](../../../self/integrity/measuring_methods/SPECS.md#build-a-world-for-a-request-to-act-on)): Build the accounts, records and outside services a request acts on and run the request end to end in them.

**Purpose:** Draft: no cases or runs exist yet.

**Limitations:** Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:**
- idea [kind=idea | scale=default | tier=1]
- offline [real=no | gate=all-pass | tier=2]
- one [sample=sample:1 | real=yes | gate=all-pass | tier=3]

**Solution ids:**
- [operate-connected-systems](#operate-connected-systems) (Operate connected systems)

**Measuring solution ids:**
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [build-a-world-for-a-request-to-act-on](../../../self/integrity/measuring_methods/SPECS.md#build-a-world-for-a-request-to-act-on) (Build a world for a request to act on)

**Ideal ids:**
- [hideal-tools-chosen-by-category](../../SPECS.md#hideal-tools-chosen-by-category) (The best tool for each kind of task)

**Parent metric ids:**
- [metric-the-tools](../../SPECS.md#metric-for-use-the-best-tool-of-each-category-the-tools)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters, Command.

### Metric for Read from a connected source

<!-- esoi-base: purpose=ef98ec9e limitations=13fd8892 cascading_conditionals=4a64665a formula=99ce181c solution_ids=0c36fe9c measuring_solution_ids=ef3edf3e ideal_ids=218dc476 command=6864b254 parent_metric_ids=dccdef10 -->

**Metric id:** metric-read-connected-sources · **Measures:** [read-from-a-connected-source](#read-from-a-connected-source)

**Formula:** [(measurement-harness, 0.5), (scripted-check, 0.5)]

> **Measured by:**
>
> - **measurement-harness** ([measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness))
> - **scripted-check** ([scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check))

**Purpose:** Conformance cases written here over fake servers and temporary folders: reads and searches stay inside the source, no credential is printed, a failure is an error observation. Cannot see: the live services themselves (a live check needs real credentials).

**Limitations:** Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:** offline [sample=full | real=no | gate=all-pass | tier=2]

**Solution ids:**
- [read-from-a-connected-source](#read-from-a-connected-source) (Read from a connected source)

**Measuring solution ids:**
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)

**Ideal ids:**
- [hideal-tools-chosen-by-category](../../SPECS.md#hideal-tools-chosen-by-category) (The best tool for each kind of task)

**Command:** python3 -m pytest hubofhubs/world/tools/file_reading/tests hubofhubs/world/tools/connected_system_operations/tests/test_notion_adapter.py hubofhubs/world/tools/connected_system_operations/tests/test_google_drive_adapter.py; esoi run read_connected_sources --impl chat_threads; esoi run read_connected_sources --impl drive_files; esoi run read_connected_sources --impl notion_pages; esoi run read_connected_sources --impl remote_files; esoi run read_connected_sources --impl mcp_server

**Parent metric ids:**
- [metric-the-tools](../../SPECS.md#metric-for-use-the-best-tool-of-each-category-the-tools)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters.

### Metric for Write through MCP

<!-- esoi-base: purpose=52831360 cascading_conditionals=2b4e5f28 formula=99ce181c solution_ids=8cbf8275 measuring_solution_ids=ef3edf3e ideal_ids=218dc476 command=afb3e2e5 parent_metric_ids=dccdef10 -->

**Metric id:** metric-write-through-mcp · **Measures:** [write-through-mcp](#write-through-mcp)

**Formula:** [(measurement-harness, 0.5), (scripted-check, 0.5)]

> **Measured by:**
>
> - **measurement-harness** ([measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness))
> - **scripted-check** ([scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check))

**Purpose:** The pass rate, passed cases out of cases run, of the live implementation on the rule's cases, recorded as a row of the results file pinned to the commit and the cases hash; a rule holds or does not, so the implementations are never ranked and a deliberately broken baseline must fail the same cases. Cannot see: Real MCP servers are not exercised; the fake is at the client seam.

**Cascading conditionals:**
- idea [kind=idea | scale=default | tier=1]
- offline [sample=full | real=no | gate=all-pass | tier=2]
- one [sample=sample:1 | real=yes | gate=all-pass | tier=3]

**Solution ids:**
- [write-through-mcp](#write-through-mcp) (Write through MCP)

**Measuring solution ids:**
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)

**Ideal ids:**
- [hideal-tools-chosen-by-category](../../SPECS.md#hideal-tools-chosen-by-category) (The best tool for each kind of task)

**Command:** esoi run write_through_mcp --impl allowlist_writer

**Parent metric ids:**
- [metric-the-tools](../../SPECS.md#metric-for-use-the-best-tool-of-each-category-the-tools)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Limitations, Expiration, Parameters.
