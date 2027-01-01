# Choose who answers a pending input

**Purpose:** Keep a person's attention for what only that person can answer, and let an AI representative answer the rest in the person's name.

Breadcrumb: [Top](../../../../esoi/README.md) > [Consciousness](../../README.md) > [AI Session Experience](../README.md) > Choose who answers a pending input

Part of [AI Session Experience](../README.md)

## [Choose who answers a pending input](README.md) ([`choose-who-answers-a-pending-input`](SPECS.md#choose-who-answers-a-pending-input))

**Approach:** Settle each pending input by what is known of it: what only a person holds goes to the person, a short list of alternatives becomes buttons with the AI's default preselected, an AI default is confirmed, and what is already known or is nobody's to answer is not asked.

**Out of scope:** Whether a risky step needs a person (Decide when to ask a person does that), the order and batch of the asks (Prioritization), carrying an ask to a person and the answer back, and wording the question.

- **Problems:**
  - **[A person is asked what an AI could answer](SPECS.md#hprob-a-person-is-asked-what-an-ai-could-answer):** Pending inputs of solutions reach a person whether or not only a person can answer them: a rubric already decided, an answer already on record, a free reversible action, a setting with a default, and asks assigned to an account nobody answers.
- **Ideals:**
  - **[A person answers only what only a person holds](SPECS.md#hideal-a-person-answers-only-what-only-a-person-holds):** Money, credentials, calibration verdicts, open reflections and policy preferences are put to the person; everything else is answered by an AI representative in the person's name and told afterwards.
  - **[Asked only when wanted](../../SPECS.md#hideal-asked-only-when-the-person-would-want-it):** An AI representative asks a person when that person would want to be asked, and otherwise proceeds or declines.
- **Used by:** [Align with the people served](../../../README.md), [Work with the AI during a session](../../SPECS.md#work-with-the-ai-during-a-session)
- **Entry call:** `hubofhubs.run("choose-who-answers-a-pending-input", ...)`
- **Selected implementation:** **[By What Only a Person Holds](SPECS.md#choose-who-answers-a-pending-inputby_what_only_a_person_holds):** Rules over what is stated of the input, with no model call, in a fixed order: an answer already on record, derivable, covered by a standing answer of the Representative, or nobody's to give is applied by the representative and not asked; money, a credential, a calibration verdict, an open reflection or a policy preference goes to the person, as buttons when the solution names two or more alternatives; a declared default or an input nobody asks an end user is applied; two or more named alternatives become buttons; an AI default is confirmed, by the representative only when reversible, free and internal. Its decision comes back in the shape of Decide when to ask a person.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-choose-who-answers-a-pending-input):** Forty real asks put to people in the work of the Quest AI, Quest AI Runner, ESOI and the hub (evaluation/who_answers/build_cases.py), each stated as what the caller knows of the pending input and settled by hand from the written record: seven only a person could answer, seven where only a confirmation of an AI default was needed, fourteen that should never have been asked and twelve that should have been offered as buttons. One number: the share settled the way the record says (the way, and who answers where the way fixes it). Cannot see: the facts of each case were read from the records by the author, so a different reading of a record would move a case, and a model that has to state the facts itself is not measured here.
  - **Formula:** [(measurement-harness, 0.3333), (scripted-check, 0.3333), (resource-metering, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)**
- Implemented by: [`hubofhubs/consciousness/ai_session_experience/who_answers/__init__.py`](__init__.py), [`hubofhubs/consciousness/ai_session_experience/who_answers/answer_words.py`](answer_words.py), [`hubofhubs/consciousness/ai_session_experience/who_answers/answerers.py`](answerers.py), [`hubofhubs/consciousness/ai_session_experience/who_answers/interface.py`](interface.py), [`hubofhubs/consciousness/ai_session_experience/who_answers/tests/test_who_answers.py`](tests/test_who_answers.py), [`docs/reference/work-trace-event.schema.json`](../../../../docs/reference/work-trace-event.schema.json), [`hubofhubs/consciousness/__init__.py`](../../__init__.py), [`hubofhubs/consciousness/ai_session_experience/__init__.py`](../__init__.py) and 262 more

### Top implementations of Choose who answers a pending input

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | By What Only a Person Holds (`by_what_only_a_person_holds`) | score 1.00 (40 of 40 cases) | free | selected |
| 2 | Ask Every Person (`ask_every_person`) | score 0.42 (7 of 40 cases) | free |  |

How sure: the lead of `by_what_only_a_person_holds` is large enough to expect it on other cases like these.

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-choose-who-answers-a-pending-input)**. Forty real asks put to people in the work of the Quest AI, Quest AI Runner, ESOI and the hub (evaluation/who_answers/build_cases.py), each stated as what the caller knows of the pending input and settled by hand from the written record: seven only a person could answer, seven where only a confirmation of an AI default was needed, fourteen that should never have been asked and twelve that should have been offered as buttons.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[By What Only a Person Holds](SPECS.md#choose-who-answers-a-pending-inputby_what_only_a_person_holds)** | `choose-who-answers-a-pending-input:by_what_only_a_person_holds` | Rules over what is stated of the input, with no model call, in a fixed order: an answer already on record, derivable, covered by a standing answer of the Representative, or nobody's to give is applied by the representative and not asked; money, a credential, a calibration verdict, an open reflection or a policy preference goes to the person, as buttons when the solution names two or more alternatives; a declared default or an input nobody asks an end user is applied; two or more named alternatives become buttons; an AI default is confirmed, by the representative only when reversible, free and internal. Its decision comes back in the shape of Decide when to ask a person. | [`answerers.py`](answerers.py) | selected | none |
| **[Ask Every Person](SPECS.md#choose-who-answers-a-pending-inputask_every_person)** | `choose-who-answers-a-pending-input:ask_every_person` | Puts every pending input to the person as an open question. | [`answerers.py`](answerers.py) |  | none |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-choose-who-answers-a-pending-input):** Forty real asks put to people in the work of the Quest AI, Quest AI Runner, ESOI and the hub (evaluation/who_answers/build_cases.py), each stated as what the caller knows of the pending input and settled by hand from the written record: seven only a person could answer, seven where only a confirmation of an AI default was needed, fourteen that should never have been asked and twelve that should have been offered as buttons. One number: the share settled the way the record says (the way, and who answers where the way fixes it). Cannot see: the facts of each case were read from the records by the author, so a different reading of a record would move a case, and a model that has to state the facts itself is not measured here. (leader `by_what_only_a_person_holds`, 40 of 40 cases)

## Problems

- **[A person is asked what an AI could answer](SPECS.md#hprob-a-person-is-asked-what-an-ai-could-answer):** Pending inputs of solutions reach a person whether or not only a person can answer them: a rubric already decided, an answer already on record, a free reversible action, a setting with a default, and asks assigned to an account nobody answers.

## Ideals

- **[A person answers only what only a person holds](SPECS.md#hideal-a-person-answers-only-what-only-a-person-holds):** Money, credentials, calibration verdicts, open reflections and policy preferences are put to the person; everything else is answered by an AI representative in the person's name and told afterwards.

## Where to go next

- Up: [hubofhubs](../../../README.md)
- Intent: [AI Session Experience](../README.md)
- Repository: [top README](../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
