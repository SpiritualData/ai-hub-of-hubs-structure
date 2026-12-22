# Limit confirmations along a path

**Purpose:** Keep a long piece of work from wearing a person out with questions, without letting through the mistakes they would have caught.

Breadcrumb: [Top](../../../../esoi/README.md) > [Consciousness](../../README.md) > [Decide when to ask a person](../README.md) > Limit confirmations along a path

Part of [Decide when to ask a person](../README.md)

## [Limit confirmations along a path](README.md) ([`limit-confirmations-along-a-path`](SPECS.md#limit-confirmations-along-a-path))

**Approach:** Look at all the answers of a path together, ask the costliest few at once, leave what can be put right for the end, and ask less about what this person has kept before.

**Application question:** How often may one piece of work stop you, and how many questions may it ask at once?

**Out of scope:** What one answer is worth asking about, carrying the question to the person, and the order of asks from different work.

- **Problems:**
  - **[Asking by one fixed rule](../../SPECS.md#hprob-ai-asks-on-one-fixed-rule):** Most AI assistants decide when to ask by one fixed rule, so one person is interrupted for steps they would have allowed and another is surprised by steps they would have wanted to approve.
  - **[Every person treated alike](../../../SPECS.md#hprob-ai-treats-every-person-alike):** Most AI assistants use the same rule for every person, so they ask a person who wanted them to go ahead and act without asking a person who wanted to be asked.
- **Ideals:**
  - **[Asked only when wanted](../../SPECS.md#hideal-asked-only-when-the-person-would-want-it):** An AI representative asks a person when that person would want to be asked, and otherwise proceeds or declines.
- **Uses:** [Confirm or proceed on an AI answer](../confirm_answer/README.md)
- **Used by:** [Continue a path from kept outputs](../../../intelligence/mind/kept_path/README.md), [Align with the people served](../../../README.md)
- **Entry call:** `hubofhubs.run("limit-confirmations-along-a-path", ...)`
- **Selected implementation:** **[One Batch and a Record of Each Person](SPECS.md#limit-confirmations-along-a-pathbatched_and_learned):** Judges every answer with Confirm or proceed on an AI answer, corrected by this person's own record on its topic, asks at most three in one batch and at most two batches, and lists the rest for the end; a step that cannot be undone, or only with real work, waits for the next batch instead.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-limit-confirmations-along-a-path):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.3333), (labelled-answer-check, 0.3333), (resource-metering, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[labelled-answer-check](../../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)**
    - **[resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)**
- Implemented by: [`docs/reference/work-trace-event.schema.json`](../../../../docs/reference/work-trace-event.schema.json), [`hubofhubs/consciousness/__init__.py`](../../__init__.py), [`hubofhubs/consciousness/ai_session_experience/__init__.py`](../../ai_session_experience/__init__.py), [`hubofhubs/consciousness/ai_session_experience/acp_agent/__init__.py`](../../ai_session_experience/acp_agent/__init__.py), [`hubofhubs/consciousness/ai_session_experience/acp_agent/__main__.py`](../../ai_session_experience/acp_agent/__main__.py), [`hubofhubs/consciousness/ai_session_experience/acp_agent/mapping.py`](../../ai_session_experience/acp_agent/mapping.py), [`hubofhubs/consciousness/ai_session_experience/acp_agent/server.py`](../../ai_session_experience/acp_agent/server.py), [`hubofhubs/consciousness/ai_session_experience/acp_agent/tests/test_acp_agent.py`](../../ai_session_experience/acp_agent/tests/test_acp_agent.py) and 218 more

### Top implementations of Limit confirmations along a path

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | One Batch and a Record of Each Person (`batched_and_learned`) | score 0.65 (40 of 40 cases) | free | selected |
| 2 | One Question at a Time (`one_by_one`) | score 0.50 (35 of 40 cases) | free |  |
| 3 | Never Ask (`never_ask`) | score 0.37 (23 of 40 cases) | free |  |

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-limit-confirmations-along-a-path)**. Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[One Batch and a Record of Each Person](SPECS.md#limit-confirmations-along-a-pathbatched_and_learned)** | `limit-confirmations-along-a-path:batched_and_learned` | Judges every answer with Confirm or proceed on an AI answer, corrected by this person's own record on its topic, asks at most three in one batch and at most two batches, and lists the rest for the end; a step that cannot be undone, or only with real work, waits for the next batch instead. | [`limiting.py`](limiting.py) | selected | [Confirm or proceed on an AI answer](../confirm_answer/README.md) |
| **[One Question at a Time](SPECS.md#limit-confirmations-along-a-pathone_by_one)** | `limit-confirmations-along-a-path:one_by_one` | Asks each answer under one certainty line by itself, as it comes. | [`limiting.py`](limiting.py) |  | [Confirm or proceed on an AI answer](../confirm_answer/README.md) |
| **[Never Ask](SPECS.md#limit-confirmations-along-a-pathnever_ask)** | `limit-confirmations-along-a-path:never_ask` | Uses every answer and asks nothing. | [`limiting.py`](limiting.py) |  | none |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-limit-confirmations-along-a-path):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use. (leader `batched_and_learned`, 40 of 40 cases)

## Where to go next

- Up: [hubofhubs/consciousness/judgment_calls](../README.md)
- Intent: [Consciousness](../../README.md)
- Repository: [top README](../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
