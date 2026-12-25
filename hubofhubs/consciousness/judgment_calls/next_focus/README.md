# Understand next focus

Breadcrumb: [Top](../../../../esoi/README.md) > [Consciousness](../../README.md) > [Decide when to ask a person](../README.md) > Understand next focus

Part of [Decide when to ask a person](../README.md)

## [Understand next focus](README.md) ([`understand-next-focus`](SPECS.md#understand-next-focus))

- **Uses:** `@esoi/evolve-python-code`
- **Used by:** [Align with the people served](../../../README.md)
- **Entry call:** `hubofhubs.run("understand-next-focus", ...)`
- **Selected implementation:** **[Compare Then Recommend](SPECS.md#understand-next-focuscompare_then_recommend):** The judgement of choosing what to do next, on ESOI's gather, compare and choose acts. Thinks of another way of the leading options and of new ideas that each differ in kind; takes repeats out; judges each option by itself and then against the strongest others, each pair both ways round, by small fast-tier questions; drafts why the first comes first and what would make each other one come first. Gives the file of esoi answer; ESOI keeps the options, the choice, the reasons and the look back. A choice that was handed to AI is made only within the limits the owner stated.
- Implemented by: [`hubofhubs/consciousness/judgment_calls/next_focus/choosing.py`](choosing.py)

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Compare Then Recommend](SPECS.md#understand-next-focuscompare_then_recommend)** | `understand-next-focus:compare_then_recommend` | The judgement of choosing what to do next, on ESOI's gather, compare and choose acts. Thinks of another way of the leading options and of new ideas that each differ in kind; takes repeats out; judges each option by itself and then against the strongest others, each pair both ways round, by small fast-tier questions; drafts why the first comes first and what would make each other one come first. Gives the file of esoi answer; ESOI keeps the options, the choice, the reasons and the look back. A choice that was handed to AI is made only within the limits the owner stated. | [`choosing.py`](choosing.py) | selected | `@esoi/evolve-python-code` |

## Where to go next

- Up: [hubofhubs/consciousness/judgment_calls](../README.md)
- Intent: [Consciousness](../../README.md)
- Repository: [top README](../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
