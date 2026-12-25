# Specifications of asks_and_answers

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Consciousness](../SPECS.md#consciousness)

## Problems

### hprob-decisions-wait-where-the-person-is-not

<!-- esoi-base: name=c8f1b4c9 description=37340ba7 who_has_it=2f13d86a significance=467df71a impediment=81075668 workarounds=b3e806b7 solution_ids=0d591a2e ideal_ids=b223ef3b parent_problem_ids=649253c0 -->

**Name:** Decisions wait where the person is not

**Description:** What an AI system needs a person to decide next sits in a queue the person never opens, or is shown as text they must answer in words that someone then turns into a command, so the decision waits, is misread, or is applied differently from what the person meant.

**Who has it:** People whose AI Representatives need decisions from them, and the teams that build the surfaces that reach them.

**Significance:** Work stays blocked while a decision waits, and an answer typed as free text and applied by hand is the step where a person is misunderstood or a command is run that no one chose.

**Impediment:** The queue of open decisions has its own data shape, every surface (an app, a chat, a mail) shows asks differently, and an answer has to change the source of the decision exactly once even when it is sent twice.

**Workarounds:** Showing the question as text and applying the reply by hand, or building the delivery and the apply step again in each consumer.

**Solution ids:**
- [carry-an-ask-to-a-person-and-the-answer-back](#carry-an-ask-to-a-person-and-the-answer-back) (Carry an ask to a person and the answer back)

**Ideal ids:**
- [hideal-a-decision-reaches-the-person-and-is-applied-once](#hideal-a-decision-reaches-the-person-and-is-applied-once) (A decision reaches the person and is applied once)

**Parent problem ids:**
- [hprob-ai-treats-every-person-alike](../../SPECS.md#hprob-ai-treats-every-person-alike) (Every person treated alike)

> Not filled in (add a line such as `**Constraints:** text` to fill one): Constraints.

## Ideals

### hideal-a-decision-reaches-the-person-and-is-applied-once

<!-- esoi-base: name=bc127b33 principle=786cbcc8 state_description=ee1fc58f hints_of_measurement=706e1caa problem_ids=698256ce solution_ids=0d591a2e parent_ideal_ids=1293bc8f -->

**Name:** A decision reaches the person and is applied once

**Principle:** What a person should decide next reaches them as a plain ask with one button per choice, and the button they press changes the source of the decision exactly once, as that source recorded the choice.

**State description:** The person sees the next decision in the surface they use, presses one button or replies in words that are matched to a choice (or are told it is a different topic), and nothing is run that the source did not record, run twice, or run for another person.

**Hints of measurement:** On written conversations with a stand-in source: the ask has a button per choice, a button applies once and a repeat runs nothing, a stale, unknown, unsafe or not-yours choice is refused in plain words, and a reply is matched in a fixed order.

**Problem ids:**
- [hprob-decisions-wait-where-the-person-is-not](#hprob-decisions-wait-where-the-person-is-not) (Decisions wait where the person is not)

**Solution ids:**
- [carry-an-ask-to-a-person-and-the-answer-back](#carry-an-ask-to-a-person-and-the-answer-back) (Carry an ask to a person and the answer back)

**Parent ideal ids:**
- [HI5](../../SPECS.md#hi5) (Every part earns its place in the whole)

## Solutions

### carry-an-ask-to-a-person-and-the-answer-back

<!-- esoi-base: name=0b4ea270 approach=52209d2e purpose=4211da98 description=a64cf7b9 out_of_scope=1be76574 measures_of_success=70de2ae5 milestones=763af2a3 knowledge=69a17941 parameters=bc24611b inputs=a8a35c8e outputs=44c43e47 effects=5bc72245 usage_notes=5a305c10 problem_ids=698256ce ideal_ids=b223ef3b metric_ids=2206bf5e implementations=e1c6a127 interface_name=b868386f selected=8fded08c authoritative_metric_id=2206bf5e milestones_sentence=2d51f0d9 -->

> Chosen now: [ESOI Queue](#carry-an-ask-to-a-person-and-the-answer-backesoi_queue) (it is the one selected and the metric determines it best, 26 of 26 cases).

**Name:** Carry an ask to a person and the answer back

**Approach:** Fetch what a person should decide next from its source, give it as a neutral ask whose buttons carry only a choice id, and apply the pressed button once from the source's own record, never from the button or the request text.

**Purpose:** Put the next decision a person owes in front of them as an ask and carry their answer back to the source of the decision, once.

**Description:** Takes the open decisions of one person from a source (ESOI's queue of acts, through its command), gives each as a neutral ask (an id, a kind, the words and one button per choice, with a later button where the source has one and always a different-topic button), and applies the pressed button: the open decision is read again from the source, the choice is found by id, the command is rebuilt from the source's record under an allowlist, run once for the authenticated person, and remembered in an answers store so a repeat runs nothing. A decision that is answered in words (a screen of what was understood, a question still open, a line handed over, what follows from a failure) is given as plain text in one fixed layout and as data with the exact field of each thing shown, has no button that applies anything, and is never put to a person when an AI or an automation holds it; the person's reply, in any words, is read by the caller's model into answers, keeps and cuts, which code holds to their words before the source checks and writes them: a quote has to stand in what they said, what is only worked out has no certainty, an answer to nothing open is dropped, keep and cut need their words, two sayings that differ are returned with both and nothing is written, and an unusable model reply is asked for once more. It also says what a reply is about: an explicit button, then an explicit focus, then a classification of free text by the caller's model call, else one question with two buttons. Where it runs, the command, the folder, the time limit, the runner, the store and the classifier are parameters; it reads no environment and makes no model call.

**Out of scope:** Ordering the asks (Prioritization does that), deciding whether anyone is asked at all (Judgment Calls does that), taking in what a person asks of the system (Request Intake does that), drawing the ask in a terminal or a frontend (AI Session Experience does that), changing the system's own specifications from feedback (ESOI Application does that) and mapping an ask to a consumer's own request or notification type (the consumer does that).

**Measures of success:** On written conversations with a stand-in source, every ask has its buttons, every button is applied once and as recorded, every unsafe, stale or not-yours answer is refused in plain words, and a reply is matched in the stated order (cases and scorer in evaluation/asks_and_answers).

**Milestones:**
- conversations-end-as-written [metric=metric-asks-and-answers@tier-2]
  - **Sentence:** Written conversations with a stand-in source end as expected: asks have their buttons, a button applies once and as recorded, unsafe or stale answers are refused and replies are matched in order (metric-asks-and-answers).

**Knowledge:** Adopted 2026-12-20 from the consumer that first built it (Quest AI Runner's esoi_next adapter, commit e2860a45), on the ruling that what is generic about carrying an ESOI act to a person lives in the hub and only the consumer's own request type, its authenticated user and its environment stay with the consumer.

**Parameters:**
- command (how to start ESOI, default python3 -m esoi)
- pythonpath (an ESOI checkout's import path when it is not installed)
- folder (the project holding esoi.toml)
- timeout (seconds a call may take)
- runner (how one program is run, default a subprocess)
- answers (an AnswersStore, else a file at answers_path, else memory)
- classifier (the caller's model call that matches free text to a candidate)

**Inputs:**
- person (the authenticated person's key, never taken from request text)
- focus (optionally, the intent the person wants to work on)
- ask_id and choice_id (the button pressed)
- text (a free-text reply)
- words (what the person said, in any length)
- ask (the caller's model call, prompt to text)
- intent and new (which intent the words are about, or that they begin another)

**Outputs:**
- asks (each with id, kind, text and buttons of choice_id and label)
- answer result (ok, status applied, refused, focus or different-topic, a plain message, and repeat when it was already answered)
- reply result (ok, status written, contradiction, not_understood or refused, what was written and dropped, the next asks, and lines handed to an AI or an automation)
- route (button, focus, classified-choice, classified-focus, or one question with two buttons)

**Effects:** runs the allowlisted esoi command once with --apply for an answer, and writes the answers store For a reply in words, writes the answers through `esoi answer --apply`, all of them or none.

**Usage notes:** `hubofhubs.run(AskCarrying)` returns the arm; construct `EsoiQueue(command=..., pythonpath=..., folder=..., answers_path=..., classifier=...)` from `hubofhubs.api` when a deployment sets them, call `offer(person)` for the asks, `answer(person, ask_id, choice_id)` for a button and `route(text, ...)` for a reply; for an ask that takes words, `reply_in_words(person, words, model_call, intent=ask['intent'])`, with `new=True` when the words begin another intent. Where the host product has its own access rule, construct with `may_decide=True` for a person it lets decide. The consumer maps an ask to its own request type and passes its authenticated person key. Justification against siblings: Prioritization orders asks and holds the rest back, Judgment Calls decides whether to ask, Request Intake takes in what people ask the system, Frontend Interface and Terminal Experience draw a live session, and ESOI Application writes a proposed change to specifications; none takes the next decision from the source, shows it as buttons and applies the pressed one once.

**Problem ids:**
- [hprob-decisions-wait-where-the-person-is-not](#hprob-decisions-wait-where-the-person-is-not) (Decisions wait where the person is not)

**Ideal ids:**
- [hideal-a-decision-reaches-the-person-and-is-applied-once](#hideal-a-decision-reaches-the-person-and-is-applied-once) (A decision reaches the person and is applied once)

**Metric ids:**
- [metric-asks-and-answers](#metric-for-carry-an-ask-to-a-person-and-the-answer-back)

**Implementations:**
- [esoi_queue](#carry-an-ask-to-a-person-and-the-answer-backesoi_queue) (ESOI Queue)
- [as_text](#carry-an-ask-to-a-person-and-the-answer-backas_text) (As Text)

**Interface name:** AskCarrying

**Selected:** [esoi_queue](#carry-an-ask-to-a-person-and-the-answer-backesoi_queue) (ESOI Queue)

**Authoritative metric id:** [metric-asks-and-answers](#metric-for-carry-an-ask-to-a-person-and-the-answer-back)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Tags:** text` to fill one): Tags, Application question.

## Implementations

### carry-an-ask-to-a-person-and-the-answer-back:esoi_queue

<!-- esoi-base: name=a4e8b541 description=bf5e3d7a advantages=f2035792 disadvantages=402760ec artifacts=4f8a3687 solution_id=0d591a2e uses_solution_ids=81101c0a -->

**Name:** ESOI Queue

**Description:** Runs esoi to fetch the open acts of one person (after checking the pinned JSON contract), gives each as a neutral ask with one button per choice, and applies a pressed button once: it re-reads esoi pending, finds the choice by id, rebuilds the command from that record under an allowlist (esoi only, one plain command, no placeholder, the caller's person key, --apply once), runs it, and keeps the result in an answers store so a repeat runs nothing. An act answered in words is laid out in the approved columns and given as data, one ask for each line that is ready. Open words about what is not yet held are read by two small questions (what is there, copied; then the form of each line), and code decides stated or worked out from whether the answer is in their words, how sure from their own words, and keeps a reason only where their words give one. A plain yes is read by code. Any other reply is read by one question and checked by code, with a second reading that looks only for a settled answer now said differently; then `esoi answer INTENT --from FILE --by ai --apply` writes it. What is AI's is done before anything more is asked: the other options and the comparison, a choice handed to it within its limits (outside them the owner is asked), and the solution a chosen idea applies. A choice between options is answered in words, a bare number read by code. A line for AI runs at once only when it was asked for now. Routes a reply in the order button, focus, classified free text, else one question with two buttons.

**Advantages:** A button carries no command, so nothing a message says is run; the same ask works in every surface; a repeat is harmless; no environment read and no model call of its own.

**Disadvantages:** Tied to ESOI's act contract (a change to it raises the pinned version), and the free-text match is only as good as the classifier the caller gives. A reply in words costs the caller up to two model calls (more when something settled is held), and about fifty small ones when several things to do have to be compared, and what a small model reads wrongly shows as a draft the person has to correct.

**Artifacts:**
- [hubofhubs/consciousness/asks_and_answers/esoi_queue.py](esoi_queue.py)
- [hubofhubs/consciousness/asks_and_answers/acts.py](acts.py)
- [hubofhubs/consciousness/asks_and_answers/answers.py](answers.py)
- [hubofhubs/consciousness/asks_and_answers/screens.py](screens.py)
- [hubofhubs/consciousness/asks_and_answers/take_reply.py](take_reply.py)
- [hubofhubs/consciousness/asks_and_answers/open_words.py](open_words.py)
- [hubofhubs/consciousness/asks_and_answers/quoting.py](quoting.py)
- [hubofhubs/consciousness/asks_and_answers/held.py](held.py)
- [hubofhubs/consciousness/asks_and_answers/reply_checks.py](reply_checks.py)
- [hubofhubs/consciousness/asks_and_answers/screen_reply.py](screen_reply.py)
- [hubofhubs/consciousness/asks_and_answers/doable.py](doable.py)
- [hubofhubs/consciousness/asks_and_answers/ai_work.py](ai_work.py)
- [hubofhubs/consciousness/asks_and_answers/choice_reply.py](choice_reply.py)

**Solution id:** [carry-an-ask-to-a-person-and-the-answer-back](#carry-an-ask-to-a-person-and-the-answer-back) (Carry an ask to a person and the answer back)

**Uses solution ids:**
- [read-how-sure-a-person-is-from-their-words](../../intelligence/critical_thinking/esoi_application/SPECS.md#read-how-sure-a-person-is-from-their-words) (Read how sure a person is from their words)
- [find-relevant-solutions](../../intelligence/subconscious/relevant_solutions/SPECS.md#find-relevant-solutions) (Find relevant solutions)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent, Baseline.

## Baselines

### carry-an-ask-to-a-person-and-the-answer-back:as_text

<!-- esoi-base: name=7740f23b description=733931de advantages=06170d8a disadvantages=1384c770 artifacts=c59bf1f0 solution_id=0d591a2e baseline=5b14fec2 -->

**Name:** As Text

**Description:** Reads the next question from the same source but offers its words only, with a different-topic button, applies nothing, and reads a reply only as text.

**Advantages:** Free and cannot run a wrong command.

**Disadvantages:** Every decision is typed out and applied by hand, so none is carried back: the bound the button-and-record arm has to beat.

**Artifacts:**
- [hubofhubs/consciousness/asks_and_answers/as_text.py](as_text.py)

**Solution id:** [carry-an-ask-to-a-person-and-the-answer-back](#carry-an-ask-to-a-person-and-the-answer-back) (Carry an ask to a person and the answer back)

**Baseline:** 2026-12-20: A comparison that does not carry out the approach of its solution, kept to measure against.

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

## Metrics

### Metric for Carry an ask to a person and the answer back

<!-- esoi-base: purpose=1cfd919a limitations=13fd8892 cascading_conditionals=d0d53fab formula=1f00d1f7 cascading_conditionals_when=ad1bda31 solution_ids=0d591a2e measuring_solution_ids=3fbb6d3b ideal_ids=b223ef3b command=9a59dc75 parent_metric_ids=d1dab7d3 -->

**Metric id:** metric-asks-and-answers · **Measures:** [carry-an-ask-to-a-person-and-the-answer-back](#carry-an-ask-to-a-person-and-the-answer-back)

**Formula:** [(measurement-harness, 0.3333), (scripted-check, 0.3333), (resource-metering, 0.3333)]

> **Measured by:**
>
> - **measurement-harness** ([measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness))
> - **scripted-check** ([scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check))
> - **resource-metering** ([resource-metering](../../self/integrity/measuring_methods/SPECS.md#resource-metering))

**Purpose:** Twenty-six written conversations (evaluation/asks_and_answers/build_cases.py) with a stand-in source: eight of what a person is shown (the ask with its buttons, nothing open, a kind not carried, a bad person key, a broken contract, an act without an id, text that is not JSON, a failing source), eleven of what a button does (applied once and a repeat runs nothing, a stale ask, an unknown choice, a different topic, four commands that are not one plain allowed command, an owner-only choice, the caller's person key, a focus) and seven of what a reply is about (button first, focus second, classified, a classified focus, three kinds of unsure). One number: the share of cases whose whole result equals the written one. Cannot see: the source is a stand-in written to the contract, so a real esoi that differs is caught by the pinned contract and by the consumer's own smoke run, and how well a real model matches free text is the consumer's classifier's measure.

**Limitations:** Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:**
- free [sample=full | real=no | gate=competitive | tier=2]
  - **When:** the arm and its rival were recorded on the same cases

**Solution ids:**
- [carry-an-ask-to-a-person-and-the-answer-back](#carry-an-ask-to-a-person-and-the-answer-back) (Carry an ask to a person and the answer back)

**Measuring solution ids:**
- [measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)
- [resource-metering](../../self/integrity/measuring_methods/SPECS.md#resource-metering)

**Ideal ids:**
- [hideal-a-decision-reaches-the-person-and-is-applied-once](#hideal-a-decision-reaches-the-person-and-is-applied-once) (A decision reaches the person and is applied once)

**Command:** esoi run asks_and_answers --impl esoi_queue; esoi run asks_and_answers --impl as_text

**Parent metric ids:**
- [metric-the-consciousness](../../SPECS.md#metric-for-align-with-the-people-served)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters.
