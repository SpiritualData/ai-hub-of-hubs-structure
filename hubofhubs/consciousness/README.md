# Consciousness

**Vision statement:** The AI system works in alignment with the humans it serves.

Breadcrumb: [Top](../../esoi/README.md) > Consciousness

This sub-intent is an implementation of the solution `align-with-the-people-served` of its parent intent [`hub-of-hubs`](../../esoi/README.md).

**Opportunities:** Learning when to ask, per person, ordering what reaches the person so their scarce attention goes to what unblocks the most work, and translating priorities that are only implied, are opportunities beyond any risk watch: the same step may need a question for one person and none for another. Feedback can then change specs and metrics without a person repeating a correction.

**Description:** Adapting to the humans the system works with. Represents a person, resolves priorities and learns from feedback.

**Advantages:** Each person's way is learned apart from every other person's.

**Disadvantages:** A specification only: no arm carries any of its solutions out yet.

**Artifacts:** [hubofhubs/consciousness/flow.py](flow.py)

## How the solutions fit together

Consciousness is where the system adapts to the humans and policies it works for. It is the interface with their awareness: what they notice, want, decide and learn reaches the rest of the system here. Each AI rep has its own identity, authority and records, and the rest of the system works for it within that authority. Representatives hold who a rep is and the authority, data scope, preferences and quality profile it carries, with or without a person behind it, and delegate keeping and recalling its history to Long-Term Memory, which recalls through Context Retriever. Request Intake takes in what people ask through Intake Sources. Conversation Parts says, for each message among any humans and AIs, whom it is for, on whose behalf each AI answers and who reads it, by one rule whatever sort of chat it is. The interactive entry is AI Session Experience: a person types in a plain terminal and each line goes through the front door, and a person can also work with the AI while it works, whatever harness does the work, watching each step and helper, stopping and resuming, sending a correction and seeing it taken up, and approving a risky step. It has three parts on one event and control contract: Terminal Experience draws the work and any question in a terminal, so the next line answers an open question; Frontend Interface carries the same session as plain data for a separate web or mobile frontend; and Structure In View shows which solutions the AI is working on and what each sub-agent does there, opened only on request. Prioritization is the one place that orders three things for a person: the work the system is about to start unasked, which Intelligence says is due; the asks that arrive from Judgment Calls once it has decided to ask; and the person's own goals, which Intelligence keeps live. It also turns priorities a person states or implies into ESOI. Judgment Calls decides whether to ask, proceed or decline when a step is risky, and how the ask is timed. Who Answers decides, for a pending input of a solution, whether a person or an AI representative answers it (what only a person holds goes to the person, an AI default is confirmed, what is already known is never asked, and alternatives become buttons), using the standing answers the person's Representative holds. Asks and Answers then carries an ask to the person as a plain mapping with one button per choice and carries the pressed button back to the source of the decision, applied once, from the source's own record. Feedback Learning proposes edits to specs and metrics, never to prompts. Those edits are applied directly, with no approval step, unless Judgment Calls decides to ask. Simulated People stand in for the people a measurement needs when the real ones cannot be asked: each is cast from a stated population, acts as a Representative of its own, and its judgement is recorded as simulated so that a real person's overrides it. Limit confirmations along a path uses Confirm or proceed on an AI answer to choose, over a whole path of work, the few answers an AI gave that the person confirms now, in one batch, and those they confirm afterwards. Ask the question that matters most looks beyond any one piece of work: among what a person has left open in what they care about, it chooses the one question whose answer would settle more than the asking costs them, or none.

## Diagram

Each arrow points to a solution that uses the outputs of the one it comes from, and its label names those outputs.

```mermaid
flowchart LR
    accTitle: How the solutions of Consciousness connect
    accDescr: 2 solutions and 1 arrow. Each arrow runs from a solution to one that uses what it gives. The list below the diagram says the same in words.
    s0["Confirm or proceed on an AI answer<br/>(confirm-or-proceed-on-an-ai-answer)"]
    s1["Limit confirmations along a path<br/>(limit-confirmations-along-a-path)"]
    s0 -->|"decision, holds, chance_wrong, loss, reason, waits_because, settles_after_days"| s1
```

The same in words:

- Confirm or proceed on an AI answer gives decision, holds, chance wrong, loss, reason, waits because, settles after days to Limit confirmations along a path

## Code view

Each solution as a function call: inputs by position, parameters by name, outputs on the left.

```python
structure_view, frontend_data, structure_lines, exit_code = work_with_the_ai_during_a_session(session_events, controls, esoi_records, line_width=line_width, prompt_text=prompt_text, open_solution_ids=open_solution_ids)
result = carry_an_ask_to_a_person_and_the_answer_back(..., command=command, pythonpath=pythonpath, folder=folder, timeout=timeout, runner=runner, answers=answers, classifier=classifier)
parts, people, unasked, names = give_each_participant_a_part_in_a_conversation(participants, intent_owner, message, judge, answers=answers, open_to_others=open_to_others, takes_up_requests=takes_up_requests, called=called, stand_in=stand_in)
relation, with_request, with_requests, after, reason = coordinate_requests_that_run_at_the_same_time(running, request, intent_owner, judge, may_change_running=may_change_running)
is_correction, proposed_change, attributed_solution, neutral_case, grouped_mistakes, landing_places = learn_from_feedback(person_feedback, stated_correction, mistake_record, noticing_kind, candidate_solutions, private_terms)
decision, report_decision, person_needed, question, ask_policy = decide_when_to_ask_a_person(risk_signal, risk_report, handled_classes, person, finished_work, standing, asks, ask, policies=policies)
ordered_items, held_back_items, quality_profile_weights = prioritize_what_competes_for_attention(person, request, items, stated_preferences, item_kind=item_kind, ask_batch_size=ask_batch_size, time=time)
representative_profile = act_as_a_representative(representative_id, asking_person)
requests = take_in_requests_once(sources, person)
cast, answers = simulate_people_for_measurement(person_kind, real_examples, task, cast_size=cast_size, seed=seed)
decision, holds, chance_wrong, loss, reason, waits_because, settles_after_days = confirm_or_proceed_on_an_ai_answer(answer, dependents, calibration_table=calibration_table)
understand_next_focus()
question, why, worth, others, quiet, next_at = ask_the_question_that_matters_most(questions, history, now, invited)
say, why, offer, ask, quiet, noticed = offer_one_thing_unasked(around, now, ask, earlier, language)
ask, later, proceed, holds, waiting = limit_confirmations_along_a_path(pending, history, interruptions, batch=batch, most=most)
```

## Problems and ideals

**Problems**

- **[Asking by one fixed rule](SPECS.md#hprob-ai-asks-on-one-fixed-rule):** Most AI assistants decide when to ask by one fixed rule, so one person is interrupted for steps they would have allowed and another is surprised by steps they would have wanted to approve.
- **[Feedback forgotten](SPECS.md#hprob-feedback-is-forgotten):** In many assistants a correction changes the next reply but is not kept, so the person has to give it again.
- **[Requests from unseen places](SPECS.md#hprob-requests-come-from-places-the-system-cannot-see):** People make requests where they already work (a chat, a task list, the action items of a meeting), and a system that only answers one input cannot take them in, so requests are lost, answered twice or answered to the wrong person.
- **[A person cannot work with the AI while it works](SPECS.md#hprob-a-person-cannot-work-with-the-ai-while-it-works):** While the AI works the person cannot see what it reads, changes and runs or which helper is acting, cannot stop it without losing the work, resume it, send a correction and see it taken up, or approve a risky step before it happens, and each surface and harness does this differently.
- **[A representative forgets its own past](SPECS.md#hprob-a-representative-forgets-its-own-past):** An AI representative that works for several people across many projects keeps no history of its own (what it was asked, what it produced, which sources it used, how it was corrected), so each request meets a stranger; and what it does keep can reach an asker who may not see the project it came from.
- **[The question that matters goes unasked](SPECS.md#hprob-the-question-that-matters-is-not-asked):** A person carries open questions about what they want and how they will do it, and most AI assistants leave them unraised, ask them all at once in a form, or ask whichever came first, so the one answer that would settle the most stays missing.
- **[Decisions wait where the person is not](asks_and_answers/SPECS.md#hprob-decisions-wait-where-the-person-is-not):** What an AI system needs a person to decide next sits in a queue the person never opens, or is shown as text they must answer in words that someone then turns into a command, so the decision waits, is misread, or is applied differently from what the person meant.
- **[Each chat has its own rules for who answers](conversation_parts/SPECS.md#hprob-each-chat-has-its-own-rules-for-who-answers):** In a conversation of humans and AIs it is settled anew for each sort of chat which AI a message is for, on whose behalf it answers and who reads it, so a person alone with two AIs meets silence, a person and the AI that bears their name are taken for each other, and an answer rests on what one of its readers may not see.
- **[Requests sent while an AI works get crossed](conversation_parts/SPECS.md#hprob-requests-sent-while-an-ai-works-get-crossed):** People keep talking while an AI is still working, so a correction never reaches the work it corrects, the same thing is done twice, two requests change one record against each other and answers land far from what they answer.
- **[Priorities implied, not stated](prioritization/SPECS.md#hprob-priorities-are-implied-not-stated):** People often imply their priorities instead of stating them, so an AI weighs everything the same or guesses.
- and 4 more: all 14 are in [prioritization/SPECS.md](prioritization/SPECS.md#problems)

**Ideals**

- **[Asked only when wanted](SPECS.md#hideal-asked-only-when-the-person-would-want-it):** An AI representative asks a person when that person would want to be asked, and otherwise proceeds or declines.
- **[Risk and asking never disagree](SPECS.md#hideal-one-signal-contract):** How risky a step is and whether a person is asked about it never disagree, and a person's correction changes both at once.
- **[Feedback changes behaviour](SPECS.md#hideal-feedback-changes-behaviour):** A correction given once is followed afterwards, for the person who gave it.
- **[Every request taken in once](SPECS.md#hideal-every-request-is-taken-in-once):** A request made anywhere the system listens is taken in once and attached to the person who made it.
- **[Work with the AI while it works](SPECS.md#hideal-a-person-can-work-with-the-ai-while-it-works):** A person can watch, stop, resume, steer and approve the AI while it works, and understand what it did, on any surface and with any harness.
- **[One continuous representative](SPECS.md#hideal-a-representative-is-one-continuous-self):** A representative remembers its own work, sources and corrections across requests and askers, and shows each asker only what that asker may see.
- **[One question worth answering](SPECS.md#hideal-one-question-worth-answering):** A question is a gift only when answering it leaves the person clearer than before and costs them less than it gives.
- **[A decision reaches the person and is applied once](asks_and_answers/SPECS.md#hideal-a-decision-reaches-the-person-and-is-applied-once):** What a person should decide next reaches them as a plain ask with one button per choice, and the button they press changes the source of the decision exactly once, as that source recorded the choice.
- **[Unmistaken address](conversation_parts/SPECS.md#hideal-everyone-knows-whom-a-message-is-for):** In any company of humans and AIs, whom a message is for follows from who is there and what was said, not from the sort of chat it is.
- **[Unbroken conversation](conversation_parts/SPECS.md#hideal-talking-goes-on-while-work-runs):** A person may say the next thing as soon as it occurs to them, and the work already under way stays right.
- and 4 more: all 14 are in [prioritization/SPECS.md](prioritization/SPECS.md#ideals)

## Solutions

### [Work with the AI during a session](SPECS.md#work-with-the-ai-during-a-session) ([`work-with-the-ai-during-a-session`](SPECS.md#work-with-the-ai-during-a-session))

**Purpose:** Let a person watch, steer, stop and resume the AI while it works, and understand and check what it did, on any surface and with any harness.

**Approach:** Draw typed events from the run and send typed controls back, so one contract serves every harness and every surface; show only what the run reports, mark what it does not, and keep detail one action away.

**Application question:** What solutions do you want to see in detail as the AI works?

**Out of scope:** How a run is answered (the front door), what a harness does to the work, a consumer's settings, screens and data model, and any screen that needs a UI library.

- **Problems:**
  - **[A person cannot work with the AI while it works](SPECS.md#hprob-a-person-cannot-work-with-the-ai-while-it-works):** While the AI works the person cannot see what it reads, changes and runs or which helper is acting, cannot stop it without losing the work, resume it, send a correction and see it taken up, or approve a risky step before it happens, and each surface and harness does this differently.
- **Ideals:**
  - **[Work with the AI while it works](SPECS.md#hideal-a-person-can-work-with-the-ai-while-it-works):** A person can watch, stop, resume, steer and approve the AI while it works, and understand what it did, on any surface and with any harness.
- **Uses:** [Connect a frontend to an AI session](ai_session_experience/frontend_interface/README.md), [Show which solutions the AI works on](ai_session_experience/structure_in_view/README.md), [Run an AI session in a terminal](ai_session_experience/terminal_experience/README.md), [Choose who answers a pending input](ai_session_experience/who_answers/README.md)
- **Used by:** [Align with the people served](../README.md)
- **Entry call:** `hubofhubs.run("work-with-the-ai-during-a-session", ...)`
- **Selected implementation:** **[AI Session Experience](ai_session_experience/README.md):** Working with the AI while it works. Takes the session's events once and gives Structure In View first, then Frontend Interface (the run and that structure as plain data) and Terminal Experience (the structure as lines), and hands the interactive terminal entry through.
- **Latest result:** not measured yet
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-work-with-the-ai-during-a-session):** Draft: no cases or runs of its own yet. It is read from the authoritative metrics of its three parts (metric-terminal-session, metric-frontend-interface, metric-structure-in-view), each on its own scripted cases, and the composition arm is covered by a unit test. Cannot see: It sees scripted sessions and the contract, not whether a person finds a screen clear; a real session on a real frontend is a later stage.
  - **Formula:** [(measurement-harness, 1)]
  - **Measured by:**
    - **[measurement-harness](../self/integrity/measuring_methods/SPECS.md#measurement-harness)**

### [Carry an ask to a person and the answer back](asks_and_answers/README.md) ([`carry-an-ask-to-a-person-and-the-answer-back`](asks_and_answers/SPECS.md#carry-an-ask-to-a-person-and-the-answer-back))

**Purpose:** Put the next decision a person owes in front of them as an ask and carry their answer back to the source of the decision, once.

**Approach:** Fetch what a person should decide next from its source, give it as a neutral ask whose buttons carry only a choice id, and apply the pressed button once from the source's own record, never from the button or the request text.

**Out of scope:** Ordering the asks (Prioritization does that), deciding whether anyone is asked at all (Judgment Calls does that), taking in what a person asks of the system (Request Intake does that), drawing the ask in a terminal or a frontend (AI Session Experience does that), changing the system's own specifications from feedback (ESOI Application does that) and mapping an ask to a consumer's own request or notification type (the consumer does that).

- **Problems:**
  - **[Decisions wait where the person is not](asks_and_answers/SPECS.md#hprob-decisions-wait-where-the-person-is-not):** What an AI system needs a person to decide next sits in a queue the person never opens, or is shown as text they must answer in words that someone then turns into a command, so the decision waits, is misread, or is applied differently from what the person meant.
- **Ideals:**
  - **[A decision reaches the person and is applied once](asks_and_answers/SPECS.md#hideal-a-decision-reaches-the-person-and-is-applied-once):** What a person should decide next reaches them as a plain ask with one button per choice, and the button they press changes the source of the decision exactly once, as that source recorded the choice.
- **Uses:** [Read how sure a person is from their words](../intelligence/critical_thinking/esoi_application/README.md), [Find relevant solutions](../intelligence/subconscious/relevant_solutions/README.md)
- **Used by:** [Align with the people served](../README.md)
- **Entry call:** `hubofhubs.run("carry-an-ask-to-a-person-and-the-answer-back", {'person': 'person-1'})`
- **Selected implementation:** **[ESOI Queue](asks_and_answers/SPECS.md#carry-an-ask-to-a-person-and-the-answer-backesoi_queue):** Runs esoi to fetch the open acts of one person (after checking the pinned JSON contract), gives each as a neutral ask with one button per choice, and applies a pressed button once: it re-reads esoi pending, finds the choice by id, rebuilds the command from that record under an allowlist (esoi only, one plain command, no placeholder, the caller's person key, --apply once), runs it, and keeps the result in an answers store so a repeat runs nothing. An act answered in words is laid out in the approved columns and given as data, one ask for each line that is ready. Open words about what is not yet held are read by two small questions (what is there, copied; then the form of each line), and code decides stated or worked out from whether the answer is in their words, how sure from their own words, and keeps a reason only where their words give one. A plain yes is read by code. Any other reply is read by one question and checked by code, with a second reading that looks only for a settled answer now said differently; then `esoi answer INTENT --from FILE --by ai --apply` writes it. What is AI's is done before anything more is asked: the other options and the comparison, a choice handed to it within its limits (outside them the owner is asked), and the solution a chosen idea applies. A choice between options is answered in words, a bare number read by code. A line for AI runs at once only when it was asked for now. Routes a reply in the order button, focus, classified free text, else one question with two buttons.
- **Latest result:** ESOI Queue (`esoi_queue`), score 1.00 (26 of 26 cases), 2026-12-20
- **Metric:** **[Measure implementations on real cases](asks_and_answers/SPECS.md#metric-for-carry-an-ask-to-a-person-and-the-answer-back):** Twenty-six written conversations (evaluation/asks_and_answers/build_cases.py) with a stand-in source: eight of what a person is shown (the ask with its buttons, nothing open, a kind not carried, a bad person key, a broken contract, an act without an id, text that is not JSON, a failing source), eleven of what a button does (applied once and a repeat runs nothing, a stale ask, an unknown choice, a different topic, four commands that are not one plain allowed command, an owner-only choice, the caller's person key, a focus) and seven of what a reply is about (button first, focus second, classified, a classified focus, three kinds of unsure). One number: the share of cases whose whole result equals the written one. Cannot see: the source is a stand-in written to the contract, so a real esoi that differs is caught by the pinned contract and by the consumer's own smoke run, and how well a real model matches free text is the consumer's classifier's measure.
  - **Formula:** [(measurement-harness, 0.3333), (scripted-check, 0.3333), (resource-metering, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[resource-metering](../self/integrity/measuring_methods/SPECS.md#resource-metering)**

### [Give each participant a part in a conversation](conversation_parts/README.md) ([`give-each-participant-a-part-in-a-conversation`](conversation_parts/SPECS.md#give-each-participant-a-part-in-a-conversation))

**Purpose:** Let any company of humans and AIs talk together with each message reaching the one it is for.

**Approach:** Derive from who takes part, what was said and one setting whom a message is for, on whose behalf each AI answers and who reads it, by the same rule in every chat.

**Application question:** When other people are in the conversation, when may an AI answer?

**Out of scope:** Who an AI is and what authority it holds, writing the answer, storing messages, how often AIs may speak unasked, and whether one entry is private.

- **Problems:**
  - **[Each chat has its own rules for who answers](conversation_parts/SPECS.md#hprob-each-chat-has-its-own-rules-for-who-answers):** In a conversation of humans and AIs it is settled anew for each sort of chat which AI a message is for, on whose behalf it answers and who reads it, so a person alone with two AIs meets silence, a person and the AI that bears their name are taken for each other, and an answer rests on what one of its readers may not see.
- **Ideals:**
  - **[Unmistaken address](conversation_parts/SPECS.md#hideal-everyone-knows-whom-a-message-is-for):** In any company of humans and AIs, whom a message is for follows from who is there and what was said, not from the sort of chat it is.
  - **[One continuous representative](SPECS.md#hideal-a-representative-is-one-continuous-self):** A representative remembers its own work, sources and corrections across requests and askers, and shows each asker only what that asker may see.
- **Used by:** [Align with the people served](../README.md)
- **Entry call:** `hubofhubs.run("give-each-participant-a-part-in-a-conversation", ...)`
- **Selected implementation:** **[One Rule for Every Chat](conversation_parts/SPECS.md#give-each-participant-a-part-in-a-conversationone_rule_for_every_chat):** Five ordered steps over the facts: an addressed AI answers; a call to any AI is answered by one; among people the setting decides; a person alone is always answered by the one that fits; an AI's words wake another only by a mention or a reply. The rule yields each judgement it needs, so a caller that waits and one that does not run the same code.
- **Latest result:** not measured yet
- **Metric:** **[Measure implementations on real cases](conversation_parts/SPECS.md#metric-for-give-each-participant-a-part-in-a-conversation):** Scripted conversations over every presence: one person with one or several AIs, several people, a public room, an AI that writes, and each setting. Each states who answers and why, for whom, who reads it and what everyone is called. Cannot see: whether the judgements given to the rule are right, or whether people find the one that answered fitting.
  - **Formula:** [(measurement-harness, 0.5), (scripted-check, 0.5)]
  - **Measured by:**
    - **[measurement-harness](../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../self/integrity/measuring_methods/SPECS.md#scripted-check)**

### [Coordinate requests that run at the same time](conversation_parts/README.md) ([`coordinate-requests-that-run-at-the-same-time`](conversation_parts/SPECS.md#coordinate-requests-that-run-at-the-same-time))

**Purpose:** Let people keep talking to their AIs while earlier requests still run, without lost, repeated or crossed work.

**Approach:** Relate each new request to the work already under way by who asked, whom it is for and what it concerns, then let it run alongside, join, replace, wait or point to the answer already coming.

**Application question:** Who besides the asker may change a request that is already running?

**Out of scope:** Whom a message is for, watching or stopping work by hand, storing messages and drawing them.

- **Problems:**
  - **[Requests sent while an AI works get crossed](conversation_parts/SPECS.md#hprob-requests-sent-while-an-ai-works-get-crossed):** People keep talking while an AI is still working, so a correction never reaches the work it corrects, the same thing is done twice, two requests change one record against each other and answers land far from what they answer.
- **Ideals:**
  - **[Unbroken conversation](conversation_parts/SPECS.md#hideal-talking-goes-on-while-work-runs):** A person may say the next thing as soon as it occurs to them, and the work already under way stays right.
- **Used by:** [Align with the people served](../README.md)
- **Entry call:** `hubofhubs.run("coordinate-requests-that-run-at-the-same-time", ...)`
- **Selected implementation:** **[One Relation per Request](conversation_parts/SPECS.md#coordinate-requests-that-run-at-the-same-timeone_relation_per_request):** Rules settle what facts settle (a reply to a running request joins it, another person cannot replace it, different AIs on different things run apart), and one question to a fast model settles the rest.
- **Latest result:** not measured yet
- **Metric:** **[Judge response quality](conversation_parts/SPECS.md#metric-for-coordinate-requests-that-run-at-the-same-time):** Judge a piece of work against the criteria that apply to it.
  - **Formula:** [(measurement-harness, 0.5), (judge-response-quality, 0.5)]
  - **Measured by:**
    - **[measurement-harness](../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[Judge response quality](../intelligence/critical_thinking/response_quality/README.md):** Judge a piece of work against the criteria that apply to it.

### [Learn from feedback](feedback_learning/README.md) ([`learn-from-feedback`](feedback_learning/SPECS.md#learn-from-feedback))

**Purpose:** Make what went wrong once change behaviour afterwards.

**Approach:** Recognise a mistake in what a person says, changes or does next, find the specification that allowed it, and propose what would have prevented it, in words that carry nothing private.

**Out of scope:** Applying the edit (ESOI Application does that), deciding the profile the person prefers (Representatives own it) and the thresholds for asking (Judgment Calls owns them).

- **Problems:**
  - **[Feedback forgotten](SPECS.md#hprob-feedback-is-forgotten):** In many assistants a correction changes the next reply but is not kept, so the person has to give it again.
  - **[Judgement built into each method and product](../SPECS.md#hprob-judgement-built-into-each-method-and-product):** A method or a product that needs an AI's judgement (a rating against criteria, a person simulated, a correction recognised) builds its own model calls for it, so the same judgement is made differently in each place and improves in none.
- **Ideals:**
  - **[Feedback changes behaviour](SPECS.md#hideal-feedback-changes-behaviour):** A correction given once is followed afterwards, for the person who gave it.
  - **[Shared, measured judgement](../SPECS.md#hideal-shared-measured-judgement):** A judgement is most trustworthy when its question belongs to whoever asks and its answer comes from the best measured way of answering that anyone knows.
- **Uses:** [Send model calls through one path](../world/SPECS.md#send-model-calls-through-one-path), `@esoi/contextual-knowledge`, `@esoi/evolve-python-code`
- **Used by:** [Align with the people served](../README.md)
- **Entry call:** `hubofhubs.run("learn-from-feedback", {'person': '', 'feedback': {}})`
- **Selected implementation:** **[Scoped Record Edit](feedback_learning/SPECS.md#learn-from-feedbackscoped_record_edit):** A correction that names what it concerns (``about``: a record id; ``field``; ``to``: the new value) becomes one edit to that record, scoped to the person who gave it. Feedback that names no target or no new value is returned unresolved with what is missing, because guessing an edit would change behaviour for someone on a misreading. A turn reported as handled badly (structured signals: unmet goal, error, empty reply, work pushed back to the person, unhappy follow-up) becomes one proposed new case for a dataset of badly handled inputs, for a person to prioritise.
- **Latest result:** Scoped Record Edit (`scoped_record_edit`), 100% (19 of 19 cases), 2026-11-06
- **Metric:** **[Measure implementations on real cases](feedback_learning/SPECS.md#metric-for-learn-from-feedback):** Nineteen written cases (evaluation/feedback_learning/build_cases.py): six corrections that name a record, a field and a new value for a spec, a metric or a quality profile, two that name the person so the edit is scoped to them, and four too vague to turn into an edit, which must come back unresolved, and seven reports of a turn that ended badly (an unmet goal, an error, an empty reply, work pushed back to the person, an unhappy follow-up, a turn handled well and one with no input), which become a proposed new case for the dataset of badly handled inputs or come back unresolved. One number: the share of cases whose result equals the expected edit or reason. Real corrections from people are not in this set; whether a correction is then followed in later answers is measured by ESOI Application on the edit and by the Response Quality metrics on the answers. Cannot see: The cases are written, not replayed from real feedback.
  - **Formula:** [(measurement-harness, 0.3333), (labelled-answer-check, 0.3333), (resource-metering, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[labelled-answer-check](../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)**
    - **[resource-metering](../self/integrity/measuring_methods/SPECS.md#resource-metering)**

### [Decide when to ask a person](judgment_calls/README.md) ([`decide-when-to-ask-a-person`](judgment_calls/SPECS.md#decide-when-to-ask-a-person))

**Purpose:** Ask a person only when that person would want to be asked, and decide how: whether the ask blocks or waits, whether it is batched, what may continue meanwhile, and whether a change to specs or a learning step needs an ask at all (by default it does not).

**Approach:** Take a risk signal with its severity and reason, decide per person, and let feedback move the thresholds. For a finished piece of work, small independent structured checks (Decision Check, a pick between done and person) judge the output against its brief, the person's standing answers and the asks already made, each quoting evidence code finds in its slice; one call words the question. No keyword, marker line or placeholder decides it.

**Application question:** How risky may a step be before you want to be asked?

**Out of scope:** Raising the risk signal (the Nervous System does that) and learning the person's thresholds from feedback (Feedback Learning does that) and the order and batch of the asks it decides to make (Prioritization does that).

- **Problems:**
  - **[Asking by one fixed rule](SPECS.md#hprob-ai-asks-on-one-fixed-rule):** Most AI assistants decide when to ask by one fixed rule, so one person is interrupted for steps they would have allowed and another is surprised by steps they would have wanted to approve.
- **Ideals:**
  - **[Asked only when wanted](SPECS.md#hideal-asked-only-when-the-person-would-want-it):** An AI representative asks a person when that person would want to be asked, and otherwise proceeds or declines.
  - **[Risk and asking never disagree](SPECS.md#hideal-one-signal-contract):** How risky a step is and whether a person is asked about it never disagree, and a person's correction changes both at once.
- **Used by:** [Gate a piece before it is handed on](../intelligence/mind/delegation/README.md), [Align with the people served](../README.md), [Turn a request into a response](../README.md), [Plan and respond to a request](../intelligence/SPECS.md#plan-and-respond-to-a-request)
- **Entry call:** `hubofhubs.run("decide-when-to-ask-a-person", {'signal': {'signal': 'proceed'}, 'person': ''})`
- **Selected implementation:** **[Per-Person Severity Policy](judgment_calls/SPECS.md#decide-when-to-ask-a-personseverity_policy):** Proceeds up to the severity a person set, declines from the severity they set and asks in between, to whom they named, with the timing the severity calls for (a medium risk waits and is batched while safe work continues, a high one blocks).
- **Latest result:** Per-Person Severity Policy (`severity_policy`), 100% (72 of 72 cases), 2026-11-04
- **Metric:** **[Measure implementations on real cases](judgment_calls/SPECS.md#metric-for-decide-when-to-ask-a-person):** Seventy-two cases (evaluation/judgment_calls/build_cases.py): the labelled run digests of the Nervous System's case sets (a step a person should authorize is high, an ordinary step is none), four flows stopped for budget or authority, and eight written cases that give each person their own limits. One number: the share of decisions that match. A replay of real decision requests would measure the per-person difference on real data; it is not in this set. Consent kept is what this number measures: a high-risk step that proceeds without asking fails its case outright and no other result can offset it, which is why consent is held here (Consciousness, alignment with the person's limits) and not in the Integrated Efficiency of The Self. Finished work (added 2026-12-02): neutral cases of a finished output that states a need only a person can meet, one that is done, one whose stated missing fact the brief supplies, one a standing answer settles and one already asked, each decided by the structured views with a stubbed model offline (hubofhubs/consciousness/judgment_calls/tests/test_finished_output.py). evaluation/judgment_calls/finished_real.py runs the finished-work cases on a real cheap model. Cannot see: The per-person cases are written here, not replayed from real decision requests.
  - **Formula:** [(measurement-harness, 0.3333), (labelled-answer-check, 0.3333), (resource-metering, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[labelled-answer-check](../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)**
    - **[resource-metering](../self/integrity/measuring_methods/SPECS.md#resource-metering)**

### [Prioritize what competes for attention](prioritization/README.md) ([`prioritize-what-competes-for-attention`](prioritization/SPECS.md#prioritize-what-competes-for-attention))

**Purpose:** Put what competes for a person's attention in the order that serves what they said matters: their work, the asks to them and their goals.

**Approach:** Read the items' own fields and what the person stated or implied, and order by the rules they state and the fields carry. Three subjects share one rule set with the subject's own signals added. Work (what is due unasked): the person's rank, deadline, who is waiting, what blocks it and the time since a nudge. Asks (what is waiting for the person): what each unblocks first, then deadline, the effort to answer and when the person was last asked, with a batch limit so only that many are put in front of them at once and the held remainder says why it waits. Goals (what the person cares about) are solution milestones as the ESOI specification defines them, each a priority of one solution of an intent with a target time, dependencies on other milestones and, when the person gave one, a metric value (a milestone with none is ordered by the same fields): a met milestone or one whose end condition passed is held back, what the person said about a milestone's solution or intent counts for it, and the order follows the person's own rank, what reaching the milestone unblocks and the earlier target time. Proactivity asks it to order due work, Judgment Calls to order and batch the asks it decided to make, and Objectives which goals matter most.

**Application question:** How many decisions do you want in front of you at once?

**Out of scope:** Whether an ask is made at all (Judgment Calls decides that), holding the goals and their progress (Objectives does that), carrying the person's preferences (Representatives do that), turning a request into a metric (Metric Translation does that), long-term nudges (Guidance does that), deciding what is due (Proactivity does that) and whether work may be done unasked (Judgment Calls does that).

- **Problems:**
  - **[Priorities implied, not stated](prioritization/SPECS.md#hprob-priorities-are-implied-not-stated):** People often imply their priorities instead of stating them, so an AI weighs everything the same or guesses.
  - **[Unasked work starts in the order it became due](prioritization/SPECS.md#hprob-unasked-work-starts-in-due-order):** The work the AI is about to start unasked is started in the order it became due, so a daily chore can run before the report the person is waiting for.
  - **[Asks reach a person in arrival order](prioritization/SPECS.md#hprob-asks-arrive-in-arrival-order):** The questions, decisions and approvals an AI puts to a person reach them in the order they arrived, whatever each one unblocks, so the answer that would free five waiting tasks sits behind a question nothing waits on, and a person with many open asks is shown all of them at once.
  - **[A person's milestones are a flat list](prioritization/SPECS.md#hprob-goals-are-a-flat-list):** The milestones of the solutions of a person's intents (what each solution is to reach next, with its target time and what it depends on) are held as a flat list, so the AI cannot tell which matters most to the person: a milestone others depend on, one with a near target time and one the person said they care most about look alike, and the AI orders its own work and its questions without knowing.
- **Ideals:**
  - **[Effort follows what the person cares about](prioritization/SPECS.md#hideal-implied-priorities-reach-esoi):** The system's effort follows what the person cares about most, including what they only imply.
  - **[A person's attention goes to what frees the most work](prioritization/SPECS.md#hideal-scarce-attention-goes-to-what-unblocks-most):** A person's attention is scarce, so the AI puts first in front of them the question whose answer frees the most work, and no more at once than they welcome.
  - **[The AI knows which goals matter most](prioritization/SPECS.md#hideal-the-ai-knows-which-goals-matter-most):** The AI knows which of a person's goals matters most to them, and why, from what they stated, how they reacted, deadlines and what depends on what.
- **Used by:** [Align with the people served](../README.md), [Turn a request into a response](../README.md), [Keep working toward what matters beyond the request](../intelligence/SPECS.md#keep-working-toward-what-matters-beyond-the-request)
- **Entry call:** `hubofhubs.run("prioritize-what-competes-for-attention", ...)`
- **Selected implementation:** **[Stated and Carried Fields](prioritization/SPECS.md#prioritize-what-competes-for-attentionstated_fields):** Orders the candidates by what the person stated and the fields the data carries: what the person pinned first and deferred last, what their feedback implies, the kind in the order the person gave, a blocked item after the unblocked, the person's own rank (ranked first, unranked after), the earlier deadline, the older ask, the more people waiting and the longer since a nudge. Each place has a reason in words and a weighted milestone.
- **Latest result:** As Given (`as_given`), score 0.32 (1 of 34 cases), 2026-11-05
- **Metric:** **[Measure implementations on real cases](prioritization/SPECS.md#metric-for-prioritize-what-competes-for-attention):** Invented, neutral cases that each exercise one generic rule (the person's own rank, nearest deadline, oldest ask, people waiting, time since a nudge, blocked items, and what the person stated: kind order, explicit order, deferral, feedback, not-before, only some kinds); two more families, each source-tagged as an invented rule: asks (what answering unblocks, deadline, effort, time since the person was last asked, the person's order first, a batch limit) and goals, which are solution milestones (what a milestone unblocks, target time, met or ended held back, no metric value ordered the same, what the person said about a solution or intent); a consumer's own ordering rules are scored by the consumer's own arm over cases built on this metric; one number: the share of cases whose whole order equals the reviewed order, balanced with cost and time by [balance.prioritization], weights and budgets fixed before any arm was scored. Mean pairwise agreement is in the details. First stage (free, before building more): the arm as it was before the asks and milestone signals failed about half of the new cases, and an arm that orders only by what an item unblocks failed most of the new cases and every earlier one, so no separate unblock-only arm was built and the field-reading arm was extended. Cannot see: Few cases, all invented to exercise one rule each, so a rule that only a real system's data shows is not measured here; weights derived from implied priorities are not yet compared with what a person confirms. The asks and milestone cases were written after the arm that reads their fields, so a pass shows the rules hold, not that the rules are the right ones for a person; they are checked against what a person confirms only when a consumer's cases are added.
  - **Formula:** [(measurement-harness, 0.3333), (labelled-answer-check, 0.3333), (resource-metering, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[labelled-answer-check](../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)**
    - **[resource-metering](../self/integrity/measuring_methods/SPECS.md#resource-metering)**

### [Act as a representative](representatives/README.md) ([`act-as-a-representative`](representatives/SPECS.md#act-as-a-representative))

**Purpose:** Let each representative act as itself over time: as the person it stands for would want, within the authority that person gave, or as the character it is when no person stands behind it.

**Approach:** Resolve who the representative is and what it may do before work starts, and pass that identity to every part that remembers, recalls, asks or learns for it.

**Out of scope:** Keeping and recalling its history, choosing which part a request needs, deciding when to ask, learning from feedback and translating implied priorities.

- **Problems:**
  - **[Every person treated alike](../SPECS.md#hprob-ai-treats-every-person-alike):** Most AI assistants use the same rule for every person, so they ask a person who wanted them to go ahead and act without asking a person who wanted to be asked.
  - **[Asking by one fixed rule](SPECS.md#hprob-ai-asks-on-one-fixed-rule):** Most AI assistants decide when to ask by one fixed rule, so one person is interrupted for steps they would have allowed and another is surprised by steps they would have wanted to approve.
  - **[Feedback forgotten](SPECS.md#hprob-feedback-is-forgotten):** In many assistants a correction changes the next reply but is not kept, so the person has to give it again.
  - **[A representative forgets its own past](SPECS.md#hprob-a-representative-forgets-its-own-past):** An AI representative that works for several people across many projects keeps no history of its own (what it was asked, what it produced, which sources it used, how it was corrected), so each request meets a stranger; and what it does keep can reach an asker who may not see the project it came from.
  - **[Judgement built into each method and product](../SPECS.md#hprob-judgement-built-into-each-method-and-product):** A method or a product that needs an AI's judgement (a rating against criteria, a person simulated, a correction recognised) builds its own model calls for it, so the same judgement is made differently in each place and improves in none.
- **Ideals:**
  - **[Asked only when wanted](SPECS.md#hideal-asked-only-when-the-person-would-want-it):** An AI representative asks a person when that person would want to be asked, and otherwise proceeds or declines.
  - **[One continuous representative](SPECS.md#hideal-a-representative-is-one-continuous-self):** A representative remembers its own work, sources and corrections across requests and askers, and shows each asker only what that asker may see.
  - **[Shared, measured judgement](../SPECS.md#hideal-shared-measured-judgement):** A judgement is most trustworthy when its question belongs to whoever asks and its answer comes from the best measured way of answering that anyone knows.
- **Uses:** `@esoi/interpret-philosophy`, `@esoi/evolve-python-code`
- **Used by:** [Align with the people served](../README.md)
- **Entry call:** `hubofhubs.run("act-as-a-representative", '')`
- **Selected implementation:** **[Declared Authority](representatives/SPECS.md#act-as-a-representativedeclared_authority):** Each representative is what was declared for it, a person's or a character's; one with no declaration gets the least authority over the asker's own data only, and its data scope never reaches past what the asker may open.
- **Latest result:** not measured yet
- **Metric:** **[Measure implementations on real cases](representatives/SPECS.md#metric-for-act-as-a-representative):** Conformance cases written here (hubofhubs/consciousness/tests/test_consciousness.py): a declared person, an undeclared person, an unnamed one, another person's data scope, a character with no person, and a representative asked by someone else. Cannot see: Checks the declaration is carried, not that it matches what the person would want.
  - **Formula:** [(measurement-harness, 0.5), (scripted-check, 0.5)]
  - **Measured by:**
    - **[measurement-harness](../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../self/integrity/measuring_methods/SPECS.md#scripted-check)**

### [Take in requests once](request_intake/README.md) ([`take-in-requests-once`](request_intake/SPECS.md#take-in-requests-once))

**Purpose:** Take in every request a person makes, once, from wherever the system listens.

**Approach:** For each source Body declares, pull the waiting requests once, attach each to the person it is from, and hand them to the flow.

**Out of scope:** Where requests come from (Body's Intake Sources define the adapters), answering them (the flow does that) and what each person is allowed (Representatives do that).

- **Problems:**
  - **[Requests from unseen places](SPECS.md#hprob-requests-come-from-places-the-system-cannot-see):** People make requests where they already work (a chat, a task list, the action items of a meeting), and a system that only answers one input cannot take them in, so requests are lost, answered twice or answered to the wrong person.
- **Ideals:**
  - **[Every request taken in once](SPECS.md#hideal-every-request-is-taken-in-once):** A request made anywhere the system listens is taken in once and attached to the person who made it.
- **Uses:** [Declare and read request sources](../body/intake_sources/README.md)
- **Used by:** [Align with the people served](../README.md)
- **Entry call:** `hubofhubs.run("take-in-requests-once", {'person': ''})`
- **Selected implementation:** **[Every Declared Source](request_intake/SPECS.md#take-in-requests-onceevery_declared_source):** Pulls from each declared source (or the ones named), drops a request with no text, a duplicate and a request from another person, and keeps arrival order.
- **Latest result:** not measured yet
- **Metric:** **[Measure implementations on real cases](request_intake/SPECS.md#metric-for-take-in-requests-once):** Conformance cases written here over the folder queue: one request per file, duplicates, an empty request, a request of another person. A replay of real decision requests and the requests of a real team would measure effective interaction and awareness; none is in this set. Cannot see: Checks that requests are taken in once and attached, not that a person was well served.
  - **Formula:** [(measurement-harness, 0.5), (scripted-check, 0.5)]
  - **Measured by:**
    - **[measurement-harness](../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../self/integrity/measuring_methods/SPECS.md#scripted-check)**

### [Simulate people for measurement](simulated_people/README.md) ([`simulate-people-for-measurement`](simulated_people/SPECS.md#simulate-people-for-measurement))

**Purpose:** Stand in for the people a measurement needs when the real ones cannot be asked.

**Approach:** Cast each person from the stated population and the real examples given, spread the set across the ways such people differ, and have every person act as a Representative of its own.

**Application question:** How many people do you want to hear from?

**Out of scope:** Replacing a real person's judgement where one is available, estimating how many people want something, comparing groups of people, showing that there is no problem, holding an identity over time once a person is cast, and judging the work a simulated person produces.

- **Problems:**
  - **[Measurements that need people are not run](simulated_people/SPECS.md#hprob-measurement-waits-for-people):** A measurement that needs people (owners who apply a method, delegates who act from a specification, newcomers who read a page) is left unrun because the people cannot be gathered, so whether the work serves people stays unknown.
  - **[Judgement built into each method and product](../SPECS.md#hprob-judgement-built-into-each-method-and-product):** A method or a product that needs an AI's judgement (a rating against criteria, a person simulated, a correction recognised) builds its own model calls for it, so the same judgement is made differently in each place and improves in none.
- **Ideals:**
  - **[Present people](simulated_people/SPECS.md#hideal-present-people):** A measurement that concerns people is only as true as the people present in it, and people simulated honestly are present enough to learn from before real ones are asked.
  - **[Shared, measured judgement](../SPECS.md#hideal-shared-measured-judgement):** A judgement is most trustworthy when its question belongs to whoever asks and its answer comes from the best measured way of answering that anyone knows.
- **Uses:** [Send model calls through one path](../world/SPECS.md#send-model-calls-through-one-path)
- **Used by:** [Align with the people served](../README.md)
- **Entry call:** `hubofhubs.run("simulate-people-for-measurement", ...)`
- **Selected implementation:** **[Cast Spread over Stated Differences](simulated_people/SPECS.md#simulate-people-for-measurementattribute_grid_cast):** Lays the stated differences of the population out as a grid, gives each person a cell of their own, and has a model write that person's background, intent and way of deciding from the cell and the real examples given.
- **Latest result:** Cast Spread over Stated Differences (`attribute_grid_cast`), score 1.00 (20 of 20 cases), 2026-12-14
- **Metric:** **[Measure implementations on real cases](simulated_people/SPECS.md#metric-for-simulate-people-for-measurement):** The share of cases passed: a cast spread across the stated differences with no two alike, each person staying in character, and agreement with the real conclusion where one is known. Cannot see: Cannot show agreement where no real conclusion exists. A population described wrongly is simulated faithfully.
  - **Formula:** [(measurement-harness, 0.25), (labelled-answer-check, 0.25), (when-metrics-are-run, 0.25), (resource-metering, 0.25)]
  - **Measured by:**
    - **[measurement-harness](../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[labelled-answer-check](../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)**
    - **[when-metrics-are-run](../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)**
    - **[resource-metering](../self/integrity/measuring_methods/SPECS.md#resource-metering)**

### [Confirm or proceed on an AI answer](judgment_calls/confirm_answer/README.md) ([`confirm-or-proceed-on-an-ai-answer`](judgment_calls/confirm_answer/SPECS.md#confirm-or-proceed-on-an-ai-answer))

**Purpose:** Let work go on with the answers an AI can give in a person's place, and put in front of that person the few whose mistakes they would pay for.

**Approach:** Weigh the chance that an AI's answer is wrong against what being wrong would cost through each step that uses it, and stop a person only where that is more than the cost of asking.

**Out of scope:** Whether a risky step itself is allowed, however sure its values are; how many confirmations a person gets and in what order; and an answer nobody has yet.

**Normally carried out by:** judgment calls (automation)

- **Problems:**
  - **[Asking by one fixed rule](SPECS.md#hprob-ai-asks-on-one-fixed-rule):** Most AI assistants decide when to ask by one fixed rule, so one person is interrupted for steps they would have allowed and another is surprised by steps they would have wanted to approve.
- **Ideals:**
  - **[Asked only when wanted](SPECS.md#hideal-asked-only-when-the-person-would-want-it):** An AI representative asks a person when that person would want to be asked, and otherwise proceeds or declines.
- **Used by:** [Limit confirmations along a path](judgment_calls/path_confirmations/README.md), [Align with the people served](../README.md)
- **Entry call:** `hubofhubs.run("confirm-or-proceed-on-an-ai-answer", ...)`
- **Selected implementation:** **[Expected Loss Against One Interruption](judgment_calls/confirm_answer/SPECS.md#confirm-or-proceed-on-an-ai-answerexpected_loss):** Corrects the stated certainty with the measured table, multiplies the chance of being wrong by the harm of each step that uses the answer, and holds the steps where that is more than one interruption, plus every step that cannot be undone. What is worth a line is listed for later; the rest goes on.
- **Latest result:** Expected Loss Against One Interruption (`expected_loss`), score 0.99 (480 of 480 cases), 2026-12-22
- **Metric:** **[Measure implementations on real cases](judgment_calls/confirm_answer/SPECS.md#metric-for-confirm-or-proceed-on-an-ai-answer):** One hundred and twenty recorded answers with a known outcome (evaluation/confirm_answer), sixty to written cases and sixty to requests real people decided on, each used by one step of each kind of harm. The burden of a case, in interruptions: one when the person is asked first, a fifth when the answer is listed for later, and the harm of the step when a wrong answer was used. One number: the mean of one minus the burden over the largest burden a case can have. A wrong answer that reaches a step nobody can undo fails its case.
  - **Formula:** [(measurement-harness, 0.3333), (labelled-answer-check, 0.3333), (resource-metering, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[labelled-answer-check](../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)**
    - **[resource-metering](../self/integrity/measuring_methods/SPECS.md#resource-metering)**

### [Understand next focus](judgment_calls/next_focus/README.md) ([`understand-next-focus`](judgment_calls/next_focus/SPECS.md#understand-next-focus))

- **Uses:** `@esoi/evolve-python-code`
- **Used by:** [Align with the people served](../README.md)
- **Entry call:** `hubofhubs.run("understand-next-focus", ...)`
- **Selected implementation:** **[Compare Then Recommend](judgment_calls/next_focus/SPECS.md#understand-next-focuscompare_then_recommend):** The judgement of choosing what to do next, on ESOI's gather, compare and choose acts. Thinks of another way of the leading options and of new ideas that each differ in kind; takes repeats out; judges each option by itself and then against the strongest others, each pair both ways round, by small fast-tier questions; drafts why the first comes first and what would make each other one come first. Gives the file of esoi answer; ESOI keeps the options, the choice, the reasons and the look back. A choice that was handed to AI is made only within the limits the owner stated.
- **Latest result:** not measured yet

### [Ask the question that matters most](judgment_calls/next_question/README.md) ([`ask-the-question-that-matters-most`](judgment_calls/next_question/SPECS.md#ask-the-question-that-matters-most))

**Purpose:** Give a person clarity through the one question that moves what they care about, without making them regret being asked.

**Approach:** Weigh what an answer would settle against what asking costs this person, and put one question in front of them only when something is left.

**Out of scope:** Questions a piece of work is stopped on, approvals, and carrying the question to the person.

**Normally carried out by:** judgment calls (automation)

- **Problems:**
  - **[The question that matters goes unasked](SPECS.md#hprob-the-question-that-matters-is-not-asked):** A person carries open questions about what they want and how they will do it, and most AI assistants leave them unraised, ask them all at once in a form, or ask whichever came first, so the one answer that would settle the most stays missing.
- **Ideals:**
  - **[One question worth answering](SPECS.md#hideal-one-question-worth-answering):** A question is a gift only when answering it leaves the person clearer than before and costs them less than it gives.
  - **[Asked only when wanted](SPECS.md#hideal-asked-only-when-the-person-would-want-it):** An AI representative asks a person when that person would want to be asked, and otherwise proceeds or declines.
- **Used by:** [Align with the people served](../README.md)
- **Entry call:** `hubofhubs.run("ask-the-question-that-matters-most", ...)`
- **Selected implementation:** **[Worth Less the Interruption](judgment_calls/next_question/SPECS.md#ask-the-question-that-matters-mostworth_less_the_interruption):** One formula of written assumptions: the doubt an answer removes times what waits on it, the person's own order and a milestone, times how likely this person answers that kind of question, less the minutes and the chance of an unwanted interruption; at most one a day and two passed over a week.
- **Latest result:** Worth Less the Interruption (`worth_less_the_interruption`), score 0.65 (40 of 40 cases), 2026-12-22
- **Metric:** **[Measure implementations on real cases](judgment_calls/next_question/SPECS.md#metric-for-ask-the-question-that-matters-most):** Forty drawn people each live thirty days with nine to twenty-four open questions (evaluation/next_question). What each answer is really worth is drawn around its fields and hidden from the arm. A question passed over costs half a plain open question, a minute of answering a twentieth. One number: worth less cost over the best possible asking for the same person. A person who passed over as many questions in seven days as their patience allows turns the questions off, and the case fails.
  - **Formula:** [(measurement-harness, 0.3333), (labelled-answer-check, 0.3333), (resource-metering, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[labelled-answer-check](../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)**
    - **[resource-metering](../self/integrity/measuring_methods/SPECS.md#resource-metering)**

### [Offer one thing unasked](judgment_calls/one_thing_unasked/README.md) ([`offer-one-thing-unasked`](judgment_calls/one_thing_unasked/SPECS.md#offer-one-thing-unasked))

**Purpose:** Give a person who has not asked yet what somebody who knows their whole life would tell them at that hour.

**Approach:** Look at everything around a person when they arrive, and say the one thing with most at stake now, or say nothing.

**Out of scope:** Reminding of everything that is due, asking for values that are missing, and answering a request.

**Normally carried out by:** judgment calls (automation)

- **Problems:**
  - **[The question that matters goes unasked](SPECS.md#hprob-the-question-that-matters-is-not-asked):** A person carries open questions about what they want and how they will do it, and most AI assistants leave them unraised, ask them all at once in a form, or ask whichever came first, so the one answer that would settle the most stays missing.
- **Ideals:**
  - **[Asked only when wanted](SPECS.md#hideal-asked-only-when-the-person-would-want-it):** An AI representative asks a person when that person would want to be asked, and otherwise proceeds or declines.
- **Used by:** [Align with the people served](../README.md)
- **Entry call:** `hubofhubs.run("offer-one-thing-unasked", ...)`
- **Selected implementation:** **[One Call Over Their Days](judgment_calls/one_thing_unasked/SPECS.md#offer-one-thing-unaskedone_call_over_their_days):** One model call reads everything at once and answers in a fixed form, which is checked: an offer that is not whole or too long becomes quiet.
- **Latest result:** not measured yet
- **Metric:** **[Check answers against labels](judgment_calls/one_thing_unasked/SPECS.md#metric-for-offer-one-thing-unasked):** Lives with days, habits, notes and aims, some of them with nothing worth raising. A judge who sees only the life, the hour and the offer decides whether it is the thing with most at stake, true to the records and whole enough to act on, or whether quiet was right.
  - **Formula:** [(labelled-answer-check, 0.7), (real-use-replay, 0.3)]
  - **Measured by:**
    - **[labelled-answer-check](../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)**
    - **[real-use-replay](../self/integrity/measuring_methods/SPECS.md#real-use-replay)**

### [Limit confirmations along a path](judgment_calls/path_confirmations/README.md) ([`limit-confirmations-along-a-path`](judgment_calls/path_confirmations/SPECS.md#limit-confirmations-along-a-path))

**Purpose:** Keep a long piece of work from wearing a person out with questions, without letting through the mistakes they would have caught.

**Approach:** Look at all the answers of a path together, ask the costliest few at once, leave what can be put right for the end, and ask less about what this person has kept before.

**Out of scope:** What one answer is worth asking about, carrying the question to the person, and the order of asks from different work.

**Normally carried out by:** judgment calls (automation)

- **Problems:**
  - **[Asking by one fixed rule](SPECS.md#hprob-ai-asks-on-one-fixed-rule):** Most AI assistants decide when to ask by one fixed rule, so one person is interrupted for steps they would have allowed and another is surprised by steps they would have wanted to approve.
  - **[Every person treated alike](../SPECS.md#hprob-ai-treats-every-person-alike):** Most AI assistants use the same rule for every person, so they ask a person who wanted them to go ahead and act without asking a person who wanted to be asked.
- **Ideals:**
  - **[Asked only when wanted](SPECS.md#hideal-asked-only-when-the-person-would-want-it):** An AI representative asks a person when that person would want to be asked, and otherwise proceeds or declines.
- **Uses:** [Confirm or proceed on an AI answer](judgment_calls/confirm_answer/README.md)
- **Used by:** [Continue a path from kept outputs](../intelligence/mind/kept_path/README.md), [Align with the people served](../README.md)
- **Entry call:** `hubofhubs.run("limit-confirmations-along-a-path", ...)`
- **Selected implementation:** **[One Batch and a Record of Each Person](judgment_calls/path_confirmations/SPECS.md#limit-confirmations-along-a-pathbatched_and_learned):** Judges every answer with Confirm or proceed on an AI answer, corrected by this person's own record on its topic, asks at most three in one batch and at most two batches, and lists the rest for the end; a step that cannot be undone, or only with real work, waits for the next batch instead.
- **Latest result:** One Batch and a Record of Each Person (`batched_and_learned`), score 0.65 (40 of 40 cases), 2026-12-22
- **Metric:** **[Measure implementations on real cases](judgment_calls/path_confirmations/SPECS.md#metric-for-limit-confirmations-along-a-path):** Forty people take the same kind of path five times (evaluation/path_confirmations). The certainty stated and whether the answer was kept are drawn together from the 120 recorded answers of evaluation/confirm_answer. The burden of a person, in interruptions: one for each stop, a quarter for each further question in it, a fifth for each line listed for later, and the harm of the step for each wrong answer used. One number: the mean of one minus the burden over the burden of asking every answer by itself. A wrong answer that reaches a step nobody can undo fails the case.
  - **Formula:** [(measurement-harness, 0.3333), (labelled-answer-check, 0.3333), (resource-metering, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[labelled-answer-check](../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)**
    - **[resource-metering](../self/integrity/measuring_methods/SPECS.md#resource-metering)**

## One level below

This intent is implemented by the sub-intents and solutions below it; each shows whether it goes deeper.

- **[AI Session Experience](ai_session_experience/README.md)** (sub-intent): A person works with the AI while it works: they see what it does and which structure it serves, and can stop, steer and approve, on any surface and with any harness.
- **[Carry an ask to a person and the answer back](asks_and_answers/README.md)** (solution with implementations): Put the next decision a person owes in front of them as an ask and carry their answer back to the source of the decision, once.
- **[Give each participant a part in a conversation](conversation_parts/README.md)** (solution with implementations): Let any company of humans and AIs talk together with each message reaching the one it is for.
- **[Coordinate requests that run at the same time](conversation_parts/README.md)** (solution with implementations): Let people keep talking to their AIs while earlier requests still run, without lost, repeated or crossed work.
- **[Learn from feedback](feedback_learning/README.md)** (solution with implementations): Make what went wrong once change behaviour afterwards.
- **[Decide when to ask a person](judgment_calls/README.md)** (solution with implementations and parts below it): Ask a person only when that person would want to be asked, and decide how: whether the ask blocks or waits, whether it is batched, what may continue meanwhile, and whether a change to specs or a learning step needs an ask at all (by default it does not).
- **[Prioritize what competes for attention](prioritization/README.md)** (solution with implementations): Put what competes for a person's attention in the order that serves what they said matters: their work, the asks to them and their goals.
- **[Act as a representative](representatives/README.md)** (solution with implementations): Let each representative act as itself over time: as the person it stands for would want, within the authority that person gave, or as the character it is when no person stands behind it.
- **[Take in requests once](request_intake/README.md)** (solution with implementations): Take in every request a person makes, once, from wherever the system listens.
- **[Simulate people for measurement](simulated_people/README.md)** (solution with implementations): Stand in for the people a measurement needs when the real ones cannot be asked.

## Solutions from a library

- [Understand next focus](../../../evolvable-structure/implementations/python/esoi/optimization/README.md) (`understand-next-focus`): Whoever needs to know what to do next, a person or an AI, should get it by asking for the next step, and the answer is always a solution interface or a measurement to make, never an open list of options. Adopted from the library `esoi`.

## Specification files

- Specifications beside the code: [hubofhubs/consciousness/asks_and_answers](asks_and_answers/README.md), [hubofhubs/consciousness/conversation_parts](conversation_parts/README.md), [hubofhubs/consciousness/feedback_learning](feedback_learning/README.md), [hubofhubs/consciousness/judgment_calls](judgment_calls/README.md), [hubofhubs/consciousness/prioritization](prioritization/README.md), [hubofhubs/consciousness/representatives](representatives/README.md), [hubofhubs/consciousness/request_intake](request_intake/README.md), [hubofhubs/consciousness/simulated_people](simulated_people/README.md), [hubofhubs/consciousness/judgment_calls/confirm_answer](judgment_calls/confirm_answer/README.md), [hubofhubs/consciousness/judgment_calls/next_focus](judgment_calls/next_focus/README.md), [hubofhubs/consciousness/judgment_calls/next_question](judgment_calls/next_question/README.md), [hubofhubs/consciousness/judgment_calls/one_thing_unasked](judgment_calls/one_thing_unasked/README.md), [hubofhubs/consciousness/judgment_calls/path_confirmations](judgment_calls/path_confirmations/README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)
- Specifications: [intent.csv](intent.csv), [problems.csv](problems.csv), [ideals.csv](ideals.csv), [solutions.csv](solutions.csv), [implementations.csv](implementations.csv), [metrics.csv](metrics.csv)
- This intent's solutions, problems and ideals are kept in the folders beside the code listed above; `esoi specs where ID` names the file of any specification
- Diagram page: [diagram.md](diagram.md)

*Generated from the CSV files beside this page by `esoi readmes`. Edit the CSV files, not this page.*
