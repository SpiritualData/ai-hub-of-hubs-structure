# Internal Context

**Purpose:** Let the AI know what a particular system knows, without the hub being written for that system: the declaration of where its data lives and whether each source belongs to the system or to a person, the configuration its tools need, and the run record the flow writes.

Breadcrumb: [Top](../../../esoi/README.md) > [The form and internal context of a system](../README.md) > Internal Context

Part of [The form and internal context of a system](../README.md)

## Internal Context (`internal-context`)

- Out of scope: Reading or writing files and operations (World tools do that), retaining or recalling memories (Long-Term Memory does that), choosing the context a request needs (Subconscious does that) and proposing cards from files (Cards From Files does that).
- Delegates to: read-files, card-store
- Entry call: `hubofhubs.run("internal-context", 'rust release')`
- Selected implementation: Declared sources, cards kept and built from files (`composition`)
- Metric: An internal source reaches the AI through one declaration
- Implemented by: [`hubofhubs/body/__init__.py`](../__init__.py), [`hubofhubs/body/example_matching/__init__.py`](../example_matching/__init__.py), [`hubofhubs/body/example_matching/embedded_search.py`](../example_matching/embedded_search.py), [`hubofhubs/body/example_matching/example_set.py`](../example_matching/example_set.py), [`hubofhubs/body/example_matching/interface.py`](../example_matching/interface.py), [`hubofhubs/body/example_matching/matching_report.py`](../example_matching/matching_report.py), [`hubofhubs/body/example_matching/nearest_example.py`](../example_matching/nearest_example.py), [`hubofhubs/body/example_matching/tests/test_example_matching.py`](../example_matching/tests/test_example_matching.py) and 88 more

### Top implementations of Internal Context

No implementation has a recorded result yet, so the choice is not backed by a measurement.

**How it is scored:** An internal source reaches the AI through one declaration. An internal source is declared once and its context reaches the AI.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## One level below

- [Card Store](card_store/README.md) (solution with implementations): Keep cards and find them again.

## Diagram

An arrow runs from the solution that provides to the solution that builds on it; its label is what the provider outputs.

```mermaid
flowchart LR
    s0["Internal Context<br/><i>internal-context</i>"]
    s1["Card Store<br/><i>card-store</i>"]
    s1 -->|"The id of an added card, a card or nothing for an id, the cards matching a query or a tag, whether a delete removed one, and the count"| s0
```

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Declared sources, cards kept and built from files | `internal-context:composition` | Reads a system's declared data through the Card Store and proposes cards through Cards From Files. | [`flow.py`](flow.py) | selected |

## Metrics

- An internal source reaches the AI through one declaration (`metric-internal-context`): An internal source is declared once and its context reaches the AI.

## Where to go next

- Up: [hubofhubs](../../README.md)
- Intent: [The form and internal context of a system](../README.md)
- Down: [hubofhubs/body/internal_context/card_store](card_store/README.md)
- Repository: [top README](../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
