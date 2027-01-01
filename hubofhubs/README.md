# hubofhubs

Breadcrumb: [Top](../esoi/README.md) > hubofhubs

Part of [The Best Parts for AI Intelligence, Assembled and Proven](../esoi/README.md)

## [Bring in the outside world](README.md) ([`bring-in-the-outside-world`](SPECS.md#bring-in-the-outside-world))

**Purpose:** Bring in what is outside the system and let the AI act on it through the best available tool.

**Approach:** Admit every outside tool, model and source through a narrow interface, and keep in use the one that measures best on the same tasks.

**Out of scope:** What the system itself keeps (its own data and its records), and what a particular system declares as its own.

- **Problems:**
  - **[Parts not compared on the job at hand](SPECS.md#hp2):** Lists of hubs say what exists, not which works best for a given job or how well parts work together. Public benchmarks rank some parts, but rarely on the cases a team actually has, and rarely together.
  - **[Wired to one hub](SPECS.md#hp4):** When a system is wired to one hub, that hub's outage, price change or shutdown can stop the system or raise its cost, and switching usually means changing code.
  - **[Two intakes wired by hand](intelligence/mind/SPECS.md#hprob-mind-has-two-intakes-wired-by-hand):** What the Mind sees for a request comes from two sources, the system's internal context and the outside, and each product wires both to the Mind its own way.
- **Ideals:**
  - **[The best option for each case is in use](SPECS.md#hi1):** The implementations selected for solutions always reflect the best alternative available across all known resources and methods.
  - **[Swappable parts](SPECS.md#hi4):** When a better part appears or a part fails, the system keeps working with the better or the working one, and no caller changes.
  - **[The best of the outside is in use](world/SPECS.md#hideal-the-outside-is-adopted-by-measurement):** A better model or tool outside the system is adopted because it measured better, with no part rewritten.
- **Uses:** [Send model calls through one path](world/SPECS.md#send-model-calls-through-one-path), [Bring in public science](world/SPECS.md#bring-in-public-science), [Use the best tool of each category](world/SPECS.md#use-the-best-tool-of-each-category), [Keep recommendations current](world/learning/README.md), [Report research freshness](world/learning/research_freshness_reader/README.md)
- **Used by:** [Run the parts as one whole](README.md)
- **Entry call:** `hubofhubs.run("bring-in-the-outside-world", 'latest Rust version')`
- **Selected implementation:** **[The World](world/README.md):** Awareness of the outside and interaction with it. Brings the outside in through Tools (Web Search) and Science. Model Plumbing and Learning are the other parts of World and have their own entries.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-bring-in-the-outside-world):** The share of outside tasks passed and the cost of each passed task, with the share still passed when the part in use is made to fail. Cannot see: Tasks nobody wrote down are not seen. A low cost can reward a part that passes only the easy tasks.
  - **Formula:** [(measurement-harness, 0.5), (resource-metering, 0.5)]
  - **Measured by:**
    - **[measurement-harness](self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[resource-metering](self/integrity/measuring_methods/SPECS.md#resource-metering)**
- Implemented by: [`hubofhubs/world/__init__.py`](world/__init__.py), [`hubofhubs/world/flow.py`](world/flow.py), [`hubofhubs/world/interface.py`](world/interface.py), [`hubofhubs/world/learning/__init__.py`](world/learning/__init__.py), [`hubofhubs/world/learning/interface.py`](world/learning/interface.py), [`hubofhubs/world/learning/investigation_record.py`](world/learning/investigation_record.py), [`hubofhubs/world/learning/investigation_store.py`](world/learning/investigation_store.py), [`hubofhubs/world/learning/recorded_research.py`](world/learning/recorded_research.py) and 289 more

### Top implementations of Bring in the outside world

| Implementation | Result | In use |
|---|---|---|
| The World (`world`) | not measured | selected |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-bring-in-the-outside-world)**. The share of outside tasks passed and the cost of each passed task, with the share still passed when the part in use is made to fail.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## [Run the parts as one whole](README.md) ([`run-the-parts-as-one-whole`](SPECS.md#run-the-parts-as-one-whole))

**Purpose:** Keep every part working as one whole for one request.

**Approach:** Run each request through one declared flow of the parts, and check what the whole says it did against the record of what it did.

**Out of scope:** How any part does its own work.

- **Problems:**
  - **[Parts re-glued by every team](SPECS.md#hp1):** Many teams research and wire up the same open-source AI parts on their own, and their private versions drift apart.
  - **[Wired to one hub](SPECS.md#hp4):** When a system is wired to one hub, that hub's outage, price change or shutdown can stop the system or raise its cost, and switching usually means changing code.
  - **[Parts not judged by what they add to the whole](SPECS.md#hp5):** Each part is usually tuned and chosen on its own, so a part can be kept for how well it does alone even when the whole gains little from it or pays more for it.
- **Ideals:**
  - **[One-step assembly](SPECS.md#hi2):** Anyone gets a working system from the best parts without writing glue code.
  - **[Always current](SPECS.md#hi3):** What the hub recommends reflects the best parts available now.
  - **[Every part earns its place in the whole](SPECS.md#hi5):** The assembled whole does real work well for its users, and every part in it adds more to the whole than it costs.
- **Uses:** [Fit the hub to a system](README.md), [Align with the people served](README.md), [Turn a request into a response](README.md), [Bring in the outside world](README.md), [Assemble the whole hub](self/assembler/README.md), [Verify system integrity](self/integrity/README.md), [Define each part's role](self/role_understanding/README.md)
- **Entry call:** `hubofhubs.run("run-the-parts-as-one-whole", ...)`
- **Selected implementation:** **[The Self](self/README.md):** The parts working as one whole. Responds to a request through Consciousness, Intelligence and the Body and reaches the outside through World.
- **Metric:** **[Would they use it](SPECS.md#metric-for-run-the-parts-as-one-whole-would-they-use-it):** How likely it is that people of very different kinds, who doubt it and have looked with their own AI for reasons not to, would use AHOHS for a case of their own and be better off than with their usual way.
  - **Formula:** [(skeptics-try-the-hub, 1)]
  - **Measured by:**
    - **`skeptics-try-the-hub`**
- Implemented by: [`hubofhubs/self/__init__.py`](self/__init__.py), [`hubofhubs/self/assembler/__init__.py`](self/assembler/__init__.py), [`hubofhubs/self/assembler/arm_needs.py`](self/assembler/arm_needs.py), [`hubofhubs/self/assembler/availability.py`](self/assembler/availability.py), [`hubofhubs/self/assembler/cli.py`](self/assembler/cli.py), [`hubofhubs/self/assembler/interface.py`](self/assembler/interface.py), [`hubofhubs/self/assembler/oneline.py`](self/assembler/oneline.py), [`hubofhubs/self/assembler/resolution.py`](self/assembler/resolution.py) and 37 more

### Top implementations of Run the parts as one whole

| Implementation | Result | In use |
|---|---|---|
| The Self (`self`) | not measured | selected |
| Hand-Wired General Agent Framework (`hand_wired_agent_framework`) | not measured |  |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Would they use it](SPECS.md#metric-for-run-the-parts-as-one-whole-would-they-use-it)**. How likely it is that people of very different kinds, who doubt it and have looked with their own AI for reasons not to, would use AHOHS for a case of their own and be better off than with their usual way.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## [Fit the hub to a system](README.md) ([`fit-the-hub-to-a-system`](SPECS.md#fit-the-hub-to-a-system))

**Purpose:** Fit the hub to one particular system from that system's own declarations.

**Approach:** Take what a system declares as its own (where its data lives, where its requests arrive, which integrations it depends on, which operations it practices) and keep what a run needs in order to act there.

**Out of scope:** Reading or changing a system's data, and choosing what a request needs from it.

- **Problems:**
  - **[Form wired to one product](SPECS.md#hprob-system-form-wired-to-one-product):** AI systems are usually built around one product's data, so another system cannot give the hub its own APIs, databases and files without rewriting parts.
- **Ideals:**
  - **[Swappable parts](SPECS.md#hi4):** When a better part appears or a part fails, the system keeps working with the better or the working one, and no caller changes.
  - **[Generic and thin](SPECS.md#hi6):** Any team can use the hub as it is, and can change any default without forking it.
- **Uses:** [Match requests to labeled examples](body/example_matching/README.md), [Make integrations accessible to the AI](body/hands/README.md), [Declare and read request sources](body/intake_sources/README.md), [Give the AI a system's internal context](body/internal_context/README.md), [Answer requests with practiced operations](body/muscle_memory/README.md), [Carry out a system's operations](body/hands/system_operations/README.md), [Store and find cards](body/internal_context/card_store/README.md), [Index by meaning](body/internal_context/card_store/README.md)
- **Used by:** [Run the parts as one whole](README.md)
- **Entry call:** `hubofhubs.run("fit-the-hub-to-a-system", '')`
- **Selected implementation:** **[The Body](body/README.md):** The form and internal context of a system. Describes the form of the system: where its data lives which enduring integrations the AI may use and which common operations it supports.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-fit-the-hub-to-a-system):** The share of a system's declared data, request sources, integrations and practiced operations that are served with no code written for that system. Cannot see: One invented system and one real one do not show every kind of system.
  - **Formula:** [(measurement-harness, 0.5), (scripted-check, 0.5)]
  - **Measured by:**
    - **[measurement-harness](self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](self/integrity/measuring_methods/SPECS.md#scripted-check)**
- Implemented by: [`hubofhubs/body/__init__.py`](body/__init__.py), [`hubofhubs/body/example_matching/__init__.py`](body/example_matching/__init__.py), [`hubofhubs/body/example_matching/embedded_search.py`](body/example_matching/embedded_search.py), [`hubofhubs/body/example_matching/example_set.py`](body/example_matching/example_set.py), [`hubofhubs/body/example_matching/improve_examples.py`](body/example_matching/improve_examples.py), [`hubofhubs/body/example_matching/interface.py`](body/example_matching/interface.py), [`hubofhubs/body/example_matching/masked_examples.py`](body/example_matching/masked_examples.py), [`hubofhubs/body/example_matching/masking.py`](body/example_matching/masking.py) and 111 more

### Top implementations of Fit the hub to a system

| Implementation | Result | In use |
|---|---|---|
| The Body (`body`) | not measured | selected |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-fit-the-hub-to-a-system)**. The share of a system's declared data, request sources, integrations and practiced operations that are served with no code written for that system.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## [Turn a request into a response](README.md) ([`turn-a-request-into-a-response`](SPECS.md#turn-a-request-into-a-response))

**Purpose:** Turn one request and what is known into a response that meets its goal.

**Approach:** Hold each request to a measure, plan and answer it from only what bears on it, and keep in view what matters beyond the request.

**Out of scope:** Where a system's data lives, what lies outside the system, and what the person a request is for would want.

- **Problems:**
  - **[Too much or too little context](SPECS.md#hprob-one-request-answered-from-too-much-or-too-little):** A request is often answered from whatever context is at hand (the recent chat, a fixed set of files), so the AI sees too much to use well or too little to answer.
- **Ideals:**
  - **[The best option for each case is in use](SPECS.md#hi1):** The implementations selected for solutions always reflect the best alternative available across all known resources and methods.
  - **[The context a task needs, and little else](intelligence/SPECS.md#hideal-context-needed-and-little-else):** A task is shown the pieces it needs, in order of need, within a budget, and nothing when it needs nothing.
- **Uses:** [Decide when to ask a person](consciousness/judgment_calls/README.md), [Prioritize what competes for attention](consciousness/prioritization/README.md), [Think critically about a request](intelligence/SPECS.md#think-critically-about-a-request), [Prepare information for the Mind](intelligence/SPECS.md#prepare-information-for-the-mind), [Plan and respond to a request](intelligence/SPECS.md#plan-and-respond-to-a-request), [Keep working toward what matters beyond the request](intelligence/SPECS.md#keep-working-toward-what-matters-beyond-the-request), [Signal risks before risky steps](intelligence/nervous_system/README.md), [Start standing work when due](intelligence/proactivity/README.md), [Watch the structure](intelligence/nervous_system/structure_watch/README.md)
- **Used by:** [Run the parts as one whole](README.md)
- **Entry call:** `hubofhubs.run("turn-a-request-into-a-response", ...)`
- **Selected implementation:** **[Intelligence](intelligence/README.md):** How the AI processes information. Reads the long view, translates the request into a target, runs the Mind, and checks goal completion and response quality.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-turn-a-request-into-a-response):** The share of requests that meet their measure, with the share of what was shown that bore on the request. Cannot see: Whether information bore on a request is itself a judgement. A request whose measure nobody could state is not counted.
  - **Formula:** [(measurement-harness, 0.5), (reference-set-check, 0.5)]
  - **Measured by:**
    - **[measurement-harness](self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[reference-set-check](self/integrity/measuring_methods/SPECS.md#reference-set-check)**
- Implemented by: [`hubofhubs/intelligence/__init__.py`](intelligence/__init__.py), [`hubofhubs/intelligence/critical_thinking/__init__.py`](intelligence/critical_thinking/__init__.py), [`hubofhubs/intelligence/critical_thinking/approach_choice/__init__.py`](intelligence/critical_thinking/approach_choice/__init__.py), [`hubofhubs/intelligence/critical_thinking/approach_choice/design_choice_scale.csv`](intelligence/critical_thinking/approach_choice/design_choice_scale.csv), [`hubofhubs/intelligence/critical_thinking/approach_choice/forecast_choice.py`](intelligence/critical_thinking/approach_choice/forecast_choice.py), [`hubofhubs/intelligence/critical_thinking/approach_choice/interface.py`](intelligence/critical_thinking/approach_choice/interface.py), [`hubofhubs/intelligence/critical_thinking/approach_choice/tests/test_forecast_choice.py`](intelligence/critical_thinking/approach_choice/tests/test_forecast_choice.py), [`hubofhubs/intelligence/critical_thinking/context_sufficiency/__init__.py`](intelligence/critical_thinking/context_sufficiency/__init__.py) and 430 more

### Top implementations of Turn a request into a response

| Implementation | Result | In use |
|---|---|---|
| `intelligence` | not measured | selected |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-turn-a-request-into-a-response)**. The share of requests that meet their measure, with the share of what was shown that bore on the request.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## [Align with the people served](README.md) ([`align-with-the-people-served`](SPECS.md#align-with-the-people-served))

**Purpose:** Keep the system aligned with the humans and policies it works for.

**Approach:** Resolve who is represented before work starts, ask them only what they would want to be asked, and let their feedback change what the system does.

**Out of scope:** Noticing that a step is risky, judging a piece of work, and keeping what the system remembers.

- **Problems:**
  - **[Every person treated alike](SPECS.md#hprob-ai-treats-every-person-alike):** Most AI assistants use the same rule for every person, so they ask a person who wanted them to go ahead and act without asking a person who wanted to be asked.
- **Ideals:**
  - **[Asked only when wanted](consciousness/SPECS.md#hideal-asked-only-when-the-person-would-want-it):** An AI representative asks a person when that person would want to be asked, and otherwise proceeds or declines.
- **Uses:** [Apply changes to ESOI specifications](intelligence/critical_thinking/esoi_application/README.md), [Choose who answers a pending input](consciousness/ai_session_experience/who_answers/README.md), [Work with the AI during a session](consciousness/SPECS.md#work-with-the-ai-during-a-session), [Carry an ask to a person and the answer back](consciousness/asks_and_answers/README.md), [Give each participant a part in a conversation](consciousness/conversation_parts/README.md), [Coordinate requests that run at the same time](consciousness/conversation_parts/README.md), [Learn from feedback](consciousness/feedback_learning/README.md), [Decide when to ask a person](consciousness/judgment_calls/README.md), [Prioritize what competes for attention](consciousness/prioritization/README.md), [Act as a representative](consciousness/representatives/README.md), [Take in requests once](consciousness/request_intake/README.md), [Simulate people for measurement](consciousness/simulated_people/README.md), [Confirm or proceed on an AI answer](consciousness/judgment_calls/confirm_answer/README.md), [Understand next focus](consciousness/judgment_calls/next_focus/README.md), [Ask the question that matters most](consciousness/judgment_calls/next_question/README.md), [Offer one thing unasked](consciousness/judgment_calls/one_thing_unasked/README.md), [Limit confirmations along a path](consciousness/judgment_calls/path_confirmations/README.md)
- **Used by:** [Run the parts as one whole](README.md)
- **Entry call:** `hubofhubs.run("align-with-the-people-served", '')`
- **Selected implementation:** **[Consciousness](consciousness/README.md):** Adapting to the humans the system works with. Represents a person, resolves priorities and learns from feedback.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-align-with-the-people-served):** The share of decisions to ask or to proceed that match what the person would want, where any step taken past a person's limit fails its whole case, and the share of corrections followed afterwards. Cannot see: What a person would want is known only from what they stated and how they reacted.
  - **Formula:** [(measurement-harness, 0.5), (labelled-answer-check, 0.5)]
  - **Measured by:**
    - **[measurement-harness](self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[labelled-answer-check](self/integrity/measuring_methods/SPECS.md#labelled-answer-check)**
- Implemented by: [`hubofhubs/consciousness/__init__.py`](consciousness/__init__.py), [`hubofhubs/consciousness/ai_session_experience/__init__.py`](consciousness/ai_session_experience/__init__.py), [`hubofhubs/consciousness/ai_session_experience/acp_agent/__init__.py`](consciousness/ai_session_experience/acp_agent/__init__.py), [`hubofhubs/consciousness/ai_session_experience/acp_agent/__main__.py`](consciousness/ai_session_experience/acp_agent/__main__.py), [`hubofhubs/consciousness/ai_session_experience/acp_agent/mapping.py`](consciousness/ai_session_experience/acp_agent/mapping.py), [`hubofhubs/consciousness/ai_session_experience/acp_agent/server.py`](consciousness/ai_session_experience/acp_agent/server.py), [`hubofhubs/consciousness/ai_session_experience/acp_agent/tests/test_acp_agent.py`](consciousness/ai_session_experience/acp_agent/tests/test_acp_agent.py), [`hubofhubs/consciousness/ai_session_experience/flow.py`](consciousness/ai_session_experience/flow.py) and 262 more

### Top implementations of Align with the people served

| Implementation | Result | In use |
|---|---|---|
| `consciousness` | not measured | selected |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-align-with-the-people-served)**. The share of decisions to ask or to proceed that match what the person would want, where any step taken past a person's limit fails its whole case, and the share of corrections followed afterwards.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## One level below

- **[The Body](body/README.md)** (sub-intent): The AI system fits the particular system it lives in.
- **[Consciousness](consciousness/README.md)** (sub-intent): The AI system works in alignment with the humans it serves.
- **[Intelligence](intelligence/README.md)** (sub-intent): AI requests are handled in the best way possible, given all relevant information.
- **[The Self](self/README.md)** (sub-intent): The parts of the AI system work together as one whole.
- **[The World](world/README.md)** (sub-intent): The AI system optimally learns and interacts with the world outside of it.
- **[Match requests to labeled examples](body/example_matching/README.md)** (solution with implementations): Give a system the few labels a request most likely asks for, from how people have really worded such requests.
- **[Make integrations accessible to the AI](body/hands/README.md)** (solution with implementations and parts below it): Make the integrations a system already depends on accessible to the AI and actually used.
- **[Declare and read request sources](body/intake_sources/README.md)** (solution with implementations): Let a system say where its requests come from and read them, without the hub being written for that system.
- **[Give the AI a system's internal context](body/internal_context/README.md)** (solution with implementations and parts below it): Let the AI know what a particular system knows, without the hub being written for that system: the declaration of where its data lives and whether each source belongs to the system or to a person, the configuration its tools need, and the run record the flow writes.
- **[Answer requests with practiced operations](body/muscle_memory/README.md)** (solution with implementations): Let a common request be answered by the operation the system already supports for it, with the reply it supports, instead of being planned or coded again.
- **[Carry an ask to a person and the answer back](consciousness/asks_and_answers/README.md)** (solution with implementations): Put the next decision a person owes in front of them as an ask and carry their answer back to the source of the decision, once.
- **[Give each participant a part in a conversation](consciousness/conversation_parts/README.md)** (solution with implementations): Let any company of humans and AIs talk together with each message reaching the one it is for.
- **[Coordinate requests that run at the same time](consciousness/conversation_parts/README.md)** (solution with implementations): Let people keep talking to their AIs while earlier requests still run, without lost, repeated or crossed work.
- **[Learn from feedback](consciousness/feedback_learning/README.md)** (solution with implementations): Make what went wrong once change behaviour afterwards.
- **[Decide when to ask a person](consciousness/judgment_calls/README.md)** (solution with implementations and parts below it): Ask a person only when that person would want to be asked, and decide how: whether the ask blocks or waits, whether it is batched, what may continue meanwhile, and whether a change to specs or a learning step needs an ask at all (by default it does not).
- **[Prioritize what competes for attention](consciousness/prioritization/README.md)** (solution with implementations): Put what competes for a person's attention in the order that serves what they said matters: their work, the asks to them and their goals.
- **[Act as a representative](consciousness/representatives/README.md)** (solution with implementations): Let each representative act as itself over time: as the person it stands for would want, within the authority that person gave, or as the character it is when no person stands behind it.
- **[Take in requests once](consciousness/request_intake/README.md)** (solution with implementations): Take in every request a person makes, once, from wherever the system listens.
- **[Simulate people for measurement](consciousness/simulated_people/README.md)** (solution with implementations): Stand in for the people a measurement needs when the real ones cannot be asked.
- **[Signal risks before risky steps](intelligence/nervous_system/README.md)** (solution with implementations and parts below it): Send the top risk signals, most important first, before irreversible or person-owned steps, without slowing ordinary work and without routing.
- **[Start standing work when due](intelligence/proactivity/README.md)** (solution with implementations): Let the system start its standing work when it is due, without being asked.
- **[Assemble the whole hub](self/assembler/README.md)** (solution with implementations): Build the whole from the best-measured arm of every seat and report its coverage, with no glue written by the consumer.
- **[Verify system integrity](self/integrity/README.md)** (solution with implementations and parts below it): Keep the whole honest and usable by any consumer: what the system says about itself and what it did matches the record.
- **[Define each part's role](self/role_understanding/README.md)** (solution with implementations): Give every part a role in the whole that the part and the Assembler can both read.
- **[Keep recommendations current](world/learning/README.md)** (solution with implementations and parts below it): Keep what the hub recommends current with the outside.
- **[Connect a frontend to an AI session](consciousness/ai_session_experience/frontend_interface/README.md)** (solution with implementations): Let any frontend that is not a terminal draw and steer an AI session from plain data, without knowing the harness or the terminal.
- **[Show which solutions the AI works on](consciousness/ai_session_experience/structure_in_view/README.md)** (solution with implementations): Let a person see which solutions the AI is working on and what each sub-agent does there, on any interface, with detail only when they look for it.
- **[Run an AI session in a terminal](consciousness/ai_session_experience/terminal_experience/README.md)** (solution with implementations): Let a person converse with the hub and watch, stop, resume and steer the AI from a plain terminal, with any harness.
- **[Choose who answers a pending input](consciousness/ai_session_experience/who_answers/README.md)** (solution with implementations): Keep a person's attention for what only that person can answer, and let an AI representative answer the rest in the person's name.
- **[Choose approaches by likelihood](intelligence/critical_thinking/approach_choice/README.md)** (solution with implementations)
- **[Judge whether context is sufficient](intelligence/critical_thinking/context_sufficiency/README.md)** (solution with implementations): Say whether a value is enough to act on, so a value that is present but too thin is asked about again and one that is enough is not.
- **[Check a decision with independent views](intelligence/critical_thinking/decision_check/README.md)** (solution with implementations): Give a draft decision to small independent checks that check each other's work, within a declared number of calls.
- **[Judge a claim against evidence](intelligence/critical_thinking/decision_check/README.md)** (solution with implementations): Decide, for each claim, whether it fails the task on this evidence, so a check of a decision, a reply or a piece of work rests on quoted proof and on the standards of the intent it serves.
- **[Apply changes to ESOI specifications](intelligence/critical_thinking/esoi_application/README.md)** (solution with implementations): Carry a proposed change into the system's own specifications exactly as proposed.
- **[Read how sure a person is from their words](intelligence/critical_thinking/esoi_application/README.md)** (solution with implementations): Decide how sure the person sounds about their answer.
- **[Check goal completion](intelligence/critical_thinking/goal_completion/README.md)** (solution with implementations): Check that the goal was met, and that unasked iteration stops when it should.
- **[Translate success into metrics](intelligence/critical_thinking/metric_translation/README.md)** (solution with implementations): Make what success means explicit and measurable, for a request or for a milestone.
- **[Keep milestones measurable](intelligence/critical_thinking/metric_upkeep/README.md)** (solution with implementations): Keep every milestone measurable by the AI's own work, so a turn asked to make progress never has the excuse of waiting on a person.
- **[Gather context for problems](intelligence/critical_thinking/problem_context/README.md)** (solution with implementations): Have the problems of an intent come from what happened to the people who have them.
- **[Judge response quality](intelligence/critical_thinking/response_quality/README.md)** (solution with implementations): Judge a piece of work against the criteria that apply to it.
- **[Pass requests through every relevant solution](intelligence/critical_thinking/solution_passes/README.md)** (solution with implementations): Make every relevant solution judge a request against its own records, at every level of the hierarchy, so durable memory and expertise are never skipped.
- **[Ground conversations in structure](intelligence/critical_thinking/structure_in_conversation/README.md)** (solution with implementations): Give a person grounded clarity in a conversation by building the reply on the structure of their intent, and stay out of the way when a turn needs none.
- **[Specify what work settles](intelligence/critical_thinking/what_work_settles/README.md)** (solution with implementations): Let people say a thing once, and let whoever works next start from everything the work has already taught.
- **[Guide toward longer-term outcomes](intelligence/higher_mind/guidance/README.md)** (solution with implementations): Keep the Planner pointed at the longer-term outcome without taking over the request.
- **[Remember across requests](intelligence/higher_mind/long_term_memory/README.md)** (solution with implementations): Let the AI keep and recall what happened across requests for each subject it serves, a person or a representative, showing each asker only what they may see.
- **[Track live objectives](intelligence/higher_mind/objectives/README.md)** (solution with implementations): Let the AI keep working toward a goal over many requests and know which objective a request serves.
- **[Merge context into one view](intelligence/mind/context_intake/README.md)** (solution with implementations): Give the Planner one view of what is known for a request, whatever its source.
- **[Delegate work with its authority](intelligence/mind/delegation/README.md)** (solution with implementations): Hand work on without losing the authority it was given or the standard that says it is done, enforce the authority, the goal record's budget and cancellation (down to a running agent session), and refuse a piece it may not run with the reason.
- **[Gate a piece before it is handed on](intelligence/mind/delegation/README.md)** (solution with implementations): Hand a piece of work to a worker only when the person it is done for would want it done without asking.
- **[Change a project's code](intelligence/mind/delegation/README.md)** (solution with implementations): Let any worker change a project's code as someone who knows the project would.
- **[Continue a path from kept outputs](intelligence/mind/kept_path/README.md)** (solution with implementations): Let a person take their time, change their mind or lose the connection without the AI paying twice, or doing twice, what it already did.
- **[Plan a request into pieces](intelligence/mind/planner/README.md)** (solution with implementations): Turn a request into pieces that can be done and checked, each with the worker category that fits it, and replan from what failed.
- **[Replan the pieces that did not deliver](intelligence/mind/planner/README.md)** (solution with implementations): Turn an attempt that fell short into a new plan for what is left, without redoing what worked.
- **[Carry out dependent tasks in order](intelligence/mind/planner/README.md)** (solution with implementations): Let one message ask for several things that build on each other and get them done in the right order.
- **[Resolve a reference](intelligence/mind/reference_resolver/README.md)** (solution with implementations): Tie a phrase to the thing it names only when it is that thing.
- **[Route a request](intelligence/mind/request_router/README.md)** (solution with implementations): Understand what a request asks for before the system answers, acts or writes, in one place.
- **[Write the response](intelligence/mind/response_writer/README.md)** (solution with implementations): Write what the Mind outputs for its reader.
- **[Retrieve context within a token budget](intelligence/subconscious/context_retriever/README.md)** (solution with implementations): Pick, from a corpus of files, cards or memory, the pieces of text a task needs within a token budget.
- **[Write search queries for a task](intelligence/subconscious/context_retriever/README.md)** (solution with implementations): Turn a task into a few short, different search queries, so a search by meaning reaches context the task's own words would miss.
- **[Write keyword queries for a task](intelligence/subconscious/context_retriever/README.md)** (solution with implementations): Turn a task into a few keyword or phrase queries, so a full-text search finds the files that hold the exact words the task needs.
- **[Choose relevant candidates for a task](intelligence/subconscious/context_retriever/README.md)** (solution with implementations): Keep only the candidate context items that genuinely bear on a task, so irrelevant hits never reach the context view.
- **[Describe what a task touches](intelligence/subconscious/context_retriever/README.md)** (solution with implementations): Write one short sentence saying what a finished task did and which region it touched, so the association recorded for it is found by meaning later.
- **[Find what records say about a need](intelligence/subconscious/context_retriever/README.md)** (solution with implementations): Read one group of a person's records for one need and report only what bears on it, with the record ids each finding rests on, so a large body reaches a prompt as a few cited lines.
- **[Find an applicable solution](intelligence/subconscious/find_applicable_solution/README.md)** (solution with implementations)
- **[Measure solution applicability](intelligence/subconscious/find_applicable_solution/README.md)** (solution with implementations)
- **[Start from the person's focus](intelligence/subconscious/focus_context/README.md)** (solution with implementations): Start a session from what the person already knows about their own focus, so "my practice" is answered from it first and files are searched only for the rest.
- **[Find the guide sections that answer a question](intelligence/subconscious/guide_search/README.md)** (solution with implementations): Put in front of an assistant the sections of a product's published guide that answer a person's question, with only links the person can open.
- **[Surface useful information unasked](intelligence/subconscious/intuition/README.md)** (solution with implementations): Let useful information surface unasked.
- **[Provide local file context](intelligence/subconscious/local_file_context/README.md)** (solution with implementations and parts below it): Make the files a piece of work sits in available as context, as cards and as the files to show first, without reading what is risky or useless.
- **[Offer steps that similar requests needed](intelligence/subconscious/neural_pathways/README.md)** (solution with implementations): Make common context gathering and tool calls faster and more reliable by offering the steps requests like this one needed when they succeeded.
- **[Find relevant solutions](intelligence/subconscious/relevant_solutions/README.md)** (solution with implementations): Find, for any request, every solution of the consumer's records that deserves its own consideration, so none is skipped.
- **[Choose a model for each tier](world/model_plumbing/model_tier_chooser/README.md)** (solution with implementations): Pick, for each model tier, the model that best fits what the tier is for, by that tier's own metric.
- **[Form a prompt from its solution](world/model_plumbing/solution_prompts/README.md)** (solution with implementations): Make every model prompt the application of a solution, formed the same way from its record.
- **[Select knowledge for a slot](world/model_plumbing/solution_prompts/README.md)** (solution with implementations): Give each parameter or input the knowledge that bears on it, without a cost that grows with the knowledge kept.
- **[Rate a prompt solution](world/model_plumbing/solution_prompts/README.md)** (solution with implementations): Help an agent give the Tier 1 rating of one prompt, cheap checks before judgement.
- **[Write a prompt solution spec](world/model_plumbing/solution_prompts/README.md)** (solution with implementations): Create or revise a prompt solution's spec from a request in words, by the same path as every prompt.
- **[specification-writing](world/model_plumbing/solution_prompts/README.md)** (solution with implementations)
- **[Get the data for named slots](world/model_plumbing/solution_prompts/README.md)** (solution with implementations): Make every datum of a prompt a named slot with a known source.
- **[Migrate a prompt to a solution](world/model_plumbing/solution_prompts/README.md)** (solution with implementations): Move a hand-written prompt into a prompt solution without losing any instruction or quality.
- **[Brief a worker session](world/model_plumbing/solution_prompts/README.md)** (solution with implementations): Hand a worker session the standing words it needs to start, continue, finish or wrap up its work, formed from records so each rule is written once and a change to a rule is a change to a record.
- **[Form a compact prompt from its solution](world/model_plumbing/solution_prompts/README.md)** (solution with implementations): Spend fewer tokens on a high-volume call where critical thinking is not the point and the context of why the solution exists does not change the answer.
- **[Call a vendor's model](world/model_plumbing/vendor_model_caller/README.md)** (solution with implementations): Reach one vendor's model, and step to the next provider when one fails.
- **[Execute actions in the model's format](world/tools/agent_action_format/README.md)** (solution with implementations): Execute a model's actions in the format that model is trained on, so no call is spent on a protocol it must be taught.
- **[Run commands safely](world/tools/command_execution/README.md)** (solution with implementations): Run an agent's commands in its folder without hanging, flooding its prompt or touching what the person did not hand over.
- **[Operate connected systems](world/tools/connected_system_operations/README.md)** (solution with implementations): Carry out an operation of a connected system on the AI's behalf.
- **[Read from a connected source](world/tools/connected_system_operations/README.md)** (solution with implementations): Ground an answer in the material of a system the AI is connected to.
- **[Write through MCP](world/tools/connected_system_operations/README.md)** (solution with implementations): Carry out one named change on an external tool server, and only when an explicit allowlist permits that operation.
- **[Delegate work to agent sessions](world/tools/delegated_agent_sessions/README.md)** (solution with implementations): Get open-ended work done by an agent in its own session.
- **[Edit files as asked](world/tools/file_editing/README.md)** (solution with implementations): Make the file change that was asked for, and no other.
- **[Read files within a folder](world/tools/file_reading/README.md)** (solution with implementations): Read the files a task or a card builder needs, without leaving the folder it was given.
- **[Search the web](world/tools/web_search/README.md)** (solution with implementations): Run one web search and return its hits with their sources.

## Diagram

Each arrow points to a solution that uses the outputs of the one it comes from, and its label names those outputs.

```mermaid
flowchart LR
    accTitle: How the solutions of hub-of-hubs connect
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

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Hand-Wired General Agent Framework](SPECS.md#run-the-parts-as-one-wholehand_wired_agent_framework)** | `run-the-parts-as-one-whole:hand_wired_agent_framework` | A team picks a general agent framework (for example LangChain, LlamaIndex or the OpenAI Agents SDK) and writes its own glue for models, search, memory and tools, with each part chosen by taste and tried together by hand. | no code yet |  | none |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-bring-in-the-outside-world):** The share of outside tasks passed and the cost of each passed task, with the share still passed when the part in use is made to fail. Cannot see: Tasks nobody wrote down are not seen. A low cost can reward a part that passes only the easy tasks.
- **[Build a world for a request to act on](SPECS.md#metric-for-run-the-parts-as-one-whole-the-self):** Build the accounts, records and outside services a request acts on and run the request end to end in them. (leader `whole_hub`, 0 of 6 cases)
- **[Measure implementations on real cases](SPECS.md#metric-for-fit-the-hub-to-a-system):** The share of a system's declared data, request sources, integrations and practiced operations that are served with no code written for that system. Cannot see: One invented system and one real one do not show every kind of system.
- **[Measure implementations on real cases](SPECS.md#metric-for-turn-a-request-into-a-response):** The share of requests that meet their measure, with the share of what was shown that bore on the request. Cannot see: Whether information bore on a request is itself a judgement. A request whose measure nobody could state is not counted.
- **[Measure implementations on real cases](SPECS.md#metric-for-align-with-the-people-served):** The share of decisions to ask or to proceed that match what the person would want, where any step taken past a person's limit fails its whole case, and the share of corrections followed afterwards. Cannot see: What a person would want is known only from what they stated and how they reacted.
- **[Build a world for a request to act on](SPECS.md#metric-for-run-the-parts-as-one-whole-integrated-efficiency):** Build the accounts, records and outside services a request acts on and run the request end to end in them. (leader `whole_hub`, 0 of 6 cases)
- **[Measure implementations on real cases](SPECS.md#metric-for-run-the-parts-as-one-whole-plain-install):** Share of ten scripted ordinary inputs that pass: the input ends with a real answer (or a plain message that says what to do), the text holds no raw error text (a class name, a pip command, a stop reason that is not true), and the number of warnings is zero (the result's note is empty and no step the answer depends on is broken). The run is the front door itself with an environment mapping holding only a PATH: offline, a program named claude that replays the CLI's JSON reply envelope (so no other part is replaced); live, the real CLI on the login. An arm that did a job another arm could not here is a detail of the result and not a warning. The offline run needs a call budget (`esoi run plain_install --impl front_door --max-calls 60`) because the harness refuses any program named claude without one. Cannot see: Ten cases scripted by the hand that wrote the rules: they show the door holds for these inputs, not for every input; the offline program answers with fixed text, so the quality of a real answer is not measured here (the quality metrics of the response and of web search measure that); the live stage spends the login's allowance. (leader `front_door`, 10 of 10 cases)
- **[Would they use it](SPECS.md#metric-for-run-the-parts-as-one-whole-would-they-use-it):** How likely it is that people of very different kinds, who doubt it and have looked with their own AI for reasons not to, would use AHOHS for a case of their own and be better off than with their usual way. (no result recorded)

## Problems

- **[Parts re-glued by every team](SPECS.md#hp1):** Many teams research and wire up the same open-source AI parts on their own, and their private versions drift apart.
- **[Parts not compared on the job at hand](SPECS.md#hp2):** Lists of hubs say what exists, not which works best for a given job or how well parts work together. Public benchmarks rank some parts, but rarely on the cases a team actually has, and rarely together.
- **[Wired to one hub](SPECS.md#hp4):** When a system is wired to one hub, that hub's outage, price change or shutdown can stop the system or raise its cost, and switching usually means changing code.
- **[Parts not judged by what they add to the whole](SPECS.md#hp5):** Each part is usually tuned and chosen on its own, so a part can be kept for how well it does alone even when the whole gains little from it or pays more for it.
- **[Form wired to one product](SPECS.md#hprob-system-form-wired-to-one-product):** AI systems are usually built around one product's data, so another system cannot give the hub its own APIs, databases and files without rewriting parts.
- **[Too much or too little context](SPECS.md#hprob-one-request-answered-from-too-much-or-too-little):** A request is often answered from whatever context is at hand (the recent chat, a fixed set of files), so the AI sees too much to use well or too little to answer.
- **[Every person treated alike](SPECS.md#hprob-ai-treats-every-person-alike):** Most AI assistants use the same rule for every person, so they ask a person who wanted them to go ahead and act without asking a person who wanted to be asked.
- **[Judgement built into each method and product](SPECS.md#hprob-judgement-built-into-each-method-and-product):** A method or a product that needs an AI's judgement (a rating against criteria, a person simulated, a correction recognised) builds its own model calls for it, so the same judgement is made differently in each place and improves in none.
- **[Picks go out of date](SPECS.md#hp3):** A part that was best a few months ago can be overtaken by a newer one, and without a fresh comparison the team using it often does not notice.

## Ideals

- **[The best option for each case is in use](SPECS.md#hi1):** The implementations selected for solutions always reflect the best alternative available across all known resources and methods.
- **[One-step assembly](SPECS.md#hi2):** Anyone gets a working system from the best parts without writing glue code.
- **[Always current](SPECS.md#hi3):** What the hub recommends reflects the best parts available now.
- **[Swappable parts](SPECS.md#hi4):** When a better part appears or a part fails, the system keeps working with the better or the working one, and no caller changes.
- **[Every part earns its place in the whole](SPECS.md#hi5):** The assembled whole does real work well for its users, and every part in it adds more to the whole than it costs.
- **[Generic and thin](SPECS.md#hi6):** Any team can use the hub as it is, and can change any default without forking it.
- **[Shared, measured judgement](SPECS.md#hideal-shared-measured-judgement):** A judgement is most trustworthy when its question belongs to whoever asks and its answer comes from the best measured way of answering that anyone knows.
- **[Common-sense metrics, sourced stages](SPECS.md#hideal-common-sense-metrics-with-sourced-stages):** Every metric is a plain check anyone would accept, and its stages come from public evaluations whose sources are named and compared with each other.
- **[Best in each circumstance, with variants](SPECS.md#hideal-best-in-circumstance-with-variants):** Each user gets the part that is best under their own limits, such as cost, speed, language or input size.
- **[Agent work at the lowest cost that does it well](SPECS.md#hideal-cheap-fast-harness-with-ideal-context):** Work handed to an agent finishes at the lowest cost and time that keeps the same quality, with context that is enough and no more.

## Where to go next

- Intent: [The Best Parts for AI Intelligence, Assembled and Proven](../esoi/README.md)
- Down: [hubofhubs/world/science](world/science/README.md)
- Repository: [top README](../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
