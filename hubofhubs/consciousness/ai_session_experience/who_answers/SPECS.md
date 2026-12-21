# Specifications of who_answers

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [AI Session Experience](../SPECS.md#ai_session_experience)

## Problems

### hprob-a-person-is-asked-what-an-ai-could-answer

<!-- esoi-base: name=31c91761 description=4fe2be6c who_has_it=531d1000 significance=517c009b impediment=c555ef19 constraints=59031cff workarounds=727d1cae solution_ids=76beccbe ideal_ids=3da12a2c parent_problem_ids=4a1b1ed9 -->

**Name:** A person is asked what an AI could answer

**Description:** Pending inputs of solutions reach a person whether or not only a person can answer them: a rubric already decided, an answer already on record, a free reversible action, a setting with a default, and asks assigned to an account nobody answers.

**Who has it:** People whose AI representatives need decisions from them, and the people who answer for a team.

**Significance:** Of forty real asks, fourteen should never have been asked and seven needed only one tap on a default the AI could state, so over half spent a person's scarce attention on nothing they alone could give, and some waited days for a yes that was never in doubt.

**Impediment:** No solution decides, for an input of a solution, whether a person or an AI representative answers it; each solution's application question asks the person for everything, and the risk gate only looks at risky steps.

**Constraints:** What only a person holds (money, a credential, a calibration verdict, an open reflection, a policy preference) is never answered for them.

**Workarounds:** A three-day rule that lets the AI decide when no one answers.

**Solution ids:**
- [choose-who-answers-a-pending-input](#choose-who-answers-a-pending-input) (Choose who answers a pending input)

**Ideal ids:**
- [hideal-a-person-answers-only-what-only-a-person-holds](#hideal-a-person-answers-only-what-only-a-person-holds) (A person answers only what only a person holds)

**Parent problem ids:**
- [hprob-ai-asks-on-one-fixed-rule](../../SPECS.md#hprob-ai-asks-on-one-fixed-rule) (Asking by one fixed rule)

## Ideals

### hideal-a-person-answers-only-what-only-a-person-holds

<!-- esoi-base: name=d20c4beb principle=e528f121 state_description=918b9acc hints_of_measurement=17a1033c problem_ids=e9a3a624 solution_ids=76beccbe parent_ideal_ids=3ae861cb -->

**Name:** A person answers only what only a person holds

**Principle:** Money, credentials, calibration verdicts, open reflections and policy preferences are put to the person; everything else is answered by an AI representative in the person's name and told afterwards.

**State description:** You are asked when your answer is the one thing missing, with the question stated on its own and your options as buttons when there are options. What the AI could settle is settled and noted in one line, and a decision you made once is not asked again.

**Hints of measurement:** On real asks, the share settled as the record shows they should have been, and the share of asks that went to a person that only a person could answer.

**Problem ids:**
- [hprob-a-person-is-asked-what-an-ai-could-answer](#hprob-a-person-is-asked-what-an-ai-could-answer) (A person is asked what an AI could answer)

**Solution ids:**
- [choose-who-answers-a-pending-input](#choose-who-answers-a-pending-input) (Choose who answers a pending input)

**Parent ideal ids:**
- [hideal-asked-only-when-the-person-would-want-it](../../SPECS.md#hideal-asked-only-when-the-person-would-want-it) (Asked only when wanted)

## Solutions

### choose-who-answers-a-pending-input

<!-- esoi-base: name=4ba19b64 approach=1e552999 purpose=839cac15 description=5a2b4cbc out_of_scope=3bd57838 measures_of_success=c6239f64 milestones=465ba3e7 parameters=903ea500 inputs=fd0df6aa outputs=d2a6b8e9 effects=b71d2d9e usage_notes=17e36ce4 application_question=665e6b73 problem_ids=e9a3a624 ideal_ids=550ce523 metric_ids=b61c65c2 implementations=444e810e interface_name=fbb2d84c selected=3514e222 authoritative_metric_id=b61c65c2 milestones_sentence=c824a3ce specializes=f8f0b8ba -->

> Chosen now: [By What Only a Person Holds](#choose-who-answers-a-pending-inputby_what_only_a_person_holds) (it is the one selected and the metric determines it best, 40 of 40 cases).

**Name:** Choose who answers a pending input

**Approach:** Settle each pending input by what is known of it: what only a person holds goes to the person, a short list of alternatives becomes buttons with the AI's default preselected, an AI default is confirmed, and what is already known or is nobody's to answer is not asked.

**Purpose:** Keep a person's attention for what only that person can answer, and let an AI representative answer the rest in the person's name.

**Description:** Decides, for one pending input of a solution (a parameter or an input nobody has supplied yet), whether a person or an AI representative answers it and in what form. What only a person holds (money, a credential, a calibration verdict, an open reflection, a policy preference) is put to the person, as an open question or, when the solution names alternatives, as buttons with a pass that lets the AI default stand. An AI default is confirmed, quietly by the representative when the change is reversible, free and touches nothing the person owns or sees, else by one tap of the person. What is already on record, can be read from what the AI holds, is covered by a standing answer of the person's Representative, has a default the solution declares, is not asked of an end user or cannot be answered by any person is applied by the representative with a note and never asked. A specialization of Decide when to ask a person: it decides on a pending input where that decides on a risk signal, and it also returns the form of the ask. It states what to put to a person; the order and the batch are Prioritization's, carrying the ask is Carry an ask to a person and the answer back.

**Out of scope:** Whether a risky step needs a person (Decide when to ask a person does that), the order and batch of the asks (Prioritization), carrying an ask to a person and the answer back, and wording the question.

**Measures of success:** The share of real pending inputs settled the way the record shows they should have been: only a person's asked of the person, a default confirmed, a known answer never asked, and alternatives offered as buttons.

**Milestones:**
- real-asks-settled [metric=metric-who-answers@tier-2]
  - **Sentence:** The share of forty real pending inputs settled the way the record shows they should have been (authoritative metric metric-who-answers).

**Parameters:** None.

**Inputs:**
- pending (what the caller knows of the input: name, kind, default, declared_default, on_record, derivable, standing, person_supplied, can_answer, candidates, reversible, free, internal)
- person (whose input it is)
- context (the standing answers the person's Representative holds)

**Outputs:**
- answerer (human or ai-representative)
- way (only-a-person, confirm-default, never-ask or offer-buttons)
- ask (whether anyone is put a question)
- mode (open-question, buttons, confirm-card or apply-and-note)
- buttons (how many choices, with a pass where the AI has a default)
- reason (why)

**Effects:** None: it reads nothing and calls no model.

**Usage notes:** `hubofhubs.run("choose-who-answers-a-pending-input", {"pending": {"name": "dollar cap per call", "kind": "money"}})` returns who answers and how. `ConsciousnessComposition.who_answers(pending, person)` passes the standing answers the person's Representative holds. The caller states what it knows of the input from the solution's own declaration (a parameter with a stated default, the alternatives it names); what only a person holds is `money`, `credential`, `verdict`, `reflection` and `policy`.

**Application question:** Which of these decisions are yours alone, and which may your AI representative settle and tell you afterwards?

**Problem ids:**
- [hprob-a-person-is-asked-what-an-ai-could-answer](#hprob-a-person-is-asked-what-an-ai-could-answer) (A person is asked what an AI could answer)

**Ideal ids:**
- [hideal-a-person-answers-only-what-only-a-person-holds](#hideal-a-person-answers-only-what-only-a-person-holds) (A person answers only what only a person holds)
- [hideal-asked-only-when-the-person-would-want-it](../../SPECS.md#hideal-asked-only-when-the-person-would-want-it) (Asked only when wanted)

**Metric ids:**
- [metric-who-answers](#metric-for-choose-who-answers-a-pending-input)

**Implementations:**
- [by_what_only_a_person_holds](#choose-who-answers-a-pending-inputby_what_only_a_person_holds) (By What Only a Person Holds)
- [ask_every_person](#choose-who-answers-a-pending-inputask_every_person) (Ask Every Person)

**Interface name:** AnswererChoosing

**Selected:** [by_what_only_a_person_holds](#choose-who-answers-a-pending-inputby_what_only_a_person_holds) (By What Only a Person Holds)

**Authoritative metric id:** [metric-who-answers](#metric-for-choose-who-answers-a-pending-input)

**Specializes:** decide-when-to-ask-a-person

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Knowledge:** text` to fill one): Knowledge, Tags.

## Implementations

### choose-who-answers-a-pending-input:by_what_only_a_person_holds

<!-- esoi-base: name=a4c7ec28 description=4cd8a73e advantages=5216eb84 disadvantages=c2d4b7a1 artifacts=98be5b07 solution_id=76beccbe -->

**Name:** By What Only a Person Holds

**Description:** Rules over what is stated of the input, with no model call, in a fixed order: an answer already on record, derivable, covered by a standing answer of the Representative, or nobody's to give is applied by the representative and not asked; money, a credential, a calibration verdict, an open reflection or a policy preference goes to the person, as buttons when the solution names two or more alternatives; a declared default or an input nobody asks an end user is applied; two or more named alternatives become buttons; an AI default is confirmed, by the representative only when reversible, free and internal. Its decision comes back in the shape of Decide when to ask a person.

**Advantages:** Free, instant and explainable: each decision states the fact that settled it, and it was written against forty real asks, a third of which should never have been put to anyone.

**Disadvantages:** It trusts what the caller states of the input, so a wrong fact (a default that is not safe, a derivable answer that is not) gives a wrong decision; the kinds it knows are five.

**Artifacts:**
- [hubofhubs/consciousness/ai_session_experience/who_answers/answerers.py](answerers.py)

**Solution id:** [choose-who-answers-a-pending-input](#choose-who-answers-a-pending-input) (Choose who answers a pending input)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent, Baseline.

### choose-who-answers-a-pending-input:ask_every_person

<!-- esoi-base: name=5a5faacf description=61b022e4 advantages=2598dde8 disadvantages=9ca8d126 artifacts=98be5b07 solution_id=76beccbe -->

**Name:** Ask Every Person

**Description:** Puts every pending input to the person as an open question.

**Advantages:** Free, and never answers for a person.

**Disadvantages:** Asks for what is already known or was never the person's, and gives no buttons: the bound the other arm has to beat.

**Artifacts:**
- [hubofhubs/consciousness/ai_session_experience/who_answers/answerers.py](answerers.py)

**Solution id:** [choose-who-answers-a-pending-input](#choose-who-answers-a-pending-input) (Choose who answers a pending input)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent, Baseline.

## Metrics

### Metric for Choose who answers a pending input

<!-- esoi-base: purpose=3b953dbe limitations=13fd8892 cascading_conditionals=d0d53fab formula=1f00d1f7 cascading_conditionals_when=ad1bda31 solution_ids=76beccbe measuring_solution_ids=3fbb6d3b ideal_ids=3da12a2c command=94f5f08d parent_metric_ids=d1dab7d3 -->

**Metric id:** metric-who-answers · **Measures:** [choose-who-answers-a-pending-input](#choose-who-answers-a-pending-input)

**Formula:** [(measurement-harness, 0.3333), (scripted-check, 0.3333), (resource-metering, 0.3333)]

> **Measured by:**
>
> - **measurement-harness** ([measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness))
> - **scripted-check** ([scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check))
> - **resource-metering** ([resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering))

**Purpose:** Forty real asks put to people in the work of the Quest AI, Quest AI Runner, ESOI and the hub (evaluation/who_answers/build_cases.py), each stated as what the caller knows of the pending input and settled by hand from the written record: seven only a person could answer, seven where only a confirmation of an AI default was needed, fourteen that should never have been asked and twelve that should have been offered as buttons. One number: the share settled the way the record says (the way, and who answers where the way fixes it). Cannot see: the facts of each case were read from the records by the author, so a different reading of a record would move a case, and a model that has to state the facts itself is not measured here.

**Limitations:** Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:**
- free [sample=full | real=no | gate=competitive | tier=2]
  - **When:** the arm and its rival were recorded on the same cases

**Solution ids:**
- [choose-who-answers-a-pending-input](#choose-who-answers-a-pending-input) (Choose who answers a pending input)

**Measuring solution ids:**
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)
- [resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)

**Ideal ids:**
- [hideal-a-person-answers-only-what-only-a-person-holds](#hideal-a-person-answers-only-what-only-a-person-holds) (A person answers only what only a person holds)

**Command:** esoi run who_answers --impl by_what_only_a_person_holds; esoi run who_answers --impl ask_every_person

**Parent metric ids:**
- [metric-the-consciousness](../../../SPECS.md#metric-for-align-with-the-people-served)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters.
