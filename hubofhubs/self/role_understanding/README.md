# Role Understanding

**Purpose:** Give every part a role in the whole that the part and the Assembler can both read.

Breadcrumb: [Top](../../../esoi/README.md) > [The parts working as one whole](../README.md) > Role Understanding

Part of [The parts working as one whole](../README.md)

## Role Understanding (`role-understanding`)

- Out of scope: Building the parts, and deciding which arm of a part is best.
- Delegates to: assembler
- Entry call: `hubofhubs.run("role-understanding", 'assembler')`
- Selected implementation: Role checked against the part's calls (`checked_role`)
- Metric: Roles stated as recorded and contradictions found
- Implemented by: [`hubofhubs/self/__init__.py`](../__init__.py), [`hubofhubs/self/assembler/__init__.py`](../assembler/__init__.py), [`hubofhubs/self/assembler/arm_needs.py`](../assembler/arm_needs.py), [`hubofhubs/self/assembler/availability.py`](../assembler/availability.py), [`hubofhubs/self/assembler/cli.py`](../assembler/cli.py), [`hubofhubs/self/assembler/interface.py`](../assembler/interface.py), [`hubofhubs/self/assembler/oneline.py`](../assembler/oneline.py), [`hubofhubs/self/assembler/resolution.py`](../assembler/resolution.py) and 34 more

### Top implementations of Role Understanding

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Role checked against the part's calls (`checked_role`) | score 1.00 (13 of 13 cases) | free | selected |
| 2 | Role as the record states it (`recorded_role`) | score 0.78 (9 of 13 cases) | free |  |

**How it is scored:** Roles stated as recorded and contradictions found. A part's behaviour matches the role the whole gives it.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Role as the record states it | `role-understanding:recorded_role` | States a part's purpose, what it is not responsible for and who owns that, word for word from the part's own row, and says so when no record knows the part. | [`roles.py`](roles.py) |  |
| Role checked against the part's calls | `role-understanding:checked_role` | States the recorded role and adds the contradictions it has with the part's records and code: an owner that names no solution, a part that names itself as owner, and a call its code makes to a solution it neither uses nor delegates to. | [`roles.py`](roles.py) | selected |

## Metrics

- Roles stated as recorded and contradictions found (`metric-role-understanding`): A part's behaviour matches the role the whole gives it. (leader `checked_role`, 13 of 13 cases)

## Where to go next

- Up: [hubofhubs](../../README.md)
- Intent: [The parts working as one whole](../README.md)
- Repository: [top README](../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
