# Carry an ask to a person and the answer back

**Purpose:** Put the next decision a person owes in front of them as an ask and carry their answer back to the source of the decision, once.

Breadcrumb: [Top](../../../esoi/README.md) > [Consciousness](../README.md) > Carry an ask to a person and the answer back

Part of [Consciousness](../README.md)

## [Carry an ask to a person and the answer back](README.md) ([`carry-an-ask-to-a-person-and-the-answer-back`](SPECS.md#carry-an-ask-to-a-person-and-the-answer-back))

**Approach:** Fetch what a person should decide next from its source, give it as a neutral ask whose buttons carry only a choice id, and apply the pressed button once from the source's own record, never from the button or the request text.

**Out of scope:** Ordering the asks (Prioritization does that), deciding whether anyone is asked at all (Judgment Calls does that), taking in what a person asks of the system (Request Intake does that), drawing the ask in a terminal or a frontend (AI Session Experience does that), changing the system's own specifications from feedback (ESOI Application does that) and mapping an ask to a consumer's own request or notification type (the consumer does that).

- **Problems:**
  - **[Decisions wait where the person is not](SPECS.md#hprob-decisions-wait-where-the-person-is-not):** What an AI system needs a person to decide next sits in a queue the person never opens, or is shown as text they must answer in words that someone then turns into a command, so the decision waits, is misread, or is applied differently from what the person meant.
- **Ideals:**
  - **[A decision reaches the person and is applied once](SPECS.md#hideal-a-decision-reaches-the-person-and-is-applied-once):** What a person should decide next reaches them as a plain ask with one button per choice, and the button they press changes the source of the decision exactly once, as that source recorded the choice.
- **Uses:** [Read how sure a person is from their words](../../intelligence/critical_thinking/esoi_application/README.md), [Find relevant solutions](../../intelligence/subconscious/relevant_solutions/README.md)
- **Used by:** [Align with the people served](../../README.md)
- **Entry call:** `hubofhubs.run("carry-an-ask-to-a-person-and-the-answer-back", {'person': 'person-1'})`
- **Selected implementation:** **[ESOI Queue](SPECS.md#carry-an-ask-to-a-person-and-the-answer-backesoi_queue):** Runs esoi to fetch the open acts of one person (after checking the pinned JSON contract), gives each as a neutral ask with one button per choice, and applies a pressed button once: it re-reads esoi pending, finds the choice by id, rebuilds the command from that record under an allowlist (esoi only, one plain command, no placeholder, the caller's person key, --apply once), runs it, and keeps the result in an answers store so a repeat runs nothing. An act answered in words is laid out in the approved columns and given as data, one ask for each line that is ready. Open words about what is not yet held are read by two small questions (what is there, copied; then the form of each line), and code decides stated or worked out from whether the answer is in their words, how sure from their own words, and keeps a reason only where their words give one. A plain yes is read by code. Any other reply is read by one question and checked by code, with a second reading that looks only for a settled answer now said differently; then `esoi answer INTENT --from FILE --by ai --apply` writes it. What is AI's is done before anything more is asked: the other options and the comparison, a choice handed to it within its limits (outside them the owner is asked), and the solution a chosen idea applies. A choice between options is answered in words, a bare number read by code. A line for AI runs at once only when it was asked for now. Routes a reply in the order button, focus, classified free text, else one question with two buttons.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-carry-an-ask-to-a-person-and-the-answer-back):** Twenty-six written conversations (evaluation/asks_and_answers/build_cases.py) with a stand-in source: eight of what a person is shown (the ask with its buttons, nothing open, a kind not carried, a bad person key, a broken contract, an act without an id, text that is not JSON, a failing source), eleven of what a button does (applied once and a repeat runs nothing, a stale ask, an unknown choice, a different topic, four commands that are not one plain allowed command, an owner-only choice, the caller's person key, a focus) and seven of what a reply is about (button first, focus second, classified, a classified focus, three kinds of unsure). One number: the share of cases whose whole result equals the written one. Cannot see: the source is a stand-in written to the contract, so a real esoi that differs is caught by the pinned contract and by the consumer's own smoke run, and how well a real model matches free text is the consumer's classifier's measure.
  - **Formula:** [(measurement-harness, 0.3333), (scripted-check, 0.3333), (resource-metering, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[resource-metering](../../self/integrity/measuring_methods/SPECS.md#resource-metering)**
- Implemented by: [`hubofhubs/consciousness/asks_and_answers/__init__.py`](__init__.py), [`hubofhubs/consciousness/asks_and_answers/acts.py`](acts.py), [`hubofhubs/consciousness/asks_and_answers/ai_work.py`](ai_work.py), [`hubofhubs/consciousness/asks_and_answers/answers.py`](answers.py), [`hubofhubs/consciousness/asks_and_answers/as_text.py`](as_text.py), [`hubofhubs/consciousness/asks_and_answers/choice_reply.py`](choice_reply.py), [`hubofhubs/consciousness/asks_and_answers/doable.py`](doable.py), [`hubofhubs/consciousness/asks_and_answers/esoi_queue.py`](esoi_queue.py) and 262 more

### Top implementations of Carry an ask to a person and the answer back

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | ESOI Queue (`esoi_queue`) | score 1.00 (26 of 26 cases) | free | selected |
| 2 | As Text (`as_text`) | score 0.68 (14 of 26 cases) | free |  |

How sure: the lead of `esoi_queue` is large enough to expect it on other cases like these.

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-carry-an-ask-to-a-person-and-the-answer-back)**. Twenty-six written conversations (evaluation/asks_and_answers/build_cases.py) with a stand-in source: eight of what a person is shown (the ask with its buttons, nothing open, a kind not carried, a bad person key, a broken contract, an act without an id, text that is not JSON, a failing source), eleven of what a button does (applied once and a repeat runs nothing, a stale ask, an unknown choice, a different topic, four commands that are not one plain allowed command, an owner-only choice, the caller's person key, a focus) and seven of what a reply is about (button first, focus second, classified, a classified focus, three kinds of unsure).
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[ESOI Queue](SPECS.md#carry-an-ask-to-a-person-and-the-answer-backesoi_queue)** | `carry-an-ask-to-a-person-and-the-answer-back:esoi_queue` | Runs esoi to fetch the open acts of one person (after checking the pinned JSON contract), gives each as a neutral ask with one button per choice, and applies a pressed button once: it re-reads esoi pending, finds the choice by id, rebuilds the command from that record under an allowlist (esoi only, one plain command, no placeholder, the caller's person key, --apply once), runs it, and keeps the result in an answers store so a repeat runs nothing. An act answered in words is laid out in the approved columns and given as data, one ask for each line that is ready. Open words about what is not yet held are read by two small questions (what is there, copied; then the form of each line), and code decides stated or worked out from whether the answer is in their words, how sure from their own words, and keeps a reason only where their words give one. A plain yes is read by code. Any other reply is read by one question and checked by code, with a second reading that looks only for a settled answer now said differently; then `esoi answer INTENT --from FILE --by ai --apply` writes it. What is AI's is done before anything more is asked: the other options and the comparison, a choice handed to it within its limits (outside them the owner is asked), and the solution a chosen idea applies. A choice between options is answered in words, a bare number read by code. A line for AI runs at once only when it was asked for now. Routes a reply in the order button, focus, classified free text, else one question with two buttons. | [`esoi_queue.py`](esoi_queue.py) | selected | [Read how sure a person is from their words](../../intelligence/critical_thinking/esoi_application/README.md), [Find relevant solutions](../../intelligence/subconscious/relevant_solutions/README.md) |
| **[As Text](SPECS.md#carry-an-ask-to-a-person-and-the-answer-backas_text)** | `carry-an-ask-to-a-person-and-the-answer-back:as_text` | Reads the next question from the same source but offers its words only, with a different-topic button, applies nothing, and reads a reply only as text. | [`as_text.py`](as_text.py) |  | none |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-carry-an-ask-to-a-person-and-the-answer-back):** Twenty-six written conversations (evaluation/asks_and_answers/build_cases.py) with a stand-in source: eight of what a person is shown (the ask with its buttons, nothing open, a kind not carried, a bad person key, a broken contract, an act without an id, text that is not JSON, a failing source), eleven of what a button does (applied once and a repeat runs nothing, a stale ask, an unknown choice, a different topic, four commands that are not one plain allowed command, an owner-only choice, the caller's person key, a focus) and seven of what a reply is about (button first, focus second, classified, a classified focus, three kinds of unsure). One number: the share of cases whose whole result equals the written one. Cannot see: the source is a stand-in written to the contract, so a real esoi that differs is caught by the pinned contract and by the consumer's own smoke run, and how well a real model matches free text is the consumer's classifier's measure. (leader `esoi_queue`, 26 of 26 cases)

## Problems

- **[Decisions wait where the person is not](SPECS.md#hprob-decisions-wait-where-the-person-is-not):** What an AI system needs a person to decide next sits in a queue the person never opens, or is shown as text they must answer in words that someone then turns into a command, so the decision waits, is misread, or is applied differently from what the person meant.

## Ideals

- **[A decision reaches the person and is applied once](SPECS.md#hideal-a-decision-reaches-the-person-and-is-applied-once):** What a person should decide next reaches them as a plain ask with one button per choice, and the button they press changes the source of the decision exactly once, as that source recorded the choice.

## Where to go next

- Up: [hubofhubs](../../README.md)
- Intent: [Consciousness](../README.md)
- Repository: [top README](../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
