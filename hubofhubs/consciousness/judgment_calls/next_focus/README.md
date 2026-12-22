# Understand next focus

Breadcrumb: [Top](../../../../esoi/README.md) > [Consciousness](../../README.md) > [Decide when to ask a person](../README.md) > Understand next focus

Part of [Decide when to ask a person](../README.md)

## [Understand next focus](README.md) ([`understand-next-focus`](SPECS.md#understand-next-focus))

- **Uses:** [Ask the question that matters most](../next_question/README.md)
- **Used by:** [Align with the people served](../../../README.md)
- **Entry call:** `hubofhubs.run("understand-next-focus", ...)`
- **Selected implementation:** **[Rules Then Judgement](SPECS.md#understand-next-focusrules_then_judgement):** ESOI finds what could come next and orders it. This adds the two judgements its rules leave open. Whether something is worth interrupting this person for is weighed for one candidate at a time, in ESOI's order, by Ask the question that matters most, so it can keep quiet but never reorder. When several stand first together, one model call says which means most for what the person works toward; with no model given, ESOI's first stands.
- Implemented by: [`hubofhubs/consciousness/judgment_calls/next_focus/judging.py`](judging.py)

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Rules Then Judgement](SPECS.md#understand-next-focusrules_then_judgement)** | `understand-next-focus:rules_then_judgement` | ESOI finds what could come next and orders it. This adds the two judgements its rules leave open. Whether something is worth interrupting this person for is weighed for one candidate at a time, in ESOI's order, by Ask the question that matters most, so it can keep quiet but never reorder. When several stand first together, one model call says which means most for what the person works toward; with no model given, ESOI's first stands. | [`judging.py`](judging.py) | selected | [Ask the question that matters most](../next_question/README.md) |

## Where to go next

- Up: [hubofhubs/consciousness/judgment_calls](../README.md)
- Intent: [Consciousness](../../README.md)
- Repository: [top README](../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
