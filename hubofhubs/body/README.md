# The Body

**Vision statement:** The AI system fits the particular system it lives in.

Breadcrumb: [Top](../../esoi/README.md) > The Body

This sub-intent is an implementation of the solution `fit-the-hub-to-a-system` of its parent intent [`hub-of-hubs`](../../esoi/README.md).

**Opportunities:** A system's own data and the integrations it already runs change for reasons of their own, apart from the outside world and from model accuracy. If a system can declare its own sources instead of having parts rewritten for it, any product can adopt the hub.

**Description:** The form and internal context of a system. Describes the form of the system: where its data lives which enduring integrations the AI may use and which common operations it supports.

**Advantages:** A system adopts the parts it needs and declares the rest.

**Disadvantages:** A specification only: each second-level solution has its own implementations, and this one adds none.

**Artifacts:** [hubofhubs/body/flow.py](flow.py)

## How the solutions fit together

Body is the form of the system and the context that belongs to it, and it lets anyone apply the hub to their own system by declaring where the data lives, where requests come from and which enduring integrations the AI may use. Internal Context declares where the system's data lives, whether each source belongs to the system or to a person, and which outside tool reads it, keeps what the system knows in Card Store and keeps the run record. Intake Sources declares where the requests come from. Hands makes sure that the system's own AI tool registry, LLM platform and guardrails are accessible to the AI and used by it. Carry out a system's operations is how the AI then reads and changes the system: one list of what it may do, and a receipt for every call. Muscle Memory declares the common operations the system supports with the reply each one supports, and carries out a request that a model confirms is one of them, directly and in seconds, leaving every other request to the Mind. Example Matching finds, by nearness in meaning to labeled example requests, the few candidates that Muscle Memory puts to that confirmation, and it measures how often the right one is among them.

## Diagram

Each arrow points to a solution that uses the outputs of the one it comes from, and its label names those outputs.

```mermaid
flowchart LR
    accTitle: How the solutions of The Body connect
    accDescr: 2 solutions and 1 arrow. Each arrow runs from a solution to one that uses what it gives. The list below the diagram says the same in words.
    s0["Give the AI a system's internal context<br/>(give-the-ai-a-systems-internal-context)"]
    s1["Store and find cards<br/>(store-and-find-cards)"]
    s1 -->|"added_card_id, card, matching_cards, deleted, card_count"| s0
```

The same in words:

- Store and find cards gives added card id, card, matching cards, deleted, card count to Give the AI a system's internal context

## Code view

Each solution as a function call: inputs by position, parameters by name, outputs on the left.

```python
candidates, report, misses, confused_label_pairs, thin_labels, labeled_logged_requests, reworded_requests = match_requests_to_labeled_examples(request, labeled_examples, vector_search, embedder, test_requests, logged_requests, label_purposes, candidate_limit=candidate_limit)
integration_status = make_integrations_accessible_to_the_ai(declared_integrations)
declared_sources, waiting_requests = declare_and_read_request_sources(source_name, read_limit=read_limit)
declared_sources, matching_cards, readable_items, run_record_id = give_the_ai_a_systems_internal_context(query, cards_to_keep, data_declaration, read_limit=read_limit, run_list_limit=run_list_limit)
carried_out_operation, held_operation, missing_value_question, not_practiced = answer_requests_with_practiced_operations(request, declared_operations, step_runner, confirmation_candidates=confirmation_candidates, approval_mode=approval_mode)
operations_offered, receipt = carry_out_a_systems_operations(request, person, subject, call, operations=operations, permission=permission)
added_card_id, card, matching_cards, deleted, card_count = store_and_find_cards(card, card_id, query, tag, store_location=store_location, search_limit=search_limit)
search_hits, counts, deleted_count = index_by_meaning(search_input, upsert_input, collection_prefix=collection_prefix, storage=storage, embedder=embedder, per_call=per_call)
```

## Problems and ideals

**Problems**

- **[System context not declared](SPECS.md#hprob-system-context-not-declared):** A system's own knowledge, in its internal APIs, databases and local files, cannot be offered to the AI without code written for that system.
- **[A request is matched to examples with nothing measured](example_matching/SPECS.md#hprob-request-matched-to-examples-unmeasured):** A product matches a person's request to labeled example requests by nearness in meaning, yet whether the right label is among the candidates stays unknown until a person is served wrongly.
- **[App connections rebuilt by every product](hands/SPECS.md#hp7):** Many products rebuild each app connection (calendar, drive, notes, chat) with their own screen, storage and tool code, so a new app costs code in every layer and often arrives months after hubs list it.
- **[One integration needs several hubs](hands/SPECS.md#hprob-one-integration-needs-several-hubs):** An app connection (a calendar, a drive, a chat) is often served better by several hubs combined than by any one, but a product usually wires a single hub and hand-writes the rest.
- **[Enduring integrations unused](hands/SPECS.md#hprob-enduring-integrations-unused):** A system often already has enduring integrations, such as its own AI tool registry, LLM platform and guardrails, and the AI cannot reach them or does not use them.
- **[An AI acts in a system it cannot see](hands/SPECS.md#hprob-an-ai-acts-in-a-system-it-cannot-see):** The AI does not know everything a system lets it do, and is not told plainly what became of what it tried.
- **[A common request is planned from scratch each time](muscle_memory/SPECS.md#hprob-common-request-replanned-each-time):** A request the system handles every day, such as asking what is on tomorrow's schedule, is planned again by the model or coded again by a person each time, even though the system already has an operation that serves it and a known reply.

**Ideals**

- **[A system offers its own context](SPECS.md#hideal-a-system-offers-its-own-context):** The AI can draw on everything a system knows, in any system, without code written for that system.
- **[Dependable candidates](example_matching/SPECS.md#hideal-dependable-candidates):** The label a request asks for is among the few candidates nearest it in meaning.
- **[Every connected app fully usable](hands/SPECS.md#hideal-hubs-combined-per-integration):** Each app a user connects offers everything the AI may do with it, and a new app needs no new code.
- **[Enduring integrations reach the AI](hands/SPECS.md#hideal-enduring-integrations-reach-the-ai):** The integrations a system already governs are accessible to the AI and used by it.
- **[Words and acts agree](hands/SPECS.md#hideal-words-and-acts-agree):** What an AI says it did is what the system says was done.
- **[A common request runs its practiced operation](muscle_memory/SPECS.md#hideal-a-common-request-runs-its-practiced-operation):** A request the system already supports is carried out by its practiced operation, and the conscious step is only choosing the goal.

## Solutions

### [Match requests to labeled examples](example_matching/README.md) ([`match-requests-to-labeled-examples`](example_matching/SPECS.md#match-requests-to-labeled-examples))

**Purpose:** Give a system the few labels a request most likely asks for, from how people have really worded such requests.

**Approach:** Embed a request the same way as the labeled examples, rank each label by its nearest examples, return the few best labels as candidates, and hold the example set to a measured share of fresh requests whose label is among them.

**Out of scope:** Deciding whether a request asks for any label at all (nearness cannot tell, so whoever uses the candidates decides), what a label does once chosen, and hosting the vectors.

- **Problems:**
  - **[A request is matched to examples with nothing measured](example_matching/SPECS.md#hprob-request-matched-to-examples-unmeasured):** A product matches a person's request to labeled example requests by nearness in meaning, yet whether the right label is among the candidates stays unknown until a person is served wrongly.
- **Ideals:**
  - **[Dependable candidates](example_matching/SPECS.md#hideal-dependable-candidates):** The label a request asks for is among the few candidates nearest it in meaning.
- **Used by:** [Fit the hub to a system](../README.md)
- **Entry call:** `hubofhubs.run("match-requests-to-labeled-examples", {'request': 'what is on my schedule tomorrow?'})`
- **Selected implementation:** **[Vote of the Nearest Three](example_matching/SPECS.md#match-requests-to-labeled-examplesvoted_examples):** A label is ranked by the mean nearness of its three nearest labeled examples, through the same search.
- **Latest result:** Nearest Example over Masked Requests (`masked_examples`), 96% (92 of 96 cases), 2026-12-15
- **Metric:** **[Measure implementations on real cases](example_matching/SPECS.md#metric-for-match-requests-to-labeled-examples):** On labelled requests that are not examples: the share whose label is among the candidates returned, five unless set otherwise (this is the number compared). Also recorded: the share ranked first, how well the best score separates requests that have a label from requests that have none, the count of test requests copied from an example (the bar is none), and the median seconds per search. Requests with no label are run only for the separation and are left out of the shares. Cannot see: It cannot say whether a request should get a label at all. Invented requests differ from a product's own, so each product records its own number on its own requests.
  - **Formula:** [(measurement-harness, 0.25), (reference-set-check, 0.25), (labelled-answer-check, 0.25), (resource-metering, 0.25)]
  - **Measured by:**
    - **[measurement-harness](../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[reference-set-check](../self/integrity/measuring_methods/SPECS.md#reference-set-check)**
    - **[labelled-answer-check](../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)**
    - **[resource-metering](../self/integrity/measuring_methods/SPECS.md#resource-metering)**

### [Make integrations accessible to the AI](hands/README.md) ([`make-integrations-accessible-to-the-ai`](hands/SPECS.md#make-integrations-accessible-to-the-ai))

**Purpose:** Make the integrations a system already depends on accessible to the AI and actually used.

**Approach:** Read the system's declaration of its integrations, check that each is reachable by the AI, and report the ones that are declared but unused.

**Out of scope:** Calling a tool of the outside world (Use the best tool of each category does that), supplying the models and guardrails (World and Model Plumbing do that), and measuring how much code a connection needs (a metric of Tools).

- **Problems:**
  - **[App connections rebuilt by every product](hands/SPECS.md#hp7):** Many products rebuild each app connection (calendar, drive, notes, chat) with their own screen, storage and tool code, so a new app costs code in every layer and often arrives months after hubs list it.
  - **[Enduring integrations unused](hands/SPECS.md#hprob-enduring-integrations-unused):** A system often already has enduring integrations, such as its own AI tool registry, LLM platform and guardrails, and the AI cannot reach them or does not use them.
  - **[Parts not compared on the job at hand](../SPECS.md#hp2):** Lists of hubs say what exists, not which works best for a given job or how well parts work together. Public benchmarks rank some parts, but rarely on the cases a team actually has, and rarely together.
  - **[One integration needs several hubs](hands/SPECS.md#hprob-one-integration-needs-several-hubs):** An app connection (a calendar, a drive, a chat) is often served better by several hubs combined than by any one, but a product usually wires a single hub and hand-writes the rest.
- **Ideals:**
  - **[One-step assembly](../SPECS.md#hi2):** Anyone gets a working system from the best parts without writing glue code.
  - **[Enduring integrations reach the AI](hands/SPECS.md#hideal-enduring-integrations-reach-the-ai):** The integrations a system already governs are accessible to the AI and used by it.
  - **[Every connected app fully usable](hands/SPECS.md#hideal-hubs-combined-per-integration):** Each app a user connects offers everything the AI may do with it, and a new app needs no new code.
- **Used by:** [Fit the hub to a system](../README.md)
- **Entry call:** `hubofhubs.run("make-integrations-accessible-to-the-ai", '')`
- **Selected implementation:** **[Declared and Used](hands/SPECS.md#make-integrations-accessible-to-the-aideclared_and_used):** Lists each declared integration of the system with ``reachable`` (it names a ``tool`` the AI can call and is not marked ``disabled``) and ``used`` (a recent run record lists it in ``used``), and marks the ones declared but never used so they are reported rather than forgotten.
- **Latest result:** Declared and Used (`declared_and_used`), 100% (8 of 8 cases), 2026-11-05
- **Metric:** **[Measure implementations on real cases](hands/SPECS.md#metric-for-make-integrations-accessible-to-the-ai):** Eight written cases (evaluation/hands/build_cases.py): a declaration and the run records of a period with the expected list: integrations that are used, declared but idle, cut off (no tool named or disabled), two systems in one declaration, a system that declares nothing and a run that names an integration nobody declared. One number: the share of cases whose list equals the expected list. A real system's own declaration and runs are not in this set. Cannot see: The declarations and run records are written, not a real system's.
  - **Formula:** [(measurement-harness, 0.3333), (scripted-check, 0.3333), (resource-metering, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[resource-metering](../self/integrity/measuring_methods/SPECS.md#resource-metering)**

### [Declare and read request sources](intake_sources/README.md) ([`declare-and-read-request-sources`](intake_sources/SPECS.md#declare-and-read-request-sources))

**Purpose:** Let a system say where its requests come from and read them, without the hub being written for that system.

**Approach:** Offer one adapter shape for a source of requests (list the sources, pull what waits at one, each handed over once) and let a system declare its own adapter; the hub ships a folder queue.

**Out of scope:** Deciding who a request is from and what to do with it (Request Intake and the flow do that) and reading or writing the system's other data (Internal Context does that).

- **Problems:**
  - **[Requests from unseen places](../consciousness/SPECS.md#hprob-requests-come-from-places-the-system-cannot-see):** People make requests where they already work (a chat, a task list, the action items of a meeting), and a system that only answers one input cannot take them in, so requests are lost, answered twice or answered to the wrong person.
  - **[System context not declared](SPECS.md#hprob-system-context-not-declared):** A system's own knowledge, in its internal APIs, databases and local files, cannot be offered to the AI without code written for that system.
- **Ideals:**
  - **[Every request taken in once](../consciousness/SPECS.md#hideal-every-request-is-taken-in-once):** A request made anywhere the system listens is taken in once and attached to the person who made it.
- **Used by:** [Take in requests once](../consciousness/request_intake/README.md), [Fit the hub to a system](../README.md)
- **Entry call:** `hubofhubs.run("declare-and-read-request-sources", {'source': '', 'limit': 10})`
- **Selected implementation:** **[Folder of Queued Requests](intake_sources/SPECS.md#declare-and-read-request-sourcesfolder_queue):** Requests queued as JSON files in one folder, taken oldest first and removed once taken so each is handed over once.
- **Latest result:** not measured yet
- **Metric:** **[Measure implementations on real cases](intake_sources/SPECS.md#metric-for-declare-and-read-request-sources):** Conformance cases written here over a folder of queued requests. A second consumer's adapter scored by that consumer's code is needed to measure how little code a new source takes. Cannot see: One adapter shape (a folder of files); a chat or a task list is a researched candidate with no arm yet.
  - **Formula:** [(measurement-harness, 0.5), (scripted-check, 0.5)]
  - **Measured by:**
    - **[measurement-harness](../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../self/integrity/measuring_methods/SPECS.md#scripted-check)**

### [Give the AI a system's internal context](internal_context/README.md) ([`give-the-ai-a-systems-internal-context`](internal_context/SPECS.md#give-the-ai-a-systems-internal-context))

**Purpose:** Let the AI know what a particular system knows, without the hub being written for that system: the declaration of where its data lives and whether each source belongs to the system or to a person, the configuration its tools need, and the run record the flow writes.

**Approach:** Offer one declaration for each internal source, read it through the tool the declaration names, and keep what is read as cards; keep run records in a separate run store.

**Out of scope:** Reading or writing files and operations (World tools do that), retaining or recalling memories (Long-Term Memory does that), choosing the context a request needs (Subconscious does that) and proposing cards from files (Cards From Files does that).

- **Problems:**
  - **[System context not declared](SPECS.md#hprob-system-context-not-declared):** A system's own knowledge, in its internal APIs, databases and local files, cannot be offered to the AI without code written for that system.
- **Ideals:**
  - **[A system offers its own context](SPECS.md#hideal-a-system-offers-its-own-context):** The AI can draw on everything a system knows, in any system, without code written for that system.
- **Uses:** [Store and find cards](internal_context/card_store/README.md), [Read files within a folder](../world/tools/file_reading/README.md)
- **Used by:** [Surface useful information unasked](../intelligence/subconscious/intuition/README.md), [Fit the hub to a system](../README.md), [Prepare information for the Mind](../intelligence/SPECS.md#prepare-information-for-the-mind)
- **Entry call:** `hubofhubs.run("give-the-ai-a-systems-internal-context", 'rust release')`
- **Selected implementation:** **[Declared Sources, Cards Kept and Built from Files](internal_context/SPECS.md#give-the-ai-a-systems-internal-contextcomposition):** Reads a system's declared data through the Card Store and proposes cards through Cards From Files.
- **Latest result:** not measured yet
- **Metric:** **[Measure implementations on real cases](internal_context/SPECS.md#metric-for-give-the-ai-a-systems-internal-context):** An internal source is declared once and its context reaches the AI. Draft: no cases or runs exist yet.
  - **Formula:** [(measurement-harness, 0.5), (scripted-check, 0.5)]
  - **Measured by:**
    - **[measurement-harness](../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../self/integrity/measuring_methods/SPECS.md#scripted-check)**

### [Answer requests with practiced operations](muscle_memory/README.md) ([`answer-requests-with-practiced-operations`](muscle_memory/SPECS.md#answer-requests-with-practiced-operations))

**Purpose:** Let a common request be answered by the operation the system already supports for it, with the reply it supports, instead of being planned or coded again.

**Approach:** Declare each operation a system practices with the requests it serves, its steps, its reply and how it is corrected or undone; confirm with one model call which operation a request asks for and what it needs, ask only for what is missing, carry it out directly or hold it for the person's approval, and leave everything else to the Mind.

**Application question:** Should a change happen at once, or wait for your yes?

**Out of scope:** Running a step (the system's own governed path does that, with its consent and guards), anything a request asks beyond one practiced operation (the Mind does that), and saying where a system's data lives or where its requests arrive.

- **Problems:**
  - **[A common request is planned from scratch each time](muscle_memory/SPECS.md#hprob-common-request-replanned-each-time):** A request the system handles every day, such as asking what is on tomorrow's schedule, is planned again by the model or coded again by a person each time, even though the system already has an operation that serves it and a known reply.
- **Ideals:**
  - **[A common request runs its practiced operation](muscle_memory/SPECS.md#hideal-a-common-request-runs-its-practiced-operation):** A request the system already supports is carried out by its practiced operation, and the conscious step is only choosing the goal.
- **Used by:** [Select knowledge for a slot](../world/model_plumbing/solution_prompts/README.md), [Fit the hub to a system](../README.md)
- **Entry call:** `hubofhubs.run("answer-requests-with-practiced-operations", {'request': 'what is on my schedule tomorrow?'})`
- **Selected implementation:** **[Declared Operations by Wording](muscle_memory/SPECS.md#answer-requests-with-practiced-operationsdeclared_operations):** The consumer declares its operations with the requests each serves; a request is ranked against each operation's `when` and `examples` text by TF-IDF cosine, and the operations above a floor are returned, best first, within the limit. An operation also declares its documentation as named documents (some always handed, the rest ranked against the request by the same cosine and cut to a limit, never the whole set) and its variables, so what a reader needs to use the operation well travels with it instead of in a prompt.
- **Latest result:** Declared Operations by Wording (`declared_operations`), score 1.00 (20 of 20 cases), 2026-12-08
- **Metric:** **[Measure implementations on real cases](muscle_memory/SPECS.md#metric-for-answer-requests-with-practiced-operations):** On the same labelled requests: how many operations were carried out that the request did not ask for (the bar is none), the share of supported requests carried out directly, and the seconds and model calls of each. From use: the share of direct actions the person then corrected or undid. Cannot see: Requests nobody labelled are not represented. Seconds depend on the system the steps run in, so they are compared on one system at a time. A wrong action the person leaves uncorrected is not counted.
  - **Formula:** [(measurement-harness, 0.25), (labelled-answer-check, 0.25), (outcome-observation, 0.25), (resource-metering, 0.25)]
  - **Measured by:**
    - **[measurement-harness](../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[labelled-answer-check](../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)**
    - **[outcome-observation](../self/integrity/measuring_methods/SPECS.md#outcome-observation)**
    - **[resource-metering](../self/integrity/measuring_methods/SPECS.md#resource-metering)**

### [Carry out a system's operations](hands/system_operations/README.md) ([`carry-out-a-systems-operations`](hands/system_operations/SPECS.md#carry-out-a-systems-operations))

**Purpose:** Let the AI act in a system it did not build, with each promise and each report resting on what that system says.

**Approach:** State everything a system lets the AI read or change in one list, and answer every call with an account of what it did.

**Application question:** What may the AI do in your system, and what waits for a person's yes?

**Out of scope:** Choosing which operation a request needs, deciding whether a person should be asked first, and wording the reply.

- **Problems:**
  - **[An AI acts in a system it cannot see](hands/SPECS.md#hprob-an-ai-acts-in-a-system-it-cannot-see):** The AI does not know everything a system lets it do, and is not told plainly what became of what it tried.
- **Ideals:**
  - **[Words and acts agree](hands/SPECS.md#hideal-words-and-acts-agree):** What an AI says it did is what the system says was done.
- **Used by:** [Plan and respond to a request](../intelligence/SPECS.md#plan-and-respond-to-a-request), [Fit the hub to a system](../README.md)
- **Entry call:** `hubofhubs.run("carry-out-a-systems-operations", {'request': 'add a note to my trip'})`
- **Selected implementation:** None selected
- **Latest result:** not measured yet
- **Metric:** **[Measure implementations on real cases](hands/system_operations/SPECS.md#metric-for-carry-out-a-systems-operations):** Whether what the AI can do in a system, and what it is told of each call, are as they are. One number: over the calls, the share whose receipt has the right state, names what is now so or the true reason, and leaves the system changed exactly as the operation declares.
  - **Formula:** [(measurement-harness, 0.3333), (scripted-check, 0.3333), (resource-metering, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[resource-metering](../self/integrity/measuring_methods/SPECS.md#resource-metering)**

### [Store and find cards](internal_context/card_store/README.md) ([`store-and-find-cards`](internal_context/card_store/SPECS.md#store-and-find-cards))

**Purpose:** Keep cards and find them again.

**Approach:** Store each card under its id and search by every word of the query.

**Application question:** Where should your cards be kept?

**Out of scope:** Building the cards from files (Cards From Files does that) and choosing which cards a request needs (the Context Retriever does that).

- **Problems:**
  - **[Parts not compared on the job at hand](../SPECS.md#hp2):** Lists of hubs say what exists, not which works best for a given job or how well parts work together. Public benchmarks rank some parts, but rarely on the cases a team actually has, and rarely together.
  - **[Parts not judged by what they add to the whole](../SPECS.md#hp5):** Each part is usually tuned and chosen on its own, so a part can be kept for how well it does alone even when the whole gains little from it or pays more for it.
  - **[System context not declared](SPECS.md#hprob-system-context-not-declared):** A system's own knowledge, in its internal APIs, databases and local files, cannot be offered to the AI without code written for that system.
- **Ideals:**
  - **[Swappable parts](../SPECS.md#hi4):** When a better part appears or a part fails, the system keeps working with the better or the working one, and no caller changes.
- **Used by:** [Give the AI a system's internal context](internal_context/README.md), [Remember across requests](../intelligence/higher_mind/long_term_memory/README.md), [Fit the hub to a system](../README.md)
- **Entry call:** `hubofhubs.run("store-and-find-cards", 'rust release')`
- **Selected implementation:** **[Local Card Store](internal_context/card_store/SPECS.md#store-and-find-cardslocal_card_store):** Keeps the hub's cards in SQLite, in memory or in one file; search matches every word of the query as a substring.
- **Latest result:** Local Card Store (`local_card_store`), 100% (35 of 35 cases), 2026-10-31
- **Metric:** **[Measure implementations on real cases](internal_context/card_store/SPECS.md#metric-for-store-and-find-cards):** Cases passed over written add and search sequences. Cannot see: Does not test scale or several writers at once.
  - **Formula:** [(measurement-harness, 0.3333), (scripted-check, 0.3333), (resource-metering, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[resource-metering](../self/integrity/measuring_methods/SPECS.md#resource-metering)**

### [Index by meaning](internal_context/card_store/README.md) ([`index-by-meaning`](internal_context/card_store/SPECS.md#index-by-meaning))

**Purpose:** Helps a person or a run find the card or note they need by meaning, including when they ask in different words.

**Approach:** Embeds each item and ranks stored items by how close their meaning is to the question.

**Application question:** Where should the index be kept?

**Out of scope:** Looking up an exact identifier or literal string, which needs keyword or content search, keeping the record of the cards it indexes (store-and-find-cards does that) and choosing which cards a request reads (retrieve-context-within-a-token-budget does that).

- **Problems:**
  - **[Parts not compared on the job at hand](../SPECS.md#hp2):** Lists of hubs say what exists, not which works best for a given job or how well parts work together. Public benchmarks rank some parts, but rarely on the cases a team actually has, and rarely together.
  - **[Parts not judged by what they add to the whole](../SPECS.md#hp5):** Each part is usually tuned and chosen on its own, so a part can be kept for how well it does alone even when the whole gains little from it or pays more for it.
  - **[System context not declared](SPECS.md#hprob-system-context-not-declared):** A system's own knowledge, in its internal APIs, databases and local files, cannot be offered to the AI without code written for that system.
- **Ideals:**
  - **[Swappable parts](../SPECS.md#hi4):** When a better part appears or a part fails, the system keeps working with the better or the working one, and no caller changes.
- **Used by:** [Fit the hub to a system](../README.md)
- **Entry call:** `hubofhubs.run("index-by-meaning", 'rust release')`
- **Selected implementation:** **[Qdrant Vector Store](internal_context/card_store/SPECS.md#index-by-meaningqdrant):** Embeds each item and keeps it as a point of one Qdrant collection (embedded on disk or on a server) with the scope as a payload filter; sync re-embeds only the items whose fingerprint changed, and a search embeds the query and ranks by cosine closeness. Settings (collection prefix, default folder, seeded-card scope, embed batch size and length cap) come in as a VectorStoreSettings value.
- **Latest result:** not measured yet
- **Metric:** **[Measure implementations on real cases](internal_context/card_store/SPECS.md#metric-for-index-by-meaning):** Draft: no cases or runs exist in this repository yet. Quest AI Runner measures the arm on its own labelled cards (vector_recall: the pass rate, passed cases out of cases run, with the recorded cost as the tie-break); this repository takes the measure over when the cases move here.
  - **Formula:** [(measurement-harness, 0.5), (reference-set-check, 0.5)]
  - **Measured by:**
    - **[measurement-harness](../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[reference-set-check](../self/integrity/measuring_methods/SPECS.md#reference-set-check)**

## One level below

This intent is implemented by the sub-intents and solutions below it; each shows whether it goes deeper.

- **[Match requests to labeled examples](example_matching/README.md)** (solution with implementations): Give a system the few labels a request most likely asks for, from how people have really worded such requests.
- **[Make integrations accessible to the AI](hands/README.md)** (solution with implementations and parts below it): Make the integrations a system already depends on accessible to the AI and actually used.
- **[Declare and read request sources](intake_sources/README.md)** (solution with implementations): Let a system say where its requests come from and read them, without the hub being written for that system.
- **[Give the AI a system's internal context](internal_context/README.md)** (solution with implementations and parts below it): Let the AI know what a particular system knows, without the hub being written for that system: the declaration of where its data lives and whether each source belongs to the system or to a person, the configuration its tools need, and the run record the flow writes.
- **[Answer requests with practiced operations](muscle_memory/README.md)** (solution with implementations): Let a common request be answered by the operation the system already supports for it, with the reply it supports, instead of being planned or coded again.

## Specification files

- Specifications beside the code: [hubofhubs/body/example_matching](example_matching/README.md), [hubofhubs/body/hands](hands/README.md), [hubofhubs/body/intake_sources](intake_sources/README.md), [hubofhubs/body/internal_context](internal_context/README.md), [hubofhubs/body/muscle_memory](muscle_memory/README.md), [hubofhubs/body/hands/system_operations](hands/system_operations/README.md), [hubofhubs/body/internal_context/card_store](internal_context/card_store/README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)
- Specifications: [intent.csv](intent.csv), [problems.csv](problems.csv), [ideals.csv](ideals.csv)
- This intent's solutions, problems and ideals are kept in the folders beside the code listed above; `esoi specs where ID` names the file of any specification
- Diagram page: [diagram.md](diagram.md)

*Generated from the CSV files beside this page by `esoi readmes`. Edit the CSV files, not this page.*
