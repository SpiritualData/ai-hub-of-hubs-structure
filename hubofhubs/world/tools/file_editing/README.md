# Edit files as asked

**Purpose:** Make the file change that was asked for, and no other.

Breadcrumb: [Top](../../../../esoi/README.md) > [Awareness of the Outside and Interaction with It](../../README.md) > [Using the Tools of the Outside World](../README.md) > Edit files as asked

Part of [Using the Tools of the Outside World](../README.md)

## [Edit files as asked](README.md) (`file-editing`)

**Approach:** Land one bounded change to a file named by the goal in one model call, with the file read first and the change checked against it; nothing else is changed.

**Application question:** What change should be made to a file, and in what folder may it write?

**Out of scope:** Deciding what to change (the Planner does that), checking the goal (Goal Completion does that) and running open-ended agent work (Delegated Agent Sessions does that).

- **Problems:**
  - **[Small edits pay for an agent](SPECS.md#hprob-small-edits-pay-for-an-agent):** A change to one file is routed to an agent session that costs and takes far more than the edit needs, or is hand-written for each product.
  - **[Parts not compared on the job at hand](../../../SPECS.md#hp2):** Lists of hubs say what exists, not which works best for a given job or how well parts work together. Public benchmarks rank some parts, but rarely on the cases a team actually has, and rarely together.
  - **[Parts not judged by what they add to the whole](../../../SPECS.md#hp5):** Each part is usually tuned and chosen on its own, so a part can be kept for how well it does alone even when the whole gains little from it or pays more for it.
  - **[Agent harness costly and slow on a subscription](../../SPECS.md#hprob-harness-dear-and-slow-on-the-subscription):** An agent harness used on a flat subscription is slow and spends more tokens than the work needs, partly because the context it is given is poor and partly because it repeats work through sub-agents and recursion.
- **Ideals:**
  - **[The best option for each case is in use](../../../SPECS.md#hi1):** The implementations selected for solutions always reflect the best alternative available across all known resources and methods.
- **Uses:** [Choose a model for each tier](../../model_plumbing/model_tier_chooser/README.md), [Call a vendor's model](../../model_plumbing/vendor_model_caller/README.md)
- **Used by:** [Use the best tool of each category](../../SPECS.md#the-tools)
- **Entry call:** `hubofhubs.run("file-editing", ...)`
- **Selected implementation:** **[One-Call File Edit](SPECS.md#file-editingfast_edit):** Lands a bounded file edit in one model call, using the context already gathered.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-edit-files-as-asked):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.2), (scripted-check, 0.2), (resource-metering, 0.2), (public-evidence, 0.2), (when-metrics-are-run, 0.2)]
  - **Measured by:**
    - **[measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)**
    - **[public-evidence](../../../self/integrity/measuring_methods/SPECS.md#public-evidence)**
    - **[when-metrics-are-run](../../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)**
- Implemented by: [`hubofhubs/world/__init__.py`](../../__init__.py), [`hubofhubs/world/flow.py`](../../flow.py), [`hubofhubs/world/interface.py`](../../interface.py), [`hubofhubs/world/learning/__init__.py`](../../learning/__init__.py), [`hubofhubs/world/learning/interface.py`](../../learning/interface.py), [`hubofhubs/world/learning/investigation_record.py`](../../learning/investigation_record.py), [`hubofhubs/world/learning/investigation_store.py`](../../learning/investigation_store.py), [`hubofhubs/world/learning/recorded_research.py`](../../learning/recorded_research.py) and 215 more

### Top implementations of Edit files as asked

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | One-Call File Edit (`fast_edit`) | score 0.99 (30 of 30 cases) | $0.0005 | selected |
| 2 | `none` | score 0.30 (0 of 30 cases) | n/a |  |

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-edit-files-as-asked)**. Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[One-Call File Edit](SPECS.md#file-editingfast_edit)** | `file-editing:fast_edit` | Lands a bounded file edit in one model call, using the context already gathered. | [`fast_edit.py`](fast_edit.py) | selected | [Choose a model for each tier](../../model_plumbing/model_tier_chooser/README.md), [Call a vendor's model](../../model_plumbing/vendor_model_caller/README.md) |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-edit-files-as-asked):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use. (leader `fast_edit`, 30 of 30 cases)

## Problems

- **[Small edits pay for an agent](SPECS.md#hprob-small-edits-pay-for-an-agent):** A change to one file is routed to an agent session that costs and takes far more than the edit needs, or is hand-written for each product.

## Where to go next

- Up: [hubofhubs](../../../README.md)
- Intent: [Using the Tools of the Outside World](../README.md)
- Repository: [top README](../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
