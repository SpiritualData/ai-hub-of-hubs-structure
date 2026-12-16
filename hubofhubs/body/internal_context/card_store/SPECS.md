# Specifications of card_store

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [The form and internal context of a system](../../SPECS.md#body)

## Solutions

### card-store

<!-- esoi-base: name=3706b57f description=028f8553 purpose=04b69f34 approach=0568a8cc out_of_scope=939a5881 measures_of_success=5a1631d3 milestones=ec6d07ab parameters=bf9dd576 inputs=7e9af608 outputs=33756a37 effects=66200b63 usage_notes=2fed33c8 application_question=4b729f43 problem_ids=ccea97d8 ideal_ids=f52f1be1 metric_ids=17164dc4 implementations=7d297f1c interface_name=7995ded8 selected=7d297f1c authoritative_metric_id=17164dc4 delegates_to=cb154c6e milestones_sentence=365c0bd0 -->

> Chosen now: [Local card store](#card-storelocal_card_store) (it is the one selected and the metric determines it best, 35 of 35 cases).

**Name**: Card Store

**Description**: A small store that keeps cards, the hub's own memory unit, and finds them again by words or a tag.

**Purpose**: Keep cards and find them again.

**Approach**: Store each card under its id and search by every word of the query.

**Out of scope**: Building the cards from files (Cards From Files does that) and choosing which cards a request needs (the Context Retriever does that).

**Measures of success**: Cards found again by words; nothing lost on a second add of the same id.

**Milestones**:
- case-passes-cards [metric=metric-card-store@tier-2]
  - **Sentence**: Every case passes: cards found again by words, nothing lost on a repeated add (metric-card-store).

**Parameters**: The store location (in memory or one SQLite file), and how many cards a search returns (10 when none is given).

**Inputs**: A card to add, a card id, and a query with an optional tag.

**Outputs**: The id of an added card, a card or nothing for an id, the cards matching a query or a tag, whether a delete removed one, and the count.

**Effects**: Writes and deletes cards in the store (a SQLite file when one is named); reads nothing else.

**Usage notes**: Default arm is local SQLite, in memory or one file. In a person's words it is asked for as: where cards are kept and found again, cards that are stale or out of date after files changed, refresh or replace what is kept, too many or duplicate cards.

**Application question**: Where should your cards be kept, and what do you want to save or look up in them?

**Problem ids**:
- [HP2](../../../SPECS.md#hp2) (Parts not compared on the job at hand)
- [HP5](../../../SPECS.md#hp5) (Parts not judged by what they add to the whole)
- [hprob-system-context-not-declared](../../SPECS.md#hprob-system-context-not-declared) (System context not declared)

**Ideal ids**:
- [HI4](../../../SPECS.md#hi4) (Swappable parts)

**Metric ids**:
- [metric-card-store](#metric-card-store)

**Implementations**:
- [local_card_store](#card-storelocal_card_store) (Local card store)

**Interface name**: CardStore

**Selected**: [local_card_store](#card-storelocal_card_store) (Local card store)

**Authoritative metric id**: [metric-card-store](#metric-card-store)

**Delegates to**:
- [cards-from-files](../../../intelligence/subconscious/local_file_context/cards_from_files/SPECS.md#cards-from-files) (Cards From Files)
- [context-retriever](../../../intelligence/subconscious/context_retriever/SPECS.md#context-retriever) (Context Retriever)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Knowledge**: text` to fill one): Knowledge, Tags, Change driver.

## Implementations

### card-store:local_card_store

<!-- esoi-base: solution_id=eb487a67 name=b59210bb description=a29a4d66 advantages=95dc867e disadvantages=ba8690d7 artifacts=ab29755b -->

**Solution id**: [card-store](#card-store) (Card Store)

**Name**: Local card store

**Description**: Keeps the hub's cards in SQLite, in memory or in one file; search matches every word of the query as a substring.

**Advantages**: Standard library only, offline and deterministic.

**Disadvantages**: No ranking and no embeddings, and a linear scan, so it is for small stores.

**Artifacts**:
- [hubofhubs/body/internal_context/card_store/cardstore.py](cardstore.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

## Metrics

### metric-card-store

<!-- esoi-base: record=cc70f39e cascading_conditionals=4a64665a cascading_conditionals_when=5eb58bbe solution_ids=eb487a67 measuring_solution_ids=3fbb6d3b parameters=98022874 ideal_ids=f52f1be1 command=d6828cbd parent_metric_ids=5c0b922b -->

**Name**:

**Purpose**:

**Record**: Cases passed over written add and search sequences. Cannot see: Does not test scale or several writers at once.

**Cascading conditionals**:
- offline [sample=full | real=no | gate=all-pass | tier=2]
  - **When**: hubofhubs/body/internal_context/card_store/tests/test_cardstore.py passes and the written add and search cases pass; the store calls no model, so the whole set runs at no cost

**Solution ids**:
- [card-store](#card-store) (Card Store)

**Measuring solution ids**:
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)
- [resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)

**Parameters**: {"measurement-harness": "A case passes when a card that was added is found again by its words and adding the same id twice loses nothing, over written add and search sequences.", "scripted-check": "Promises: an added card is found again by its words; adding an id twice loses nothing. One script per written sequence. Held-out scripts, written after the implementation last changed by someone other than its implementer: none recorded yet. A script that involves timing, injected failure or concurrency is repeated and fails if its runs disagree. A clause with no script is reported.", "resource-metering": "Per case at most $0.001 and 1 seconds ([balance.card_store] in esoi.toml); an arm that spends the whole of either gets zero for it."}

**Ideal ids**:
- [HI4](../../../SPECS.md#hi4) (Swappable parts)

**Command**: esoi run card_store --impl local_card_store

**Parent metric ids**:
- [metric-internal-context](../SPECS.md#metric-internal-context)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration.
