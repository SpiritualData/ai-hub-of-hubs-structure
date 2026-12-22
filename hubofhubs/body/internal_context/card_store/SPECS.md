# Specifications of card_store

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [The Body](../../SPECS.md#body)

## Solutions

### store-and-find-cards

<!-- esoi-base: name=d20d760f approach=0568a8cc purpose=04b69f34 description=028f8553 out_of_scope=939a5881 measures_of_success=5a1631d3 milestones=ec6d07ab parameters=67570e5e inputs=5e1b49f2 outputs=c2d103f5 effects=9e9d2865 usage_notes=2fed33c8 application_question=4b729f43 problem_ids=ccea97d8 ideal_ids=f52f1be1 metric_ids=17164dc4 implementations=7d297f1c interface_name=7995ded8 selected=7d297f1c authoritative_metric_id=17164dc4 milestones_sentence=365c0bd0 -->

> Chosen now: [Local Card Store](#store-and-find-cardslocal_card_store) (it is the one selected and the metric determines it best, 35 of 35 cases).

**Name:** Store and find cards

**Approach:** Store each card under its id and search by every word of the query.

**Purpose:** Keep cards and find them again.

**Description:** A small store that keeps cards, the hub's own memory unit, and finds them again by words or a tag.

**Out of scope:** Building the cards from files (Cards From Files does that) and choosing which cards a request needs (the Context Retriever does that).

**Measures of success:** Cards found again by words; nothing lost on a second add of the same id.

**Milestones:**
- case-passes-cards [metric=metric-card-store@tier-2]
  - **Sentence:** Every case passes: cards found again by words, nothing lost on a repeated add (metric-card-store).

**Parameters:**
- store_location (the store location, in memory or one SQLite file)
- search_limit (how many cards a search returns, 10 when none is given)

**Inputs:**
- card (a card to add)
- card_id (a card id)
- query (a query to search by)
- tag (an optional tag to go with the query)

**Outputs:**
- added_card_id (the id of an added card)
- card (a card, or nothing, for an id)
- matching_cards (the cards matching a query or a tag)
- deleted (whether a delete removed one)
- card_count (the count of cards)

**Effects:**
- card_writes (writes and deletes cards in the store, a SQLite file when one is named)
- no_other_reads (reads nothing else)

**Usage notes:** Default arm is local SQLite, in memory or one file. In a person's words it is asked for as: where cards are kept and found again, cards that are stale or out of date after files changed, refresh or replace what is kept, too many or duplicate cards.

**Application question:** Where should your cards be kept, and what do you want to save or look up in them?

**Problem ids:**
- [HP2](../../../SPECS.md#hp2) (Parts not compared on the job at hand)
- [HP5](../../../SPECS.md#hp5) (Parts not judged by what they add to the whole)
- [hprob-system-context-not-declared](../../SPECS.md#hprob-system-context-not-declared) (System context not declared)

**Ideal ids:**
- [HI4](../../../SPECS.md#hi4) (Swappable parts)

**Metric ids:**
- [metric-card-store](#metric-for-store-and-find-cards)

**Implementations:**
- [local_card_store](#store-and-find-cardslocal_card_store) (Local Card Store)

**Interface name:** CardStore

**Selected:** [local_card_store](#store-and-find-cardslocal_card_store) (Local Card Store)

**Authoritative metric id:** [metric-card-store](#metric-for-store-and-find-cards)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Knowledge:** text` to fill one): Knowledge, Tags.

### index-by-meaning

<!-- esoi-base: name=0d9d885a approach=a298b2df purpose=7717844d description=8fe3d2b3 out_of_scope=168d0f75 measures_of_success=23a43eb3 milestones=0ec92cca knowledge=6acc11b7 parameters=0d6caeab inputs=03e81e0f outputs=ec54d7a4 effects=f52da7dd usage_notes=94b62295 application_question=8656b43e problem_ids=ccea97d8 ideal_ids=f52f1be1 metric_ids=8dcb4f31 implementations=cfc35d18 interface_name=c547afb8 selected=cfc35d18 authoritative_metric_id=8dcb4f31 milestones_sentence=19263dbf -->

> Chosen now: [Qdrant Vector Store](#index-by-meaningqdrant) (it is the one selected).

**Name:** Index by meaning

**Approach:** Embeds each item and ranks stored items by how close their meaning is to the question.

**Purpose:** Helps a person or a run find the card or note they need by meaning, including when they ask in different words.

**Description:** A card is found by what it means, however the question is worded.

**Out of scope:** Looking up an exact identifier or literal string, which needs keyword or content search, keeping the record of the cards it indexes (store-and-find-cards does that) and choosing which cards a request reads (retrieve-context-within-a-token-budget does that).

**Measures of success:** The labelled card is among the first few results for most questions, mostly paraphrases, and median and tail latency stay under the interactive caps at the stated corpus size.

**Milestones:**
- labelled-card-among [metric=metric-index-by-meaning@tier-3]
  - **Sentence:** The labelled card is among the first three results for most questions, and median and tail query latency stay under the interactive caps at a fixed corpus size, measured against a Qdrant server.

**Knowledge:** Embedding only the start of a long item loses facts near its end, an incident pinned by a failing case. Latency of an embedded local store is not the latency of a networked server, and the local embedder is smaller than the deployed one. Multi-tenant isolation by payload filter is preferred over a collection per tenant.

**Parameters:** collection_prefix (collection prefix), storage (storage path or server url), embedder (embedder and vector size), per_call (per-call scope and number of results)

**Inputs:** search_input (a query string and optional scope for search), upsert_input (item dictionaries with id, text, payload and fingerprint for upsert and sync)

**Outputs:** search_hits (ranked hits with id, score, text and payload for search), counts (counts for sync and count), deleted_count (the number deleted for eviction)

**Effects:** write_points (writes embedded points to the collection and re-embeds only items whose fingerprint changed), never_raises (never raises, returning empty or zero on error)

**Usage notes:** Call sync on every run to keep the index fresh, pass a scope so private points stay private, and treat unscoped points as shared. Add a second store by implementing the protocol.

**Application question:** What do you want to find by meaning, and how many results do you want back?

**Problem ids:**
- [HP2](../../../SPECS.md#hp2) (Parts not compared on the job at hand)
- [HP5](../../../SPECS.md#hp5) (Parts not judged by what they add to the whole)
- [hprob-system-context-not-declared](../../SPECS.md#hprob-system-context-not-declared) (System context not declared)

**Ideal ids:**
- [HI4](../../../SPECS.md#hi4) (Swappable parts)

**Metric ids:**
- [metric-index-by-meaning](#metric-for-index-by-meaning)

**Implementations:**
- [qdrant](#index-by-meaningqdrant) (Qdrant Vector Store)

**Interface name:** MeaningIndexing

**Selected:** [qdrant](#index-by-meaningqdrant) (Qdrant Vector Store)

**Authoritative metric id:** [metric-index-by-meaning](#metric-for-index-by-meaning)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Tags:** text` to fill one): Tags.

## Implementations

### store-and-find-cards:local_card_store

<!-- esoi-base: name=d918dd7a description=a29a4d66 advantages=95dc867e disadvantages=ba8690d7 artifacts=ab29755b solution_id=7fdda0d1 -->

**Name:** Local Card Store

**Description:** Keeps the hub's cards in SQLite, in memory or in one file; search matches every word of the query as a substring.

**Advantages:** Standard library only, offline and deterministic.

**Disadvantages:** No ranking and no embeddings, and a linear scan, so it is for small stores.

**Artifacts:**
- [hubofhubs/body/internal_context/card_store/cardstore.py](cardstore.py)

**Solution id:** [store-and-find-cards](#store-and-find-cards) (Store and find cards)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### index-by-meaning:qdrant

<!-- esoi-base: name=b381f994 description=1c139177 advantages=e694e674 disadvantages=7b78360e artifacts=9d9fc79b solution_id=d838e880 -->

**Name:** Qdrant Vector Store

**Description:** Embeds each item and keeps it as a point of one Qdrant collection (embedded on disk or on a server) with the scope as a payload filter; sync re-embeds only the items whose fingerprint changed, and a search embeds the query and ranks by cosine closeness. Settings (collection prefix, default folder, seeded-card scope, embed batch size and length cap) come in as a VectorStoreSettings value.

**Advantages:** Real vector search with no server needed, scoped so private points stay private, and incremental so a run pays only for what changed.

**Disadvantages:** Needs the qdrant extra (qdrant-client, fastembed); the local model is small, so long items are embedded from their start only (the length cap), and an embedded store is not a networked one.

**Artifacts:**
- [hubofhubs/body/internal_context/card_store/qdrant_store.py](qdrant_store.py)

**Solution id:** [index-by-meaning](#index-by-meaning) (Index by meaning)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

## Metrics

### Metric for Store and find cards

<!-- esoi-base: purpose=cc70f39e limitations=13fd8892 cascading_conditionals=4a64665a formula=1f00d1f7 cascading_conditionals_when=5eb58bbe solution_ids=7fdda0d1 measuring_solution_ids=3fbb6d3b ideal_ids=f52f1be1 command=d6828cbd parent_metric_ids=5c0b922b -->

**Metric id:** metric-card-store · **Measures:** [store-and-find-cards](#store-and-find-cards)

**Formula:** [(measurement-harness, 0.3333), (scripted-check, 0.3333), (resource-metering, 0.3333)]

> **Measured by:**
>
> - **measurement-harness** ([measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness))
> - **scripted-check** ([scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check))
> - **resource-metering** ([resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering))

**Purpose:** Cases passed over written add and search sequences. Cannot see: Does not test scale or several writers at once.

**Limitations:** Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:**
- offline [sample=full | real=no | gate=all-pass | tier=2]
  - **When:** hubofhubs/body/internal_context/card_store/tests/test_cardstore.py passes and the written add and search cases pass; the store calls no model, so the whole set runs at no cost

**Solution ids:**
- [store-and-find-cards](#store-and-find-cards) (Store and find cards)

**Measuring solution ids:**
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)
- [resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)

**Ideal ids:**
- [HI4](../../../SPECS.md#hi4) (Swappable parts)

**Command:** esoi run card_store --impl local_card_store

**Parent metric ids:**
- [metric-internal-context](../SPECS.md#metric-for-give-the-ai-a-systems-internal-context)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters.

### Metric for Index by meaning

<!-- esoi-base: purpose=ecb079da cascading_conditionals=2b4e5f28 formula=898aec96 solution_ids=d838e880 measuring_solution_ids=54af77c5 parent_metric_ids=5c0b922b -->

**Metric id:** metric-index-by-meaning · **Measures:** [index-by-meaning](#index-by-meaning)

**Formula:** [(measurement-harness, 0.5), (reference-set-check, 0.5)]

> **Measured by:**
>
> - **measurement-harness** ([measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness))
> - **reference-set-check** ([reference-set-check](../../../self/integrity/measuring_methods/SPECS.md#reference-set-check))

**Purpose:** Draft: no cases or runs exist in this repository yet. Quest AI Runner measures the arm on its own labelled cards (vector_recall: the pass rate, passed cases out of cases run, with the recorded cost as the tie-break); this repository takes the measure over when the cases move here.

**Cascading conditionals:**
- idea [kind=idea | scale=default | tier=1]
- offline [sample=full | real=no | gate=all-pass | tier=2]
- one [sample=sample:1 | real=yes | gate=all-pass | tier=3]

**Solution ids:**
- [index-by-meaning](#index-by-meaning) (Index by meaning)

**Measuring solution ids:**
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [reference-set-check](../../../self/integrity/measuring_methods/SPECS.md#reference-set-check)

**Parent metric ids:**
- [metric-internal-context](../SPECS.md#metric-for-give-the-ai-a-systems-internal-context)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Limitations, Expiration, Parameters, Ideal ids, Command.
