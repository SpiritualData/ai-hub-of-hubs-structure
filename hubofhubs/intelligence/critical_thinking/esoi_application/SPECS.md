# Specifications of esoi_application

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Holding a request to a measure by reasoned judgement](../SPECS.md#critical_thinking)

## Solutions

### esoi-application

<!-- esoi-base: name=eabd5794 description=362ae60e purpose=ef78550f approach=ed104934 out_of_scope=9aa43358 measures_of_success=483f544a milestones=4ef0b460 parameters=903ea500 inputs=ad7a99ed outputs=9898ae72 effects=a69ea06c usage_notes=85a04b19 application_question=9fc0cd8b problem_ids=e761637b ideal_ids=bd0f7f38 metric_ids=14ff016c implementations=c1fd3e07 interface_name=e89735e3 selected=ddae6223 authoritative_metric_id=14ff016c delegates_to=5e205189 milestones_sentence=ca1b22da -->

> Chosen now: [Record field edit](#esoi-applicationrecord_field_edit) (it is the one selected and it leads the metric, 10 of 10 cases).

**Name**: ESOI Application

**Description**: Applies a proposed change to the specs and metrics of the system, as an edit to one field of one record and never as a longer prompt, so what a request needs becomes a measured specification.

**Purpose**: Carry a proposed change into the system's own specifications exactly as proposed.

**Approach**: Find the specification and field a change names, write it through the structure's own writer as the author it came from, and say what changed or why it was refused.

**Out of scope**: Choosing the metric for a request (Metric Translation does that), proposing edits from feedback (Feedback Learning does that) and deciding whether anyone is asked first (Judgment Calls does that).

**Measures of success**: A proposed edit changes exactly the field it names, and a refused one changes nothing.

**Milestones**:
- writes-as-its-author [metric=metric-esoi-application@tier-2]
  - **Sentence**: An edit is written through the structure's own writer with its author named, a field a person wrote is refused unless that person replaces it, and a milestone's latest work is rewritten whole.
- proposed-edit-changes [metric=metric-esoi-application@tier-2]
  - **Sentence**: A proposed edit changes exactly the field it names, and an edit that cannot be applied is refused and changes nothing (metric-esoi-application).

**Parameters**: None.

**Inputs**: A proposed change to a spec, a metric, a quality profile or another ESOI record, and optionally the subject whose records it concerns.

**Outputs**: What changed (table, target, field, before and after, or the record created or already there), that it is proposed and waiting for approval, or why the change was refused.

**Effects**: Edits the records at the records location it was given (a RecordsSource: tables in memory by default, the rows of a service for a consumer that keeps them there); writing in-memory tables back to files is the caller's.

**Usage notes**: Construct with the records as `{table: {id: row}}` (problems, ideals, solutions, implementations, metrics, profiles), or with a `source` (a RecordsSource: `read(subject)` and `apply(edit)`) that says where the consumer's records live; call `apply` with a change from Feedback Learning or an `edit` of the same shape: a field edit (`spec_edit`, `metric_edit`, `problem_edit`, `ideal_edit`, `implementation_edit`, `quality_profile_edit`), or an ensure-one addition (`record_add` with a table, a key and fields; `milestone_add` with a solution, the milestone sentence and its metric). A result is applied, proposed (held for approval, not done) or refused with the reason. Beside the arm, `elicit(request, interface, ask, known)`, `interface_of(row)`, `use_record(solution_id, values, certainty, by)`, `open_to_experiment(record)` and `certainty_from_words(text, ask)` (all in `hubofhubs.api`) turn a request into a structured use of a solution: they take the values the person already gave, ask only the missing part of the solution's Application Question, and record the answer and a five-level certainty (`CERTAINTY_SCALE`) per use, never in the specification.

**Application question**: What change do you want made to your specifications, and what subject do they belong to?

**Problem ids**:
- [hprob-goal-not-turned-into-a-metric](../SPECS.md#hprob-goal-not-turned-into-a-metric) (Goal not turned into a metric)

**Ideal ids**:
- [hideal-every-request-has-a-target](../SPECS.md#hideal-every-request-has-a-target) (Every request has a target)

**Metric ids**:
- [metric-esoi-application](#metric-esoi-application)

**Implementations**:
- [record_field_edit](#esoi-applicationrecord_field_edit) (Record field edit)
- [append_to_description](#esoi-applicationappend_to_description) (Append to description)

**Interface name**: EsoiApplying

**Selected**: [record_field_edit](#esoi-applicationrecord_field_edit) (Record field edit)

**Authoritative metric id**: [metric-esoi-application](#metric-esoi-application)

**Delegates to**:
- [metric-translation](../metric_translation/SPECS.md#metric-translation) (Metric Translation)
- [feedback-learning](../../../consciousness/feedback_learning/SPECS.md#feedback-learning) (Feedback Learning)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Knowledge**: text` to fill one): Knowledge, Tags, Change driver.

## Implementations

### esoi-application:append_to_description

<!-- esoi-base: solution_id=21aff281 name=2e0505f4 description=6ac68a78 advantages=35aea476 disadvantages=d5aae6d2 artifacts=03089aba -->

**Solution id**: [esoi-application](#esoi-application) (ESOI Application)

**Name**: Append to description

**Description**: Adds the change as a sentence to the end of the record's description: the longer-prompt way, where each correction makes the text longer and no field is edited.

**Advantages**: Accepts any change, whatever it names.

**Disadvantages**: Appends instead of editing, so each correction makes the description longer and the field it concerns is unchanged: the longer-prompt baseline the edit has to beat.

**Artifacts**:
- [hubofhubs/intelligence/critical_thinking/esoi_application/apply.py](apply.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### esoi-application:record_field_edit

<!-- esoi-base: solution_id=21aff281 name=6b35552f description=df6ec2ad advantages=96df4919 disadvantages=d891a3ca artifacts=03089aba -->

**Solution id**: [esoi-application](#esoi-application) (ESOI Application)

**Name**: Record field edit

**Description**: Sets the one field a change names on the one record it names, or adds one record or milestone once (ensure-one), in the table its kind belongs to (problems, ideals, solutions, implementations, metrics, quality profiles), at the records location it is given. It refuses a change whose target, field or kind does not exist, whose value is empty or carries an em dash, and says why; a refused change leaves every record as it was, and a change the location holds for a person's approval is reported as proposed, never as applied.

**Advantages**: Edits exactly the field named, says what it was before and after, and refuses a change that cannot be applied while leaving every record as it was.

**Disadvantages**: Applies one field or one record per change, so a change that spans several records is several changes.

**Artifacts**:
- [hubofhubs/intelligence/critical_thinking/esoi_application/apply.py](apply.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

## Metrics

### metric-esoi-application

<!-- esoi-base: record=5eda4bb5 cascading_conditionals=d0d53fab cascading_conditionals_when=ad1bda31 solution_ids=21aff281 measuring_solution_ids=3fbb6d3b parameters=c2275d8a ideal_ids=bd0f7f38 command=f16ccdcf parent_metric_ids=22b78ed3 -->

**Name**:

**Purpose**:

**Record**: Sixteen written cases (evaluation/esoi_application/build_cases.py) over a small set of records and records locations: four edits that must apply to the field named (a spec, a metric, a quality profile, and a second field of a spec), eight that must be refused with the reason and leave every record unchanged (unknown target, field or kind, an empty value, an em dash, no target, an addition with no key, a location that refuses a write), one record added once, a repeat of an addition and of a milestone that adds nothing, and one edit that a records location holds for a person's approval and that is reported as proposed with the records unchanged. One number: the share of cases whose result and resulting records both equal what is expected. Cannot see: The cases are written; an edit is checked for being the edit asked for, not yet for scoring no worse on the metric it touches.

**Cascading conditionals**:
- free [sample=full | real=no | gate=competitive | tier=2]
  - **When**: the arm and its rival were recorded on the same cases

**Solution ids**:
- [esoi-application](#esoi-application) (ESOI Application)

**Measuring solution ids**:
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)
- [resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)

**Parameters**: {"measurement-harness": "A case passes when its result and the resulting records both equal what is expected, over sixteen written cases: four edits that must apply to the field named (a spec, a metric, a quality profile, a second field of a spec), eight that must be refused with the reason and leave every record unchanged, one record added once, a repeat that adds nothing, and one edit that a records location holds for approval and that is reported as proposed.", "scripted-check": "Promises: a proposed edit changes exactly the field it names; an addition is made once; an edit held for approval is reported as proposed; an edit that cannot be applied changes nothing. One script per written case. Held-out scripts, written after the implementation last changed by someone other than its implementer: none recorded yet. A script that involves timing, injected failure or concurrency is repeated and fails if its runs disagree. A clause with no script is reported.", "resource-metering": "Per case at most $0.001 and 1 seconds ([balance.esoi_application] in esoi.toml); an arm that spends the whole of either gets zero for it."}

**Ideal ids**:
- [hideal-every-request-has-a-target](../SPECS.md#hideal-every-request-has-a-target) (Every request has a target)

**Command**: esoi run esoi_application --impl record_field_edit; esoi run esoi_application --impl append_to_description

**Parent metric ids**:
- [metric-critical-thinking](../../SPECS.md#metric-critical-thinking)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration.
