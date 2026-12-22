# Specifications of body

**The Body**
*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Parent intent: [The Best Parts for AI Intelligence, Assembled and Proven](../../esoi/SPECS.md#hub-of-hubs)

## Intent

### body

<!-- esoi-base: name=a3426b4e vision_statement=f5becc4b opportunities=11a4a121 solution_coherence=bd760bc2 implements=cc276d25 artifacts=080c313f disadvantages=3da9c4fc advantages=78f6ce55 description=3479f62f -->

**Name:** The Body

**Vision statement:** The AI system fits the particular system it lives in.

**Opportunities:** A system's own data and the integrations it already runs change for reasons of their own, apart from the outside world and from model accuracy. If a system can declare its own sources instead of having parts rewritten for it, any product can adopt the hub.

**Solution coherence:** Body is the form of the system and the context that belongs to it, and it lets anyone apply the hub to their own system by declaring where the data lives, where requests come from and which enduring integrations the AI may use. Internal Context declares where the system's data lives, whether each source belongs to the system or to a person, and which outside tool reads it, keeps what the system knows in Card Store and keeps the run record. Intake Sources declares where the requests come from. Hands makes sure that the system's own AI tool registry, LLM platform and guardrails are accessible to the AI and used by it. Carry out a system's operations is how the AI then reads and changes the system: one list of what it may do, and a receipt for every call. Muscle Memory declares the common operations the system supports with the reply each one supports, and carries out a request that a model confirms is one of them, directly and in seconds, leaving every other request to the Mind. Example Matching finds, by nearness in meaning to labeled example requests, the few candidates that Muscle Memory puts to that confirmation, and it measures how often the right one is among them.

**Implements:** [fit-the-hub-to-a-system](../SPECS.md#fit-the-hub-to-a-system) (Fit the hub to a system)

**Artifacts:**
- [hubofhubs/body/flow.py](flow.py)

**Disadvantages:** A specification only: each second-level solution has its own implementations, and this one adds none.

**Advantages:** A system adopts the parts it needs and declares the rest.

**Description:** The form and internal context of a system. Describes the form of the system: where its data lives which enduring integrations the AI may use and which common operations it supports.

> Not filled in (add a line such as `**Solution diagram:** text` to fill one): Solution diagram.

## Problems

### hprob-system-context-not-declared

<!-- esoi-base: name=34b3469a description=6047c92d who_has_it=ea9fbb6c significance=4c84a12f impediment=71cfd6ec workarounds=bcc2f7e1 solution_ids=fa1e0289 ideal_ids=ab2a0581 parent_problem_ids=64e5f6f4 -->

**Name:** System context not declared

**Description:** A system's own knowledge, in its internal APIs, databases and local files, cannot be offered to the AI without code written for that system.

**Who has it:** Teams that apply the hub to a system of their own.

**Significance:** The AI then answers from the web and its model, and misses what the system itself knows.

**Impediment:** Each system keeps its knowledge in different places, formats and permissions.

**Workarounds:** Hand-written adapters inside each product.

**Solution ids:**
- [give-the-ai-a-systems-internal-context](internal_context/SPECS.md#give-the-ai-a-systems-internal-context) (Give the AI a system's internal context)
- [store-and-find-cards](internal_context/card_store/SPECS.md#store-and-find-cards) (Store and find cards)
- [declare-and-read-request-sources](intake_sources/SPECS.md#declare-and-read-request-sources) (Declare and read request sources)
- [index-by-meaning](internal_context/card_store/SPECS.md#index-by-meaning) (Index by meaning)

**Ideal ids:**
- [hideal-a-system-offers-its-own-context](#hideal-a-system-offers-its-own-context) (A system offers its own context)

**Parent problem ids:**
- [HP2](../SPECS.md#hp2) (Parts not compared on the job at hand)

> Not filled in (add a line such as `**Constraints:** text` to fill one): Constraints.

## Ideals

### hideal-a-system-offers-its-own-context

<!-- esoi-base: name=26cff895 principle=9e94cdee state_description=bb70575f hints_of_measurement=27290ab9 problem_ids=9869cd33 solution_ids=425e28cb parent_ideal_ids=f52f1be1 -->

**Name:** A system offers its own context

**Principle:** The AI can draw on everything a system knows, in any system, without code written for that system.

**State description:** The AI answers from what the system knows without code written for each system.

**Hints of measurement:** A new source is declared with no change to the hub's parts.

**Problem ids:**
- [hprob-system-context-not-declared](#hprob-system-context-not-declared) (System context not declared)

**Solution ids:**
- [give-the-ai-a-systems-internal-context](internal_context/SPECS.md#give-the-ai-a-systems-internal-context) (Give the AI a system's internal context)

**Parent ideal ids:**
- [HI4](../SPECS.md#hi4) (Swappable parts)
