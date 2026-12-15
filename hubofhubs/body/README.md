# The form and internal context of a system

**Vision statement:** The AI system fits the particular system it lives in.

Breadcrumb: [Top](../../esoi/README.md) > The form and internal context of a system

This sub-intent is an implementation of the solution `the-body` of its parent intent [`hub-of-hubs`](../../esoi/README.md). Opportunities: A system's own data and the integrations it already runs change for reasons of their own, apart from the outside world and from model accuracy. If a system can declare its own sources instead of having parts rewritten for it, any product can adopt the hub.

## How the solutions fit together

Body is the form of the system and the context that belongs to it, and it lets anyone apply the hub to their own system by declaring where the data lives, where requests come from and which enduring integrations the AI may use. Internal Context declares where the system's data lives, whether each source belongs to the system or to a person, and which outside tool reads it, keeps what the system knows in Card Store and keeps the run record. Intake Sources declares where the requests come from. Hands makes sure that the system's own AI tool registry, LLM platform and guardrails are accessible to the AI and used by it. Muscle Memory declares the common operations the system supports with the reply each one supports, and carries out a request that a model confirms is one of them, directly and in seconds, leaving every other request to the Mind. Example Matching finds, by nearness in meaning to labeled example requests, the few candidates that Muscle Memory puts to that confirmation, and it measures how often the right one is among them.

## Diagram

An arrow runs from the solution that provides to the solution that builds on it; its label is what the provider outputs.

```mermaid
flowchart LR
    s0["Internal Context<br/><i>internal-context</i>"]
    s1["Card Store<br/><i>card-store</i>"]
    s1 -->|"The id of an added card, a card or nothing for an id, the cards matching a query or a tag, whether a delete removed one, and the count"| s0
```

## One level below

This intent is implemented by the sub-intents and solutions below it; each shows whether it goes deeper.

- [Example Matching](example_matching/README.md) (solution with implementations): Give a system the few labels a request most likely asks for, from how people have really worded such requests.
- [Hands](hands/README.md) (solution with implementations): Make the integrations a system already depends on accessible to the AI and actually used.
- [Intake Sources](intake_sources/README.md) (solution with implementations): Let a system say where its requests come from and read them, without the hub being written for that system.
- [Internal Context](internal_context/README.md) (solution with implementations and parts below it): Let the AI know what a particular system knows, without the hub being written for that system: the declaration of where its data lives and whether each source belongs to the system or to a person, the configuration its tools need, and the run record the flow writes.
- [Muscle Memory](muscle_memory/README.md) (solution with implementations): Let a common request be answered by the operation the system already supports for it, with the reply it supports, instead of being planned or coded again.

## Solutions at a glance

| Solution | Handle | Entry call | Selected implementation | Metric |
|---|---|---|---|---|
| Example Matching: Embed a request the same way as the labeled examples, rank each label by its nearest examples, return the few best labels as candidates, and hold the example set to a measured share of fresh requests whose label is among them. | `example-matching` | `hubofhubs.run("example-matching", {'request': 'what is on my schedule tomorrow?'})` | Vote of the nearest three (`voted_examples`) | Right label among the candidates |
| Hands: Read the system's declaration of its integrations, check that each is reachable by the AI, and report the ones that are declared but unused. | `hands` | `hubofhubs.run("hands", '')` | Declared and used (`declared_and_used`) | Declared integrations are reachable and used |
| Intake Sources: Offer one adapter shape for a source of requests (list the sources, pull what waits at one, each handed over once) and let a system declare its own adapter; the hub ships a folder queue. | `intake-sources` | `hubofhubs.run("intake-sources", {'source': '', 'limit': 10})` | Folder of queued requests (`folder_queue`) | Requests read from a declared source, once |
| Internal Context: Offer one declaration for each internal source, read it through the tool the declaration names, and keep what is read as cards; keep run records in a separate run store. | `internal-context` | `hubofhubs.run("internal-context", 'rust release')` | Declared sources, cards kept and built from files (`composition`) | An internal source reaches the AI through one declaration |
| Muscle Memory: Declare each operation a system practices with the requests it serves, its steps, its reply and how it is corrected or undone; confirm with one model call which operation a request asks for and what it needs, ask only for what is missing, carry it out directly or hold it for the person's approval, and leave everything else to the Mind. | `muscle-memory` | `hubofhubs.run("muscle-memory", {'request': 'what is on my schedule tomorrow?'})` | Declared operations by wording (`declared_operations`) | Practiced requests carried out directly, rightly and fast |
| Card Store: Store each card under its id and search by every word of the query. | `card-store` | `hubofhubs.run("card-store", 'rust release')` | Local card store (`local_card_store`) | Cards found again, none lost |

## Problems and ideals

**Problems**

- System context not declared (`hprob-system-context-not-declared`): A system's own knowledge, in its internal APIs, databases and local files, cannot be offered to the AI without code written for that system.
- A request is matched to examples with nothing measured (`hprob-request-matched-to-examples-unmeasured`): A product matches a person's request to labeled example requests by nearness in meaning, yet whether the right label is among the candidates stays unknown until a person is served wrongly.
- App connections rebuilt by every product (`HP7`): Many products rebuild each app connection (calendar, drive, notes, chat) with their own screen, storage and tool code, so a new app costs code in every layer and often arrives months after hubs list it.
- One integration needs several hubs (`hprob-one-integration-needs-several-hubs`): An app connection (a calendar, a drive, a chat) is often served better by several hubs combined than by any one, but a product usually wires a single hub and hand-writes the rest.
- Enduring integrations unused (`hprob-enduring-integrations-unused`): A system often already has enduring integrations, such as its own AI tool registry, LLM platform and guardrails, and the AI cannot reach them or does not use them.
- A common request is planned from scratch each time (`hprob-common-request-replanned-each-time`): A request the system handles every day, such as asking what is on tomorrow's schedule, is planned again by the model or coded again by a person each time, even though the system already has an operation that serves it and a known reply.

**Ideals**

- A system offers its own context (`hideal-a-system-offers-its-own-context`): The AI can draw on everything a system knows, in any system, without code written for that system.
- Dependable candidates (`hideal-dependable-candidates`): The label a request asks for is among the few candidates nearest it in meaning.
- Every connected app fully usable (`hideal-hubs-combined-per-integration`): Each app a user connects offers everything the AI may do with it, and a new app needs no new code.
- Enduring integrations reach the AI (`hideal-enduring-integrations-reach-the-ai`): The integrations a system already governs are accessible to the AI and used by it.
- A common request runs its practiced operation (`hideal-a-common-request-runs-its-practiced-operation`): A request the system already supports is carried out by its practiced operation, and the conscious step is only choosing the goal.

## Metrics and their leaders

- Right label among the candidates (`metric-example-matching`): Ensures the label a request asks for is among the few candidates found by meaning, on requests that are not copies of any example, so whatever decides next chooses from the right short list.: leader `voted_examples`, 94 of 96 cases
- Declared integrations are reachable and used (`metric-hands-integrations-used`): Every enduring integration a system declares is reachable by the AI, and one that is declared but never used is reported.: leader `declared_and_used`, 8 of 8 cases
- Requests read from a declared source, once (`metric-intake-sources`): An adapter hands over each waiting request once, skips what is not a request and leaves the rest of the source alone.
- An internal source reaches the AI through one declaration (`metric-internal-context`): An internal source is declared once and its context reaches the AI.
- Practiced requests carried out directly, rightly and fast (`metric-muscle-memory`): Ensures a request a system practices is carried out directly, in seconds, and only when it was what the request asked for, so everyday requests stay cheap and the Mind is kept for what is new.: leader `declared_operations`, 20 of 20 cases
- Cards found again, none lost (`metric-card-store`): A card that was added is found again by its words, and adding the same id twice loses nothing.: leader `local_card_store`, 35 of 35 cases

## Where to go next

- Parent intent: [The best parts for AI intelligence, assembled and proven](../../esoi/README.md)
- Repository: [top README](../../README.md)
- Specifications beside the code: [hubofhubs/body/example_matching](example_matching/README.md), [hubofhubs/body/hands](hands/README.md), [hubofhubs/body/intake_sources](intake_sources/README.md), [hubofhubs/body/internal_context](internal_context/README.md), [hubofhubs/body/muscle_memory](muscle_memory/README.md), [hubofhubs/body/internal_context/card_store](internal_context/card_store/README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)
- Specifications: [intent.csv](intent.csv), [problems.csv](problems.csv), [ideals.csv](ideals.csv)
- This intent's solutions, problems and ideals are kept in the folders beside the code listed above; `esoi specs where ID` names the file of any specification
- Diagram page: [diagram.md](diagram.md)

---

## The full specifications

### Problems

- System context not declared (`hprob-system-context-not-declared`): A system's own knowledge, in its internal APIs, databases and local files, cannot be offered to the AI without code written for that system.
- A request is matched to examples with nothing measured (`hprob-request-matched-to-examples-unmeasured`): A product matches a person's request to labeled example requests by nearness in meaning, yet whether the right label is among the candidates stays unknown until a person is served wrongly.
- App connections rebuilt by every product (`HP7`): Many products rebuild each app connection (calendar, drive, notes, chat) with their own screen, storage and tool code, so a new app costs code in every layer and often arrives months after hubs list it.
- One integration needs several hubs (`hprob-one-integration-needs-several-hubs`): An app connection (a calendar, a drive, a chat) is often served better by several hubs combined than by any one, but a product usually wires a single hub and hand-writes the rest.
- Enduring integrations unused (`hprob-enduring-integrations-unused`): A system often already has enduring integrations, such as its own AI tool registry, LLM platform and guardrails, and the AI cannot reach them or does not use them.
- A common request is planned from scratch each time (`hprob-common-request-replanned-each-time`): A request the system handles every day, such as asking what is on tomorrow's schedule, is planned again by the model or coded again by a person each time, even though the system already has an operation that serves it and a known reply.

### Ideals

- A system offers its own context (`hideal-a-system-offers-its-own-context`): The AI can draw on everything a system knows, in any system, without code written for that system.
- Dependable candidates (`hideal-dependable-candidates`): The label a request asks for is among the few candidates nearest it in meaning.
- Every connected app fully usable (`hideal-hubs-combined-per-integration`): Each app a user connects offers everything the AI may do with it, and a new app needs no new code.
- Enduring integrations reach the AI (`hideal-enduring-integrations-reach-the-ai`): The integrations a system already governs are accessible to the AI and used by it.
- A common request runs its practiced operation (`hideal-a-common-request-runs-its-practiced-operation`): A request the system already supports is carried out by its practiced operation, and the conscious step is only choosing the goal.

### Solutions

| Solution | Handle | Selected | Metric |
|---|---|---|---|
| Example Matching: Embed a request the same way as the labeled examples, rank each label by its nearest examples, return the few best labels as candidates, and hold the example set to a measured share of fresh requests whose label is among them. | `example-matching` | Vote of the nearest three (`voted_examples`) | Right label among the candidates |
| Hands: Read the system's declaration of its integrations, check that each is reachable by the AI, and report the ones that are declared but unused. | `hands` | Declared and used (`declared_and_used`) | Declared integrations are reachable and used |
| Intake Sources: Offer one adapter shape for a source of requests (list the sources, pull what waits at one, each handed over once) and let a system declare its own adapter; the hub ships a folder queue. | `intake-sources` | Folder of queued requests (`folder_queue`) | Requests read from a declared source, once |
| Internal Context: Offer one declaration for each internal source, read it through the tool the declaration names, and keep what is read as cards; keep run records in a separate run store. | `internal-context` | Declared sources, cards kept and built from files (`composition`) | An internal source reaches the AI through one declaration |
| Muscle Memory: Declare each operation a system practices with the requests it serves, its steps, its reply and how it is corrected or undone; confirm with one model call which operation a request asks for and what it needs, ask only for what is missing, carry it out directly or hold it for the person's approval, and leave everything else to the Mind. | `muscle-memory` | Declared operations by wording (`declared_operations`) | Practiced requests carried out directly, rightly and fast |
| Card Store: Store each card under its id and search by every word of the query. | `card-store` | Local card store (`local_card_store`) | Cards found again, none lost |

### Implementations

| Implementation | Handle | Where | Sub-intent |
|---|---|---|---|
| One nearest example | `example-matching:nearest_example` | [hubofhubs/body/example_matching/nearest_example.py](example_matching/nearest_example.py) |  |
| Vote of the nearest three | `example-matching:voted_examples` | [hubofhubs/body/example_matching/voted_examples.py](example_matching/voted_examples.py) |  |
| Nearest example over masked requests | `example-matching:masked_examples` | [hubofhubs/body/example_matching/masked_examples.py](example_matching/masked_examples.py) |  |
| Plain and masked rankings fused | `example-matching:fused_masked_examples` | [hubofhubs/body/example_matching/masked_examples.py](example_matching/masked_examples.py) |  |
| Declaration only | `hands:declaration_only` | [hubofhubs/body/hands/integrations.py](hands/integrations.py) |  |
| Declared and used | `hands:declared_and_used` | [hubofhubs/body/hands/integrations.py](hands/integrations.py) |  |
| Folder of queued requests | `intake-sources:folder_queue` | [hubofhubs/body/intake_sources/queue.py](intake_sources/queue.py) |  |
| Declared sources, cards kept and built from files | `internal-context:composition` | [hubofhubs/body/internal_context/flow.py](internal_context/flow.py) |  |
| Declared operations by wording | `muscle-memory:declared_operations` | [hubofhubs/body/muscle_memory/declared_operations.py](muscle_memory/declared_operations.py) |  |
| Nearest labeled examples | `muscle-memory:labeled_examples` | [hubofhubs/body/muscle_memory/labeled_examples.py](muscle_memory/labeled_examples.py) |  |
| Candidates confirmed by a model | `muscle-memory:confirmed_recall` | [hubofhubs/body/muscle_memory/confirmed_recall.py](muscle_memory/confirmed_recall.py) |  |
| Confirmed operation carried out directly | `muscle-memory:carried_out` | [hubofhubs/body/muscle_memory/carried_out.py](muscle_memory/carried_out.py) |  |
| Local card store | `card-store:local_card_store` | [hubofhubs/body/internal_context/card_store/cardstore.py](internal_context/card_store/cardstore.py) |  |

### Metrics

- Right label among the candidates (`metric-example-matching`): Ensures the label a request asks for is among the few candidates found by meaning, on requests that are not copies of any example, so whatever decides next chooses from the right short list.; `esoi run example_matching --impl nearest_example`
- Declared integrations are reachable and used (`metric-hands-integrations-used`): Every enduring integration a system declares is reachable by the AI, and one that is declared but never used is reported.; `esoi run hands --impl declared_and_used; esoi run hands --impl declaration_only`
- Requests read from a declared source, once (`metric-intake-sources`): An adapter hands over each waiting request once, skips what is not a request and leaves the rest of the source alone.; `python3 -m pytest tests/test_intake.py`
- An internal source reaches the AI through one declaration (`metric-internal-context`): An internal source is declared once and its context reaches the AI.; `none`
- Practiced requests carried out directly, rightly and fast (`metric-muscle-memory`): Ensures a request a system practices is carried out directly, in seconds, and only when it was what the request asked for, so everyday requests stay cheap and the Mind is kept for what is new.; `esoi run muscle_memory --impl declared_operations`
- Cards found again, none lost (`metric-card-store`): A card that was added is found again by its words, and adding the same id twice loses nothing.; `esoi run card_store --impl local_card_store`


*Generated from the CSV files beside this page by `esoi readmes`. Edit the CSV files, not this page.*
