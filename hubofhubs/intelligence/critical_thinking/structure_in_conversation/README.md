# Ground conversations in structure

**Purpose:** Give a person grounded clarity in a conversation by building the reply on the structure of their intent, and stay out of the way when a turn needs none.

Breadcrumb: [Top](../../../../esoi/README.md) > [How the AI Processes Information](../../README.md) > [Holding a Request to a Measure by Reasoned Judgement](../README.md) > Ground conversations in structure

Part of [Holding a Request to a Measure by Reasoned Judgement](../README.md)

## [Ground conversations in structure](README.md) (`structure-in-conversation`)

**Approach:** Take the move the turn calls for and the records held, show each part from the records first and from the caller's draft for what is missing, never state a metric value the records do not hold, and offer at most one batch of ensure-one additions for the missing pieces.

**Application question:** What are you trying to get clear on, and what solutions of your own should the reply build on?

**Out of scope:** Classifying the turn into a move (the planner does that), writing the reply (the Response Writer does that), applying an accepted offer (ESOI Application does that) and finding which solutions a request concerns (Relevant Solutions does that).

- **Problems:**
  - **[Reply ignores the structure held](../SPECS.md#hprob-reply-ignores-the-structure-held):** A reply to a person's question lists general options and ignores the structure the system already holds for what they are working toward: what stands in the way, what good looks like, which alternatives are being compared, how they would tell which works and the next milestone. The person gets no grounded clarity, the alternatives are never compared on a measure, and nothing said is kept for the next conversation.
- **Ideals:**
  - **[A reply builds on the structure held](../SPECS.md#hideal-a-reply-builds-on-the-structure-held):** A reply that serves a person's intent uses the problem, ideal, solution, alternatives, metric and milestone the system already holds, in sentences that stand on their own, proposes only what is missing, offers at most one way to keep it, and stays plain where structure would only get in the way.
- **Used by:** [Think critically about a request](../../SPECS.md#critical-thinking)
- **Entry call:** `hubofhubs.run("structure-in-conversation", {'turn': {'move': 'none'}})`
- **Selected implementation:** **[Structure Move](SPECS.md#structure-in-conversationstructure_move):** Builds the block the move calls for from the records first and the caller's draft for what is missing, and at most one offer that keeps the missing pieces as ensure-one additions; a plain move leaves the reply plain.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-ground-conversations-in-structure):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.2), (labelled-answer-check, 0.2), (response-quality, 0.2), (real-use-replay, 0.2), (resource-metering, 0.2)]
  - **Measured by:**
    - **[measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[labelled-answer-check](../../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)**
    - **[Judge response quality](../response_quality/README.md):** Judge a piece of work against the criteria that apply to it.
    - **[real-use-replay](../../../self/integrity/measuring_methods/SPECS.md#real-use-replay)**
    - **[resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)**
- Implemented by: [`hubofhubs/intelligence/__init__.py`](../../__init__.py), [`hubofhubs/intelligence/critical_thinking/__init__.py`](../__init__.py), [`hubofhubs/intelligence/critical_thinking/context_sufficiency/__init__.py`](../context_sufficiency/__init__.py), [`hubofhubs/intelligence/critical_thinking/context_sufficiency/interface.py`](../context_sufficiency/interface.py), [`hubofhubs/intelligence/critical_thinking/context_sufficiency/judge.py`](../context_sufficiency/judge.py), [`hubofhubs/intelligence/critical_thinking/context_sufficiency/tests/test_judge.py`](../context_sufficiency/tests/test_judge.py), [`hubofhubs/intelligence/critical_thinking/decision_check/__init__.py`](../decision_check/__init__.py), [`hubofhubs/intelligence/critical_thinking/decision_check/agreement.py`](../decision_check/agreement.py) and 340 more

### Top implementations of Ground conversations in structure

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Structure Move (`structure_move`) | 100% (36 of 36 cases) | free | selected |
| 2 | No Structure (`none`) | 17% (6 of 36 cases) | free |  |

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-ground-conversations-in-structure)**. Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[No Structure](SPECS.md#structure-in-conversationnone)** | `structure-in-conversation:none` | Makes no structure move whatever the turn: no block, no offer. The reply is the general answer alone. | [`moves.py`](moves.py) |  | none |
| **[Structure Move](SPECS.md#structure-in-conversationstructure_move)** | `structure-in-conversation:structure_move` | Builds the block the move calls for from the records first and the caller's draft for what is missing, and at most one offer that keeps the missing pieces as ensure-one additions; a plain move leaves the reply plain. | [`moves.py`](moves.py) | selected | none |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-ground-conversations-in-structure):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use. (leader `structure_move`, 36 of 36 cases)

## Where to go next

- Up: [hubofhubs](../../../README.md)
- Intent: [Holding a Request to a Measure by Reasoned Judgement](../README.md)
- Repository: [top README](../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
