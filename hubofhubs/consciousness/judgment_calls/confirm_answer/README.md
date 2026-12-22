# Confirm or proceed on an AI answer

**Purpose:** Let work go on with the answers an AI can give in a person's place, and put in front of that person the few whose mistakes they would pay for.

Breadcrumb: [Top](../../../../esoi/README.md) > [Consciousness](../../README.md) > [Decide when to ask a person](../README.md) > Confirm or proceed on an AI answer

Part of [Decide when to ask a person](../README.md)

## [Confirm or proceed on an AI answer](README.md) ([`confirm-or-proceed-on-an-ai-answer`](SPECS.md#confirm-or-proceed-on-an-ai-answer))

**Approach:** Weigh the chance that an AI's answer is wrong against what being wrong would cost through each step that uses it, and stop a person only where that is more than the cost of asking.

**Application question:** What would a wrong answer do through each step that uses it: nothing, a rerun, something you notice, something lasting, or something nobody can undo?

**Out of scope:** Whether a risky step itself is allowed, however sure its values are; how many confirmations a person gets and in what order; and an answer nobody has yet.

- **Problems:**
  - **[Asking by one fixed rule](../../SPECS.md#hprob-ai-asks-on-one-fixed-rule):** Most AI assistants decide when to ask by one fixed rule, so one person is interrupted for steps they would have allowed and another is surprised by steps they would have wanted to approve.
- **Ideals:**
  - **[Asked only when wanted](../../SPECS.md#hideal-asked-only-when-the-person-would-want-it):** An AI representative asks a person when that person would want to be asked, and otherwise proceeds or declines.
- **Used by:** [Limit confirmations along a path](../path_confirmations/README.md), [Align with the people served](../../../README.md)
- **Entry call:** `hubofhubs.run("confirm-or-proceed-on-an-ai-answer", ...)`
- **Selected implementation:** **[Expected Loss Against One Interruption](SPECS.md#confirm-or-proceed-on-an-ai-answerexpected_loss):** Corrects the stated certainty with the measured table, multiplies the chance of being wrong by the harm of each step that uses the answer, and holds the steps where that is more than one interruption, plus every step that cannot be undone. What is worth a line is listed for later; the rest goes on.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-confirm-or-proceed-on-an-ai-answer):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.3333), (labelled-answer-check, 0.3333), (resource-metering, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[labelled-answer-check](../../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)**
    - **[resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)**
- Implemented by: [`docs/reference/work-trace-event.schema.json`](../../../../docs/reference/work-trace-event.schema.json), [`hubofhubs/consciousness/__init__.py`](../../__init__.py), [`hubofhubs/consciousness/ai_session_experience/__init__.py`](../../ai_session_experience/__init__.py), [`hubofhubs/consciousness/ai_session_experience/acp_agent/__init__.py`](../../ai_session_experience/acp_agent/__init__.py), [`hubofhubs/consciousness/ai_session_experience/acp_agent/__main__.py`](../../ai_session_experience/acp_agent/__main__.py), [`hubofhubs/consciousness/ai_session_experience/acp_agent/mapping.py`](../../ai_session_experience/acp_agent/mapping.py), [`hubofhubs/consciousness/ai_session_experience/acp_agent/server.py`](../../ai_session_experience/acp_agent/server.py), [`hubofhubs/consciousness/ai_session_experience/acp_agent/tests/test_acp_agent.py`](../../ai_session_experience/acp_agent/tests/test_acp_agent.py) and 218 more

### Top implementations of Confirm or proceed on an AI answer

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Expected Loss Against One Interruption (`expected_loss`) | score 0.99 (480 of 480 cases) | free | selected |
| 2 | Ask About Every Answer (`ask_every_answer`) | score 0.99 (480 of 480 cases) | free |  |
| 3 | One Certainty Line (`certainty_line`) | score 0.98 (472 of 480 cases) | free |  |

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-confirm-or-proceed-on-an-ai-answer)**. Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Expected Loss Against One Interruption](SPECS.md#confirm-or-proceed-on-an-ai-answerexpected_loss)** | `confirm-or-proceed-on-an-ai-answer:expected_loss` | Corrects the stated certainty with the measured table, multiplies the chance of being wrong by the harm of each step that uses the answer, and holds the steps where that is more than one interruption, plus every step that cannot be undone. What is worth a line is listed for later; the rest goes on. | [`judging.py`](judging.py) | selected | none |
| **[One Certainty Line](SPECS.md#confirm-or-proceed-on-an-ai-answercertainty_line)** | `confirm-or-proceed-on-an-ai-answer:certainty_line` | Asks whenever the stated certainty is under Leaning, whatever the answer is used for. | [`judging.py`](judging.py) |  | none |
| **[Ask About Every Answer](SPECS.md#confirm-or-proceed-on-an-ai-answerask_every_answer)** | `confirm-or-proceed-on-an-ai-answer:ask_every_answer` | Has the person confirm every answer before anything uses it. | [`judging.py`](judging.py) |  | none |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-confirm-or-proceed-on-an-ai-answer):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use. (leader `expected_loss`, 480 of 480 cases)

## Where to go next

- Up: [hubofhubs/consciousness/judgment_calls](../README.md)
- Intent: [Consciousness](../../README.md)
- Repository: [top README](../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
