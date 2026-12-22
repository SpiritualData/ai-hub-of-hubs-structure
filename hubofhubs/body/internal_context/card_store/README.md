# card_store

Breadcrumb: [Top](../../../../esoi/README.md) > [The Body](../../README.md) > [Give the AI a system's internal context](../README.md) > card_store

Part of [Give the AI a system's internal context](../README.md)

## [Store and find cards](README.md) ([`store-and-find-cards`](SPECS.md#store-and-find-cards))

**Purpose:** Keep cards and find them again.

**Approach:** Store each card under its id and search by every word of the query.

**Application question:** Where should your cards be kept, and what do you want to save or look up in them?

**Out of scope:** Building the cards from files (Cards From Files does that) and choosing which cards a request needs (the Context Retriever does that).

- **Problems:**
  - **[Parts not compared on the job at hand](../../../SPECS.md#hp2):** Lists of hubs say what exists, not which works best for a given job or how well parts work together. Public benchmarks rank some parts, but rarely on the cases a team actually has, and rarely together.
  - **[Parts not judged by what they add to the whole](../../../SPECS.md#hp5):** Each part is usually tuned and chosen on its own, so a part can be kept for how well it does alone even when the whole gains little from it or pays more for it.
  - **[System context not declared](../../SPECS.md#hprob-system-context-not-declared):** A system's own knowledge, in its internal APIs, databases and local files, cannot be offered to the AI without code written for that system.
- **Ideals:**
  - **[Swappable parts](../../../SPECS.md#hi4):** When a better part appears or a part fails, the system keeps working with the better or the working one, and no caller changes.
- **Used by:** [Give the AI a system's internal context](../README.md), [Remember across requests](../../../intelligence/higher_mind/long_term_memory/README.md), [Fit the hub to a system](../../../README.md)
- **Entry call:** `hubofhubs.run("store-and-find-cards", 'rust release')`
- **Selected implementation:** **[Local Card Store](SPECS.md#store-and-find-cardslocal_card_store):** Keeps the hub's cards in SQLite, in memory or in one file; search matches every word of the query as a substring.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-store-and-find-cards):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.3333), (scripted-check, 0.3333), (resource-metering, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)**
- Implemented by: [`hubofhubs/body/__init__.py`](../../__init__.py), [`hubofhubs/body/example_matching/__init__.py`](../../example_matching/__init__.py), [`hubofhubs/body/example_matching/embedded_search.py`](../../example_matching/embedded_search.py), [`hubofhubs/body/example_matching/example_set.py`](../../example_matching/example_set.py), [`hubofhubs/body/example_matching/improve_examples.py`](../../example_matching/improve_examples.py), [`hubofhubs/body/example_matching/interface.py`](../../example_matching/interface.py), [`hubofhubs/body/example_matching/masked_examples.py`](../../example_matching/masked_examples.py), [`hubofhubs/body/example_matching/masking.py`](../../example_matching/masking.py) and 105 more

### Top implementations of Store and find cards

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Local Card Store (`local_card_store`) | 100% (35 of 35 cases) | free | selected |

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-store-and-find-cards)**. Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## [Index by meaning](README.md) ([`index-by-meaning`](SPECS.md#index-by-meaning))

**Purpose:** Helps a person or a run find the card or note they need by meaning, including when they ask in different words.

**Approach:** Embeds each item and ranks stored items by how close their meaning is to the question.

**Application question:** What do you want to find by meaning, and how many results do you want back?

**Out of scope:** Looking up an exact identifier or literal string, which needs keyword or content search, keeping the record of the cards it indexes (store-and-find-cards does that) and choosing which cards a request reads (retrieve-context-within-a-token-budget does that).

- **Problems:**
  - **[Parts not compared on the job at hand](../../../SPECS.md#hp2):** Lists of hubs say what exists, not which works best for a given job or how well parts work together. Public benchmarks rank some parts, but rarely on the cases a team actually has, and rarely together.
  - **[Parts not judged by what they add to the whole](../../../SPECS.md#hp5):** Each part is usually tuned and chosen on its own, so a part can be kept for how well it does alone even when the whole gains little from it or pays more for it.
  - **[System context not declared](../../SPECS.md#hprob-system-context-not-declared):** A system's own knowledge, in its internal APIs, databases and local files, cannot be offered to the AI without code written for that system.
- **Ideals:**
  - **[Swappable parts](../../../SPECS.md#hi4):** When a better part appears or a part fails, the system keeps working with the better or the working one, and no caller changes.
- **Used by:** [Fit the hub to a system](../../../README.md)
- **Entry call:** `hubofhubs.run("index-by-meaning", 'rust release')`
- **Selected implementation:** **[Qdrant Vector Store](SPECS.md#index-by-meaningqdrant):** Embeds each item and keeps it as a point of one Qdrant collection (embedded on disk or on a server) with the scope as a payload filter; sync re-embeds only the items whose fingerprint changed, and a search embeds the query and ranks by cosine closeness. Settings (collection prefix, default folder, seeded-card scope, embed batch size and length cap) come in as a VectorStoreSettings value.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-index-by-meaning):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.5), (reference-set-check, 0.5)]
  - **Measured by:**
    - **[measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[reference-set-check](../../../self/integrity/measuring_methods/SPECS.md#reference-set-check)**
- Implemented by: [`hubofhubs/body/__init__.py`](../../__init__.py), [`hubofhubs/body/example_matching/__init__.py`](../../example_matching/__init__.py), [`hubofhubs/body/example_matching/embedded_search.py`](../../example_matching/embedded_search.py), [`hubofhubs/body/example_matching/example_set.py`](../../example_matching/example_set.py), [`hubofhubs/body/example_matching/improve_examples.py`](../../example_matching/improve_examples.py), [`hubofhubs/body/example_matching/interface.py`](../../example_matching/interface.py), [`hubofhubs/body/example_matching/masked_examples.py`](../../example_matching/masked_examples.py), [`hubofhubs/body/example_matching/masking.py`](../../example_matching/masking.py) and 105 more

### Top implementations of Index by meaning

| Implementation | Result | In use |
|---|---|---|
| Qdrant Vector Store (`qdrant`) | not measured | selected |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-index-by-meaning)**. Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Local Card Store](SPECS.md#store-and-find-cardslocal_card_store)** | `store-and-find-cards:local_card_store` | Keeps the hub's cards in SQLite, in memory or in one file; search matches every word of the query as a substring. | [`cardstore.py`](cardstore.py) | selected | none |
| **[Qdrant Vector Store](SPECS.md#index-by-meaningqdrant)** | `index-by-meaning:qdrant` | Embeds each item and keeps it as a point of one Qdrant collection (embedded on disk or on a server) with the scope as a payload filter; sync re-embeds only the items whose fingerprint changed, and a search embeds the query and ranks by cosine closeness. Settings (collection prefix, default folder, seeded-card scope, embed batch size and length cap) come in as a VectorStoreSettings value. | [`qdrant_store.py`](qdrant_store.py) | selected | none |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-store-and-find-cards):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use. (leader `local_card_store`, 35 of 35 cases)
- **[Measure implementations on real cases](SPECS.md#metric-for-index-by-meaning):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.

## Where to go next

- Up: [hubofhubs/body/internal_context](../README.md)
- Intent: [The Body](../../README.md)
- Repository: [top README](../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
