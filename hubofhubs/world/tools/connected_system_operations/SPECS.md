# Specifications of connected_system_operations

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Using the tools of the outside world](../SPECS.md#tools)

## Problems

### hprob-each-system-operation-is-wired-by-hand

<!-- esoi-base: name=f4ab81c4 description=c74cdb2f who_has_it=6b960c62 significance=8e9d7a1d impediment=671f31a2 workarounds=e0253512 solution_ids=f059c7d4 ideal_ids=218dc476 parent_problem_ids=64e5f6f4 -->

**Name**: System operations wired by hand

**Description**: Most products wire each connected system's operations by hand.

**Who has it**: Teams that connect an AI to the systems they already use.

**Significance**: Each connection is code to write, secure and keep current.

**Impediment**: Systems expose operations in different ways.

**Workarounds**: A hand-written client per system, and MCP servers, which cover some systems but leave each product to choose and call the operations.

**Solution ids**:
- [connected-system-operations](#connected-system-operations) (Connected System Operations)

**Ideal ids**:
- [hideal-tools-chosen-by-category](../../SPECS.md#hideal-tools-chosen-by-category) (The best tool for each kind of task)

**Parent problem ids**:
- [HP2](../../../SPECS.md#hp2) (Parts not compared on the job at hand)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints.

## Solutions

### connected-system-operations

<!-- esoi-base: name=01f6b3b6 description=c03a9f76 purpose=b60cf88a approach=1bbafed2 out_of_scope=f9c7dd0a measures_of_success=07865934 milestones=58e82455 tags=51262688 parameters=f33c6944 inputs=88713f31 outputs=b5d2d283 effects=1e99a5d0 usage_notes=193d920c application_question=11d9bf58 problem_ids=43a90f2f ideal_ids=218dc476 metric_ids=d1d4915a implementations=65715ea9 interface_name=d9382d5d authoritative_metric_id=d1d4915a delegates_to=f00aa833 milestones_sentence=2789a435 -->

> No implementation is selected yet.

**Name**: Connected System Operations

**Description**: Calls an operation of a connected system, such as a write through an MCP server. A consumer that declares its own system's operations (for example a product's operations tool) supplies that as another alternative of the same job.

**Purpose**: Carry out an operation of a connected system on the AI's behalf.

**Approach**: Call one write operation of a connected system through its protocol, with the operation named by the goal, and report the result; nothing else is changed.

**Out of scope**: Deciding to call it (the Planner and Delegation do that), the system's enduring integrations (Hands does that) and editing files (File Editing does that).

**Measures of success**: A called operation does what was asked and nothing else.

**Milestones**:
- called-operation-does [metric=metric-connected-system-operations@tier-3]
  - **Sentence**: A called operation does what was asked and nothing else (authoritative metric metric-connected-system-operations).

**Tags**: consumer-provided

**Parameters**: model, max_turns, run_id and context_preamble, all optional; the writer the arm may use is a constructor argument.

**Inputs**: A goal naming the operation wanted in the connected system, and a brief that says when it is done.

**Outputs**: The result of the operation, or the reason it was declined.

**Effects**: Changes files or calls a write operation inside the writer the consumer grants; nothing changes when the arm declines.

**Usage notes**: Call hubofhubs.run('connected-system-operations', {'goal': ..., 'brief': ...}); the model or writer the arm needs is a constructor argument the consumer provides.

**Application question**: What should be changed in your connected system, and how will you know it was?

**Problem ids**:
- [hprob-each-system-operation-is-wired-by-hand](#hprob-each-system-operation-is-wired-by-hand) (System operations wired by hand)
- [HP2](../../../SPECS.md#hp2) (Parts not compared on the job at hand)
- [HP5](../../../SPECS.md#hp5) (Parts not judged by what they add to the whole)
- [hprob-harness-dear-and-slow-on-the-subscription](../../SPECS.md#hprob-harness-dear-and-slow-on-the-subscription) (Agent harness costly and slow on a subscription)

**Ideal ids**:
- [hideal-tools-chosen-by-category](../../SPECS.md#hideal-tools-chosen-by-category) (The best tool for each kind of task)

**Metric ids**:
- [metric-connected-system-operations](#metric-connected-system-operations)

**Implementations**:
- [mcp_operations](#connected-system-operationsmcp_operations) (One-call MCP write)

**Interface name**: ConnectedOperating

**Authoritative metric id**: [metric-connected-system-operations](#metric-connected-system-operations)

**Delegates to**:
- [planner](../../../intelligence/mind/planner/SPECS.md#planner) (Planner)
- [delegation](../../../intelligence/mind/delegation/SPECS.md#delegation) (Delegation)
- [hands](../../../body/hands/SPECS.md#hands) (Hands)
- [file-editing](../file_editing/SPECS.md#file-editing) (File Editing)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Knowledge**: text` to fill one): Knowledge, Selected, Change driver.

## Implementations

### connected-system-operations:mcp_operations

<!-- esoi-base: solution_id=f059c7d4 name=ef65d380 description=bbdf3a8a advantages=70591c7f disadvantages=37d61352 artifacts=8564f3ee -->

**Solution id**: [connected-system-operations](#connected-system-operations) (Connected System Operations)

**Name**: One-call MCP write

**Description**: Picks at most one writable operation of an MCP server and its arguments in one model call and runs it.

**Advantages**: One round trip for a single write.

**Disadvantages**: Writes through operations, not files, so the file-edit cases cannot test it.

**Artifacts**:
- [hubofhubs/world/tools/connected_system_operations/mcp_operations.py](mcp_operations.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

## Metrics

### metric-connected-system-operations

<!-- esoi-base: record=4da7edee cascading_conditionals=b138bf67 solution_ids=f059c7d4 measuring_solution_ids=fdabbdf9 parameters=df019ed2 ideal_ids=218dc476 parent_metric_ids=dccdef10 -->

**Name**:

**Purpose**:

**Record**: Draft: no cases or runs exist yet.

**Cascading conditionals**:
- idea [kind=idea | scale=default | tier=1]
- offline [real=no | gate=all-pass | tier=2]
- one [sample=sample:1 | real=yes | gate=all-pass | tier=3]

**Solution ids**:
- [connected-system-operations](#connected-system-operations) (Connected System Operations)

**Measuring solution ids**:
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [built-world](../../SPECS.md#built-world) (Built World)

**Parameters**: {"measurement-harness": "Draft, no cases or runs yet. Intended pass rule: a called operation does what was asked and nothing else.", "built-world": "Each case's built state is a connected system built from recorded responses, with the expected change of the operation and the forbidden changes (nothing else). No cases are written yet."}

**Ideal ids**:
- [hideal-tools-chosen-by-category](../../SPECS.md#hideal-tools-chosen-by-category) (The best tool for each kind of task)

**Parent metric ids**:
- [metric-the-tools](../../SPECS.md#metric-the-tools)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration, Command.
