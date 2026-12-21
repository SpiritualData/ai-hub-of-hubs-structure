# Delegate work with its authority

**Purpose:** Hand work on without losing the authority it was given or the standard that says it is done, enforce the authority, the goal record's budget and cancellation (down to a running agent session), and refuse a piece it may not run with the reason.

Breadcrumb: [Top](../../../../esoi/README.md) > [Intelligence](../../README.md) > [The Mind](../README.md) > Delegate work with its authority

Part of [The Mind](../README.md)

## [Delegate work with its authority](README.md) (`delegate-work-with-its-authority`)

**Approach:** Hand each piece to the worker its category names only when a worker is needed, carrying the Representative's authority and the sub-goal's done-standard, enforce authority, budget and cancellation, and answer a piece that needs no worker from the view.

**Application question:** What work should be handed on, what may it be trusted to do, and how much may it spend?

**Out of scope:** Deciding the pieces (the Planner does that), checking the done-standard (Goal Completion does that), and carrying out the work (the tools do that).

- **Problems:**
  - **[Handoff loses authority and done standard](SPECS.md#hprob-handoff-loses-authority-and-done-standard):** A worker given one piece of a request is often not told the authority it carries or what done means for that piece.
- **Ideals:**
  - **[Every handoff carries authority and a standard](SPECS.md#hideal-every-handoff-carries-authority-and-done-standard):** Each handoff names the authority it carries and the done-standard of its sub-goal.
- **Uses:** [Send model calls through one path](../../../world/SPECS.md#send-model-calls-through-one-path), [Define each part's role](../../../self/role_understanding/README.md), [Bring in public science](../../../world/SPECS.md#bring-in-public-science), [Use the best tool of each category](../../../world/SPECS.md#use-the-best-tool-of-each-category)
- **Used by:** [Plan and respond to a request](../../SPECS.md#plan-and-respond-to-a-request)
- **Entry call:** `hubofhubs.run("delegate-work-with-its-authority", {'pieces': [], 'authority': {}})`
- **Selected implementation:** **[Route to Tools and Science](SPECS.md#delegate-work-with-its-authorityto_tools):** Hands each piece to the worker its tool names (web search, file reading or editing, connected systems, agent sessions, Science), refusing a category the authority does not allow, a piece past the budget or after a cancel, and handing a stop hook to the worker.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-delegate-work-with-its-authority):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.5), (scripted-check, 0.5)]
  - **Measured by:**
    - **[measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
- Implemented by: [`hubofhubs/intelligence/__init__.py`](../../__init__.py), [`hubofhubs/intelligence/critical_thinking/__init__.py`](../../critical_thinking/__init__.py), [`hubofhubs/intelligence/critical_thinking/context_sufficiency/__init__.py`](../../critical_thinking/context_sufficiency/__init__.py), [`hubofhubs/intelligence/critical_thinking/context_sufficiency/interface.py`](../../critical_thinking/context_sufficiency/interface.py), [`hubofhubs/intelligence/critical_thinking/context_sufficiency/judge.py`](../../critical_thinking/context_sufficiency/judge.py), [`hubofhubs/intelligence/critical_thinking/context_sufficiency/tests/test_judge.py`](../../critical_thinking/context_sufficiency/tests/test_judge.py), [`hubofhubs/intelligence/critical_thinking/decision_check/__init__.py`](../../critical_thinking/decision_check/__init__.py), [`hubofhubs/intelligence/critical_thinking/decision_check/agreement.py`](../../critical_thinking/decision_check/agreement.py) and 340 more

### Top implementations of Delegate work with its authority

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-delegate-work-with-its-authority)**. Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Route to Tools and Science](SPECS.md#delegate-work-with-its-authorityto_tools)** | `delegate-work-with-its-authority:to_tools` | Hands each piece to the worker its tool names (web search, file reading or editing, connected systems, agent sessions, Science), refusing a category the authority does not allow, a piece past the budget or after a cancel, and handing a stop hook to the worker. | [`delegation.py`](delegation.py) | selected | [Send model calls through one path](../../../world/SPECS.md#send-model-calls-through-one-path), [Define each part's role](../../../self/role_understanding/README.md), [Bring in public science](../../../world/SPECS.md#bring-in-public-science), [Use the best tool of each category](../../../world/SPECS.md#use-the-best-tool-of-each-category) |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-delegate-work-with-its-authority):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.

## Problems

- **[Handoff loses authority and done standard](SPECS.md#hprob-handoff-loses-authority-and-done-standard):** A worker given one piece of a request is often not told the authority it carries or what done means for that piece.

## Ideals

- **[Every handoff carries authority and a standard](SPECS.md#hideal-every-handoff-carries-authority-and-done-standard):** Each handoff names the authority it carries and the done-standard of its sub-goal.

## Where to go next

- Up: [hubofhubs](../../../README.md)
- Intent: [The Mind](../README.md)
- Repository: [top README](../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
