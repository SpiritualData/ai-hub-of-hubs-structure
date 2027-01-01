# Define each part's role

**Purpose:** Give every part a role in the whole that the part and the Assembler can both read.

Breadcrumb: [Top](../../../esoi/README.md) > [The Self](../README.md) > Define each part's role

Part of [The Self](../README.md)

## [Define each part's role](README.md) ([`define-each-parts-role`](SPECS.md#define-each-parts-role))

**Approach:** State each part's role as data the part and the Assembler can read, and compare what a part does with the role it states.

**Out of scope:** Building the parts, and deciding which arm of a part is best.

- **Problems:**
  - **[Parts forget their role](../SPECS.md#hprob-parts-forget-their-role):** Parts assembled together drift: one does another part's work, hides its own failure or claims more than its evidence shows, and no part is responsible for the coherence of the whole.
- **Ideals:**
  - **[Every part knows its role](../SPECS.md#hideal-every-part-knows-its-role):** Each part knows what it is for, what it hands on and what it leaves to the others.
- **Used by:** [Delegate work with its authority](../../intelligence/mind/delegation/README.md), [Run the parts as one whole](../../README.md)
- **Entry call:** `hubofhubs.run("define-each-parts-role", 'assemble-the-whole-hub')`
- **Selected implementation:** **[Role Checked against the Part's Calls](SPECS.md#define-each-parts-rolechecked_role):** States the recorded role and adds the contradictions it has with the part's records and code: an owner that names no solution, a part that names itself as owner, and a call its code makes to a solution it neither uses nor delegates to.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-define-each-parts-role):** A written case set (evaluation/role_understanding/build_cases.py): the role of written records read back word for word (origin: written from the records format), a part no record knows, which must come back unstated, and written sets of records and code (origin: written from esoi rules S48 and S50) in which an honest checker reports exactly the expected contradictions, consistent twins included. One number: the share of cases that match, balanced with cost and time by [balance.role_understanding] (the library's default weights, fixed before any arm was scored). No model call, no network. Cannot see: The record cases are the hub's own words read back, so they show an arm does not distort or invent a role, not that the role is right; whether a stated role is the right one is for a person, and a model arm that judges the words is not built or run.
  - **Formula:** [(measurement-harness, 0.3333), (scripted-check, 0.3333), (resource-metering, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[resource-metering](../integrity/measuring_methods/SPECS.md#resource-metering)**
- Implemented by: [`hubofhubs/self/role_understanding/__init__.py`](__init__.py), [`hubofhubs/self/role_understanding/glossary.csv`](glossary.csv), [`hubofhubs/self/role_understanding/hub_description.py`](hub_description.py), [`hubofhubs/self/role_understanding/interface.py`](interface.py), [`hubofhubs/self/role_understanding/owners.py`](owners.py), [`hubofhubs/self/role_understanding/roles.py`](roles.py), [`hubofhubs/self/role_understanding/term_grounding.py`](term_grounding.py), [`hubofhubs/self/role_understanding/tests/test_roles.py`](tests/test_roles.py) and 37 more

### Top implementations of Define each part's role

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Role Checked against the Part's Calls (`checked_role`) | score 1.00 (13 of 13 cases) | free | selected |
| 2 | Role as the Record States It (`recorded_role`) | score 0.78 (9 of 13 cases) | free |  |

How sure: not yet. The lead of `checked_role` over `recorded_role` isn't enough to expect the same on other cases, and more would settle it.

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-define-each-parts-role)**. A written case set (evaluation/role_understanding/build_cases.py): the role of written records read back word for word (origin: written from the records format), a part no record knows, which must come back unstated, and written sets of records and code (origin: written from esoi rules S48 and S50) in which an honest checker reports exactly the expected contradictions, consistent twins included.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Role as the Record States It](SPECS.md#define-each-parts-rolerecorded_role)** | `define-each-parts-role:recorded_role` | States a part's purpose, what it is not responsible for and who owns that, word for word from the part's own row, and says so when no record knows the part. | [`roles.py`](roles.py) |  | none |
| **[Role Checked against the Part's Calls](SPECS.md#define-each-parts-rolechecked_role)** | `define-each-parts-role:checked_role` | States the recorded role and adds the contradictions it has with the part's records and code: an owner that names no solution, a part that names itself as owner, and a call its code makes to a solution it neither uses nor delegates to. | [`roles.py`](roles.py) | selected | none |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-define-each-parts-role):** A written case set (evaluation/role_understanding/build_cases.py): the role of written records read back word for word (origin: written from the records format), a part no record knows, which must come back unstated, and written sets of records and code (origin: written from esoi rules S48 and S50) in which an honest checker reports exactly the expected contradictions, consistent twins included. One number: the share of cases that match, balanced with cost and time by [balance.role_understanding] (the library's default weights, fixed before any arm was scored). No model call, no network. Cannot see: The record cases are the hub's own words read back, so they show an arm does not distort or invent a role, not that the role is right; whether a stated role is the right one is for a person, and a model arm that judges the words is not built or run. (leader `checked_role`, 13 of 13 cases)

## Where to go next

- Up: [hubofhubs](../../README.md)
- Intent: [The Self](../README.md)
- Repository: [top README](../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
