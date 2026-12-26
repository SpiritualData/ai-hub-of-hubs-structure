# esoi_application

Breadcrumb: [Top](../../../../esoi/README.md) > [Intelligence](../../README.md) > [Critical Thinking](../README.md) > esoi_application

Part of [Critical Thinking](../README.md)

## [Apply changes to ESOI specifications](README.md) ([`apply-changes-to-esoi-specifications`](SPECS.md#apply-changes-to-esoi-specifications))

**Purpose:** Carry a proposed change into the system's own specifications exactly as proposed.

**Approach:** Find the specification and field a change names, write it through the structure's own writer as the author it came from, and say what changed or why it was refused.

**Out of scope:** Choosing the metric for a request (Metric Translation does that), proposing edits from feedback (Feedback Learning does that) and deciding whether anyone is asked first (Judgment Calls does that).

- **Problems:**
  - **[Goal not turned into a metric](../SPECS.md#hprob-goal-not-turned-into-a-metric):** Most requests are answered without a stated target, so it is hard to say whether the goal was met or whether a second try was better.
- **Ideals:**
  - **[Every request has a target](../SPECS.md#hideal-every-request-has-a-target):** For every request and sub-goal, the AI and the person can tell whether the goal was met and how close it came, in terms that roll up to the objective it serves.
  - **[Ask only what is still thin](../SPECS.md#hideal-ask-only-what-is-still-thin):** A person is asked about an item only when what is held for it is missing or too thin to act on, and never about what is already enough.
- **Uses:** [Send model calls through one path](../../../world/SPECS.md#send-model-calls-through-one-path)
- **Used by:** [Keep milestones measurable](../metric_upkeep/README.md), [Specify what work settles](../what_work_settles/README.md), [Align with the people served](../../../README.md), [Think critically about a request](../../SPECS.md#think-critically-about-a-request)
- **Entry call:** `hubofhubs.run("apply-changes-to-esoi-specifications", {'change': {}})`
- **Selected implementation:** **[Record Field Edit](SPECS.md#apply-changes-to-esoi-specificationsrecord_field_edit):** Sets the one field a change names on the one record it names, or adds one record or milestone once (ensure-one), in the table its kind belongs to (problems, ideals, solutions, implementations, metrics, quality profiles), at the records location it is given. It refuses a change whose target, field or kind does not exist, whose value is empty or carries an em dash, and says why; a refused change leaves every record as it was, and a change the location holds for a person's approval is reported as proposed, never as applied. Text an AI writes into a specification is first rated for structure fit by the cheapest model tier; a refused write has the part the refusal names mended once, else it is not made, and the rating is kept with the implementation it describes.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-apply-changes-to-esoi-specifications-esoi-application):** Sixteen written cases (evaluation/esoi_application/build_cases.py) over a small set of records and records locations: four edits that must apply to the field named (a spec, a metric, a quality profile, and a second field of a spec), eight that must be refused with the reason and leave every record unchanged (unknown target, field or kind, an empty value, an em dash, no target, an addition with no key, a location that refuses a write), one record added once, a repeat of an addition and of a milestone that adds nothing, and one edit that a records location holds for a person's approval and that is reported as proposed with the records unchanged. One number: the share of cases whose result and resulting records both equal what is expected. Cannot see: The cases are written; an edit is checked for being the edit asked for, not yet for scoring no worse on the metric it touches.
  - **Formula:** [(measurement-harness, 0.3333), (scripted-check, 0.3333), (resource-metering, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)**
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-apply-changes-to-esoi-specifications-elicit):** Twenty-one written cases (evaluation/elicit/build_cases.py) of Elicit: 8 of behaviour it had before 2026-12-17 (stated values taken, a default is not missing, the question trimmed, an input the caller marks not the person's is not asked, an inferred value is a draft, an unreadable reply asks for everything) and 13 of the three additions (a sufficiency check asks a thin known, stated or drafted value again and never checks a default; an item with a prompt is asked in its words and one without is not; several interfaces are read in one call and asked together, drafts first). One number: the share of cases whose every expected key equals the run, with the old and new groups beside it. Before the change 8 of 21 (0 of 13 new); after 21 of 21. Cannot see: The model reply is written into each case, so how well a real model reads a request is not measured, nor whether people are asked fewer questions.
  - **Formula:** [(measurement-harness, 0.5), (labelled-answer-check, 0.5)]
  - **Measured by:**
    - **[measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[labelled-answer-check](../../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)**
- Implemented by: [`hubofhubs/intelligence/critical_thinking/esoi_application/__init__.py`](__init__.py), [`hubofhubs/intelligence/critical_thinking/esoi_application/application_drafts.py`](application_drafts.py), [`hubofhubs/intelligence/critical_thinking/esoi_application/apply.py`](apply.py), [`hubofhubs/intelligence/critical_thinking/esoi_application/certainty.py`](certainty.py), [`hubofhubs/intelligence/critical_thinking/esoi_application/elicit.py`](elicit.py), [`hubofhubs/intelligence/critical_thinking/esoi_application/folder_specifications.py`](folder_specifications.py), [`hubofhubs/intelligence/critical_thinking/esoi_application/interface.py`](interface.py), [`hubofhubs/intelligence/critical_thinking/esoi_application/repo_records.py`](repo_records.py) and 418 more

### Top implementations of Apply changes to ESOI specifications

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Record Field Edit (`record_field_edit`) | 100% (10 of 10 cases) | free | selected |
| 2 | Append to Description (`append_to_description`) | 0% (0 of 10 cases) | n/a |  |

How sure: chance alone would rarely give `record_field_edit` a lead this large.

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-apply-changes-to-esoi-specifications-esoi-application)**. Sixteen written cases (evaluation/esoi_application/build_cases.py) over a small set of records and records locations: four edits that must apply to the field named (a spec, a metric, a quality profile, and a second field of a spec), eight that must be refused with the reason and leave every record unchanged (unknown target, field or kind, an empty value, an em dash, no target, an addition with no key, a location that refuses a write), one record added once, a repeat of an addition and of a milestone that adds nothing, and one edit that a records location holds for a person's approval and that is reported as proposed with the records unchanged.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## [Read how sure a person is from their words](README.md) ([`read-how-sure-a-person-is-from-their-words`](SPECS.md#read-how-sure-a-person-is-from-their-words))

**Purpose:** Decide how sure the person sounds about their answer.

**Approach:** Give the model the person's words as data and ESOI's certainty levels, and have it fill one input: the level that fits, or none when the words say nothing about sureness.

**Out of scope:** Deciding what the person's answer is (Elicit does that) and acting on a low certainty (the Application Question rules do that).

- **Problems:**
  - **[Sureness lost in an answer](../SPECS.md#hprob-sureness-lost-in-an-answer):** A person words an answer with how sure they are ('probably', 'no idea'), and what is stored is the value alone, so a guess is acted on like a decision.
  - **[Prompts written by hand at each call site](../../../world/model_plumbing/SPECS.md#hprob-prompts-written-by-hand):** When each call site writes its own prompt text, the same parts (the question, what each value means, how sure the model is, the reply shape) are written again in each, in different words, and none of them can be rated or improved with the others.
- **Ideals:**
  - **[Every prompt is a solution](../../../world/model_plumbing/SPECS.md#hideal-every-prompt-is-a-solution):** A prompt is the application of a solution, so it has the solution's purpose, interface, risks and metric, and nothing about it is written twice.
  - **[Sureness kept with the answer](../SPECS.md#hideal-sureness-kept-with-the-answer):** An answer is kept with how sure the person is of it, on the one scale ESOI defines.
- **Uses:** [Form a prompt from its solution](../../../world/model_plumbing/solution_prompts/README.md)
- **Used by:** [Carry an ask to a person and the answer back](../../../consciousness/asks_and_answers/README.md), [Think critically about a request](../../SPECS.md#think-critically-about-a-request)
- **Entry call:** `hubofhubs.run("read-how-sure-a-person-is-from-their-words", {'words': 'probably Lisbon'})`
- **Selected implementation:** **[Formed Prompt](SPECS.md#read-how-sure-a-person-is-from-their-wordsformed_prompt):** The prompt is formed from this solution's own row by the core, with the words given and the level asked.
- **Metric:** **[Check promises with scripts](SPECS.md#metric-for-read-how-sure-a-person-is-from-their-words):** The prompt of this solution, rated by Rate a prompt solution (every deterministic check, then ESOI's Tier 1), and the unchanged behaviour of reading a level in the written cases of elicit's tests. Cannot see: how a real model reads real words.
  - **Formula:** [(scripted-check, 0.5), (measurement-harness, 0.5)]
  - **Measured by:**
    - **[scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
- Implemented by: [`hubofhubs/intelligence/critical_thinking/esoi_application/__init__.py`](__init__.py), [`hubofhubs/intelligence/critical_thinking/esoi_application/application_drafts.py`](application_drafts.py), [`hubofhubs/intelligence/critical_thinking/esoi_application/apply.py`](apply.py), [`hubofhubs/intelligence/critical_thinking/esoi_application/certainty.py`](certainty.py), [`hubofhubs/intelligence/critical_thinking/esoi_application/elicit.py`](elicit.py), [`hubofhubs/intelligence/critical_thinking/esoi_application/folder_specifications.py`](folder_specifications.py), [`hubofhubs/intelligence/critical_thinking/esoi_application/interface.py`](interface.py), [`hubofhubs/intelligence/critical_thinking/esoi_application/repo_records.py`](repo_records.py) and 418 more

### Top implementations of Read how sure a person is from their words

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Formed Prompt (`formed_prompt`) | score 1.00 (7 of 7 cases) | free | selected |

**How it is scored:** **[Check promises with scripts](SPECS.md#metric-for-read-how-sure-a-person-is-from-their-words)**. The prompt of this solution, rated by Rate a prompt solution (every deterministic check, then ESOI's Tier 1), and the unchanged behaviour of reading a level in the written cases of elicit's tests.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Append to Description](SPECS.md#apply-changes-to-esoi-specificationsappend_to_description)** | `apply-changes-to-esoi-specifications:append_to_description` | Adds the change as a sentence to the end of the record's description: the longer-prompt way, where each correction makes the text longer and no field is edited. | [`apply.py`](apply.py) |  | none |
| **[Record Field Edit](SPECS.md#apply-changes-to-esoi-specificationsrecord_field_edit)** | `apply-changes-to-esoi-specifications:record_field_edit` | Sets the one field a change names on the one record it names, or adds one record or milestone once (ensure-one), in the table its kind belongs to (problems, ideals, solutions, implementations, metrics, quality profiles), at the records location it is given. It refuses a change whose target, field or kind does not exist, whose value is empty or carries an em dash, and says why; a refused change leaves every record as it was, and a change the location holds for a person's approval is reported as proposed, never as applied. Text an AI writes into a specification is first rated for structure fit by the cheapest model tier; a refused write has the part the refusal names mended once, else it is not made, and the rating is kept with the implementation it describes. | [`apply.py`](apply.py) | selected | [Send model calls through one path](../../../world/SPECS.md#send-model-calls-through-one-path) |
| **[Formed Prompt](SPECS.md#read-how-sure-a-person-is-from-their-wordsformed_prompt)** | `read-how-sure-a-person-is-from-their-words:formed_prompt` | The prompt is formed from this solution's own row by the core, with the words given and the level asked. | [`certainty.py`](certainty.py) | selected | [Form a prompt from its solution](../../../world/model_plumbing/solution_prompts/README.md) |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-apply-changes-to-esoi-specifications-esoi-application):** Sixteen written cases (evaluation/esoi_application/build_cases.py) over a small set of records and records locations: four edits that must apply to the field named (a spec, a metric, a quality profile, and a second field of a spec), eight that must be refused with the reason and leave every record unchanged (unknown target, field or kind, an empty value, an em dash, no target, an addition with no key, a location that refuses a write), one record added once, a repeat of an addition and of a milestone that adds nothing, and one edit that a records location holds for a person's approval and that is reported as proposed with the records unchanged. One number: the share of cases whose result and resulting records both equal what is expected. Cannot see: The cases are written; an edit is checked for being the edit asked for, not yet for scoring no worse on the metric it touches. (leader `record_field_edit`, 10 of 10 cases)
- **[Measure implementations on real cases](SPECS.md#metric-for-apply-changes-to-esoi-specifications-elicit):** Twenty-one written cases (evaluation/elicit/build_cases.py) of Elicit: 8 of behaviour it had before 2026-12-17 (stated values taken, a default is not missing, the question trimmed, an input the caller marks not the person's is not asked, an inferred value is a draft, an unreadable reply asks for everything) and 13 of the three additions (a sufficiency check asks a thin known, stated or drafted value again and never checks a default; an item with a prompt is asked in its words and one without is not; several interfaces are read in one call and asked together, drafts first). One number: the share of cases whose every expected key equals the run, with the old and new groups beside it. Before the change 8 of 21 (0 of 13 new); after 21 of 21. Cannot see: The model reply is written into each case, so how well a real model reads a request is not measured, nor whether people are asked fewer questions.
- **[Check promises with scripts](SPECS.md#metric-for-read-how-sure-a-person-is-from-their-words):** The prompt of this solution, rated by Rate a prompt solution (every deterministic check, then ESOI's Tier 1), and the unchanged behaviour of reading a level in the written cases of elicit's tests. Cannot see: how a real model reads real words. (leader `formed_prompt`, 7 of 7 cases)

## Where to go next

- Up: [hubofhubs](../../../README.md)
- Intent: [Critical Thinking](../README.md)
- Repository: [top README](../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
