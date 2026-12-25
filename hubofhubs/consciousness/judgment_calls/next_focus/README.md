# Understand next focus

Breadcrumb: [Top](../../../../esoi/README.md) > [Consciousness](../../README.md) > [Decide when to ask a person](../README.md) > Understand next focus

Part of [Decide when to ask a person](../README.md)

## [Understand next focus](README.md) ([`understand-next-focus`](SPECS.md#understand-next-focus))

- **Uses:** [Ask the question that matters most](../next_question/README.md), `@esoi/evolve-python-code`
- **Used by:** [Align with the people served](../../../README.md)
- **Entry call:** `hubofhubs.run("understand-next-focus", ...)`
- **Selected implementation:** **[Compare Then Recommend](SPECS.md#understand-next-focuscompare_then_recommend):** Choose first, apply second. Gathers options from ESOI's open steps, drafted lines, the most applicable library solutions, another way of the leading ones and new ideas that each differ in kind; removes repeats; compares the strongest with each other and every other with the leader, each pair both ways round, by small fast-tier questions; recommends one with its reason, the second, the count, the best few and at most one question; records the owner's choice with their words and hands that one alone to apply; asked again says why; looks back. AI gathers and compares, an automation shows, the owner chooses unless they handed over the choice within stated limits, AI drafts the answers of apply.
- Implemented by: [`hubofhubs/consciousness/judgment_calls/next_focus/choosing.py`](choosing.py)

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Compare Then Recommend](SPECS.md#understand-next-focuscompare_then_recommend)** | `understand-next-focus:compare_then_recommend` | Choose first, apply second. Gathers options from ESOI's open steps, drafted lines, the most applicable library solutions, another way of the leading ones and new ideas that each differ in kind; removes repeats; compares the strongest with each other and every other with the leader, each pair both ways round, by small fast-tier questions; recommends one with its reason, the second, the count, the best few and at most one question; records the owner's choice with their words and hands that one alone to apply; asked again says why; looks back. AI gathers and compares, an automation shows, the owner chooses unless they handed over the choice within stated limits, AI drafts the answers of apply. | [`choosing.py`](choosing.py) | selected | [Ask the question that matters most](../next_question/README.md), `@esoi/evolve-python-code` |

## Where to go next

- Up: [hubofhubs/consciousness/judgment_calls](../README.md)
- Intent: [Consciousness](../../README.md)
- Repository: [top README](../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
