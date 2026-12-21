# Specifications of esoi_application

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Critical Thinking](../SPECS.md#critical_thinking)

## Solutions

### apply-changes-to-esoi-specifications

<!-- esoi-base: name=93ef3fc7 approach=ed104934 purpose=ef78550f description=362ae60e out_of_scope=9aa43358 measures_of_success=483f544a milestones=4ef0b460 knowledge=02964bf6 parameters=903ea500 inputs=c7e24fe3 outputs=399bc862 effects=24ddc908 usage_notes=85a04b19 application_question=9fc0cd8b problem_ids=e761637b ideal_ids=796002d4 metric_ids=be5f78ce implementations=c1fd3e07 interface_name=e89735e3 selected=ddae6223 authoritative_metric_id=14ff016c milestones_sentence=ca1b22da -->

> Chosen now: [Record Field Edit](#apply-changes-to-esoi-specificationsrecord_field_edit) (it is the one selected and it leads the metric, 10 of 10 cases).

**Name:** Apply changes to ESOI specifications

**Approach:** Find the specification and field a change names, write it through the structure's own writer as the author it came from, and say what changed or why it was refused.

**Purpose:** Carry a proposed change into the system's own specifications exactly as proposed.

**Description:** Applies a proposed change to the specs and metrics of the system, as an edit to one field of one record and never as a longer prompt, so what a request needs becomes a measured specification.

**Out of scope:** Choosing the metric for a request (Metric Translation does that), proposing edits from feedback (Feedback Learning does that) and deciding whether anyone is asked first (Judgment Calls does that).

**Measures of success:** A proposed edit changes exactly the field it names, and a refused one changes nothing.

**Milestones:**
- writes-as-its-author [metric=metric-esoi-application@tier-2]
  - **Sentence:** An edit is written through the structure's own writer with its author named, a field a person wrote is refused unless that person replaces it, and a milestone's latest work is rewritten whole.
- proposed-edit-changes [metric=metric-esoi-application@tier-2]
  - **Sentence:** A proposed edit changes exactly the field it names, and an edit that cannot be applied is refused and changes nothing (metric-esoi-application).

**Knowledge:**
- When a solution with several parameters is applied, the AI drafts the parameters from the person's answer to the application question and from other context, then lets the person edit them. *(lesson; person:the author, 2026-12-18 (said once))* <!-- k-esoi-application-1 -->

**Parameters:** None.

**Inputs:**
- proposed_change (a proposed change to a spec, a metric, a quality profile or another ESOI record)
- subject (optionally, the subject whose records it concerns)

**Outputs:**
- change_made (what changed: table, target, field, before and after, or the record created or already there)
- pending_approval (that it is proposed and waiting for approval)
- refusal_reason (why the change was refused)

**Effects:**
- record_edits (edits the records at the records location it was given, a RecordsSource: tables in memory by default, the rows of a service for a consumer that keeps them there)
- write_back (writing in-memory tables back to files is the caller's)

**Usage notes:** Construct with the records as `{table: {id: row}}` (problems, ideals, solutions, implementations, metrics, profiles), or with a `source` (a RecordsSource: `read(subject)` and `apply(edit)`) that says where the consumer's records live; call `apply` with a change from Feedback Learning or an `edit` of the same shape: a field edit (`spec_edit`, `metric_edit`, `problem_edit`, `ideal_edit`, `implementation_edit`, `quality_profile_edit`), or an ensure-one addition (`record_add` with a table, a key and fields; `milestone_add` with a solution, the milestone sentence and its metric). A result is applied, proposed (held for approval, not done) or refused with the reason. Beside the arm, `elicit(request, interface, ask, known)`, `interface_of(row)`, `use_record(solution_id, values, certainty, by)`, `open_to_experiment(record)` and `certainty_from_words(text, ask)` (all in `hubofhubs.api`) turn a request into a structured use of a solution: they take the values the person already gave, ask only the missing part of the solution's Application Question, and record the answer and a five-level certainty (`CERTAINTY_SCALE`) per use, never in the specification.

**Application question:** What change do you want made to your specifications, and what subject do they belong to?

**Problem ids:**
- [hprob-goal-not-turned-into-a-metric](../SPECS.md#hprob-goal-not-turned-into-a-metric) (Goal not turned into a metric)

**Ideal ids:**
- [hideal-every-request-has-a-target](../SPECS.md#hideal-every-request-has-a-target) (Every request has a target)
- [hideal-ask-only-what-is-still-thin](../SPECS.md#hideal-ask-only-what-is-still-thin) (Ask only what is still thin)

**Metric ids:**
- [metric-esoi-application](#metric-for-apply-changes-to-esoi-specifications-esoi-application)
- [metric-elicit](#metric-for-apply-changes-to-esoi-specifications-elicit)

**Implementations:**
- [record_field_edit](#apply-changes-to-esoi-specificationsrecord_field_edit) (Record Field Edit)
- [append_to_description](#apply-changes-to-esoi-specificationsappend_to_description) (Append to Description)

**Interface name:** EsoiApplying

**Selected:** [record_field_edit](#apply-changes-to-esoi-specificationsrecord_field_edit) (Record Field Edit)

**Authoritative metric id:** [metric-esoi-application](#metric-for-apply-changes-to-esoi-specifications-esoi-application)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Tags:** text` to fill one): Tags.

## Implementations

### apply-changes-to-esoi-specifications:append_to_description

<!-- esoi-base: name=ebbe9c26 description=6ac68a78 advantages=35aea476 disadvantages=d5aae6d2 artifacts=03089aba solution_id=5cb71025 -->

**Name:** Append to Description

**Description:** Adds the change as a sentence to the end of the record's description: the longer-prompt way, where each correction makes the text longer and no field is edited.

**Advantages:** Accepts any change, whatever it names.

**Disadvantages:** Appends instead of editing, so each correction makes the description longer and the field it concerns is unchanged: the longer-prompt baseline the edit has to beat.

**Artifacts:**
- [hubofhubs/intelligence/critical_thinking/esoi_application/apply.py](apply.py)

**Solution id:** [apply-changes-to-esoi-specifications](#apply-changes-to-esoi-specifications) (Apply changes to ESOI specifications)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### apply-changes-to-esoi-specifications:record_field_edit

<!-- esoi-base: name=485a297d description=df6ec2ad advantages=96df4919 disadvantages=d891a3ca artifacts=03089aba solution_id=5cb71025 -->

**Name:** Record Field Edit

**Description:** Sets the one field a change names on the one record it names, or adds one record or milestone once (ensure-one), in the table its kind belongs to (problems, ideals, solutions, implementations, metrics, quality profiles), at the records location it is given. It refuses a change whose target, field or kind does not exist, whose value is empty or carries an em dash, and says why; a refused change leaves every record as it was, and a change the location holds for a person's approval is reported as proposed, never as applied.

**Advantages:** Edits exactly the field named, says what it was before and after, and refuses a change that cannot be applied while leaving every record as it was.

**Disadvantages:** Applies one field or one record per change, so a change that spans several records is several changes.

**Artifacts:**
- [hubofhubs/intelligence/critical_thinking/esoi_application/apply.py](apply.py)

**Solution id:** [apply-changes-to-esoi-specifications](#apply-changes-to-esoi-specifications) (Apply changes to ESOI specifications)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

## Metrics

### Metric for Apply changes to ESOI specifications (esoi-application)

<!-- esoi-base: purpose=5eda4bb5 limitations=13fd8892 cascading_conditionals=d0d53fab formula=1f00d1f7 cascading_conditionals_when=ad1bda31 solution_ids=5cb71025 measuring_solution_ids=3fbb6d3b ideal_ids=bd0f7f38 command=f16ccdcf parent_metric_ids=22b78ed3 -->

**Metric id:** metric-esoi-application · **Measures:** [apply-changes-to-esoi-specifications](#apply-changes-to-esoi-specifications)

**Formula:** [(measurement-harness, 0.3333), (scripted-check, 0.3333), (resource-metering, 0.3333)]

> **Measured by:**
>
> - **measurement-harness** ([measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness))
> - **scripted-check** ([scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check))
> - **resource-metering** ([resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering))

**Purpose:** Sixteen written cases (evaluation/esoi_application/build_cases.py) over a small set of records and records locations: four edits that must apply to the field named (a spec, a metric, a quality profile, and a second field of a spec), eight that must be refused with the reason and leave every record unchanged (unknown target, field or kind, an empty value, an em dash, no target, an addition with no key, a location that refuses a write), one record added once, a repeat of an addition and of a milestone that adds nothing, and one edit that a records location holds for a person's approval and that is reported as proposed with the records unchanged. One number: the share of cases whose result and resulting records both equal what is expected. Cannot see: The cases are written; an edit is checked for being the edit asked for, not yet for scoring no worse on the metric it touches.

**Limitations:** Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:**
- free [sample=full | real=no | gate=competitive | tier=2]
  - **When:** the arm and its rival were recorded on the same cases

**Solution ids:**
- [apply-changes-to-esoi-specifications](#apply-changes-to-esoi-specifications) (Apply changes to ESOI specifications)

**Measuring solution ids:**
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)
- [resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)

**Ideal ids:**
- [hideal-every-request-has-a-target](../SPECS.md#hideal-every-request-has-a-target) (Every request has a target)

**Command:** esoi run esoi_application --impl record_field_edit; esoi run esoi_application --impl append_to_description

**Parent metric ids:**
- [metric-critical-thinking](../../SPECS.md#metric-for-think-critically-about-a-request)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters.

### Metric for Apply changes to ESOI specifications (elicit)

<!-- esoi-base: purpose=9301d6fa limitations=13fd8892 cascading_conditionals=d0d53fab formula=16033b7b cascading_conditionals_when=953789a4 solution_ids=5cb71025 measuring_solution_ids=cd4c6f6b ideal_ids=bdf35c56 command=ee0d653d parent_metric_ids=22b78ed3 -->

**Metric id:** metric-elicit · **Measures:** [apply-changes-to-esoi-specifications](#apply-changes-to-esoi-specifications)

**Formula:** [(measurement-harness, 0.5), (labelled-answer-check, 0.5)]

> **Measured by:**
>
> - **measurement-harness** ([measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness))
> - **labelled-answer-check** ([labelled-answer-check](../../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check))

**Purpose:** Twenty-one written cases (evaluation/elicit/build_cases.py) of Elicit: 8 of behaviour it had before 2026-12-17 (stated values taken, a default is not missing, the question trimmed, an input the caller marks not the person's is not asked, an inferred value is a draft, an unreadable reply asks for everything) and 13 of the three additions (a sufficiency check asks a thin known, stated or drafted value again and never checks a default; an item with a prompt is asked in its words and one without is not; several interfaces are read in one call and asked together, drafts first). One number: the share of cases whose every expected key equals the run, with the old and new groups beside it. Before the change 8 of 21 (0 of 13 new); after 21 of 21. Cannot see: The model reply is written into each case, so how well a real model reads a request is not measured, nor whether people are asked fewer questions.

**Limitations:** Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:**
- free [sample=full | real=no | gate=competitive | tier=2]
  - **When:** a change to elicit.py

**Solution ids:**
- [apply-changes-to-esoi-specifications](#apply-changes-to-esoi-specifications) (Apply changes to ESOI specifications)

**Measuring solution ids:**
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [labelled-answer-check](../../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)

**Ideal ids:**
- [hideal-ask-only-what-is-still-thin](../SPECS.md#hideal-ask-only-what-is-still-thin) (Ask only what is still thin)

**Command:** PYTHONPATH=.:../evolvable-structure/implementations/python python3 evaluation/elicit/run.py

**Parent metric ids:**
- [metric-critical-thinking](../../SPECS.md#metric-for-think-critically-about-a-request)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters.
