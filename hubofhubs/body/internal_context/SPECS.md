# Specifications of internal_context

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [The Body](../SPECS.md#body)

## Solutions

### give-the-ai-a-systems-internal-context

<!-- esoi-base: name=db1cd176 approach=c7bca929 purpose=e971af2d description=58257a44 out_of_scope=2e3665cf measures_of_success=cb5bd9ca milestones=5cf1cb18 parameters=1d870955 inputs=e944dbf1 outputs=227ab91b effects=a05c2e34 usage_notes=c40c7f12 application_question=6f529533 problem_ids=9869cd33 ideal_ids=ab2a0581 metric_ids=5c0b922b implementations=730d725c interface_name=92631a81 selected=730d725c authoritative_metric_id=5c0b922b milestones_sentence=464c911e -->

> Chosen now: [Declared Sources, Cards Kept and Built from Files](#give-the-ai-a-systems-internal-contextcomposition) (it is the one selected).

**Name:** Give the AI a system's internal context

**Approach:** Offer one declaration for each internal source, read it through the tool the declaration names, and keep what is read as cards; keep run records in a separate run store.

**Purpose:** Let the AI know what a particular system knows, without the hub being written for that system: the declaration of where its data lives and whether each source belongs to the system or to a person, the configuration its tools need, and the run record the flow writes.

**Description:** Declares where the system's data lives and which World tool reads it. The default is local files at a folder the system names, read through File Reading. A system that keeps its data elsewhere declares that instead, with its own tool, through an adapter. The Subconscious reads the system's context only through here, and the run record goes to the run store, apart from the kept cards.

**Out of scope:** Reading or writing files and operations (World tools do that), retaining or recalling memories (Long-Term Memory does that), choosing the context a request needs (Subconscious does that) and proposing cards from files (Cards From Files does that).

**Measures of success:** An internal source is declared once and its context reaches the AI.

**Milestones:**
- internal-source-declared [metric=metric-internal-context@tier-3]
  - **Sentence:** An internal source is declared once and its context reaches the AI (metric-internal-context).

**Parameters:**
- read_limit (how many cards a read returns, 5 when none is given)
- run_list_limit (how many earlier runs are listed, 10 when none is given)

**Inputs:**
- query (a query)
- cards_to_keep (the cards to keep)
- data_declaration (the system's declaration of where its data lives)

**Outputs:**
- declared_sources (the declared sources of the system's data)
- matching_cards (the cards that match a query)
- readable_items (every readable item as text by id)
- run_record_id (the run record id)

**Effects:** delegated_calls (reads and writes nothing itself: it calls the entry points of the parts it uses)

**Usage notes:** `hubofhubs.run("give-the-ai-a-systems-internal-context", "rust release")` returns the matching cards; `corpus` returns everything readable.

**Application question:** What do you want to look up in your system's own data, and does each source belong to the system or to a person?

**Problem ids:**
- [hprob-system-context-not-declared](../SPECS.md#hprob-system-context-not-declared) (System context not declared)

**Ideal ids:**
- [hideal-a-system-offers-its-own-context](../SPECS.md#hideal-a-system-offers-its-own-context) (A system offers its own context)

**Metric ids:**
- [metric-internal-context](#metric-for-give-the-ai-a-systems-internal-context)

**Implementations:**
- [composition](#give-the-ai-a-systems-internal-contextcomposition) (Declared Sources, Cards Kept and Built from Files)

**Interface name:** InternalContexting

**Selected:** [composition](#give-the-ai-a-systems-internal-contextcomposition) (Declared Sources, Cards Kept and Built from Files)

**Authoritative metric id:** [metric-internal-context](#metric-for-give-the-ai-a-systems-internal-context)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Knowledge:** text` to fill one): Knowledge, Tags.

## Implementations

### give-the-ai-a-systems-internal-context:composition

<!-- esoi-base: name=e1455d5f description=e6379b05 advantages=6402207c disadvantages=bb1a6ff4 artifacts=a5ebda44 solution_id=425e28cb uses_solution_ids=9597b409 -->

**Name:** Declared Sources, Cards Kept and Built from Files

**Description:** Reads a system's declared data through the Card Store and proposes cards through Cards From Files.

**Advantages:** Defaults to local files at a standard location.

**Disadvantages:** Only the local card store and card builders exist.

**Artifacts:**
- [hubofhubs/body/internal_context/flow.py](flow.py)

**Solution id:** [give-the-ai-a-systems-internal-context](#give-the-ai-a-systems-internal-context) (Give the AI a system's internal context)

**Uses solution ids:**
- [store-and-find-cards](card_store/SPECS.md#store-and-find-cards) (Store and find cards)
- [read-files-within-a-folder](../../world/tools/file_reading/SPECS.md#read-files-within-a-folder) (Read files within a folder)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

## Metrics

### Metric for Give the AI a system's internal context

<!-- esoi-base: purpose=0ef4ce45 limitations=13fd8892 cascading_conditionals=b138bf67 formula=99ce181c solution_ids=425e28cb measuring_solution_ids=ef3edf3e ideal_ids=ab2a0581 parent_metric_ids=dc04f5fc -->

**Metric id:** metric-internal-context · **Measures:** [give-the-ai-a-systems-internal-context](#give-the-ai-a-systems-internal-context)

**Formula:** [(measurement-harness, 0.5), (scripted-check, 0.5)]

> **Measured by:**
>
> - **measurement-harness** ([measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness))
> - **scripted-check** ([scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check))

**Purpose:** An internal source is declared once and its context reaches the AI. Draft: no cases or runs exist yet.

**Limitations:** Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:**
- idea [kind=idea | scale=default | tier=1]
- offline [real=no | gate=all-pass | tier=2]
- one [sample=sample:1 | real=yes | gate=all-pass | tier=3]

**Solution ids:**
- [give-the-ai-a-systems-internal-context](#give-the-ai-a-systems-internal-context) (Give the AI a system's internal context)

**Measuring solution ids:**
- [measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)

**Ideal ids:**
- [hideal-a-system-offers-its-own-context](../SPECS.md#hideal-a-system-offers-its-own-context) (A system offers its own context)

**Parent metric ids:**
- [metric-the-body](../../SPECS.md#metric-for-fit-the-hub-to-a-system)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters, Command.
