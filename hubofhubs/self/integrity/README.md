# Integrity

**Purpose:** Keep the whole honest and usable by any consumer: what the system says about itself and what it did matches the record.

Breadcrumb: [Top](../../../esoi/README.md) > [The parts working as one whole](../README.md) > Integrity

Part of [The parts working as one whole](../README.md)

## Integrity (`system-integrity`)

- Out of scope: Judging whether an answer to a person is good (Response Quality does that), fixing what it finds, and choosing which arm is best.
- Delegates to: assembler
- Entry call: `hubofhubs.run("system-integrity", ['examplevendor'])`
- Selected implementation: Audit of vendor wording, staleness and configuration (`prompts_as_data`)
- Metric: Consumer-specific strings found by scan, Intents whose solutions one paragraph and one diagram explain as the code builds them, Specification quality
- Implemented by: [`hubofhubs/self/__init__.py`](../__init__.py), [`hubofhubs/self/assembler/__init__.py`](../assembler/__init__.py), [`hubofhubs/self/assembler/arm_needs.py`](../assembler/arm_needs.py), [`hubofhubs/self/assembler/availability.py`](../assembler/availability.py), [`hubofhubs/self/assembler/cli.py`](../assembler/cli.py), [`hubofhubs/self/assembler/interface.py`](../assembler/interface.py), [`hubofhubs/self/assembler/oneline.py`](../assembler/oneline.py), [`hubofhubs/self/assembler/resolution.py`](../assembler/resolution.py) and 34 more

### Top implementations of Integrity

No implementation has a recorded result yet, so the choice is not backed by a measurement.

**How it is scored:** Consumer-specific strings found by scan. Consumer-specific strings found by scan (target 0).
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Audit of vendor wording, staleness and configuration | `system-integrity:prompts_as_data` | Scans the hub for vendor-name branches and reports how stale its research is and how much of it connects by configuration. | [`audit.py`](audit.py) | selected |

## Metrics

- Consumer-specific strings found by scan (`metric-system-integrity`): Consumer-specific strings found by scan (target 0).
- Intents whose solutions one paragraph and one diagram explain as the code builds them (`metric-solution-coherence`): Every intent's solutions are explained by one coherent paragraph and one diagram that match how they relate in the records and in the code, in a hierarchy a reader can take in.
- Specification quality (`metric-specification-quality`): Ensures every specification represents its intent owner according to the role each field serves with the best wording possible, so that a delegated intent owner would act as the original.

## Problems

- One product leaks into shared code (`HP6`): One product's prompts and settings creep into shared code, so others have to find and strip them out before they can reuse it.

## Where to go next

- Up: [hubofhubs](../../README.md)
- Intent: [The parts working as one whole](../README.md)
- Repository: [top README](../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
