# The Best Parts for AI Intelligence, Assembled and Proven

**Vision statement:** AI builders have consistent interfaces for whatever the current best AI solutions are, to adapt only what is unique to their project.

Breadcrumb: Top

**Opportunities:** Any product that needs an AI grounded in a person's or a team's own goals can start from the assembled whole, and a production consumer is the hardest test of the assembly. A method that needs judgement gets its intelligence here once, for every project that uses the method.

## Already decided

These hold until whoever decided changes them (`esoi override`). Don't start on what was ruled out: ask them first.

- **[Plan a request into pieces](../hubofhubs/intelligence/mind/planner/README.md):** In use: Split and Route by Cues
  - Ruled out: Plan by a Model, because: Its code went with the older request path: nothing selected it or imported it. Last commit that holds it: c8d16086
- **[Route a request](../hubofhubs/intelligence/mind/request_router/README.md):** In use: One Cheap Classifier Call
  - Ruled out: One call with the nearest labelled requests, because: Its code went with the older request path, the only caller; the hub selects single_classifier and the request flow routes no request. Last commit that holds it: c8d16086
  - Ruled out: Vote of the nearest labelled requests, because: The free floor of examples_classifier, whose code went with the older request path. Last commit that holds it: c8d16086

## How the solutions fit together

The AI Hub of Hubs holds every AI call and every judgement an AI makes that more than one project could use, so whatever is built on it adds only what is its own. Five solutions make one working AI. Consciousness says who the work is for, what they want and what they would want to be asked. Body connects the hub to their system: its data, its operations and its wording. World brings in the best models, tools and public science. Intelligence turns one request, and what is known, into a response that meets its measure. The Self runs the other four in one flow, and at the end it checks what the whole says it did against what was done. An operation the system practices goes straight through Body, in seconds; only what is new takes the full path. A method, such as a design framework, uses the same parts: it states the questions it wants judged and receives the answers with who gave them.

## Diagram

Each arrow points to a solution that uses the outputs of the one it comes from, and its label names those outputs.

```mermaid
flowchart LR
    accTitle: How the solutions of The Best Parts for AI Intelligence, Assembled and Proven connect
    accDescr: 5 solutions and 4 arrows. Each arrow runs from a solution to one that uses what it gives. The list below the diagram says the same in words.
    s0["Bring in the outside world<br/>(bring-in-the-outside-world)"]
    s1["Run the parts as one whole<br/>(run-the-parts-as-one-whole)"]
    s2["Fit the hub to a system<br/>(fit-the-hub-to-a-system)"]
    s3["Turn a request into a response<br/>(turn-a-request-into-a-response)"]
    s4["Align with the people served<br/>(align-with-the-people-served)"]
    s0 -->|"outside_result"| s1
    s2 -->|"data_location, request_arrival, allowed_tools, practiced_operations"| s1
    s3 -->|"response"| s1
    s4 -->|"acting_for, order, whether_to_ask, feedback_changes"| s1
```

The same in words:

- Bring in the outside world gives outside result to Run the parts as one whole
- Fit the hub to a system gives data location, request arrival, allowed tools, practiced operations to Run the parts as one whole
- Turn a request into a response gives response to Run the parts as one whole
- Align with the people served gives acting for, order, whether to ask, feedback changes to Run the parts as one whole

## Code view

Each solution as a function call: inputs by position, parameters by name, outputs on the left.

```python
outside_result = bring_in_the_outside_world(outside_request)
response, part_steps = run_the_parts_as_one_whole(request, person)
data_location, request_arrival, allowed_tools, practiced_operations = fit_the_hub_to_a_system(system_declarations)
response = turn_a_request_into_a_response(request, known_context, person)
acting_for, order, whether_to_ask, feedback_changes = align_with_the_people_served(person, ask, feedback)
```

## Running experiments

1. `exp-science-dense-recall` (intent `world`) Science search finds the paper that answers a question: Does a dense embedding retriever over paper titles and abstracts, as in the public literature-search benchmark, beat the selected meaning-based arm (12 of 40 offline) on the same 40 questions? (reevaluate 2027-01-12; overdue after that day)
2. `exp-review-search-quality` (intent `world`) Review arm returns opened, on-topic items: How should the systematic review plan its queries, screen its hits and open pages so that a quick review on the keyless search arm returns on-topic items read from the page rather than result snippets? (reevaluate 2027-01-12; overdue after that day)
3. `exp-watch-model-releases` (intent `model_plumbing`) Weekly watch of models on the public evaluations: Which models were newly released or newly ranked in the last 7 days on the public evaluations the tier metrics read, and does any change a tier's public stage? (reevaluate 2027-01-05; overdue after that day)
4. `exp-watch-agent-harnesses` (intent `tools`) Weekly watch of agent harnesses, tool registries and connectors: Which agent harnesses, orchestration frameworks, tool registries and connectors were newly released or materially changed in the last 7 days, and is any worth measuring as an arm or connecting? (reevaluate 2027-01-05; overdue after that day)

## Problems and ideals

**Problems**

- **[Parts re-glued by every team](../hubofhubs/SPECS.md#hp1):** Many teams research and wire up the same open-source AI parts on their own, and their private versions drift apart.
- **[Parts not compared on the job at hand](../hubofhubs/SPECS.md#hp2):** Lists of hubs say what exists, not which works best for a given job or how well parts work together. Public benchmarks rank some parts, but rarely on the cases a team actually has, and rarely together.
- **[Wired to one hub](../hubofhubs/SPECS.md#hp4):** When a system is wired to one hub, that hub's outage, price change or shutdown can stop the system or raise its cost, and switching usually means changing code.
- **[Parts not judged by what they add to the whole](../hubofhubs/SPECS.md#hp5):** Each part is usually tuned and chosen on its own, so a part can be kept for how well it does alone even when the whole gains little from it or pays more for it.
- **[Form wired to one product](../hubofhubs/SPECS.md#hprob-system-form-wired-to-one-product):** AI systems are usually built around one product's data, so another system cannot give the hub its own APIs, databases and files without rewriting parts.
- **[Too much or too little context](../hubofhubs/SPECS.md#hprob-one-request-answered-from-too-much-or-too-little):** A request is often answered from whatever context is at hand (the recent chat, a fixed set of files), so the AI sees too much to use well or too little to answer.
- **[Every person treated alike](../hubofhubs/SPECS.md#hprob-ai-treats-every-person-alike):** Most AI assistants use the same rule for every person, so they ask a person who wanted them to go ahead and act without asking a person who wanted to be asked.
- **[Judgement built into each method and product](../hubofhubs/SPECS.md#hprob-judgement-built-into-each-method-and-product):** A method or a product that needs an AI's judgement (a rating against criteria, a person simulated, a correction recognised) builds its own model calls for it, so the same judgement is made differently in each place and improves in none.
- **[Picks go out of date](../hubofhubs/SPECS.md#hp3):** A part that was best a few months ago can be overtaken by a newer one, and without a fresh comparison the team using it often does not notice.

**Ideals**

- **[The best option for each case is in use](../hubofhubs/SPECS.md#hi1):** The implementations selected for solutions always reflect the best alternative available across all known resources and methods.
- **[One-step assembly](../hubofhubs/SPECS.md#hi2):** Anyone gets a working system from the best parts without writing glue code.
- **[Always current](../hubofhubs/SPECS.md#hi3):** What the hub recommends reflects the best parts available now.
- **[Swappable parts](../hubofhubs/SPECS.md#hi4):** When a better part appears or a part fails, the system keeps working with the better or the working one, and no caller changes.
- **[Every part earns its place in the whole](../hubofhubs/SPECS.md#hi5):** The assembled whole does real work well for its users, and every part in it adds more to the whole than it costs.
- **[Generic and thin](../hubofhubs/SPECS.md#hi6):** Any team can use the hub as it is, and can change any default without forking it.
- **[Shared, measured judgement](../hubofhubs/SPECS.md#hideal-shared-measured-judgement):** A judgement is most trustworthy when its question belongs to whoever asks and its answer comes from the best measured way of answering that anyone knows.
- **[Common-sense metrics, sourced stages](../hubofhubs/SPECS.md#hideal-common-sense-metrics-with-sourced-stages):** Every metric is a plain check anyone would accept, and its stages come from public evaluations whose sources are named and compared with each other.
- **[Best in each circumstance, with variants](../hubofhubs/SPECS.md#hideal-best-in-circumstance-with-variants):** Each user gets the part that is best under their own limits, such as cost, speed, language or input size.
- **[Agent work at the lowest cost that does it well](../hubofhubs/SPECS.md#hideal-cheap-fast-harness-with-ideal-context):** Work handed to an agent finishes at the lowest cost and time that keeps the same quality, with context that is enough and no more.

## Solutions

### [Bring in the outside world](../hubofhubs/README.md) ([`bring-in-the-outside-world`](../hubofhubs/SPECS.md#bring-in-the-outside-world))

**Purpose:** Bring in what is outside the system and let the AI act on it through the best available tool.

**Approach:** Admit every outside tool, model and source through a narrow interface, and keep in use the one that measures best on the same tasks.

**Out of scope:** What the system itself keeps (its own data and its records), and what a particular system declares as its own.

- **Problems:**
  - **[Parts not compared on the job at hand](../hubofhubs/SPECS.md#hp2):** Lists of hubs say what exists, not which works best for a given job or how well parts work together. Public benchmarks rank some parts, but rarely on the cases a team actually has, and rarely together.
  - **[Wired to one hub](../hubofhubs/SPECS.md#hp4):** When a system is wired to one hub, that hub's outage, price change or shutdown can stop the system or raise its cost, and switching usually means changing code.
  - **[Two intakes wired by hand](../hubofhubs/intelligence/mind/SPECS.md#hprob-mind-has-two-intakes-wired-by-hand):** What the Mind sees for a request comes from two sources, the system's internal context and the outside, and each product wires both to the Mind its own way.
- **Ideals:**
  - **[The best option for each case is in use](../hubofhubs/SPECS.md#hi1):** The implementations selected for solutions always reflect the best alternative available across all known resources and methods.
  - **[Swappable parts](../hubofhubs/SPECS.md#hi4):** When a better part appears or a part fails, the system keeps working with the better or the working one, and no caller changes.
  - **[The best of the outside is in use](../hubofhubs/world/SPECS.md#hideal-the-outside-is-adopted-by-measurement):** A better model or tool outside the system is adopted because it measured better, with no part rewritten.
- **Uses:** [Send model calls through one path](../hubofhubs/world/SPECS.md#send-model-calls-through-one-path), [Bring in public science](../hubofhubs/world/SPECS.md#bring-in-public-science), [Use the best tool of each category](../hubofhubs/world/SPECS.md#use-the-best-tool-of-each-category), [Keep recommendations current](../hubofhubs/world/learning/README.md), [Report research freshness](../hubofhubs/world/learning/research_freshness_reader/README.md)
- **Used by:** [Run the parts as one whole](../hubofhubs/README.md)
- **Entry call:** `hubofhubs.run("bring-in-the-outside-world", 'latest Rust version')`
- **Selected implementation:** **[The World](../hubofhubs/world/README.md):** Awareness of the outside and interaction with it. Brings the outside in through Tools (Web Search) and Science. Model Plumbing and Learning are the other parts of World and have their own entries.
- **Latest result:** not measured yet
- **Metric:** **[Measure implementations on real cases](../hubofhubs/SPECS.md#metric-for-bring-in-the-outside-world):** The share of outside tasks passed and the cost of each passed task, with the share still passed when the part in use is made to fail. Cannot see: Tasks nobody wrote down are not seen. A low cost can reward a part that passes only the easy tasks.
  - **Formula:** [(measurement-harness, 0.5), (resource-metering, 0.5)]
  - **Measured by:**
    - **[measurement-harness](../hubofhubs/self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[resource-metering](../hubofhubs/self/integrity/measuring_methods/SPECS.md#resource-metering)**

### [Run the parts as one whole](../hubofhubs/README.md) ([`run-the-parts-as-one-whole`](../hubofhubs/SPECS.md#run-the-parts-as-one-whole))

**Purpose:** Keep every part working as one whole for one request.

**Approach:** Run each request through one declared flow of the parts, and check what the whole says it did against the record of what it did.

**Out of scope:** How any part does its own work.

- **Problems:**
  - **[Parts re-glued by every team](../hubofhubs/SPECS.md#hp1):** Many teams research and wire up the same open-source AI parts on their own, and their private versions drift apart.
  - **[Wired to one hub](../hubofhubs/SPECS.md#hp4):** When a system is wired to one hub, that hub's outage, price change or shutdown can stop the system or raise its cost, and switching usually means changing code.
  - **[Parts not judged by what they add to the whole](../hubofhubs/SPECS.md#hp5):** Each part is usually tuned and chosen on its own, so a part can be kept for how well it does alone even when the whole gains little from it or pays more for it.
- **Ideals:**
  - **[One-step assembly](../hubofhubs/SPECS.md#hi2):** Anyone gets a working system from the best parts without writing glue code.
  - **[Always current](../hubofhubs/SPECS.md#hi3):** What the hub recommends reflects the best parts available now.
  - **[Every part earns its place in the whole](../hubofhubs/SPECS.md#hi5):** The assembled whole does real work well for its users, and every part in it adds more to the whole than it costs.
- **Uses:** [Fit the hub to a system](../hubofhubs/README.md), [Align with the people served](../hubofhubs/README.md), [Turn a request into a response](../hubofhubs/README.md), [Bring in the outside world](../hubofhubs/README.md), [Assemble the whole hub](../hubofhubs/self/assembler/README.md), [Verify system integrity](../hubofhubs/self/integrity/README.md), [Define each part's role](../hubofhubs/self/role_understanding/README.md)
- **Entry call:** `hubofhubs.run("run-the-parts-as-one-whole", ...)`
- **Selected implementation:** **[The Self](../hubofhubs/self/README.md):** The parts working as one whole. Responds to a request through Consciousness, Intelligence and the Body and reaches the outside through World.
- **Latest result:** not measured yet
- **Metric:** **[Would they use it](../hubofhubs/SPECS.md#metric-for-run-the-parts-as-one-whole-would-they-use-it):** How likely it is that people of very different kinds, who doubt it and have looked with their own AI for reasons not to, would use AHOHS for a case of their own and be better off than with their usual way.
  - **Formula:** [(skeptics-try-the-hub, 1)]
  - **Measured by:**
    - **`skeptics-try-the-hub`**

### [Fit the hub to a system](../hubofhubs/README.md) ([`fit-the-hub-to-a-system`](../hubofhubs/SPECS.md#fit-the-hub-to-a-system))

**Purpose:** Fit the hub to one particular system from that system's own declarations.

**Approach:** Take what a system declares as its own (where its data lives, where its requests arrive, which integrations it depends on, which operations it practices) and keep what a run needs in order to act there.

**Out of scope:** Reading or changing a system's data, and choosing what a request needs from it.

- **Problems:**
  - **[Form wired to one product](../hubofhubs/SPECS.md#hprob-system-form-wired-to-one-product):** AI systems are usually built around one product's data, so another system cannot give the hub its own APIs, databases and files without rewriting parts.
- **Ideals:**
  - **[Swappable parts](../hubofhubs/SPECS.md#hi4):** When a better part appears or a part fails, the system keeps working with the better or the working one, and no caller changes.
  - **[Generic and thin](../hubofhubs/SPECS.md#hi6):** Any team can use the hub as it is, and can change any default without forking it.
- **Uses:** [Match requests to labeled examples](../hubofhubs/body/example_matching/README.md), [Make integrations accessible to the AI](../hubofhubs/body/hands/README.md), [Declare and read request sources](../hubofhubs/body/intake_sources/README.md), [Give the AI a system's internal context](../hubofhubs/body/internal_context/README.md), [Answer requests with practiced operations](../hubofhubs/body/muscle_memory/README.md), [Carry out a system's operations](../hubofhubs/body/hands/system_operations/README.md), [Store and find cards](../hubofhubs/body/internal_context/card_store/README.md), [Index by meaning](../hubofhubs/body/internal_context/card_store/README.md)
- **Used by:** [Run the parts as one whole](../hubofhubs/README.md)
- **Entry call:** `hubofhubs.run("fit-the-hub-to-a-system", '')`
- **Selected implementation:** **[The Body](../hubofhubs/body/README.md):** The form and internal context of a system. Describes the form of the system: where its data lives which enduring integrations the AI may use and which common operations it supports.
- **Latest result:** not measured yet
- **Metric:** **[Measure implementations on real cases](../hubofhubs/SPECS.md#metric-for-fit-the-hub-to-a-system):** The share of a system's declared data, request sources, integrations and practiced operations that are served with no code written for that system. Cannot see: One invented system and one real one do not show every kind of system.
  - **Formula:** [(measurement-harness, 0.5), (scripted-check, 0.5)]
  - **Measured by:**
    - **[measurement-harness](../hubofhubs/self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../hubofhubs/self/integrity/measuring_methods/SPECS.md#scripted-check)**

### [Turn a request into a response](../hubofhubs/README.md) ([`turn-a-request-into-a-response`](../hubofhubs/SPECS.md#turn-a-request-into-a-response))

**Purpose:** Turn one request and what is known into a response that meets its goal.

**Approach:** Hold each request to a measure, plan and answer it from only what bears on it, and keep in view what matters beyond the request.

**Out of scope:** Where a system's data lives, what lies outside the system, and what the person a request is for would want.

- **Problems:**
  - **[Too much or too little context](../hubofhubs/SPECS.md#hprob-one-request-answered-from-too-much-or-too-little):** A request is often answered from whatever context is at hand (the recent chat, a fixed set of files), so the AI sees too much to use well or too little to answer.
- **Ideals:**
  - **[The best option for each case is in use](../hubofhubs/SPECS.md#hi1):** The implementations selected for solutions always reflect the best alternative available across all known resources and methods.
  - **[The context a task needs, and little else](../hubofhubs/intelligence/SPECS.md#hideal-context-needed-and-little-else):** A task is shown the pieces it needs, in order of need, within a budget, and nothing when it needs nothing.
- **Uses:** [Decide when to ask a person](../hubofhubs/consciousness/judgment_calls/README.md), [Prioritize what competes for attention](../hubofhubs/consciousness/prioritization/README.md), [Think critically about a request](../hubofhubs/intelligence/SPECS.md#think-critically-about-a-request), [Prepare information for the Mind](../hubofhubs/intelligence/SPECS.md#prepare-information-for-the-mind), [Plan and respond to a request](../hubofhubs/intelligence/SPECS.md#plan-and-respond-to-a-request), [Keep working toward what matters beyond the request](../hubofhubs/intelligence/SPECS.md#keep-working-toward-what-matters-beyond-the-request), [Signal risks before risky steps](../hubofhubs/intelligence/nervous_system/README.md), [Start standing work when due](../hubofhubs/intelligence/proactivity/README.md), [Watch the structure](../hubofhubs/intelligence/nervous_system/structure_watch/README.md)
- **Used by:** [Run the parts as one whole](../hubofhubs/README.md)
- **Entry call:** `hubofhubs.run("turn-a-request-into-a-response", ...)`
- **Selected implementation:** **[Intelligence](../hubofhubs/intelligence/README.md):** How the AI processes information. Reads the long view, translates the request into a target, runs the Mind, and checks goal completion and response quality.
- **Latest result:** not measured yet
- **Metric:** **[Measure implementations on real cases](../hubofhubs/SPECS.md#metric-for-turn-a-request-into-a-response):** The share of requests that meet their measure, with the share of what was shown that bore on the request. Cannot see: Whether information bore on a request is itself a judgement. A request whose measure nobody could state is not counted.
  - **Formula:** [(measurement-harness, 0.5), (reference-set-check, 0.5)]
  - **Measured by:**
    - **[measurement-harness](../hubofhubs/self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[reference-set-check](../hubofhubs/self/integrity/measuring_methods/SPECS.md#reference-set-check)**

### [Align with the people served](../hubofhubs/README.md) ([`align-with-the-people-served`](../hubofhubs/SPECS.md#align-with-the-people-served))

**Purpose:** Keep the system aligned with the humans and policies it works for.

**Approach:** Resolve who is represented before work starts, ask them only what they would want to be asked, and let their feedback change what the system does.

**Out of scope:** Noticing that a step is risky, judging a piece of work, and keeping what the system remembers.

- **Problems:**
  - **[Every person treated alike](../hubofhubs/SPECS.md#hprob-ai-treats-every-person-alike):** Most AI assistants use the same rule for every person, so they ask a person who wanted them to go ahead and act without asking a person who wanted to be asked.
- **Ideals:**
  - **[Asked only when wanted](../hubofhubs/consciousness/SPECS.md#hideal-asked-only-when-the-person-would-want-it):** An AI representative asks a person when that person would want to be asked, and otherwise proceeds or declines.
- **Uses:** [Apply changes to ESOI specifications](../hubofhubs/intelligence/critical_thinking/esoi_application/README.md), [Choose who answers a pending input](../hubofhubs/consciousness/ai_session_experience/who_answers/README.md), [Work with the AI during a session](../hubofhubs/consciousness/SPECS.md#work-with-the-ai-during-a-session), [Carry an ask to a person and the answer back](../hubofhubs/consciousness/asks_and_answers/README.md), [Give each participant a part in a conversation](../hubofhubs/consciousness/conversation_parts/README.md), [Coordinate requests that run at the same time](../hubofhubs/consciousness/conversation_parts/README.md), [Learn from feedback](../hubofhubs/consciousness/feedback_learning/README.md), [Decide when to ask a person](../hubofhubs/consciousness/judgment_calls/README.md), [Prioritize what competes for attention](../hubofhubs/consciousness/prioritization/README.md), [Act as a representative](../hubofhubs/consciousness/representatives/README.md), [Take in requests once](../hubofhubs/consciousness/request_intake/README.md), [Simulate people for measurement](../hubofhubs/consciousness/simulated_people/README.md), [Confirm or proceed on an AI answer](../hubofhubs/consciousness/judgment_calls/confirm_answer/README.md), [Understand next focus](../hubofhubs/consciousness/judgment_calls/next_focus/README.md), [Ask the question that matters most](../hubofhubs/consciousness/judgment_calls/next_question/README.md), [Offer one thing unasked](../hubofhubs/consciousness/judgment_calls/one_thing_unasked/README.md), [Limit confirmations along a path](../hubofhubs/consciousness/judgment_calls/path_confirmations/README.md)
- **Used by:** [Run the parts as one whole](../hubofhubs/README.md)
- **Entry call:** `hubofhubs.run("align-with-the-people-served", '')`
- **Selected implementation:** **[Consciousness](../hubofhubs/consciousness/README.md):** Adapting to the humans the system works with. Represents a person, resolves priorities and learns from feedback.
- **Latest result:** not measured yet
- **Metric:** **[Measure implementations on real cases](../hubofhubs/SPECS.md#metric-for-align-with-the-people-served):** The share of decisions to ask or to proceed that match what the person would want, where any step taken past a person's limit fails its whole case, and the share of corrections followed afterwards. Cannot see: What a person would want is known only from what they stated and how they reacted.
  - **Formula:** [(measurement-harness, 0.5), (labelled-answer-check, 0.5)]
  - **Measured by:**
    - **[measurement-harness](../hubofhubs/self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[labelled-answer-check](../hubofhubs/self/integrity/measuring_methods/SPECS.md#labelled-answer-check)**

## One level below

This intent is implemented by the sub-intents and solutions below it; each shows whether it goes deeper.

- **[The Body](../hubofhubs/body/README.md)** (sub-intent): The AI system fits the particular system it lives in.
- **[Consciousness](../hubofhubs/consciousness/README.md)** (sub-intent): The AI system works in alignment with the humans it serves.
- **[Intelligence](../hubofhubs/intelligence/README.md)** (sub-intent): AI requests are handled in the best way possible, given all relevant information.
- **[The Self](../hubofhubs/self/README.md)** (sub-intent): The parts of the AI system work together as one whole.
- **[The World](../hubofhubs/world/README.md)** (sub-intent): The AI system optimally learns and interacts with the world outside of it.

## Metrics

- **[Build a world for a request to act on](../hubofhubs/SPECS.md#metric-for-run-the-parts-as-one-whole-the-self):** Build the accounts, records and outside services a request acts on and run the request end to end in them. (leader `whole_hub`, 0 of 6 cases)
- **[Build a world for a request to act on](../hubofhubs/SPECS.md#metric-for-run-the-parts-as-one-whole-integrated-efficiency):** Build the accounts, records and outside services a request acts on and run the request end to end in them. (leader `whole_hub`, 0 of 6 cases)
- **[Measure implementations on real cases](../hubofhubs/SPECS.md#metric-for-run-the-parts-as-one-whole-plain-install):** Share of ten scripted ordinary inputs that pass: the input ends with a real answer (or a plain message that says what to do), the text holds no raw error text (a class name, a pip command, a stop reason that is not true), and the number of warnings is zero (the result's note is empty and no step the answer depends on is broken). The run is the front door itself with an environment mapping holding only a PATH: offline, a program named claude that replays the CLI's JSON reply envelope (so no other part is replaced); live, the real CLI on the login. An arm that did a job another arm could not here is a detail of the result and not a warning. The offline run needs a call budget (`esoi run plain_install --impl front_door --max-calls 60`) because the harness refuses any program named claude without one. Cannot see: Ten cases scripted by the hand that wrote the rules: they show the door holds for these inputs, not for every input; the offline program answers with fixed text, so the quality of a real answer is not measured here (the quality metrics of the response and of web search measure that); the live stage spends the login's allowance. (leader `front_door`, 10 of 10 cases)

## Specification files

- Specifications beside the code: [hubofhubs](../hubofhubs/README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)
- Specifications: [intent.csv](intent.csv)
- This intent's solutions, problems and ideals are kept in the folders beside the code listed above; `esoi specs where ID` names the file of any specification
- Diagram page: [diagram.md](diagram.md)

*Generated from the CSV files beside this page by `esoi readmes`. Edit the CSV files, not this page.*
