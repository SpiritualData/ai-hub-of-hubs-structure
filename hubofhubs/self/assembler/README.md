# Assembler

**Purpose:** Build the whole from the best-measured arm of every seat and report its coverage, with no glue written by the consumer.

Breadcrumb: [Top](../../../esoi/README.md) > [The parts working as one whole](../README.md) > Assembler

Part of [The parts working as one whole](../README.md)

## Assembler (`assembler`)

- Out of scope: Running a request (The Self does that), deciding what a part does, and judging whether a response is good.
- Delegates to: role-understanding
- Entry call: `hubofhubs.run("assembler", {})`
- Selected implementation: One-call assembly of the whole hub (`zero_config`)
- Metric: Whole assembly
- Implemented by: [`.env.example`](../../../.env.example), [`.gitignore`](../../../.gitignore), [`CHANGELOG.md`](../../../CHANGELOG.md), [`CLAUDE.md`](../../../CLAUDE.md), [`CONTRIBUTING.md`](../../../CONTRIBUTING.md), [`LICENSE`](../../../LICENSE), [`NOTICE`](../../../NOTICE), [`conftest.py`](../../../conftest.py) and 551 more

### Top implementations of Assembler

No implementation has a recorded result yet, so the choice is not backed by a measurement.

**How it is scored:** Whole assembly. Every seat resolves to its selected arm or says exactly what to pass, and no consumer wording enters the hub.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| One-call assembly of the whole hub | `assembler:zero_config` | Answers a question from what is remembered and from the web, holds the answer to its sources, acts on a goal only when the risk watch lets the step through, and audits the hub for consumer wording; each part comes from its selected arm. | [`zero_config.py`](zero_config.py) | selected |

## Metrics

- Whole assembly (`metric-assembler`): Every seat resolves to its selected arm or says exactly what to pass, and no consumer wording enters the hub.

## Problems

- Assembly judged part by part (`hprob-assembly-judged-part-by-part`): An assembled system is mostly measured part by part, and whole-system checks are usually hand-run demos, so few teams have a repeatable, recorded way to see whether it behaves as one capable assistant: knowing what it may do, asking before anything irreversible and saying truthfully what it did.

## Ideals

- Capable from the user's seat (`hideal-capable-from-the-users-seat`): Used as a whole, the hub is one capable assistant that gets real work done, asks before anything that cannot be undone, and reports only what it did.

## Where to go next

- Up: [hubofhubs](../../README.md)
- Intent: [The parts working as one whole](../README.md)
- Repository: [top README](../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
