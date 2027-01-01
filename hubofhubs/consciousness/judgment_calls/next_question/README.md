# Ask the question that matters most

**Purpose:** Give a person clarity through the one question that moves what they care about, without making them regret being asked.

Breadcrumb: [Top](../../../../esoi/README.md) > [Consciousness](../../README.md) > [Decide when to ask a person](../README.md) > Ask the question that matters most

Part of [Decide when to ask a person](../README.md)

## [Ask the question that matters most](README.md) ([`ask-the-question-that-matters-most`](SPECS.md#ask-the-question-that-matters-most))

**Approach:** Weigh what an answer would settle against what asking costs this person, and put one question in front of them only when something is left.

**Out of scope:** Questions a piece of work is stopped on, approvals, and carrying the question to the person.

**Normally carried out by:** judgment calls (automation)

- **Problems:**
  - **[The question that matters goes unasked](../../SPECS.md#hprob-the-question-that-matters-is-not-asked):** A person carries open questions about what they want and how they will do it, and most AI assistants leave them unraised, ask them all at once in a form, or ask whichever came first, so the one answer that would settle the most stays missing.
- **Ideals:**
  - **[One question worth answering](../../SPECS.md#hideal-one-question-worth-answering):** A question is a gift only when answering it leaves the person clearer than before and costs them less than it gives.
  - **[Asked only when wanted](../../SPECS.md#hideal-asked-only-when-the-person-would-want-it):** An AI representative asks a person when that person would want to be asked, and otherwise proceeds or declines.
- **Used by:** [Align with the people served](../../../README.md)
- **Entry call:** `hubofhubs.run("ask-the-question-that-matters-most", ...)`
- **Selected implementation:** **[Worth Less the Interruption](SPECS.md#ask-the-question-that-matters-mostworth_less_the_interruption):** One formula of written assumptions: the doubt an answer removes times what waits on it, the person's own order and a milestone, times how likely this person answers that kind of question, less the minutes and the chance of an unwanted interruption; at most one a day and two passed over a week.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-ask-the-question-that-matters-most):** Forty drawn people each live thirty days with nine to twenty-four open questions (evaluation/next_question). What each answer is really worth is drawn around its fields and hidden from the arm. A question passed over costs half a plain open question, a minute of answering a twentieth. One number: worth less cost over the best possible asking for the same person. A person who passed over as many questions in seven days as their patience allows turns the questions off, and the case fails.
  - **Formula:** [(measurement-harness, 0.3333), (labelled-answer-check, 0.3333), (resource-metering, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[labelled-answer-check](../../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)**
    - **[resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)**
- Implemented by: [`hubofhubs/consciousness/judgment_calls/next_question/__init__.py`](__init__.py), [`hubofhubs/consciousness/judgment_calls/next_question/choosing.py`](choosing.py), [`hubofhubs/consciousness/judgment_calls/next_question/interface.py`](interface.py), [`hubofhubs/consciousness/judgment_calls/next_question/tests/test_next_question.py`](tests/test_next_question.py), [`docs/reference/work-trace-event.schema.json`](../../../../docs/reference/work-trace-event.schema.json), [`hubofhubs/consciousness/__init__.py`](../../__init__.py), [`hubofhubs/consciousness/ai_session_experience/__init__.py`](../../ai_session_experience/__init__.py), [`hubofhubs/consciousness/ai_session_experience/acp_agent/__init__.py`](../../ai_session_experience/acp_agent/__init__.py) and 262 more

### Top implementations of Ask the question that matters most

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Worth Less the Interruption (`worth_less_the_interruption`) | score 0.65 (40 of 40 cases) | free | selected |
| 2 | The Most Important, Always (`most_important_always`) | score 0.52 (9 of 40 cases) | free |  |
| 3 | First Come, First Asked (`oldest_first`) | score 0.47 (8 of 40 cases) | free |  |

How sure: the lead of `worth_less_the_interruption` is large enough to expect it on other cases like these.

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-ask-the-question-that-matters-most)**. Forty drawn people each live thirty days with nine to twenty-four open questions (evaluation/next_question).
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Worth Less the Interruption](SPECS.md#ask-the-question-that-matters-mostworth_less_the_interruption)** | `ask-the-question-that-matters-most:worth_less_the_interruption` | One formula of written assumptions: the doubt an answer removes times what waits on it, the person's own order and a milestone, times how likely this person answers that kind of question, less the minutes and the chance of an unwanted interruption; at most one a day and two passed over a week. | [`choosing.py`](choosing.py) | selected | none |
| **[The Most Important, Always](SPECS.md#ask-the-question-that-matters-mostmost_important_always)** | `ask-the-question-that-matters-most:most_important_always` | The question whose answer would settle most, every day, whatever the person did with it before. | [`choosing.py`](choosing.py) |  | none |
| **[First Come, First Asked](SPECS.md#ask-the-question-that-matters-mostoldest_first)** | `ask-the-question-that-matters-most:oldest_first` | The questions in the order they came. | [`choosing.py`](choosing.py) |  | none |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-ask-the-question-that-matters-most):** Forty drawn people each live thirty days with nine to twenty-four open questions (evaluation/next_question). What each answer is really worth is drawn around its fields and hidden from the arm. A question passed over costs half a plain open question, a minute of answering a twentieth. One number: worth less cost over the best possible asking for the same person. A person who passed over as many questions in seven days as their patience allows turns the questions off, and the case fails. (leader `worth_less_the_interruption`, 40 of 40 cases)

## Where to go next

- Up: [hubofhubs/consciousness/judgment_calls](../README.md)
- Intent: [Consciousness](../../README.md)
- Repository: [top README](../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
