# Learn from feedback

**Purpose:** Make what went wrong once change behaviour afterwards.

Breadcrumb: [Top](../../../esoi/README.md) > [Consciousness](../README.md) > Learn from feedback

Part of [Consciousness](../README.md)

## [Learn from feedback](README.md) ([`learn-from-feedback`](SPECS.md#learn-from-feedback))

**Approach:** Recognise a mistake in what a person says, changes or does next, find the specification that allowed it, and propose what would have prevented it, in words that carry nothing private.

**Out of scope:** Applying the edit (ESOI Application does that), deciding the profile the person prefers (Representatives own it) and the thresholds for asking (Judgment Calls owns them).

- **Problems:**
  - **[Feedback forgotten](../SPECS.md#hprob-feedback-is-forgotten):** In many assistants a correction changes the next reply but is not kept, so the person has to give it again.
  - **[Judgement built into each method and product](../../SPECS.md#hprob-judgement-built-into-each-method-and-product):** A method or a product that needs an AI's judgement (a rating against criteria, a person simulated, a correction recognised) builds its own model calls for it, so the same judgement is made differently in each place and improves in none.
- **Ideals:**
  - **[Feedback changes behaviour](../SPECS.md#hideal-feedback-changes-behaviour):** A correction given once is followed afterwards, for the person who gave it.
  - **[Shared, measured judgement](../../SPECS.md#hideal-shared-measured-judgement):** A judgement is most trustworthy when its question belongs to whoever asks and its answer comes from the best measured way of answering that anyone knows.
- **Uses:** [Send model calls through one path](../../world/SPECS.md#send-model-calls-through-one-path), `@esoi/contextual-knowledge`, `@esoi/evolve-python-code`
- **Used by:** [Align with the people served](../../README.md)
- **Entry call:** `hubofhubs.run("learn-from-feedback", {'person': '', 'feedback': {}})`
- **Selected implementation:** **[Scoped Record Edit](SPECS.md#learn-from-feedbackscoped_record_edit):** A correction that names what it concerns (``about``: a record id; ``field``; ``to``: the new value) becomes one edit to that record, scoped to the person who gave it. Feedback that names no target or no new value is returned unresolved with what is missing, because guessing an edit would change behaviour for someone on a misreading. A turn reported as handled badly (structured signals: unmet goal, error, empty reply, work pushed back to the person, unhappy follow-up) becomes one proposed new case for a dataset of badly handled inputs, for a person to prioritise.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-learn-from-feedback):** Nineteen written cases (evaluation/feedback_learning/build_cases.py): six corrections that name a record, a field and a new value for a spec, a metric or a quality profile, two that name the person so the edit is scoped to them, and four too vague to turn into an edit, which must come back unresolved, and seven reports of a turn that ended badly (an unmet goal, an error, an empty reply, work pushed back to the person, an unhappy follow-up, a turn handled well and one with no input), which become a proposed new case for the dataset of badly handled inputs or come back unresolved. One number: the share of cases whose result equals the expected edit or reason. Real corrections from people are not in this set; whether a correction is then followed in later answers is measured by ESOI Application on the edit and by the Response Quality metrics on the answers. Cannot see: The cases are written, not replayed from real feedback.
  - **Formula:** [(measurement-harness, 0.3333), (labelled-answer-check, 0.3333), (resource-metering, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[labelled-answer-check](../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)**
    - **[resource-metering](../../self/integrity/measuring_methods/SPECS.md#resource-metering)**
- Implemented by: [`hubofhubs/consciousness/feedback_learning/__init__.py`](__init__.py), [`hubofhubs/consciousness/feedback_learning/feedback_ledger.py`](feedback_ledger.py), [`hubofhubs/consciousness/feedback_learning/interface.py`](interface.py), [`hubofhubs/consciousness/feedback_learning/mistakes.py`](mistakes.py), [`hubofhubs/consciousness/feedback_learning/propose.py`](propose.py), [`hubofhubs/consciousness/feedback_learning/recognised_correction.py`](recognised_correction.py), [`hubofhubs/consciousness/feedback_learning/tests/test_feedback_learning.py`](tests/test_feedback_learning.py), [`hubofhubs/consciousness/feedback_learning/tests/test_feedback_ledger_acceptance.py`](tests/test_feedback_ledger_acceptance.py) and 262 more

### Top implementations of Learn from feedback

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Scoped Record Edit (`scoped_record_edit`) | 100% (19 of 19 cases) | free | selected |
| 2 | Kept Note (`kept_note`) | 0% (0 of 19 cases) | n/a |  |

How sure: the lead of `scoped_record_edit` is large enough to expect it on other cases like these.

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-learn-from-feedback)**. Nineteen written cases (evaluation/feedback_learning/build_cases.py): six corrections that name a record, a field and a new value for a spec, a metric or a quality profile, two that name the person so the edit is scoped to them, and four too vague to turn into an edit, which must come back unresolved, and seven reports of a turn that ended badly (an unmet goal, an error, an empty reply, work pushed back to the person, an unhappy follow-up, a turn handled well and one with no input), which become a proposed new case for the dataset of badly handled inputs or come back unresolved.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Kept Note](SPECS.md#learn-from-feedbackkept_note)** | `learn-from-feedback:kept_note` | Keeps the feedback text as a note for the next reply: the common way, which changes the next answer and proposes no edit, so the person gives the correction again once the note is gone. | [`propose.py`](propose.py) |  | none |
| **[Scoped Record Edit](SPECS.md#learn-from-feedbackscoped_record_edit)** | `learn-from-feedback:scoped_record_edit` | A correction that names what it concerns (``about``: a record id; ``field``; ``to``: the new value) becomes one edit to that record, scoped to the person who gave it. Feedback that names no target or no new value is returned unresolved with what is missing, because guessing an edit would change behaviour for someone on a misreading. A turn reported as handled badly (structured signals: unmet goal, error, empty reply, work pushed back to the person, unhappy follow-up) becomes one proposed new case for a dataset of badly handled inputs, for a person to prioritise. | [`propose.py`](propose.py) | selected | none |
| **[Correction Recognised and Traced](SPECS.md#learn-from-feedbackrecognised_correction)** | `learn-from-feedback:recognised_correction` | A fast model decides whether a person's message or edit corrects the work it answers and states the correction in one sentence. Relevant Solutions names the specifications the work rested on, and the proposal names the one that allowed the mistake, the improvement to it, worded from the person's own words and adding nothing they did not say, and the knowledge item to keep: a lesson held as ESOI holds knowledge in context (whose it is, the correction it came from, the specification it applies to, and a status that takes it out of use). | [`recognised_correction.py`](recognised_correction.py) |  | [Send model calls through one path](../../world/SPECS.md#send-model-calls-through-one-path), `@esoi/contextual-knowledge`, `@esoi/evolve-python-code` |
| **[File-Backed Feedback Ledger](SPECS.md#learn-from-feedbackledger)** | `learn-from-feedback:ledger` | Keeps every tracked item in one small JSON document beside the lane's state, locked across threads and processes and written atomically, with a state machine of open, in progress, partially applied, needs reapplying and done. It exposes a two-method store seam so another store can replace the file, and offers standing rules to a guidance writer. | [`feedback_ledger.py`](feedback_ledger.py) |  | none |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-learn-from-feedback):** Nineteen written cases (evaluation/feedback_learning/build_cases.py): six corrections that name a record, a field and a new value for a spec, a metric or a quality profile, two that name the person so the edit is scoped to them, and four too vague to turn into an edit, which must come back unresolved, and seven reports of a turn that ended badly (an unmet goal, an error, an empty reply, work pushed back to the person, an unhappy follow-up, a turn handled well and one with no input), which become a proposed new case for the dataset of badly handled inputs or come back unresolved. One number: the share of cases whose result equals the expected edit or reason. Real corrections from people are not in this set; whether a correction is then followed in later answers is measured by ESOI Application on the edit and by the Response Quality metrics on the answers. Cannot see: The cases are written, not replayed from real feedback. (leader `scoped_record_edit`, 19 of 19 cases)

## Where to go next

- Up: [hubofhubs](../../README.md)
- Intent: [Consciousness](../README.md)
- Repository: [top README](../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
