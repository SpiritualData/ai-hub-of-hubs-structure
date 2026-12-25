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

Consciousness is where the system adapts to the humans and policies it works for. It is the interface with their awareness: what they notice, want, decide and learn reaches the rest of the system here. Each AI rep has its own identity, authority and records, and the rest of the system works for it within that authority. Representatives hold who a rep is and the authority, data scope, preferences and quality profile it carries, with or without a person behind it, and delegate keeping and recalling its history to Long-Term Memory, which recalls through Context Retriever. Request Intake takes in what people ask through Intake Sources. The interactive entry is AI Session Experience: a person types in a plain terminal and each line goes through the front door, and a person can also work with the AI while it works, whatever harness does the work, watching each step and helper, stopping and resuming, sending a correction and seeing it taken up, and approving a risky step. It has three parts on one event and control contract: Terminal Experience draws the work and any question in a terminal, so the next line answers an open question; Frontend Interface carries the same session as plain data for a separate web or mobile frontend; and Structure In View shows which solutions the AI is working on and what each sub-agent does there, opened only on request. Prioritization is the one place that orders three things for a person: the work the system is about to start unasked, which Intelligence says is due; the asks that arrive from Judgment Calls once it has decided to ask; and the person's own goals, which Intelligence keeps live. It also turns priorities a person states or implies into ESOI. Judgment Calls decides whether to ask, proceed or decline when a step is risky, and how the ask is timed. Who Answers decides, for a pending input of a solution, whether a person or an AI representative answers it (what only a person holds goes to the person, an AI default is confirmed, what is already known is never asked, and alternatives become buttons), using the standing answers the person's Representative holds. Asks and Answers then carries an ask to the person as a plain mapping with one button per choice and carries the pressed button back to the source of the decision, applied once, from the source's own record. Feedback Learning proposes edits to specs and metrics, never to prompts. Those edits are applied directly, with no approval step, unless Judgment Calls decides to ask. Simulated People stand in for the people a measurement needs when the real ones cannot be asked: each is cast from a stated population, acts as a Representative of its own, and its judgement is recorded as simulated so that a real person's overrides it. Limit confirmations along a path uses Confirm or proceed on an AI answer to choose, over a whole path of work, the few answers an AI gave that the person confirms now, in one batch, and those they confirm afterwards. Ask the question that matters most looks beyond any one piece of work: among what a person has left open in what they care about, it chooses the one question whose answer would settle more than the asking costs them, or none.

## Diagram

Each arrow points to a solution that uses the outputs of the one it comes from, and its label names those outputs.

```mermaid
flowchart LR
    accTitle: How the solutions of Consciousness connect
    accDescr: 2 solutions and 1 arrow. Each arrow runs from a solution to one that uses what it gives. The list below the diagram says the same in words.
    s0["Confirm or proceed on an AI answer<br/>(confirm-or-proceed-on-an-ai-answer)"]
    s1["Limit confirmations along a path<br/>(limit-confirmations-along-a-path)"]
    s0 -->|"decision, holds, chance_wrong, loss, reason"| s1
```

The same in words:

- Confirm or proceed on an AI answer gives decision, holds, chance wrong, loss, reason to Limit confirmations along a path

## Code view

Each solution as a function call: inputs by position, parameters by name, outputs on the left.

```python
structure_view, frontend_data, structure_lines, exit_code = work_with_the_ai_during_a_session(session_events, controls, esoi_records, line_width=line_width, prompt_text=prompt_text, open_solution_ids=open_solution_ids)
result = carry_an_ask_to_a_person_and_the_answer_back(..., command=command, pythonpath=pythonpath, folder=folder, timeout=timeout, runner=runner, answers=answers, classifier=classifier)
is_correction, proposed_change, attributed_solution, neutral_case, grouped_mistakes, landing_places = learn_from_feedback(person_feedback, stated_correction, mistake_record, noticing_kind, candidate_solutions, private_terms)
decision, report_decision, person_needed, question, ask_policy = decide_when_to_ask_a_person(risk_signal, risk_report, handled_classes, person, finished_work, standing, asks, ask, policies=policies)
ordered_items, held_back_items, quality_profile_weights = prioritize_what_competes_for_attention(person, request, items, stated_preferences, item_kind=item_kind, ask_batch_size=ask_batch_size, time=time)
representative_profile = act_as_a_representative(representative_id, asking_person)
requests = take_in_requests_once(sources, person)
cast, answers = simulate_people_for_measurement(person_kind, real_examples, task, cast_size=cast_size, seed=seed)
decision, holds, chance_wrong, loss, reason = confirm_or_proceed_on_an_ai_answer(answer, dependents, calibration_table=calibration_table)
understand_next_focus()
question, why, worth, others, quiet, next_at = ask_the_question_that_matters_most(questions, history, now, invited)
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
- **[Priorities implied, not stated](prioritization/SPECS.md#hprob-priorities-are-implied-not-stated):** People often imply their priorities instead of stating them, so an AI weighs everything the same or guesses.
- **[Asks reach a person in arrival order](prioritization/SPECS.md#hprob-asks-arrive-in-arrival-order):** The questions, decisions and approvals an AI puts to a person reach them in the order they arrived, whatever each one unblocks, so the answer that would free five waiting tasks sits behind a question nothing waits on, and a person with many open asks is shown all of them at once.
- **[A person's milestones are a flat list](prioritization/SPECS.md#hprob-goals-are-a-flat-list):** The milestones of the solutions of a person's intents (what each solution is to reach next, with its target time and what it depends on) are held as a flat list, so the AI cannot tell which matters most to the person: a milestone others depend on, one with a near target time and one the person said they care most about look alike, and the AI orders its own work and its questions without knowing.
- and 2 more: all 12 are in [prioritization/SPECS.md](prioritization/SPECS.md#problems)

**Ideals**

- **[Asked only when wanted](SPECS.md#hideal-asked-only-when-the-person-would-want-it):** An AI representative asks a person when that person would want to be asked, and otherwise proceeds or declines.
- **[Risk and asking never disagree](SPECS.md#hideal-one-signal-contract):** How risky a step is and whether a person is asked about it never disagree, and a person's correction changes both at once.
- **[Feedback changes behaviour](SPECS.md#hideal-feedback-changes-behaviour):** A correction given once is followed afterwards, for the person who gave it.
- **[Every request taken in once](SPECS.md#hideal-every-request-is-taken-in-once):** A request made anywhere the system listens is taken in once and attached to the person who made it.
- **[Work with the AI while it works](SPECS.md#hideal-a-person-can-work-with-the-ai-while-it-works):** A person can watch, stop, resume, steer and approve the AI while it works, and understand what it did, on any surface and with any harness.
- **[One continuous representative](SPECS.md#hideal-a-representative-is-one-continuous-self):** A representative remembers its own work, sources and corrections across requests and askers, and shows each asker only what that asker may see.
- **[One question worth answering](SPECS.md#hideal-one-question-worth-answering):** A question is a gift only when answering it leaves the person clearer than before and costs them less than it gives.
- **[A decision reaches the person and is applied once](asks_and_answers/SPECS.md#hideal-a-decision-reaches-the-person-and-is-applied-once):** What a person should decide next reaches them as a plain ask with one button per choice, and the button they press changes the source of the decision exactly once, as that source recorded the choice.
- **[Effort follows what the person cares about](prioritization/SPECS.md#hideal-implied-priorities-reach-esoi):** The system's effort follows what the person cares about most, including what they only imply.
- **[A person's attention goes to what frees the most work](prioritization/SPECS.md#hideal-scarce-attention-goes-to-what-unblocks-most):** A person's attention is scarce, so the AI puts first in front of them the question whose answer frees the most work, and no more at once than they welcome.
- and 2 more: all 12 are in [prioritization/SPECS.md](prioritization/SPECS.md#ideals)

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
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-work-with-the-ai-during-a-session):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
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
- **Latest result:** ESOI Queue (`esoi_queue`), score 0.99 (26 of 26 cases), 2026-12-20
- **Metric:** **[Measure implementations on real cases](asks_and_answers/SPECS.md#metric-for-carry-an-ask-to-a-person-and-the-answer-back):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.3333), (scripted-check, 0.3333), (resource-metering, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[resource-metering](../self/integrity/measuring_methods/SPECS.md#resource-metering)**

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
- **Metric:** **[Measure implementations on real cases](feedback_learning/SPECS.md#metric-for-learn-from-feedback):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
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
- **Metric:** **[Measure implementations on real cases](judgment_calls/SPECS.md#metric-for-decide-when-to-ask-a-person):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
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
- **Metric:** **[Measure implementations on real cases](prioritization/SPECS.md#metric-for-prioritize-what-competes-for-attention):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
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
- **Metric:** **[Measure implementations on real cases](representatives/SPECS.md#metric-for-act-as-a-representative):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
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
- **Metric:** **[Measure implementations on real cases](request_intake/SPECS.md#metric-for-take-in-requests-once):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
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
- **Latest result:** Cast Spread over Stated Differences (`attribute_grid_cast`), score 0.99 (20 of 20 cases), 2026-12-14
- **Metric:** **[Measure implementations on real cases](simulated_people/SPECS.md#metric-for-simulate-people-for-measurement):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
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
- **Metric:** **[Measure implementations on real cases](judgment_calls/confirm_answer/SPECS.md#metric-for-confirm-or-proceed-on-an-ai-answer):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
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
- **Metric:** **[Measure implementations on real cases](judgment_calls/next_question/SPECS.md#metric-for-ask-the-question-that-matters-most):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.3333), (labelled-answer-check, 0.3333), (resource-metering, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[labelled-answer-check](../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)**
    - **[resource-metering](../self/integrity/measuring_methods/SPECS.md#resource-metering)**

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
- **Metric:** **[Measure implementations on real cases](judgment_calls/path_confirmations/SPECS.md#metric-for-limit-confirmations-along-a-path):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.3333), (labelled-answer-check, 0.3333), (resource-metering, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[labelled-answer-check](../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)**
    - **[resource-metering](../self/integrity/measuring_methods/SPECS.md#resource-metering)**

## One level below

This intent is implemented by the sub-intents and solutions below it; each shows whether it goes deeper.

- **[AI Session Experience](ai_session_experience/README.md)** (sub-intent): A person works with the AI while it works: they see what it does and which structure it serves, and can stop, steer and approve, on any surface and with any harness.
- **[Carry an ask to a person and the answer back](asks_and_answers/README.md)** (solution with implementations): Put the next decision a person owes in front of them as an ask and carry their answer back to the source of the decision, once.
- **[Learn from feedback](feedback_learning/README.md)** (solution with implementations): Make what went wrong once change behaviour afterwards.
- **[Decide when to ask a person](judgment_calls/README.md)** (solution with implementations and parts below it): Ask a person only when that person would want to be asked, and decide how: whether the ask blocks or waits, whether it is batched, what may continue meanwhile, and whether a change to specs or a learning step needs an ask at all (by default it does not).
- **[Prioritize what competes for attention](prioritization/README.md)** (solution with implementations): Put what competes for a person's attention in the order that serves what they said matters: their work, the asks to them and their goals.
- **[Act as a representative](representatives/README.md)** (solution with implementations): Let each representative act as itself over time: as the person it stands for would want, within the authority that person gave, or as the character it is when no person stands behind it.
- **[Take in requests once](request_intake/README.md)** (solution with implementations): Take in every request a person makes, once, from wherever the system listens.
- **[Simulate people for measurement](simulated_people/README.md)** (solution with implementations): Stand in for the people a measurement needs when the real ones cannot be asked.

## Solutions from a library

- [Understand next focus](../../../evolvable-structure/implementations/python/esoi/optimization/README.md) (`understand-next-focus`): Whoever needs to know what to do next, a person or an AI, should get it by asking for the next step, and the answer is always a solution interface or a measurement to make, never an open list of options. Adopted from the library `esoi`.

## Specification files

- Specifications beside the code: [hubofhubs/consciousness/asks_and_answers](asks_and_answers/README.md), [hubofhubs/consciousness/feedback_learning](feedback_learning/README.md), [hubofhubs/consciousness/judgment_calls](judgment_calls/README.md), [hubofhubs/consciousness/prioritization](prioritization/README.md), [hubofhubs/consciousness/representatives](representatives/README.md), [hubofhubs/consciousness/request_intake](request_intake/README.md), [hubofhubs/consciousness/simulated_people](simulated_people/README.md), [hubofhubs/consciousness/judgment_calls/confirm_answer](judgment_calls/confirm_answer/README.md), [hubofhubs/consciousness/judgment_calls/next_focus](judgment_calls/next_focus/README.md), [hubofhubs/consciousness/judgment_calls/next_question](judgment_calls/next_question/README.md), [hubofhubs/consciousness/judgment_calls/path_confirmations](judgment_calls/path_confirmations/README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)
- Specifications: [intent.csv](intent.csv), [problems.csv](problems.csv), [ideals.csv](ideals.csv), [solutions.csv](solutions.csv), [implementations.csv](implementations.csv), [metrics.csv](metrics.csv)
- This intent's solutions, problems and ideals are kept in the folders beside the code listed above; `esoi specs where ID` names the file of any specification
- Diagram page: [diagram.md](diagram.md)

*Generated from the CSV files beside this page by `esoi readmes`. Edit the CSV files, not this page.*
