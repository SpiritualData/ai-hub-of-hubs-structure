# Apply changes to ESOI specifications

**Purpose:** Carry a proposed change into the system's own specifications exactly as proposed.

Breadcrumb: [Top](../../../../esoi/README.md) > [Intelligence](../../README.md) > [Critical Thinking](../README.md) > Apply changes to ESOI specifications

Part of [Critical Thinking](../README.md)

## [Apply changes to ESOI specifications](README.md) (`apply-changes-to-esoi-specifications`)

**Approach:** Find the specification and field a change names, write it through the structure's own writer as the author it came from, and say what changed or why it was refused.

**Application question:** What change do you want made to your specifications, and what subject do they belong to?

**Out of scope:** Choosing the metric for a request (Metric Translation does that), proposing edits from feedback (Feedback Learning does that) and deciding whether anyone is asked first (Judgment Calls does that).

- **Problems:**
  - **[Goal not turned into a metric](../SPECS.md#hprob-goal-not-turned-into-a-metric):** Most requests are answered without a stated target, so it is hard to say whether the goal was met or whether a second try was better.
- **Ideals:**
  - **[Every request has a target](../SPECS.md#hideal-every-request-has-a-target):** For every request and sub-goal, the AI and the person can tell whether the goal was met and how close it came, in terms that roll up to the objective it serves.
  - **[Ask only what is still thin](../SPECS.md#hideal-ask-only-what-is-still-thin):** A person is asked about an item only when what is held for it is missing or too thin to act on, and never about what is already enough.
- **Used by:** [Keep milestones measurable](../metric_upkeep/README.md), [Align with the people served](../../../README.md), [Think critically about a request](../../SPECS.md#think-critically-about-a-request)
- **Entry call:** `hubofhubs.run("apply-changes-to-esoi-specifications", {'change': {}})`
- **Selected implementation:** **[Record Field Edit](SPECS.md#apply-changes-to-esoi-specificationsrecord_field_edit):** Sets the one field a change names on the one record it names, or adds one record or milestone once (ensure-one), in the table its kind belongs to (problems, ideals, solutions, implementations, metrics, quality profiles), at the records location it is given. It refuses a change whose target, field or kind does not exist, whose value is empty or carries an em dash, and says why; a refused change leaves every record as it was, and a change the location holds for a person's approval is reported as proposed, never as applied.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-apply-changes-to-esoi-specifications-esoi-application):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.3333), (scripted-check, 0.3333), (resource-metering, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)**
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-apply-changes-to-esoi-specifications-elicit):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.5), (labelled-answer-check, 0.5)]
  - **Measured by:**
    - **[measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[labelled-answer-check](../../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)**
- Implemented by: [`hubofhubs/intelligence/__init__.py`](../../__init__.py), [`hubofhubs/intelligence/critical_thinking/__init__.py`](../__init__.py), [`hubofhubs/intelligence/critical_thinking/context_sufficiency/__init__.py`](../context_sufficiency/__init__.py), [`hubofhubs/intelligence/critical_thinking/context_sufficiency/interface.py`](../context_sufficiency/interface.py), [`hubofhubs/intelligence/critical_thinking/context_sufficiency/judge.py`](../context_sufficiency/judge.py), [`hubofhubs/intelligence/critical_thinking/context_sufficiency/tests/test_judge.py`](../context_sufficiency/tests/test_judge.py), [`hubofhubs/intelligence/critical_thinking/decision_check/__init__.py`](../decision_check/__init__.py), [`hubofhubs/intelligence/critical_thinking/decision_check/agreement.py`](../decision_check/agreement.py) and 344 more

### Top implementations of Apply changes to ESOI specifications

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Record Field Edit (`record_field_edit`) | 100% (10 of 10 cases) | free | selected |
| 2 | Append to Description (`append_to_description`) | 0% (0 of 10 cases) | n/a |  |

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-apply-changes-to-esoi-specifications-esoi-application)**. Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Append to Description](SPECS.md#apply-changes-to-esoi-specificationsappend_to_description)** | `apply-changes-to-esoi-specifications:append_to_description` | Adds the change as a sentence to the end of the record's description: the longer-prompt way, where each correction makes the text longer and no field is edited. | [`apply.py`](apply.py) |  | none |
| **[Record Field Edit](SPECS.md#apply-changes-to-esoi-specificationsrecord_field_edit)** | `apply-changes-to-esoi-specifications:record_field_edit` | Sets the one field a change names on the one record it names, or adds one record or milestone once (ensure-one), in the table its kind belongs to (problems, ideals, solutions, implementations, metrics, quality profiles), at the records location it is given. It refuses a change whose target, field or kind does not exist, whose value is empty or carries an em dash, and says why; a refused change leaves every record as it was, and a change the location holds for a person's approval is reported as proposed, never as applied. | [`apply.py`](apply.py) | selected | none |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-apply-changes-to-esoi-specifications-esoi-application):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use. (leader `record_field_edit`, 10 of 10 cases)
- **[Measure implementations on real cases](SPECS.md#metric-for-apply-changes-to-esoi-specifications-elicit):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.

## Where to go next

- Up: [hubofhubs](../../../README.md)
- Intent: [Critical Thinking](../README.md)
- Repository: [top README](../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
