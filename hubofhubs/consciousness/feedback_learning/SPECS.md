# Specifications of feedback_learning

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Adapting to the humans the system works with](../SPECS.md#consciousness)

## Solutions

### feedback-learning

<!-- esoi-base: name=afb1eb2e description=f115f3cc purpose=70d5e7c3 approach=c5684749 out_of_scope=1fc1f09a measures_of_success=7c27c8f6 milestones=794bc882 parameters=903ea500 inputs=3eb83b00 outputs=90f07652 effects=aa3c66e8 problem_ids=bd33602b ideal_ids=fe08a6ee metric_ids=7da834f6 implementations=d8692181 usage_notes=aeaa4f8e interface_name=ae16767a selected=b7962c08 authoritative_metric_id=7da834f6 delegates_to=2fb10ef7 milestones_sentence=e7b42a24 -->

> Chosen now: [Scoped record edit](#feedback-learningscoped_record_edit) (it is the one selected and it leads the metric, 19 of 19 cases).

**Name**: Feedback Learning

**Description**: A correction given once is followed afterwards, because it changes the specification that allowed the mistake and not the instructions of every task. What a person says or changes after AI work is read for whether it corrects that work. A correction becomes a rating of the specifications the work rested on, a proposed improvement to the one that allowed the mistake, and a knowledge item on the most relevant solution.

**Purpose**: Make what went wrong once change behaviour afterwards.

**Approach**: Recognise a correction in what a person says or changes, find the specification that allowed the mistake, and propose the change that would have prevented it, kept as knowledge where the next actor reads it.

**Out of scope**: Applying the edit (ESOI Application does that), deciding the profile the person prefers (Representatives own it) and the thresholds for asking (Judgment Calls owns them).

**Measures of success**: A correction given once is followed afterwards, and a message that corrects nothing changes nothing.

**Milestones**:
- correction-recognised-and-traced [metric=metric-feedback-learning@tier-2]
  - **Sentence**: A correction in a person's own words is recognised, traced to the specification that allowed the mistake and proposed with its knowledge item, and a message that corrects nothing proposes nothing.
- correction-followed-on-real-work [metric=metric-feedback-learning@tier-3]
  - **Sentence**: On one real piece of work, a correction a person gives once is followed the next time the same situation arises.

**Parameters**: None.

**Inputs**: What a person said or changed, with the work it answers; or feedback already stated as a correction; or a turn reported as handled badly through structured signals.

**Outputs**: Whether the message is a correction and what it corrects; a rating of each specification the work rested on; one proposed edit (kind, target, field, value, the person it is scoped to and why) with its knowledge item, or a proposed new case for a dataset of badly handled inputs; or the reason nothing is proposed.

**Effects**: Reads and writes nothing: it returns a proposal and leaves applying it to ESOI Application.

**Problem ids**:
- [hprob-feedback-is-forgotten](../SPECS.md#hprob-feedback-is-forgotten) (Feedback forgotten)
- [hprob-judgement-built-into-each-method-and-product](../../SPECS.md#hprob-judgement-built-into-each-method-and-product) (Judgement built into each method and product)

**Ideal ids**:
- [hideal-feedback-changes-behaviour](../SPECS.md#hideal-feedback-changes-behaviour) (Feedback changes behaviour)
- [hideal-shared-measured-judgement](../../SPECS.md#hideal-shared-measured-judgement) (Shared, measured judgement)

**Metric ids**:
- [metric-feedback-learning](#metric-feedback-learning) (A correction given once is followed afterwards)

**Implementations**:
- [scoped_record_edit](#feedback-learningscoped_record_edit) (Scoped record edit)
- [kept_note](#feedback-learningkept_note) (Kept note)
- [recognised_correction](#feedback-learningrecognised_correction) (Correction recognised and traced)

**Usage notes**: Pass the person and feedback that names what it concerns (`about`), the `field` and the new value (`to`); `concerns` is `spec` (the default), `metric`, `quality_profile`, `risk_weights` (how much a kind of risk matters to the person: `field` is the risk class, `to` the weight) or `ask_policy` (when they want to be asked: `field` is `proceed_up_to`, `decline_from` (a severity) or `ask_to`, and `proceed_up_to:<risk class>` for one class). Feedback that names both passes `corrections`, a list of such parts, and gets one proposal each in `edits`.

**Interface name**: FeedbackLearning

**Selected**: [scoped_record_edit](#feedback-learningscoped_record_edit) (Scoped record edit)

**Authoritative metric id**: [metric-feedback-learning](#metric-feedback-learning) (A correction given once is followed afterwards)

**Delegates to**:
- [esoi-application](../../intelligence/critical_thinking/esoi_application/SPECS.md#esoi-application) (ESOI Application)
- [representatives](../representatives/SPECS.md#representatives) (Representatives)
- [judgment-calls](../judgment_calls/SPECS.md#judgment-calls) (Judgment Calls)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Application question**: text` to fill one): Application question, Application answer, Certainty, Knowledge, Tags, Change driver.

## Implementations

### feedback-learning:kept_note

<!-- esoi-base: solution_id=8b266870 name=2c616f44 description=d325d98a advantages=3a2c25fb disadvantages=9a5d5774 artifacts=f397f303 -->

**Solution id**: [feedback-learning](#feedback-learning) (Feedback Learning)

**Name**: Kept note

**Description**: Keeps the feedback text as a note for the next reply: the common way, which changes the next answer and proposes no edit, so the person gives the correction again once the note is gone.

**Advantages**: Takes any feedback text, however vague.

**Disadvantages**: Proposes no edit, so nothing is kept in a spec or metric and the person gives the correction again: the baseline the edit has to beat.

**Artifacts**:
- [hubofhubs/consciousness/feedback_learning/propose.py](propose.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### feedback-learning:scoped_record_edit

<!-- esoi-base: solution_id=8b266870 name=d356d476 description=38e0c3e7 advantages=fa596dca disadvantages=a2d66ac2 artifacts=f397f303 -->

**Solution id**: [feedback-learning](#feedback-learning) (Feedback Learning)

**Name**: Scoped record edit

**Description**: A correction that names what it concerns (``about``: a record id; ``field``; ``to``: the new value) becomes one edit to that record, scoped to the person who gave it. Feedback that names no target or no new value is returned unresolved with what is missing, because guessing an edit would change behaviour for someone on a misreading. A turn reported as handled badly (structured signals: unmet goal, error, empty reply, work pushed back to the person, unhappy follow-up) becomes one proposed new case for a dataset of badly handled inputs, for a person to prioritise.

**Advantages**: Produces a reviewable edit to one record that Judgment Calls can decide on and ESOI Application can apply, so the correction is kept and is the person's own.

**Disadvantages**: Needs the feedback to name its target, field and new value; vaguer feedback comes back unresolved until a person or an upstream reader names them.

**Artifacts**:
- [hubofhubs/consciousness/feedback_learning/propose.py](propose.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### feedback-learning:recognised_correction

<!-- esoi-base: solution_id=8b266870 name=26a083be description=ae8c90f0 advantages=8e9c9a95 disadvantages=c6c1f627 artifacts=f8ea1c9a uses_solution_ids=a154addd -->

**Solution id**: [feedback-learning](#feedback-learning) (Feedback Learning)

**Name**: Correction recognised and traced

**Description**: A fast model decides whether a person's message or edit corrects the work it answers and states the correction in one sentence. Relevant Solutions names the specifications the work rested on, and the proposal names the one that allowed the mistake, the improvement to it and the knowledge item to keep.

**Advantages**: A person corrects in their own words, once, with no form to fill in, and the learning lands where the next actor reads it.

**Disadvantages**: Model calls for each message that follows AI work. A message wrongly read as a correction proposes an edit nobody wanted.

**Artifacts**:
- [hubofhubs/consciousness/feedback_learning/recognised_correction.py](recognised_correction.py)

**Uses solution ids**:
- [model-plumbing](../../world/SPECS.md#model-plumbing) (Model Plumbing)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent.

## Metrics

### metric-feedback-learning

<!-- esoi-base: name=a7356271 purpose=b6fa97a8 record=576c3e15 limitations=0bea25bd cascading_conditionals=835af2bc cascading_conditionals_when=ebe69654 solution_ids=8b266870 ideal_ids=992f096e command=4307ad4c parent_metric_ids=d1dab7d3 -->

**Name**: A correction given once is followed afterwards

**Purpose**: A correction given once is followed afterwards.

**Record**: Nineteen written cases (evaluation/feedback_learning/build_cases.py): six corrections that name a record, a field and a new value for a spec, a metric or a quality profile, two that name the person so the edit is scoped to them, and four too vague to turn into an edit, which must come back unresolved, and seven reports of a turn that ended badly (an unmet goal, an error, an empty reply, work pushed back to the person, an unhappy follow-up, a turn handled well and one with no input), which become a proposed new case for the dataset of badly handled inputs or come back unresolved. One number: the share of cases whose result equals the expected edit or reason. Real corrections from people are not in this set; whether a correction is then followed in later answers is measured by ESOI Application on the edit and by the Response Quality metrics on the answers.

**Limitations**: The cases are written, not replayed from real feedback.

**Cascading conditionals**:
- free [sample=full | real=no | gate=competitive | tier=2]
  - **When**: the arm and its rival were recorded on the same cases
- one [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **When**: the cases with no model call pass: one real case runs end to end and is read by the intent owner

**Solution ids**:
- [feedback-learning](#feedback-learning) (Feedback Learning)

**Ideal ids**:
- [hideal-feedback-changes-behaviour](../SPECS.md#hideal-feedback-changes-behaviour) (Feedback changes behaviour)

**Command**: esoi run feedback_learning --impl scoped_record_edit; esoi run feedback_learning --impl kept_note

**Parent metric ids**:
- [metric-the-consciousness](../../SPECS.md#metric-the-consciousness) (A representative asks when the person would want to be asked)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration.
