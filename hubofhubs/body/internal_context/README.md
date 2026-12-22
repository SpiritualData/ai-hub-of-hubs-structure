# Give the AI a system's internal context

**Purpose:** Let the AI know what a particular system knows, without the hub being written for that system: the declaration of where its data lives and whether each source belongs to the system or to a person, the configuration its tools need, and the run record the flow writes.

Breadcrumb: [Top](../../../esoi/README.md) > [The Body](../README.md) > Give the AI a system's internal context

Part of [The Body](../README.md)

## [Give the AI a system's internal context](README.md) ([`give-the-ai-a-systems-internal-context`](SPECS.md#give-the-ai-a-systems-internal-context))

**Approach:** Offer one declaration for each internal source, read it through the tool the declaration names, and keep what is read as cards; keep run records in a separate run store.

**Application question:** What do you want to look up in your system's own data, and does each source belong to the system or to a person?

**Out of scope:** Reading or writing files and operations (World tools do that), retaining or recalling memories (Long-Term Memory does that), choosing the context a request needs (Subconscious does that) and proposing cards from files (Cards From Files does that).

- **Problems:**
  - **[System context not declared](../SPECS.md#hprob-system-context-not-declared):** A system's own knowledge, in its internal APIs, databases and local files, cannot be offered to the AI without code written for that system.
- **Ideals:**
  - **[A system offers its own context](../SPECS.md#hideal-a-system-offers-its-own-context):** The AI can draw on everything a system knows, in any system, without code written for that system.
- **Uses:** [Store and find cards](card_store/README.md), [Read files within a folder](../../world/tools/file_reading/README.md)
- **Used by:** [Surface useful information unasked](../../intelligence/subconscious/intuition/README.md), [Fit the hub to a system](../../README.md), [Prepare information for the Mind](../../intelligence/SPECS.md#prepare-information-for-the-mind)
- **Entry call:** `hubofhubs.run("give-the-ai-a-systems-internal-context", 'rust release')`
- **Selected implementation:** **[Declared Sources, Cards Kept and Built from Files](SPECS.md#give-the-ai-a-systems-internal-contextcomposition):** Reads a system's declared data through the Card Store and proposes cards through Cards From Files.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-give-the-ai-a-systems-internal-context):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.5), (scripted-check, 0.5)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
- Implemented by: [`hubofhubs/body/__init__.py`](../__init__.py), [`hubofhubs/body/example_matching/__init__.py`](../example_matching/__init__.py), [`hubofhubs/body/example_matching/embedded_search.py`](../example_matching/embedded_search.py), [`hubofhubs/body/example_matching/example_set.py`](../example_matching/example_set.py), [`hubofhubs/body/example_matching/improve_examples.py`](../example_matching/improve_examples.py), [`hubofhubs/body/example_matching/interface.py`](../example_matching/interface.py), [`hubofhubs/body/example_matching/masked_examples.py`](../example_matching/masked_examples.py), [`hubofhubs/body/example_matching/masking.py`](../example_matching/masking.py) and 109 more

### Top implementations of Give the AI a system's internal context

| Implementation | Result | In use |
|---|---|---|
| Declared Sources, Cards Kept and Built from Files (`composition`) | not measured | selected |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-give-the-ai-a-systems-internal-context)**. Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## One level below

- **[Store and find cards](card_store/README.md)** (solution with implementations): Keep cards and find them again.
- **[Index by meaning](card_store/README.md)** (solution with implementations): Helps a person or a run find the card or note they need by meaning, including when they ask in different words.

## Diagram

Each arrow points to a solution that uses the outputs of the one it comes from, and its label names those outputs.

```mermaid
flowchart LR
    s0["Give the AI a system's internal context<br/>(give-the-ai-a-systems-internal-context)"]
    s1["Store and find cards<br/>(store-and-find-cards)"]
    s1 -->|"added_card_id, card, matching_cards, deleted, card_count"| s0
```

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Declared Sources, Cards Kept and Built from Files](SPECS.md#give-the-ai-a-systems-internal-contextcomposition)** | `give-the-ai-a-systems-internal-context:composition` | Reads a system's declared data through the Card Store and proposes cards through Cards From Files. | [`flow.py`](flow.py) | selected | [Store and find cards](card_store/README.md), [Read files within a folder](../../world/tools/file_reading/README.md) |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-give-the-ai-a-systems-internal-context):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.

## Where to go next

- Up: [hubofhubs](../../README.md)
- Intent: [The Body](../README.md)
- Repository: [top README](../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
