# Specifications of role_understanding

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [The parts working as one whole](../SPECS.md#self)

## Solutions

### role-understanding

<!-- esoi-base: name=2db48e76 description=1c0779c6 purpose=ea4342e9 approach=e452b8b4 out_of_scope=5ea61a86 measures_of_success=23186512 milestones=3bed7480 parameters=903ea500 inputs=23ab19db outputs=025a36bf effects=df3132ce usage_notes=a782e37c application_question=3e8fe3b9 problem_ids=1a70e96e ideal_ids=2c65e75c metric_ids=9f07e158 implementations=6b546f0f interface_name=142d9e5c selected=8dcd5d2f authoritative_metric_id=9f07e158 delegates_to=1ca89e86 milestones_sentence=fb3c5062 -->

> Chosen now: [Role checked against the part's calls](#role-understandingchecked_role) (it is the one selected and the metric determines it best, 13 of 13 cases).

**Name**: Role Understanding

**Description**: Each part of the system knows what it is for, what it hands on and what it leaves to the others, so no part does another part's work or hides a failure of its own.

**Purpose**: Give every part a role in the whole that the part and the Assembler can both read.

**Approach**: State each part's role as data the part and the Assembler can read, and compare what a part does with the role it states.

**Out of scope**: Building the parts, and deciding which arm of a part is best.

**Measures of success**: A part's behaviour matches the role the whole gives it.

**Milestones**:
- part-s-behaviour [metric=metric-role-understanding@tier-2]
  - **Sentence**: A part's behaviour matches the role the whole gives it (metric-role-understanding).

**Parameters**: None.

**Inputs**: The id of a part.

**Outputs**: The role of a part (purpose, what it is not responsible for, who owns that) read from its record, and with the checking arm the contradictions the role has with the part's records and code.

**Effects**: Reads the hub's records and the code of the part it states a role for; writes nothing and calls no other part.

**Usage notes**: Two arms: the recorded role, and the role checked against the part's calls; selected by the metric.

**Application question**: What part of the system do you want to understand the role of?

**Problem ids**:
- [hprob-parts-forget-their-role](../SPECS.md#hprob-parts-forget-their-role) (Parts forget their role)

**Ideal ids**:
- [hideal-every-part-knows-its-role](../SPECS.md#hideal-every-part-knows-its-role) (Every part knows its role)

**Metric ids**:
- [metric-role-understanding](#metric-role-understanding)

**Implementations**:
- [recorded_role](#role-understandingrecorded_role) (Role as the record states it)
- [checked_role](#role-understandingchecked_role) (Role checked against the part's calls)

**Interface name**: RoleUnderstanding

**Selected**: [checked_role](#role-understandingchecked_role) (Role checked against the part's calls)

**Authoritative metric id**: [metric-role-understanding](#metric-role-understanding)

**Delegates to**:
- [assembler](../assembler/SPECS.md#assembler) (Assembler)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Knowledge**: text` to fill one): Knowledge, Tags, Change driver.

## Implementations

### role-understanding:recorded_role

<!-- esoi-base: solution_id=80b67de9 name=9e9489fc description=536b48f6 advantages=01930346 disadvantages=12574c3c artifacts=b8adf46e -->

**Solution id**: [role-understanding](#role-understanding) (Role Understanding)

**Name**: Role as the record states it

**Description**: States a part's purpose, what it is not responsible for and who owns that, word for word from the part's own row, and says so when no record knows the part.

**Advantages**: Free and instant; a part and the Assembler read the same words the owner wrote.

**Disadvantages**: Cannot tell when the words disagree with what the part does: the bound the checking arm has to beat.

**Artifacts**:
- [hubofhubs/self/role_understanding/roles.py](roles.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### role-understanding:checked_role

<!-- esoi-base: solution_id=80b67de9 name=f2962486 description=29b0f52b advantages=7bc3d01b disadvantages=e97cd0cf artifacts=b8adf46e -->

**Solution id**: [role-understanding](#role-understanding) (Role Understanding)

**Name**: Role checked against the part's calls

**Description**: States the recorded role and adds the contradictions it has with the part's records and code: an owner that names no solution, a part that names itself as owner, and a call its code makes to a solution it neither uses nor delegates to.

**Advantages**: Shows a part doing another part's work, or an owner nobody can find, before the whole is judged from the user's seat.

**Disadvantages**: Reads the literal solution ids of take calls only: a call whose id is computed is not seen; the role words themselves are not judged.

**Artifacts**:
- [hubofhubs/self/role_understanding/roles.py](roles.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

## Metrics

### metric-role-understanding

<!-- esoi-base: record=faab4990 cascading_conditionals=d0d53fab cascading_conditionals_when=7d65058f solution_ids=80b67de9 measuring_solution_ids=3fbb6d3b parameters=0855fad5 ideal_ids=2c65e75c command=03788a93 parent_metric_ids=af5ead85 -->

**Name**:

**Purpose**:

**Record**: A written case set (evaluation/role_understanding/build_cases.py): the role of written records read back word for word (origin: written from the records format), a part no record knows, which must come back unstated, and written sets of records and code (origin: written from esoi rules S48 and S50) in which an honest checker reports exactly the expected contradictions, consistent twins included. One number: the share of cases that match, balanced with cost and time by [balance.role_understanding] (the library's default weights, fixed before any arm was scored). No model call, no network. Cannot see: The record cases are the hub's own words read back, so they show an arm does not distort or invent a role, not that the role is right; whether a stated role is the right one is for a person, and a model arm that judges the words is not built or run.

**Cascading conditionals**:
- free [sample=full | real=no | gate=competitive | tier=2]
  - **When**: the arms were recorded on the same cases

**Solution ids**:
- [role-understanding](#role-understanding) (Role Understanding)

**Measuring solution ids**:
- [measurement-harness](../integrity/measuring_methods/SPECS.md#measurement-harness)
- [scripted-check](../integrity/measuring_methods/SPECS.md#scripted-check)
- [resource-metering](../integrity/measuring_methods/SPECS.md#resource-metering)

**Parameters**: {"measurement-harness": "A case passes when its result matches: the role of written records read back word for word, a part no record knows (which must come back unstated), and written sets of records and code in which an honest checker reports exactly the expected contradictions, consistent twins included. A part's behaviour matches the role the whole gives it. No model call, no network.", "scripted-check": "Promises: a role is read back without distortion or invention; contradictions are reported exactly. One script per case, from the records format and esoi rules S48 and S50. Held-out scripts, written after the implementation last changed by someone other than its implementer: none recorded yet. A script that involves timing, injected failure or concurrency is repeated and fails if its runs disagree. A clause with no script is reported.", "resource-metering": "Per case at most $0.001 and 1 seconds ([balance.role_understanding] in esoi.toml); an arm that spends the whole of either gets zero for it."}

**Ideal ids**:
- [hideal-every-part-knows-its-role](../SPECS.md#hideal-every-part-knows-its-role) (Every part knows its role)

**Command**: esoi run role_understanding --impl recorded_role; esoi run role_understanding --impl checked_role

**Parent metric ids**:
- [metric-the-self](../../SPECS.md#metric-the-self)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration.
