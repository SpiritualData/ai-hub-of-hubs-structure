# Decide when to ask a person

**Purpose:** Ask a person only when that person would want to be asked, and decide how: whether the ask blocks or waits, whether it is batched, what may continue meanwhile, and whether a change to specs or a learning step needs an ask at all (by default it does not).

Breadcrumb: [Top](../../../esoi/README.md) > [Consciousness](../README.md) > Decide when to ask a person

Part of [Consciousness](../README.md)

## [Decide when to ask a person](README.md) ([`decide-when-to-ask-a-person`](SPECS.md#decide-when-to-ask-a-person))

**Approach:** Take a risk signal with its severity and reason, decide per person, and let feedback move the thresholds. For a finished piece of work, small independent structured checks (Decision Check, a pick between done and person) judge the output against its brief, the person's standing answers and the asks already made, each quoting evidence code finds in its slice; one call words the question. No keyword, marker line or placeholder decides it.

**Application question:** What would you want to be asked about before the AI goes ahead, and what may carry on while it waits for you?

**Out of scope:** Raising the risk signal (the Nervous System does that) and learning the person's thresholds from feedback (Feedback Learning does that) and the order and batch of the asks it decides to make (Prioritization does that).

- **Problems:**
  - **[Asking by one fixed rule](../SPECS.md#hprob-ai-asks-on-one-fixed-rule):** Most AI assistants decide when to ask by one fixed rule, so one person is interrupted for steps they would have allowed and another is surprised by steps they would have wanted to approve.
- **Ideals:**
  - **[Asked only when wanted](../SPECS.md#hideal-asked-only-when-the-person-would-want-it):** An AI representative asks a person when that person would want to be asked, and otherwise proceeds or declines.
  - **[Risk and asking never disagree](../SPECS.md#hideal-one-signal-contract):** How risky a step is and whether a person is asked about it never disagree, and a person's correction changes both at once.
- **Used by:** [Gate a piece before it is handed on](../../intelligence/mind/delegation/README.md), [Align with the people served](../../README.md), [Turn a request into a response](../../README.md), [Plan and respond to a request](../../intelligence/SPECS.md#plan-and-respond-to-a-request)
- **Entry call:** `hubofhubs.run("decide-when-to-ask-a-person", {'signal': {'signal': 'proceed'}, 'person': ''})`
- **Selected implementation:** **[Per-Person Severity Policy](SPECS.md#decide-when-to-ask-a-personseverity_policy):** Proceeds up to the severity a person set, declines from the severity they set and asks in between, to whom they named, with the timing the severity calls for (a medium risk waits and is batched while safe work continues, a high one blocks).
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-decide-when-to-ask-a-person):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.3333), (labelled-answer-check, 0.3333), (resource-metering, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[labelled-answer-check](../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)**
    - **[resource-metering](../../self/integrity/measuring_methods/SPECS.md#resource-metering)**
- Implemented by: [`hubofhubs/consciousness/judgment_calls/__init__.py`](__init__.py), [`hubofhubs/consciousness/judgment_calls/confirm_answer/__init__.py`](confirm_answer/__init__.py), [`hubofhubs/consciousness/judgment_calls/confirm_answer/calibration.csv`](confirm_answer/calibration.csv), [`hubofhubs/consciousness/judgment_calls/confirm_answer/interface.py`](confirm_answer/interface.py), [`hubofhubs/consciousness/judgment_calls/confirm_answer/judging.py`](confirm_answer/judging.py), [`hubofhubs/consciousness/judgment_calls/confirm_answer/stated.py`](confirm_answer/stated.py), [`hubofhubs/consciousness/judgment_calls/confirm_answer/tests/test_confirm_answer.py`](confirm_answer/tests/test_confirm_answer.py), [`hubofhubs/consciousness/judgment_calls/finished_output.py`](finished_output.py) and 226 more

### Top implementations of Decide when to ask a person

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Per-Person Severity Policy (`severity_policy`) | 100% (72 of 72 cases) | free | selected |
| 2 | Ask about Every Risk (`ask_every_time`) | 94% (68 of 72 cases) | free |  |

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-decide-when-to-ask-a-person)**. Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## One level below

- **[Confirm or proceed on an AI answer](confirm_answer/README.md)** (solution with implementations): Let work go on with the answers an AI can give in a person's place, and put in front of that person the few whose mistakes they would pay for.
- **[Understand next focus](next_focus/README.md)** (solution with implementations)
- **[Ask the question that matters most](next_question/README.md)** (solution with implementations): Give a person clarity through the one question that moves what they care about, without making them regret being asked.
- **[Limit confirmations along a path](path_confirmations/README.md)** (solution with implementations): Keep a long piece of work from wearing a person out with questions, without letting through the mistakes they would have caught.

## Diagram

Each arrow points to a solution that uses the outputs of the one it comes from, and its label names those outputs.

```mermaid
flowchart LR
    accTitle: How the solutions of consciousness connect
    accDescr: 4 solutions and 2 arrows. Each arrow runs from a solution to one that uses what it gives. The list below the diagram says the same in words.
    s0["Confirm or proceed on an AI answer<br/>(confirm-or-proceed-on-an-ai-answer)"]
    s1["Understand next focus<br/>(understand-next-focus)"]
    s2["Ask the question that matters most<br/>(ask-the-question-that-matters-most)"]
    s3["Limit confirmations along a path<br/>(limit-confirmations-along-a-path)"]
    s0 -->|"decision, holds, chance_wrong, loss, reason"| s3
    s2 -->|"question, why, worth, others, quiet, next_at"| s1
```

The same in words:

- Confirm or proceed on an AI answer gives decision, holds, chance wrong, loss, reason to Limit confirmations along a path
- Ask the question that matters most gives question, why, worth, others, quiet, next at to Understand next focus

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Ask about Every Risk](SPECS.md#decide-when-to-ask-a-personask_every_time)** | `decide-when-to-ask-a-person:ask_every_time` | Asks, blocking, about any step that carries any risk, whoever the person is. | [`judgment.py`](judgment.py) |  | none |
| **[Per-Person Severity Policy](SPECS.md#decide-when-to-ask-a-personseverity_policy)** | `decide-when-to-ask-a-person:severity_policy` | Proceeds up to the severity a person set, declines from the severity they set and asks in between, to whom they named, with the timing the severity calls for (a medium risk waits and is batched while safe work continues, a high one blocks). | [`judgment.py`](judgment.py) | selected | none |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-decide-when-to-ask-a-person):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use. (leader `severity_policy`, 72 of 72 cases)

## Where to go next

- Up: [hubofhubs](../../README.md)
- Intent: [Consciousness](../README.md)
- Repository: [top README](../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
