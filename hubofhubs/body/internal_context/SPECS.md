# Specifications of internal_context

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [The form and internal context of a system](../SPECS.md#body)

## Solutions

### internal-context

<!-- esoi-base: name=dde41799 description=58257a44 purpose=e971af2d approach=c7bca929 out_of_scope=2e3665cf measures_of_success=cb5bd9ca milestones=5cf1cb18 parameters=29554c66 inputs=13019bbb outputs=2909914b effects=f798d6d9 usage_notes=4b5605e9 application_question=6f529533 problem_ids=9869cd33 ideal_ids=ab2a0581 metric_ids=5c0b922b implementations=730d725c interface_name=92631a81 selected=730d725c authoritative_metric_id=5c0b922b delegates_to=2f8207f7 milestones_sentence=464c911e -->

> Chosen now: [Declared sources, cards kept and built from files](#internal-contextcomposition) (it is the one selected).

**Name**: Internal Context

**Description**: Declares where the system's data lives and which World tool reads it. The default is local files at a folder the system names, read through File Reading. A system that keeps its data elsewhere declares that instead, with its own tool, through an adapter. The Subconscious reads the system's context only through here, and the run record goes to the run store, apart from the kept cards.

**Purpose**: Let the AI know what a particular system knows, without the hub being written for that system: the declaration of where its data lives and whether each source belongs to the system or to a person, the configuration its tools need, and the run record the flow writes.

**Approach**: Offer one declaration for each internal source, read it through the tool the declaration names, and keep what is read as cards; keep run records in a separate run store.

**Out of scope**: Reading or writing files and operations (World tools do that), retaining or recalling memories (Long-Term Memory does that), choosing the context a request needs (Subconscious does that) and proposing cards from files (Cards From Files does that).

**Measures of success**: An internal source is declared once and its context reaches the AI.

**Milestones**:
- internal-source-declared [metric=metric-internal-context@tier-3]
  - **Sentence**: An internal source is declared once and its context reaches the AI (metric-internal-context).

**Parameters**: How many cards a read returns (5 when none is given), and how many earlier runs are listed (10 when none is given).

**Inputs**: A query, the cards to keep, and the system's declaration of where its data lives.

**Outputs**: The declared sources of the system's data, the cards that match a query, every readable item as text by id, and the run record id.

**Effects**: Reads and writes nothing itself: it calls the entry points of the parts it uses.

**Usage notes**: `hubofhubs.run("internal-context", "rust release")` returns the matching cards; `corpus` returns everything readable.

**Application question**: What do you want to look up in your system's own data, and does each source belong to the system or to a person?

**Problem ids**:
- [hprob-system-context-not-declared](../SPECS.md#hprob-system-context-not-declared) (System context not declared)

**Ideal ids**:
- [hideal-a-system-offers-its-own-context](../SPECS.md#hideal-a-system-offers-its-own-context) (A system offers its own context)

**Metric ids**:
- [metric-internal-context](#metric-internal-context)

**Implementations**:
- [composition](#internal-contextcomposition) (Declared sources, cards kept and built from files)

**Interface name**: InternalContexting

**Selected**: [composition](#internal-contextcomposition) (Declared sources, cards kept and built from files)

**Authoritative metric id**: [metric-internal-context](#metric-internal-context)

**Delegates to**:
- [read-files](../../world/tools/file_reading/SPECS.md#read-files) (File Reading)
- [card-store](card_store/SPECS.md#card-store) (Card Store)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Knowledge**: text` to fill one): Knowledge, Tags, Change driver.

## Implementations

### internal-context:composition

<!-- esoi-base: solution_id=4fe70674 name=e1c664e4 description=e6379b05 advantages=6402207c disadvantages=bb1a6ff4 artifacts=a5ebda44 uses_solution_ids=4c1f88ec -->

**Solution id**: [internal-context](#internal-context) (Internal Context)

**Name**: Declared sources, cards kept and built from files

**Description**: Reads a system's declared data through the Card Store and proposes cards through Cards From Files.

**Advantages**: Defaults to local files at a standard location.

**Disadvantages**: Only the local card store and card builders exist.

**Artifacts**:
- [hubofhubs/body/internal_context/flow.py](flow.py)

**Uses solution ids**:
- [card-store](card_store/SPECS.md#card-store) (Card Store)
- [read-files](../../world/tools/file_reading/SPECS.md#read-files) (File Reading)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent.

## Metrics

### metric-internal-context

<!-- esoi-base: record=0ef4ce45 cascading_conditionals=b138bf67 solution_ids=4fe70674 measuring_solution_ids=ef3edf3e parameters=56d09eb3 ideal_ids=ab2a0581 parent_metric_ids=dc04f5fc -->

**Name**:

**Purpose**:

**Record**: An internal source is declared once and its context reaches the AI. Draft: no cases or runs exist yet.

**Cascading conditionals**:
- idea [kind=idea | scale=default | tier=1]
- offline [real=no | gate=all-pass | tier=2]
- one [sample=sample:1 | real=yes | gate=all-pass | tier=3]

**Solution ids**:
- [internal-context](#internal-context) (Internal Context)

**Measuring solution ids**:
- [measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)

**Parameters**: {"measurement-harness": "Draft, no cases or runs yet. The intended pass rule: an internal source is declared once and its context reaches the AI.", "scripted-check": "Promise: one declaration of an internal source makes its context reach the AI. No scripts are written yet, so the clause is reported as unscripted."}

**Ideal ids**:
- [hideal-a-system-offers-its-own-context](../SPECS.md#hideal-a-system-offers-its-own-context) (A system offers its own context)

**Parent metric ids**:
- [metric-the-body](../../SPECS.md#metric-the-body)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration, Command.
