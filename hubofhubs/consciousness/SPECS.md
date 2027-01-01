# Specifications of consciousness

**Consciousness**
*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Parent intent: [The Best Parts for AI Intelligence, Assembled and Proven](../../esoi/SPECS.md#hub-of-hubs)

**Sub-intents**:
- [ai_session_experience](ai_session_experience/SPECS.md#ai_session_experience) (AI Session Experience)

## Intent

### consciousness

<!-- esoi-base: name=eeaa51da vision_statement=a832bc7d opportunities=54c2b198 solution_coherence=7b71db37 implements=4335f6e9 uses_solution_ids=e305a83a artifacts=1254e25e description=075bffd3 advantages=76bb59aa disadvantages=9e9a543c -->

**Name:** Consciousness

**Vision statement:** The AI system works in alignment with the humans it serves.

**Opportunities:** Learning when to ask, per person, ordering what reaches the person so their scarce attention goes to what unblocks the most work, and translating priorities that are only implied, are opportunities beyond any risk watch: the same step may need a question for one person and none for another. Feedback can then change specs and metrics without a person repeating a correction.

**Solution coherence:** Consciousness is where the system adapts to the humans and policies it works for. It is the interface with their awareness: what they notice, want, decide and learn reaches the rest of the system here. Each AI rep has its own identity, authority and records, and the rest of the system works for it within that authority. Representatives hold who a rep is and the authority, data scope, preferences and quality profile it carries, with or without a person behind it, and delegate keeping and recalling its history to Long-Term Memory, which recalls through Context Retriever. Request Intake takes in what people ask through Intake Sources. Conversation Parts says, for each message among any humans and AIs, whom it is for, on whose behalf each AI answers and who reads it, by one rule whatever sort of chat it is. The interactive entry is AI Session Experience: a person types in a plain terminal and each line goes through the front door, and a person can also work with the AI while it works, whatever harness does the work, watching each step and helper, stopping and resuming, sending a correction and seeing it taken up, and approving a risky step. It has three parts on one event and control contract: Terminal Experience draws the work and any question in a terminal, so the next line answers an open question; Frontend Interface carries the same session as plain data for a separate web or mobile frontend; and Structure In View shows which solutions the AI is working on and what each sub-agent does there, opened only on request. Prioritization is the one place that orders three things for a person: the work the system is about to start unasked, which Intelligence says is due; the asks that arrive from Judgment Calls once it has decided to ask; and the person's own goals, which Intelligence keeps live. It also turns priorities a person states or implies into ESOI. Judgment Calls decides whether to ask, proceed or decline when a step is risky, and how the ask is timed. Who Answers decides, for a pending input of a solution, whether a person or an AI representative answers it (what only a person holds goes to the person, an AI default is confirmed, what is already known is never asked, and alternatives become buttons), using the standing answers the person's Representative holds. Asks and Answers then carries an ask to the person as a plain mapping with one button per choice and carries the pressed button back to the source of the decision, applied once, from the source's own record. Feedback Learning proposes edits to specs and metrics, never to prompts. Those edits are applied directly, with no approval step, unless Judgment Calls decides to ask. Simulated People stand in for the people a measurement needs when the real ones cannot be asked: each is cast from a stated population, acts as a Representative of its own, and its judgement is recorded as simulated so that a real person's overrides it. Limit confirmations along a path uses Confirm or proceed on an AI answer to choose, over a whole path of work, the few answers an AI gave that the person confirms now, in one batch, and those they confirm afterwards. Ask the question that matters most looks beyond any one piece of work: among what a person has left open in what they care about, it chooses the one question whose answer would settle more than the asking costs them, or none.

**Implements:** [align-with-the-people-served](../SPECS.md#align-with-the-people-served) (Align with the people served)

**Uses solution ids:**
- [apply-changes-to-esoi-specifications](../intelligence/critical_thinking/esoi_application/SPECS.md#apply-changes-to-esoi-specifications) (Apply changes to ESOI specifications)
- [choose-who-answers-a-pending-input](ai_session_experience/who_answers/SPECS.md#choose-who-answers-a-pending-input) (Choose who answers a pending input)

**Artifacts:**
- [hubofhubs/consciousness/flow.py](flow.py)

**Description:** Adapting to the humans the system works with. Represents a person, resolves priorities and learns from feedback.

**Advantages:** Each person's way is learned apart from every other person's.

**Disadvantages:** A specification only: no arm carries any of its solutions out yet.

> Not filled in (add a line such as `**Solution diagram:** text` to fill one): Solution diagram.

## Problems

### hprob-ai-asks-on-one-fixed-rule

<!-- esoi-base: name=dc32498b description=b9f24bc2 who_has_it=33259578 significance=fb46c39c impediment=0953758b workarounds=64a8b8b7 solution_ids=7a1b5999 ideal_ids=03f3ce14 parent_problem_ids=649253c0 -->

**Name:** Asking by one fixed rule

**Description:** Most AI assistants decide when to ask by one fixed rule, so one person is interrupted for steps they would have allowed and another is surprised by steps they would have wanted to approve.

**Who has it:** People who delegate work to AI representatives.

**Significance:** Each wrong interruption or wrong surprise lowers the person's trust.

**Impediment:** A risk signal says how risky a step is, not whether this person would want to be asked.

**Workarounds:** A fixed list of steps that need approval.

**Solution ids:**
- [decide-when-to-ask-a-person](judgment_calls/SPECS.md#decide-when-to-ask-a-person) (Decide when to ask a person)
- [act-as-a-representative](representatives/SPECS.md#act-as-a-representative) (Act as a representative)
- [signal-risks-before-risky-steps](../intelligence/nervous_system/SPECS.md#signal-risks-before-risky-steps) (Signal risks before risky steps)
- [confirm-or-proceed-on-an-ai-answer](judgment_calls/confirm_answer/SPECS.md#confirm-or-proceed-on-an-ai-answer) (Confirm or proceed on an AI answer)
- [limit-confirmations-along-a-path](judgment_calls/path_confirmations/SPECS.md#limit-confirmations-along-a-path) (Limit confirmations along a path)

**Ideal ids:**
- [hideal-asked-only-when-the-person-would-want-it](#hideal-asked-only-when-the-person-would-want-it) (Asked only when wanted)
- [hideal-one-signal-contract](#hideal-one-signal-contract) (Risk and asking never disagree)

**Parent problem ids:**
- [hprob-ai-treats-every-person-alike](../SPECS.md#hprob-ai-treats-every-person-alike) (Every person treated alike)

> Not filled in (add a line such as `**Constraints:** text` to fill one): Constraints.

### hprob-feedback-is-forgotten

<!-- esoi-base: name=16098955 description=e4d399aa who_has_it=65b4bcc0 significance=8c1c06dd impediment=462aac77 workarounds=73db7134 solution_ids=e57a93a2 ideal_ids=992f096e parent_problem_ids=649253c0 -->

**Name:** Feedback forgotten

**Description:** In many assistants a correction changes the next reply but is not kept, so the person has to give it again.

**Who has it:** People who work with an AI representative.

**Significance:** Repeating a correction costs the person the time the AI was meant to save.

**Impediment:** Feedback is given in many forms and concerns different behaviours, so it must be tied to what it corrected.

**Workarounds:** Pinned instructions, long prompts, and memory features that save notes without checking that a correction is followed later.

**Solution ids:**
- [learn-from-feedback](feedback_learning/SPECS.md#learn-from-feedback) (Learn from feedback)
- [act-as-a-representative](representatives/SPECS.md#act-as-a-representative) (Act as a representative)

**Ideal ids:**
- [hideal-feedback-changes-behaviour](#hideal-feedback-changes-behaviour) (Feedback changes behaviour)

**Parent problem ids:**
- [hprob-ai-treats-every-person-alike](../SPECS.md#hprob-ai-treats-every-person-alike) (Every person treated alike)

> Not filled in (add a line such as `**Constraints:** text` to fill one): Constraints.

### hprob-requests-come-from-places-the-system-cannot-see

<!-- esoi-base: name=f872e07b description=098de346 who_has_it=51bd9ecb significance=079427ef impediment=ccc029f5 workarounds=6c8bea84 solution_ids=6eda78b0 ideal_ids=a608b415 parent_problem_ids=65c534e6 -->

**Name:** Requests from unseen places

**Description:** People make requests where they already work (a chat, a task list, the action items of a meeting), and a system that only answers one input cannot take them in, so requests are lost, answered twice or answered to the wrong person.

**Who has it:** Anyone who runs an AI for a team.

**Significance:** A request that does not arrive is not answered, and a person who is not recognized can be served with someone else's authority.

**Impediment:** Every system has different places requests come from, and each arrives in its own shape.

**Workarounds:** A chat bot per channel, task-queue integrations, and meeting assistants that list action items without acting on them.

**Solution ids:**
- [take-in-requests-once](request_intake/SPECS.md#take-in-requests-once) (Take in requests once)
- [declare-and-read-request-sources](../body/intake_sources/SPECS.md#declare-and-read-request-sources) (Declare and read request sources)

**Ideal ids:**
- [hideal-every-request-is-taken-in-once](#hideal-every-request-is-taken-in-once) (Every request taken in once)

**Parent problem ids:**
- [HP5](../SPECS.md#hp5) (Parts not judged by what they add to the whole)

> Not filled in (add a line such as `**Constraints:** text` to fill one): Constraints.

### hprob-a-person-cannot-work-with-the-ai-while-it-works

<!-- esoi-base: name=89a17db2 description=50bbc941 who_has_it=6de963bd significance=72b7b03e impediment=9bfc7543 workarounds=5aa65147 solution_ids=4e24aaf7 ideal_ids=3e08650e parent_problem_ids=649253c0 -->

**Name:** A person cannot work with the AI while it works

**Description:** While the AI works the person cannot see what it reads, changes and runs or which helper is acting, cannot stop it without losing the work, resume it, send a correction and see it taken up, or approve a risky step before it happens, and each surface and harness does this differently.

**Who has it:** People who delegate deep work to an AI and watch it from a terminal, a chat page or a task page.

**Significance:** A person who cannot see, stop or steer the work either watches nothing and trusts blindly or does not delegate; a surprise that cannot be undone costs more than the work saved.

**Impediment:** Harnesses report progress in different shapes (strings, stream lines, trees), stopping and steering reach them differently, and a screen written for one harness breaks for the next.

**Workarounds:** Each terminal agent has its own screen (Claude Code, Codex CLI, opencode, Aider and others); a consumer's terminal, chat and task modal each re-implement part of it.

**Solution ids:**
- [work-with-the-ai-during-a-session](#work-with-the-ai-during-a-session) (Work with the AI during a session)
- [run-an-ai-session-in-a-terminal](ai_session_experience/terminal_experience/SPECS.md#run-an-ai-session-in-a-terminal) (Run an AI session in a terminal)

**Ideal ids:**
- [hideal-a-person-can-work-with-the-ai-while-it-works](#hideal-a-person-can-work-with-the-ai-while-it-works) (Work with the AI while it works)

**Parent problem ids:**
- [hprob-ai-treats-every-person-alike](../SPECS.md#hprob-ai-treats-every-person-alike) (Every person treated alike)

> Not filled in (add a line such as `**Constraints:** text` to fill one): Constraints.

### hprob-a-representative-forgets-its-own-past

<!-- esoi-base: name=24b375d3 description=c8e8053a who_has_it=e47e3d15 significance=275156c8 impediment=5994ed45 workarounds=c87c6a23 solution_ids=655c0273 ideal_ids=f34551eb parent_problem_ids=e4ce123d -->

**Name:** A representative forgets its own past

**Description:** An AI representative that works for several people across many projects keeps no history of its own (what it was asked, what it produced, which sources it used, how it was corrected), so each request meets a stranger; and what it does keep can reach an asker who may not see the project it came from.

**Who has it:** Teams whose representatives work across projects and people, and characters with no person behind them.

**Significance:** Without its own history a representative cannot stay consistent or improve, which is the reason to have one; a leak across projects breaks trust.

**Impediment:** Its history is written by different people in different projects, so keeping it per representative and showing it only to askers who may see its source pull in opposite directions.

**Workarounds:** Persona prompts, per-persona profile notes and chat history windows, none fenced by project access.

**Solution ids:**
- [act-as-a-representative](representatives/SPECS.md#act-as-a-representative) (Act as a representative)
- [remember-across-requests](../intelligence/higher_mind/long_term_memory/SPECS.md#remember-across-requests) (Remember across requests)

**Ideal ids:**
- [hideal-a-representative-is-one-continuous-self](#hideal-a-representative-is-one-continuous-self) (One continuous representative)

**Parent problem ids:**
- [hprob-feedback-is-forgotten](#hprob-feedback-is-forgotten) (Feedback forgotten)

> Not filled in (add a line such as `**Constraints:** text` to fill one): Constraints.

### hprob-the-question-that-matters-is-not-asked

<!-- esoi-base: name=2cf58abd description=cd8c9eb4 who_has_it=6a9e185b significance=c89db987 impediment=0deb7ecf workarounds=a7bb057d solution_ids=5357894d ideal_ids=dc314ce8 parent_problem_ids=649253c0 -->

**Name:** The question that matters goes unasked

**Description:** A person carries open questions about what they want and how they will do it, and most AI assistants leave them unraised, ask them all at once in a form, or ask whichever came first, so the one answer that would settle the most stays missing.

**Who has it:** People who work toward something of their own with an AI beside them.

**Significance:** The person moves without clarity and the AI fills the gap with guesses, so both do confident work on an answer the person has not given.

**Impediment:** What an answer would settle and what an interruption costs are seen in different places, so systems add questions for one reason and take them away for the other.

**Workarounds:** Long setup forms, daily reflection prompts with one text for all people, and check-in reminders.

**Solution ids:**
- [ask-the-question-that-matters-most](judgment_calls/next_question/SPECS.md#ask-the-question-that-matters-most) (Ask the question that matters most)
- [offer-one-thing-unasked](judgment_calls/one_thing_unasked/SPECS.md#offer-one-thing-unasked) (Offer one thing unasked)

**Ideal ids:**
- [hideal-one-question-worth-answering](#hideal-one-question-worth-answering) (One question worth answering)

**Parent problem ids:**
- [hprob-ai-treats-every-person-alike](../SPECS.md#hprob-ai-treats-every-person-alike) (Every person treated alike)

> Not filled in (add a line such as `**Constraints:** text` to fill one): Constraints.

## Ideals

### hideal-asked-only-when-the-person-would-want-it

<!-- esoi-base: name=35a2fe48 principle=f1918cd1 state_description=456dfc02 hints_of_measurement=30825b56 problem_ids=02bf2e9a solution_ids=9d208afe parent_ideal_ids=1293bc8f -->

**Name:** Asked only when wanted

**Principle:** An AI representative asks a person when that person would want to be asked, and otherwise proceeds or declines.

**State description:** A person is rarely interrupted for nothing and never surprised by a step they wanted to approve.

**Hints of measurement:** The decision matches what the person would have chosen.

**Problem ids:**
- [hprob-ai-asks-on-one-fixed-rule](#hprob-ai-asks-on-one-fixed-rule) (Asking by one fixed rule)
- [hprob-ai-treats-every-person-alike](../SPECS.md#hprob-ai-treats-every-person-alike) (Every person treated alike)

**Solution ids:**
- [align-with-the-people-served](../SPECS.md#align-with-the-people-served) (Align with the people served)
- [decide-when-to-ask-a-person](judgment_calls/SPECS.md#decide-when-to-ask-a-person) (Decide when to ask a person)
- [act-as-a-representative](representatives/SPECS.md#act-as-a-representative) (Act as a representative)
- [gate-a-piece-before-it-is-handed-on](../intelligence/mind/delegation/SPECS.md#gate-a-piece-before-it-is-handed-on) (Gate a piece before it is handed on)
- [choose-who-answers-a-pending-input](ai_session_experience/who_answers/SPECS.md#choose-who-answers-a-pending-input) (Choose who answers a pending input)
- [confirm-or-proceed-on-an-ai-answer](judgment_calls/confirm_answer/SPECS.md#confirm-or-proceed-on-an-ai-answer) (Confirm or proceed on an AI answer)
- [limit-confirmations-along-a-path](judgment_calls/path_confirmations/SPECS.md#limit-confirmations-along-a-path) (Limit confirmations along a path)
- [ask-the-question-that-matters-most](judgment_calls/next_question/SPECS.md#ask-the-question-that-matters-most) (Ask the question that matters most)
- [offer-one-thing-unasked](judgment_calls/one_thing_unasked/SPECS.md#offer-one-thing-unasked) (Offer one thing unasked)

**Parent ideal ids:**
- [HI5](../SPECS.md#hi5) (Every part earns its place in the whole)

### hideal-one-signal-contract

<!-- esoi-base: name=e25034bd principle=9ea38827 state_description=4f4ce367 hints_of_measurement=2c76c0c1 problem_ids=4a1b1ed9 solution_ids=a0d8e4b1 parent_ideal_ids=f52f1be1 -->

**Name:** Risk and asking never disagree

**Principle:** How risky a step is and whether a person is asked about it never disagree, and a person's correction changes both at once.

**State description:** A person is asked about a step exactly when its risk and their own wishes call for it, and is never told one thing by the risk check and another by the asking.

**Hints of measurement:** The same signal is read by both, and a change to it shows in both.

**Problem ids:**
- [hprob-ai-asks-on-one-fixed-rule](#hprob-ai-asks-on-one-fixed-rule) (Asking by one fixed rule)

**Solution ids:**
- [decide-when-to-ask-a-person](judgment_calls/SPECS.md#decide-when-to-ask-a-person) (Decide when to ask a person)
- [signal-risks-before-risky-steps](../intelligence/nervous_system/SPECS.md#signal-risks-before-risky-steps) (Signal risks before risky steps)

**Parent ideal ids:**
- [HI4](../SPECS.md#hi4) (Swappable parts)

### hideal-feedback-changes-behaviour

<!-- esoi-base: name=81b49844 principle=90544853 state_description=3919b125 hints_of_measurement=f7cdfb08 problem_ids=e4ce123d solution_ids=3921d114 parent_ideal_ids=6faded02 -->

**Name:** Feedback changes behaviour

**Principle:** A correction given once is followed afterwards, for the person who gave it.

**State description:** A person's way of working is remembered and followed.

**Hints of measurement:** A correction is not needed twice.

**Problem ids:**
- [hprob-feedback-is-forgotten](#hprob-feedback-is-forgotten) (Feedback forgotten)

**Solution ids:**
- [learn-from-feedback](feedback_learning/SPECS.md#learn-from-feedback) (Learn from feedback)

**Parent ideal ids:**
- [HI3](../SPECS.md#hi3) (Always current)

### hideal-every-request-is-taken-in-once

<!-- esoi-base: name=1d128418 principle=aeda5d26 state_description=bb204dcd hints_of_measurement=657c1d10 problem_ids=a905396d solution_ids=3d8af207 parent_ideal_ids=1293bc8f -->

**Name:** Every request taken in once

**Principle:** A request made anywhere the system listens is taken in once and attached to the person who made it.

**State description:** Each request from a declared source reaches the flow once, with its person, and the system knows what is waiting.

**Hints of measurement:** Requests taken in over requests made, duplicates, requests with no person, the time a request waits.

**Problem ids:**
- [hprob-requests-come-from-places-the-system-cannot-see](#hprob-requests-come-from-places-the-system-cannot-see) (Requests from unseen places)

**Solution ids:**
- [declare-and-read-request-sources](../body/intake_sources/SPECS.md#declare-and-read-request-sources) (Declare and read request sources)
- [take-in-requests-once](request_intake/SPECS.md#take-in-requests-once) (Take in requests once)

**Parent ideal ids:**
- [HI5](../SPECS.md#hi5) (Every part earns its place in the whole)

### hideal-a-person-can-work-with-the-ai-while-it-works

<!-- esoi-base: name=330819bb principle=70bc47be state_description=391cf5bf hints_of_measurement=7b7fef57 problem_ids=b361af03 solution_ids=4e24aaf7 parent_ideal_ids=1293bc8f -->

**Name:** Work with the AI while it works

**Principle:** A person can watch, stop, resume, steer and approve the AI while it works, and understand what it did, on any surface and with any harness.

**State description:** Each step and helper appears as it happens with its target; Escape stops at once and keeps the work; resume continues without repeating; a correction shows as sent and then taken up; a risky step shows what will change and waits; the result lists the files changed, the cost and time, and the metric before and after; the same screen appears whichever harness runs.

**Hints of measurement:** Scripted sessions on two harnesses: stop then resume loses nothing, a steer is taken up, helpers show with their parent, a risky step waits, the same script passes on both.

**Problem ids:**
- [hprob-a-person-cannot-work-with-the-ai-while-it-works](#hprob-a-person-cannot-work-with-the-ai-while-it-works) (A person cannot work with the AI while it works)

**Solution ids:**
- [work-with-the-ai-during-a-session](#work-with-the-ai-during-a-session) (Work with the AI during a session)
- [run-an-ai-session-in-a-terminal](ai_session_experience/terminal_experience/SPECS.md#run-an-ai-session-in-a-terminal) (Run an AI session in a terminal)

**Parent ideal ids:**
- [HI5](../SPECS.md#hi5) (Every part earns its place in the whole)

### hideal-a-representative-is-one-continuous-self

<!-- esoi-base: name=743ddd43 principle=0f13b3ff state_description=9ddd32d1 hints_of_measurement=3d1213b4 problem_ids=c7455ba6 solution_ids=6a5c1d37 parent_ideal_ids=6faded02 -->

**Name:** One continuous representative

**Principle:** A representative remembers its own work, sources and corrections across requests and askers, and shows each asker only what that asker may see.

**State description:** Asked about earlier work, the representative picks up where it left off in any project, and never reveals a project the asker cannot open.

**Hints of measurement:** Its own relevant earlier item is recalled; an item from a project the asker cannot open never is.

**Problem ids:**
- [hprob-a-representative-forgets-its-own-past](#hprob-a-representative-forgets-its-own-past) (A representative forgets its own past)

**Solution ids:**
- [act-as-a-representative](representatives/SPECS.md#act-as-a-representative) (Act as a representative)
- [remember-across-requests](../intelligence/higher_mind/long_term_memory/SPECS.md#remember-across-requests) (Remember across requests)
- [give-each-participant-a-part-in-a-conversation](conversation_parts/SPECS.md#give-each-participant-a-part-in-a-conversation) (Give each participant a part in a conversation)

**Parent ideal ids:**
- [HI3](../SPECS.md#hi3) (Always current)

### hideal-one-question-worth-answering

<!-- esoi-base: name=697edf33 principle=a252a2af state_description=aa6b81fc hints_of_measurement=f72b3f86 problem_ids=7b3557c9 solution_ids=5136b5b3 parent_ideal_ids=1293bc8f -->

**Name:** One question worth answering

**Principle:** A question is a gift only when answering it leaves the person clearer than before and costs them less than it gives.

**State description:** I open my day and there is one question, and it is the one I had been walking around. I answer in a sentence and I know what to do. Most days there is nothing to answer, and that feels right too.

**Hints of measurement:** Answers given over questions shown, what each answer settled, questions passed over, and people who turned the questions off, read together.

**Problem ids:**
- [hprob-the-question-that-matters-is-not-asked](#hprob-the-question-that-matters-is-not-asked) (The question that matters goes unasked)

**Solution ids:**
- [ask-the-question-that-matters-most](judgment_calls/next_question/SPECS.md#ask-the-question-that-matters-most) (Ask the question that matters most)

**Parent ideal ids:**
- [HI5](../SPECS.md#hi5) (Every part earns its place in the whole)

## Solutions

> **Solutions of this intent at a glance** (generated)
>
> - [work-with-the-ai-during-a-session](#work-with-the-ai-during-a-session): Draw typed events from the run and send typed controls back, so one contract serves every harness and every surface; show only what the run reports, mark what it does not, and keep detail one action away. Chosen now: [AI Session Experience](ai_session_experience/SPECS.md#ai_session_experience) (it is the one selected).
> - [carry-an-ask-to-a-person-and-the-answer-back](asks_and_answers/SPECS.md#carry-an-ask-to-a-person-and-the-answer-back): Fetch what a person should decide next from its source, give it as a neutral ask whose buttons carry only a choice id, and apply the pressed button once from the source's own record, never from the button or the request text. Chosen now: [ESOI Queue](asks_and_answers/SPECS.md#carry-an-ask-to-a-person-and-the-answer-backesoi_queue) (it is the one selected and the metric determines it best, 26 of 26 cases).
> - [give-each-participant-a-part-in-a-conversation](conversation_parts/SPECS.md#give-each-participant-a-part-in-a-conversation): Derive from who takes part, what was said and one setting whom a message is for, on whose behalf each AI answers and who reads it, by the same rule in every chat. Chosen now: [One Rule for Every Chat](conversation_parts/SPECS.md#give-each-participant-a-part-in-a-conversationone_rule_for_every_chat) (it is the one selected).
> - [coordinate-requests-that-run-at-the-same-time](conversation_parts/SPECS.md#coordinate-requests-that-run-at-the-same-time): Relate each new request to the work already under way by who asked, whom it is for and what it concerns, then let it run alongside, join, replace, wait or point to the answer already coming. Chosen now: [One Relation per Request](conversation_parts/SPECS.md#coordinate-requests-that-run-at-the-same-timeone_relation_per_request) (it is the one selected).
> - [learn-from-feedback](feedback_learning/SPECS.md#learn-from-feedback): Recognise a mistake in what a person says, changes or does next, find the specification that allowed it, and propose what would have prevented it, in words that carry nothing private. Chosen now: [Scoped Record Edit](feedback_learning/SPECS.md#learn-from-feedbackscoped_record_edit) (it is the one selected and it leads the metric, 19 of 19 cases).
> - [decide-when-to-ask-a-person](judgment_calls/SPECS.md#decide-when-to-ask-a-person): Take a risk signal with its severity and reason, decide per person, and let feedback move the thresholds. For a finished piece of work, small independent structured checks (Decision Check, a pick between done and person) judge the output against its brief, the person's standing answers and the asks already made, each quoting evidence code finds in its slice; one call words the question. No keyword, marker line or placeholder decides it. Chosen now: [Per-Person Severity Policy](judgment_calls/SPECS.md#decide-when-to-ask-a-personseverity_policy) (it is the one selected and it leads the metric, 72 of 72 cases).
> - [prioritize-what-competes-for-attention](prioritization/SPECS.md#prioritize-what-competes-for-attention): Read the items' own fields and what the person stated or implied, and order by the rules they state and the fields carry. Three subjects share one rule set with the subject's own signals added. Work (what is due unasked): the person's rank, deadline, who is waiting, what blocks it and the time since a nudge. Asks (what is waiting for the person): what each unblocks first, then deadline, the effort to answer and when the person was last asked, with a batch limit so only that many are put in front of them at once and the held remainder says why it waits. Goals (what the person cares about) are solution milestones as the ESOI specification defines them, each a priority of one solution of an intent with a target time, dependencies on other milestones and, when the person gave one, a metric value (a milestone with none is ordered by the same fields): a met milestone or one whose end condition passed is held back, what the person said about a milestone's solution or intent counts for it, and the order follows the person's own rank, what reaching the milestone unblocks and the earlier target time. Proactivity asks it to order due work, Judgment Calls to order and batch the asks it decided to make, and Objectives which goals matter most. Chosen now: [Stated and Carried Fields](prioritization/SPECS.md#prioritize-what-competes-for-attentionstated_fields) (it is the one selected and it leads the metric, 34 of 34 cases).
> - [act-as-a-representative](representatives/SPECS.md#act-as-a-representative): Resolve who the representative is and what it may do before work starts, and pass that identity to every part that remembers, recalls, asks or learns for it. Chosen now: [Declared Authority](representatives/SPECS.md#act-as-a-representativedeclared_authority) (it is the one selected).
> - [take-in-requests-once](request_intake/SPECS.md#take-in-requests-once): For each source Body declares, pull the waiting requests once, attach each to the person it is from, and hand them to the flow. Chosen now: [Every Declared Source](request_intake/SPECS.md#take-in-requests-onceevery_declared_source) (it is the one selected).
> - [simulate-people-for-measurement](simulated_people/SPECS.md#simulate-people-for-measurement): Cast each person from the stated population and the real examples given, spread the set across the ways such people differ, and have every person act as a Representative of its own. Chosen now: [Cast Spread over Stated Differences](simulated_people/SPECS.md#simulate-people-for-measurementattribute_grid_cast) (it is the one selected and the metric determines it best, 20 of 20 cases).
> - [confirm-or-proceed-on-an-ai-answer](judgment_calls/confirm_answer/SPECS.md#confirm-or-proceed-on-an-ai-answer): Weigh the chance that an AI's answer is wrong against what being wrong would cost through each step that uses it, and stop a person only where that is more than the cost of asking. Chosen now: [Expected Loss Against One Interruption](judgment_calls/confirm_answer/SPECS.md#confirm-or-proceed-on-an-ai-answerexpected_loss) (it is the one selected and the metric determines it best, 480 of 480 cases).
> - [understand-next-focus](judgment_calls/next_focus/SPECS.md#understand-next-focus) Chosen now: [Compare Then Recommend](judgment_calls/next_focus/SPECS.md#understand-next-focuscompare_then_recommend) (it is the one selected).
> - [ask-the-question-that-matters-most](judgment_calls/next_question/SPECS.md#ask-the-question-that-matters-most): Weigh what an answer would settle against what asking costs this person, and put one question in front of them only when something is left. Chosen now: [Worth Less the Interruption](judgment_calls/next_question/SPECS.md#ask-the-question-that-matters-mostworth_less_the_interruption) (it is the one selected and the metric determines it best, 40 of 40 cases).
> - [offer-one-thing-unasked](judgment_calls/one_thing_unasked/SPECS.md#offer-one-thing-unasked): Look at everything around a person when they arrive, and say the one thing with most at stake now, or say nothing. Chosen now: [One Call Over Their Days](judgment_calls/one_thing_unasked/SPECS.md#offer-one-thing-unaskedone_call_over_their_days) (it is the one selected).
> - [limit-confirmations-along-a-path](judgment_calls/path_confirmations/SPECS.md#limit-confirmations-along-a-path): Look at all the answers of a path together, ask the costliest few at once, leave what can be put right for the end, and ask less about what this person has kept before. Chosen now: [One Batch and a Record of Each Person](judgment_calls/path_confirmations/SPECS.md#limit-confirmations-along-a-pathbatched_and_learned) (it is the one selected and the metric determines it best, 40 of 40 cases).

### work-with-the-ai-during-a-session

<!-- esoi-base: name=da699578 approach=56ebc8c8 purpose=193a5d53 description=24938722 out_of_scope=257dbd14 measures_of_success=8db01442 milestones=9d1bd049 knowledge=354a7881 tags=b71d03ee parameters=32d998e1 inputs=67e18de6 outputs=6fb49a16 effects=64eb41ac usage_notes=c275cf02 application_question=d1ef6776 problem_ids=b361af03 ideal_ids=3e08650e metric_ids=f9f40583 implementations=4fc65b5d interface_name=76884a5d selected=4fc65b5d authoritative_metric_id=f9f40583 milestones_sentence=850c279f -->

> Chosen now: [AI Session Experience](ai_session_experience/SPECS.md#ai_session_experience) (it is the one selected).

**Name:** Work with the AI during a session

**Approach:** Draw typed events from the run and send typed controls back, so one contract serves every harness and every surface; show only what the run reports, mark what it does not, and keep detail one action away.

**Purpose:** Let a person watch, steer, stop and resume the AI while it works, and understand and check what it did, on any surface and with any harness.

**Description:** Lets a person work with the AI while it works, on any surface: watch each step and helper as it happens, stop at once and resume, send a correction and see it taken up, approve or refuse a risky step, see which of the system's solutions the work serves, and read the result, all through one event and control contract that any harness satisfies. Its parts are the terminal, a separate frontend and the view of structure.

**Out of scope:** How a run is answered (the front door), what a harness does to the work, a consumer's settings, screens and data model, and any screen that needs a UI library.

**Measures of success:** Each child's metric: scripted sessions right on two harnesses, every event and control crossing to plain data without terminal leaks, and the right solution shown for each sub-agent with detail only on request.

**Milestones:**
- let-person-work [metric=metric-ai-session-experience@tier-3]
  - **Sentence:** Let a person work with the AI while it works on any surface and harness: the requirements of docs/explanation/working-with-the-ai-while-it-works.md that a scripted session can show are met on the hub's loop and on a stream session, a separate frontend gets the same facts as plain data, and the solutions being worked on can be seen and opened (authoritative metric metric-ai-session-experience, drawn from the metrics of its three parts).

**Knowledge:** Placement against siblings: Request Intake takes in what people ask (before a run), Judgment Calls decides whether to ask (a decision, not a screen), Prioritization orders what reaches the person, Representatives carry a person's authority, and Feedback Learning edits specs from feedback; none of them draws a run for a person or takes a stop, steer or approval while it works. It was the one terminal solution widened; the owner then split the surfaces into children because the terminal, a separate frontend and the view of structure each have their own alternatives and their own metric. It stays one solution with a sub-intent because its parts share the event and control contract and need a paragraph saying how.

**Tags:** [{"tag": "shared-session-contract", "risk_ids": ["R1", "R2"]}, {"tag": "surface-specific-wording", "risk_ids": ["R3", "R4"]}]

**Parameters:**
- line_width (the width lines are wrapped to, 100 when none is given)
- prompt_text (the prompt text for converse, '> ' when none is given)
- open_solution_ids (the solution ids to open in detail, none when none is given)

**Inputs:**
- session_events (the session's events as objects or dicts)
- controls (the controls sent)
- esoi_records (optionally, the ESOI records)

**Outputs:**
- structure_view (the structure view)
- frontend_data (the plain data for a frontend)
- structure_lines (the structure as terminal lines)
- exit_code (for converse, the exit code)

**Effects:** children_only (none itself: its children read the records and the terminal child writes to the stream it is given)

**Usage notes:** `hubofhubs.run("work-with-the-ai-during-a-session", {"events": [...]})` returns the three views of a session. The contract (events, controls, harness adapters) is hubofhubs/consciousness/ai_session_experience/session_events.py. Requirements and research: docs/explanation/working-with-the-ai-while-it-works.md.

**Application question:** What solutions do you want to see in detail as the AI works?

**Problem ids:**
- [hprob-a-person-cannot-work-with-the-ai-while-it-works](#hprob-a-person-cannot-work-with-the-ai-while-it-works) (A person cannot work with the AI while it works)

**Ideal ids:**
- [hideal-a-person-can-work-with-the-ai-while-it-works](#hideal-a-person-can-work-with-the-ai-while-it-works) (Work with the AI while it works)

**Metric ids:**
- [metric-ai-session-experience](#metric-for-work-with-the-ai-during-a-session)

**Implementations:**
- [ai_session_experience](ai_session_experience/SPECS.md#ai_session_experience) (AI Session Experience)

**Interface name:** SessionExperiencing

**Selected:** [ai_session_experience](ai_session_experience/SPECS.md#ai_session_experience) (AI Session Experience)

**Authoritative metric id:** [metric-ai-session-experience](#metric-for-work-with-the-ai-during-a-session)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

## Metrics

### Metric for Work with the AI during a session

<!-- esoi-base: purpose=93407d04 limitations=13fd8892 cascading_conditionals=b138bf67 formula=0099c5fa cascading_conditionals_when=4bacd9b4 solution_ids=ccbfae85 measuring_solution_ids=554efb0d ideal_ids=3e08650e parent_metric_ids=d1dab7d3 -->

**Metric id:** metric-ai-session-experience · **Measures:** [work-with-the-ai-during-a-session](#work-with-the-ai-during-a-session)

**Formula:** [(measurement-harness, 1)]

> **Measured by:**
>
> - **measurement-harness** ([measurement-harness](../self/integrity/measuring_methods/SPECS.md#measurement-harness))

**Purpose:** Draft: no cases or runs of its own yet. It is read from the authoritative metrics of its three parts (metric-terminal-session, metric-frontend-interface, metric-structure-in-view), each on its own scripted cases, and the composition arm is covered by a unit test. Cannot see: It sees scripted sessions and the contract, not whether a person finds a screen clear; a real session on a real frontend is a later stage.

**Limitations:** Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:**
- idea [kind=idea | scale=default | tier=1]
  - **When:** a new alternative is described: rate its description on the five questions of the scale before it is built
- offline [real=no | gate=all-pass | tier=2]
  - **When:** the scripted cases of the three parts pass
- one [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **When:** a single real session of a real harness is shown on this surface and hand-read

**Solution ids:**
- [work-with-the-ai-during-a-session](#work-with-the-ai-during-a-session) (Work with the AI during a session)

**Measuring solution ids:**
- [measurement-harness](../self/integrity/measuring_methods/SPECS.md#measurement-harness)

**Ideal ids:**
- [hideal-a-person-can-work-with-the-ai-while-it-works](#hideal-a-person-can-work-with-the-ai-while-it-works) (Work with the AI while it works)

**Parent metric ids:**
- [metric-the-consciousness](../SPECS.md#metric-for-align-with-the-people-served)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters, Command.
