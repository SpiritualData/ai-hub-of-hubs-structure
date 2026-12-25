# Specifications of feedback_learning

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Consciousness](../SPECS.md#consciousness)

## Solutions

### learn-from-feedback

<!-- esoi-base: name=7d5a12a1 approach=643d6ead purpose=70d5e7c3 description=ad2a5a2d out_of_scope=1fc1f09a measures_of_success=5903a338 milestones=9398f58f parameters=903ea500 inputs=6d4bab3e outputs=a0751a24 effects=3e1185de usage_notes=593abc31 problem_ids=bd33602b ideal_ids=fe08a6ee metric_ids=7da834f6 implementations=3e6085a5 interface_name=82f8fb1e selected=b7962c08 authoritative_metric_id=7da834f6 milestones_sentence=d294993d -->

> Chosen now: [Scoped Record Edit](#learn-from-feedbackscoped_record_edit) (it is the one selected and it leads the metric, 19 of 19 cases).

**Name:** Learn from feedback

**Approach:** Recognise a mistake in what a person says, changes or does next, find the specification that allowed it, and propose what would have prevented it, in words that carry nothing private.

**Purpose:** Make what went wrong once change behaviour afterwards.

**Description:** What goes wrong once changes behaviour afterwards, for everyone the product serves and not only for the person who noticed. A correction, a piece of feedback or a turn that ended badly is traced to the specification that allowed it, and what is learned lands there as a proposed change, a case for its metric or knowledge. The person's real words stay in the deployment that holds them; only a rewrite with nothing private in it travels further.

**Out of scope:** Applying the edit (ESOI Application does that), deciding the profile the person prefers (Representatives own it) and the thresholds for asking (Judgment Calls owns them).

**Measures of success:** A correction given once is followed afterwards, and a message that corrects nothing changes nothing. A mistake is attributed to the solution that allowed it or left unattributed, never attributed confidently to the wrong one. Nothing private appears in what leaves the deployment.

**Milestones [human]:**
- correction-recognised-and-traced [metric=metric-feedback-learning@tier-2]
  - **Sentence:** A set of scripted messages exists, some corrections and some not: each correction is recognised and traced to the specification that allowed the mistake, and a message that corrects nothing proposes nothing.
- mistakes-attributed-nothing-private [metric=metric-feedback-learning@tier-2]
  - **Sentence:** A set of written mistakes of each kind exists: each is attributed to the solution that allowed it or left unattributed, the most frequent failing solution comes first, and no neutral case carries a private term.
- correction-followed-on-real-work [metric=metric-feedback-learning@tier-3]
  - **Sentence:** On one real piece of work, a correction a person gives once is followed the next time the same situation arises.

**Parameters:** None.

**Inputs:**
- person_feedback (what a person said or changed, with the work it answers)
- stated_correction (feedback already stated as a correction)
- mistake_record (a mistake record: how it was noticed, the request, the reply, the person's words and the steps the turn took)
- noticing_kind (how a mistake was noticed: stated feedback, the next message, a correction, an undo, a cancelled approval, a request the quick path declined and the full path then did, a repeated request, a regenerated reply, or noticed by the system itself)
- candidate_solutions (for attribution, the solutions that could have allowed it, each with its approach and its parent)
- private_terms (for the rewrite, the terms private to that person)

**Outputs:**
- is_correction (whether what the person said or changed is a correction)
- proposed_change (if so, the change proposed to the specification that allowed it, with what was learned)
- attributed_solution (for a mistake record, the solution that most likely allowed it, with a reason and how sure, or none when it cannot tell)
- neutral_case (a case with the request rewritten with nothing private, and what a good handling does, or none when anything private remains)
- grouped_mistakes (the mistakes grouped by solution and kind, most frequent first)
- landing_places (where each group should land: a new example, a case for that solution's metric, or proposed knowledge once the same lesson recurs)

**Effects:** none_of_its_own (what it proposes is applied elsewhere)

**Usage notes:** Hand it what a person said or changed together with the work it answers. A product records each mistake where it is noticed, off the reply path, keeps the real words in its own store, and runs attribution and the rewrite in small batches. Give attribution only the solutions on the turn's trace and the product's top-level ones, never the whole collection. A rewrite that still carries a private term is dropped, never retried with a weaker check. Only neutral cases leave a deployment, and through a reviewed path.

**Problem ids:**
- [hprob-feedback-is-forgotten](../SPECS.md#hprob-feedback-is-forgotten) (Feedback forgotten)
- [hprob-judgement-built-into-each-method-and-product](../../SPECS.md#hprob-judgement-built-into-each-method-and-product) (Judgement built into each method and product)

**Ideal ids:**
- [hideal-feedback-changes-behaviour](../SPECS.md#hideal-feedback-changes-behaviour) (Feedback changes behaviour)
- [hideal-shared-measured-judgement](../../SPECS.md#hideal-shared-measured-judgement) (Shared, measured judgement)

**Metric ids:**
- [metric-feedback-learning](#metric-for-learn-from-feedback)

**Implementations:**
- [scoped_record_edit](#learn-from-feedbackscoped_record_edit) (Scoped Record Edit)
- [kept_note](#learn-from-feedbackkept_note) (Kept Note)
- [recognised_correction](#learn-from-feedbackrecognised_correction) (Correction Recognised and Traced)
- [ledger](#learn-from-feedbackledger) (File-Backed Feedback Ledger)

**Interface name:** FeedbackLearning;FeedbackKeeping;FeedbackStore

**Selected:** [scoped_record_edit](#learn-from-feedbackscoped_record_edit) (Scoped Record Edit)

**Authoritative metric id:** [metric-feedback-learning](#metric-for-learn-from-feedback)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Knowledge:** text` to fill one): Knowledge, Tags, Application question.

## Implementations

### learn-from-feedback:kept_note

<!-- esoi-base: name=37583a56 description=d325d98a advantages=3a2c25fb disadvantages=9a5d5774 artifacts=f397f303 solution_id=3921d114 -->

**Name:** Kept Note

**Description:** Keeps the feedback text as a note for the next reply: the common way, which changes the next answer and proposes no edit, so the person gives the correction again once the note is gone.

**Advantages:** Takes any feedback text, however vague.

**Disadvantages:** Proposes no edit, so nothing is kept in a spec or metric and the person gives the correction again: the baseline the edit has to beat.

**Artifacts:**
- [hubofhubs/consciousness/feedback_learning/propose.py](propose.py)

**Solution id:** [learn-from-feedback](#learn-from-feedback) (Learn from feedback)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### learn-from-feedback:scoped_record_edit

<!-- esoi-base: name=c4317cd7 description=38e0c3e7 advantages=fa596dca disadvantages=a2d66ac2 artifacts=f397f303 solution_id=3921d114 -->

**Name:** Scoped Record Edit

**Description:** A correction that names what it concerns (``about``: a record id; ``field``; ``to``: the new value) becomes one edit to that record, scoped to the person who gave it. Feedback that names no target or no new value is returned unresolved with what is missing, because guessing an edit would change behaviour for someone on a misreading. A turn reported as handled badly (structured signals: unmet goal, error, empty reply, work pushed back to the person, unhappy follow-up) becomes one proposed new case for a dataset of badly handled inputs, for a person to prioritise.

**Advantages:** Produces a reviewable edit to one record that Judgment Calls can decide on and ESOI Application can apply, so the correction is kept and is the person's own.

**Disadvantages:** Needs the feedback to name its target, field and new value; vaguer feedback comes back unresolved until a person or an upstream reader names them.

**Artifacts:**
- [hubofhubs/consciousness/feedback_learning/propose.py](propose.py)

**Solution id:** [learn-from-feedback](#learn-from-feedback) (Learn from feedback)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### learn-from-feedback:recognised_correction

<!-- esoi-base: name=c6f0ce5a description=0d8c53ff advantages=8e9c9a95 disadvantages=c6c1f627 artifacts=f8ea1c9a solution_id=3921d114 uses_solution_ids=5499318c -->

**Name:** Correction Recognised and Traced

**Description:** A fast model decides whether a person's message or edit corrects the work it answers and states the correction in one sentence. Relevant Solutions names the specifications the work rested on, and the proposal names the one that allowed the mistake, the improvement to it, worded from the person's own words and adding nothing they did not say, and the knowledge item to keep: a lesson held as ESOI holds knowledge in context (whose it is, the correction it came from, the specification it applies to, and a status that takes it out of use).

**Advantages:** A person corrects in their own words, once, with no form to fill in, and the learning lands where the next actor reads it.

**Disadvantages:** Model calls for each message that follows AI work. A message wrongly read as a correction proposes an edit nobody wanted.

**Artifacts:**
- [hubofhubs/consciousness/feedback_learning/recognised_correction.py](recognised_correction.py)

**Solution id:** [learn-from-feedback](#learn-from-feedback) (Learn from feedback)

**Uses solution ids:**
- [send-model-calls-through-one-path](../../world/SPECS.md#send-model-calls-through-one-path) (Send model calls through one path)
- @esoi/contextual-knowledge
- @esoi/evolve-python-code

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

### learn-from-feedback:ledger

<!-- esoi-base: name=83e70e47 description=d579f04b advantages=bfc5e24e disadvantages=7cb0b4b5 artifacts=b6ec7101 solution_id=3921d114 -->

**Name:** File-Backed Feedback Ledger

**Description:** Keeps every tracked item in one small JSON document beside the lane's state, locked across threads and processes and written atomically, with a state machine of open, in progress, partially applied, needs reapplying and done. It exposes a two-method store seam so another store can replace the file, and offers standing rules to a guidance writer.

**Advantages:** Needs no database, survives restarts, keeps the person's words intact, and the vocabulary and state machine are shared by any store behind the seam.

**Disadvantages:** Whole-document read and replace does not scale to very large histories, and the file is single-host. Correctness of status rests on the run reporting its disposition honestly.

**Artifacts:**
- [hubofhubs/consciousness/feedback_learning/feedback_ledger.py](feedback_ledger.py)

**Solution id:** [learn-from-feedback](#learn-from-feedback) (Learn from feedback)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

## Metrics

### Metric for Learn from feedback

<!-- esoi-base: purpose=e1ee68fb limitations=13fd8892 cascading_conditionals=835af2bc formula=b802b04e cascading_conditionals_when=ebe69654 solution_ids=3921d114 measuring_solution_ids=df7138e5 ideal_ids=992f096e command=4307ad4c parent_metric_ids=d1dab7d3 -->

**Metric id:** metric-feedback-learning · **Measures:** [learn-from-feedback](#learn-from-feedback)

**Formula:** [(measurement-harness, 0.3333), (labelled-answer-check, 0.3333), (resource-metering, 0.3333)]

> **Measured by:**
>
> - **measurement-harness** ([measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness))
> - **labelled-answer-check** ([labelled-answer-check](../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check))
> - **resource-metering** ([resource-metering](../../self/integrity/measuring_methods/SPECS.md#resource-metering))

**Purpose:** Nineteen written cases (evaluation/feedback_learning/build_cases.py): six corrections that name a record, a field and a new value for a spec, a metric or a quality profile, two that name the person so the edit is scoped to them, and four too vague to turn into an edit, which must come back unresolved, and seven reports of a turn that ended badly (an unmet goal, an error, an empty reply, work pushed back to the person, an unhappy follow-up, a turn handled well and one with no input), which become a proposed new case for the dataset of badly handled inputs or come back unresolved. One number: the share of cases whose result equals the expected edit or reason. Real corrections from people are not in this set; whether a correction is then followed in later answers is measured by ESOI Application on the edit and by the Response Quality metrics on the answers. Cannot see: The cases are written, not replayed from real feedback.

**Limitations:** Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:**
- free [sample=full | real=no | gate=competitive | tier=2]
  - **When:** the arm and its rival were recorded on the same cases
- one [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **When:** the cases with no model call pass: one real case runs end to end and is read by the intent owner

**Solution ids:**
- [learn-from-feedback](#learn-from-feedback) (Learn from feedback)

**Measuring solution ids:**
- [measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [labelled-answer-check](../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)
- [resource-metering](../../self/integrity/measuring_methods/SPECS.md#resource-metering)

**Ideal ids:**
- [hideal-feedback-changes-behaviour](../SPECS.md#hideal-feedback-changes-behaviour) (Feedback changes behaviour)

**Command:** esoi run feedback_learning --impl scoped_record_edit; esoi run feedback_learning --impl kept_note

**Parent metric ids:**
- [metric-the-consciousness](../../SPECS.md#metric-for-align-with-the-people-served)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters.
