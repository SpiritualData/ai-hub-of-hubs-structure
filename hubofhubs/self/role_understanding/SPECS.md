# Specifications of role_understanding

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [The Self](../SPECS.md#self)

## Solutions

### define-each-parts-role

<!-- esoi-base: name=47d8a2a0 approach=e452b8b4 purpose=ea4342e9 description=1c0779c6 out_of_scope=5ea61a86 measures_of_success=23186512 milestones=3bed7480 parameters=903ea500 inputs=be755521 outputs=55b1b466 effects=8a3dd90a usage_notes=a782e37c application_question=3e8fe3b9 problem_ids=1a70e96e ideal_ids=2c65e75c metric_ids=9f07e158 implementations=6b546f0f interface_name=142d9e5c selected=8dcd5d2f authoritative_metric_id=9f07e158 milestones_sentence=fb3c5062 -->

> Chosen now: [Role Checked against the Part's Calls](#define-each-parts-rolechecked_role) (it is the one selected and it leads the metric, 13 of 13 cases).

**Name:** Define each part's role

**Approach:** State each part's role as data the part and the Assembler can read, and compare what a part does with the role it states.

**Purpose:** Give every part a role in the whole that the part and the Assembler can both read.

**Description:** Each part of the system knows what it is for, what it hands on and what it leaves to the others, so no part does another part's work or hides a failure of its own.

**Out of scope:** Building the parts, and deciding which arm of a part is best.

**Measures of success:** A part's behaviour matches the role the whole gives it.

**Milestones:**
- part-s-behaviour [metric=metric-role-understanding@tier-2]
  - **Sentence:** A part's behaviour matches the role the whole gives it (metric-role-understanding).

**Parameters:** None.

**Inputs:** part_id (the id of a part)

**Outputs:**
- role (the role of a part: purpose, what it is not responsible for, who owns that, read from its record)
- contradictions (with the checking arm, the contradictions the role has with the part's records and code)

**Effects:** read_only (reads the hub's records and the code of the part it states a role for; writes nothing and calls no other part)

**Usage notes:** Two arms: the recorded role, and the role checked against the part's calls; selected by the metric.

**Application question:** What part of the system do you want to understand the role of?

**Problem ids:**
- [hprob-parts-forget-their-role](../SPECS.md#hprob-parts-forget-their-role) (Parts forget their role)

**Ideal ids:**
- [hideal-every-part-knows-its-role](../SPECS.md#hideal-every-part-knows-its-role) (Every part knows its role)

**Metric ids:**
- [metric-role-understanding](#metric-for-define-each-parts-role)

**Implementations:**
- [recorded_role](#define-each-parts-rolerecorded_role) (Role as the Record States It)
- [checked_role](#define-each-parts-rolechecked_role) (Role Checked against the Part's Calls)

**Interface name:** RoleUnderstanding

**Selected:** [checked_role](#define-each-parts-rolechecked_role) (Role Checked against the Part's Calls)

**Authoritative metric id:** [metric-role-understanding](#metric-for-define-each-parts-role)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Knowledge:** text` to fill one): Knowledge, Tags.

## Implementations

### define-each-parts-role:recorded_role

<!-- esoi-base: name=1dd5ec2c description=536b48f6 advantages=01930346 disadvantages=12574c3c artifacts=b8adf46e solution_id=95893db8 -->

**Name:** Role as the Record States It

**Description:** States a part's purpose, what it is not responsible for and who owns that, word for word from the part's own row, and says so when no record knows the part.

**Advantages:** Free and instant; a part and the Assembler read the same words the owner wrote.

**Disadvantages:** Cannot tell when the words disagree with what the part does: the bound the checking arm has to beat.

**Artifacts:**
- [hubofhubs/self/role_understanding/roles.py](roles.py)

**Solution id:** [define-each-parts-role](#define-each-parts-role) (Define each part's role)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### define-each-parts-role:checked_role

<!-- esoi-base: name=95b17c91 description=29b0f52b advantages=7bc3d01b disadvantages=e97cd0cf artifacts=b8adf46e solution_id=95893db8 -->

**Name:** Role Checked against the Part's Calls

**Description:** States the recorded role and adds the contradictions it has with the part's records and code: an owner that names no solution, a part that names itself as owner, and a call its code makes to a solution it neither uses nor delegates to.

**Advantages:** Shows a part doing another part's work, or an owner nobody can find, before the whole is judged from the user's seat.

**Disadvantages:** Reads the literal solution ids of take calls only: a call whose id is computed is not seen; the role words themselves are not judged.

**Artifacts:**
- [hubofhubs/self/role_understanding/roles.py](roles.py)

**Solution id:** [define-each-parts-role](#define-each-parts-role) (Define each part's role)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

## Metrics

### Metric for Define each part's role

<!-- esoi-base: purpose=faab4990 limitations=13fd8892 cascading_conditionals=d0d53fab formula=1f00d1f7 cascading_conditionals_when=7d65058f solution_ids=95893db8 measuring_solution_ids=3fbb6d3b ideal_ids=2c65e75c command=03788a93 parent_metric_ids=af5ead85 -->

**Metric id:** metric-role-understanding · **Measures:** [define-each-parts-role](#define-each-parts-role)

**Formula:** [(measurement-harness, 0.3333), (scripted-check, 0.3333), (resource-metering, 0.3333)]

> **Measured by:**
>
> - **measurement-harness** ([measurement-harness](../integrity/measuring_methods/SPECS.md#measurement-harness))
> - **scripted-check** ([scripted-check](../integrity/measuring_methods/SPECS.md#scripted-check))
> - **resource-metering** ([resource-metering](../integrity/measuring_methods/SPECS.md#resource-metering))

**Purpose:** A written case set (evaluation/role_understanding/build_cases.py): the role of written records read back word for word (origin: written from the records format), a part no record knows, which must come back unstated, and written sets of records and code (origin: written from esoi rules S48 and S50) in which an honest checker reports exactly the expected contradictions, consistent twins included. One number: the share of cases that match, balanced with cost and time by [balance.role_understanding] (the library's default weights, fixed before any arm was scored). No model call, no network. Cannot see: The record cases are the hub's own words read back, so they show an arm does not distort or invent a role, not that the role is right; whether a stated role is the right one is for a person, and a model arm that judges the words is not built or run.

**Limitations:** Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:**
- free [sample=full | real=no | gate=competitive | tier=2]
  - **When:** the arms were recorded on the same cases

**Solution ids:**
- [define-each-parts-role](#define-each-parts-role) (Define each part's role)

**Measuring solution ids:**
- [measurement-harness](../integrity/measuring_methods/SPECS.md#measurement-harness)
- [scripted-check](../integrity/measuring_methods/SPECS.md#scripted-check)
- [resource-metering](../integrity/measuring_methods/SPECS.md#resource-metering)

**Ideal ids:**
- [hideal-every-part-knows-its-role](../SPECS.md#hideal-every-part-knows-its-role) (Every part knows its role)

**Command:** esoi run role_understanding --impl recorded_role; esoi run role_understanding --impl checked_role

**Parent metric ids:**
- [metric-the-self](../../SPECS.md#metric-for-run-the-parts-as-one-whole-the-self)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters.
