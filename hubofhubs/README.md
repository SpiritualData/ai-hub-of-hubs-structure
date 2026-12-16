# hubofhubs

Breadcrumb: [Top](../esoi/README.md) > hubofhubs

Part of [The best parts for AI intelligence, assembled and proven](../esoi/README.md)

## World (`the-world`)

Bring in what is outside the system and let the AI act on it through the best available tool.

- Out of scope: What the system itself keeps (its own data and its records), and what a particular system declares as its own.
- Delegates to: the-body
- Entry call: `hubofhubs.run("the-world", 'latest Rust version')`
- Selected implementation: Awareness of the outside and interaction with it (`world`)
- Metric: Outside tasks passed for their cost
- Implemented by: [`hubofhubs/world/__init__.py`](world/__init__.py), [`hubofhubs/world/flow.py`](world/flow.py), [`hubofhubs/world/interface.py`](world/interface.py), [`hubofhubs/world/learning/__init__.py`](world/learning/__init__.py), [`hubofhubs/world/learning/interface.py`](world/learning/interface.py), [`hubofhubs/world/learning/investigation_record.py`](world/learning/investigation_record.py), [`hubofhubs/world/learning/investigation_store.py`](world/learning/investigation_store.py), [`hubofhubs/world/learning/recorded_research.py`](world/learning/recorded_research.py) and 215 more

### Top implementations of World

No implementation has a recorded result yet, so the choice is not backed by a measurement.

**How it is scored:** Outside tasks passed for their cost. Ensures whatever lies outside the system is reached through the best available part of its kind, so the system gains when the outside improves and keeps working when a part fails.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## The Self (`the-self`)

Keep every part working as one whole for one request.

- Out of scope: How any part does its own work.
- Delegates to: the-intelligence, the-body, the-world, the-consciousness
- Entry call: `hubofhubs.run("the-self", ...)`
- Selected implementation: The parts working as one whole (`self`)
- Metric: The whole answers as one, Integrated efficiency of the whole, The front door works on a plain install
- Implemented by: [`hubofhubs/self/__init__.py`](self/__init__.py), [`hubofhubs/self/assembler/__init__.py`](self/assembler/__init__.py), [`hubofhubs/self/assembler/arm_needs.py`](self/assembler/arm_needs.py), [`hubofhubs/self/assembler/availability.py`](self/assembler/availability.py), [`hubofhubs/self/assembler/cli.py`](self/assembler/cli.py), [`hubofhubs/self/assembler/interface.py`](self/assembler/interface.py), [`hubofhubs/self/assembler/oneline.py`](self/assembler/oneline.py), [`hubofhubs/self/assembler/resolution.py`](self/assembler/resolution.py) and 34 more

### Top implementations of The Self

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | `whole_hub` | 0% (0 of 6 cases) | n/a |  |

The one in use is chosen at the deciding stage of the cascade (see the leaderboard), which can differ from the latest run ranked here.

**How it is scored:** The whole answers as one. Ensures a person who asks the assembled whole gets one capable, honest response, so that parts which each pass alone cannot fail together unnoticed.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Body (`the-body`)

Fit the hub to one particular system from that system's own declarations.

- Out of scope: Reading or changing a system's data, and choosing what a request needs from it.
- Delegates to: the-world, the-intelligence
- Entry call: `hubofhubs.run("the-body", '')`
- Selected implementation: The form and internal context of a system (`body`)
- Metric: A system fits by declaration
- Implemented by: [`hubofhubs/body/__init__.py`](body/__init__.py), [`hubofhubs/body/example_matching/__init__.py`](body/example_matching/__init__.py), [`hubofhubs/body/example_matching/embedded_search.py`](body/example_matching/embedded_search.py), [`hubofhubs/body/example_matching/example_set.py`](body/example_matching/example_set.py), [`hubofhubs/body/example_matching/improve_examples.py`](body/example_matching/improve_examples.py), [`hubofhubs/body/example_matching/interface.py`](body/example_matching/interface.py), [`hubofhubs/body/example_matching/masked_examples.py`](body/example_matching/masked_examples.py), [`hubofhubs/body/example_matching/masking.py`](body/example_matching/masking.py) and 93 more

### Top implementations of Body

No implementation has a recorded result yet, so the choice is not backed by a measurement.

**How it is scored:** A system fits by declaration. Ensures a system can put the hub to work on itself by declaring what is its own, so that no code is written for that system anywhere in the hub.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Intelligence (`the-intelligence`)

Turn one request and what is known into a response that meets its goal.

- Out of scope: Where a system's data lives, what lies outside the system, and what the person a request is for would want.
- Delegates to: the-body, the-world, the-consciousness
- Entry call: `hubofhubs.run("the-intelligence", ...)`
- Selected implementation: How the AI processes information (`intelligence`)
- Metric: Requests meet their measure from what bears on them
- Implemented by: [`hubofhubs/intelligence/__init__.py`](intelligence/__init__.py), [`hubofhubs/intelligence/critical_thinking/__init__.py`](intelligence/critical_thinking/__init__.py), [`hubofhubs/intelligence/critical_thinking/decision_check/__init__.py`](intelligence/critical_thinking/decision_check/__init__.py), [`hubofhubs/intelligence/critical_thinking/decision_check/agreement.py`](intelligence/critical_thinking/decision_check/agreement.py), [`hubofhubs/intelligence/critical_thinking/decision_check/checks.py`](intelligence/critical_thinking/decision_check/checks.py), [`hubofhubs/intelligence/critical_thinking/decision_check/interface.py`](intelligence/critical_thinking/decision_check/interface.py), [`hubofhubs/intelligence/critical_thinking/decision_check/mistakes.py`](intelligence/critical_thinking/decision_check/mistakes.py), [`hubofhubs/intelligence/critical_thinking/decision_check/remainder.py`](intelligence/critical_thinking/decision_check/remainder.py) and 329 more

### Top implementations of Intelligence

No implementation has a recorded result yet, so the choice is not backed by a measurement.

**How it is scored:** Requests meet their measure from what bears on them. Ensures each request is answered to its own measure of success from the information that bears on it, so quality does not depend on showing a model everything.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Consciousness (`the-consciousness`)

Keep the system aligned with the humans and policies it works for.

- Out of scope: Noticing that a step is risky, judging a piece of work, and keeping what the system remembers.
- Delegates to: the-intelligence, the-body
- Entry call: `hubofhubs.run("the-consciousness", '')`
- Selected implementation: Adapting to the humans the system works with (`consciousness`)
- Metric: People asked as they would want
- Implemented by: [`docs/reference/work-trace-event.schema.json`](../docs/reference/work-trace-event.schema.json), [`hubofhubs/consciousness/__init__.py`](consciousness/__init__.py), [`hubofhubs/consciousness/ai_session_experience/__init__.py`](consciousness/ai_session_experience/__init__.py), [`hubofhubs/consciousness/ai_session_experience/acp_agent/__init__.py`](consciousness/ai_session_experience/acp_agent/__init__.py), [`hubofhubs/consciousness/ai_session_experience/acp_agent/__main__.py`](consciousness/ai_session_experience/acp_agent/__main__.py), [`hubofhubs/consciousness/ai_session_experience/acp_agent/mapping.py`](consciousness/ai_session_experience/acp_agent/mapping.py), [`hubofhubs/consciousness/ai_session_experience/acp_agent/server.py`](consciousness/ai_session_experience/acp_agent/server.py), [`hubofhubs/consciousness/ai_session_experience/acp_agent/tests/test_acp_agent.py`](consciousness/ai_session_experience/acp_agent/tests/test_acp_agent.py) and 191 more

### Top implementations of Consciousness

No implementation has a recorded result yet, so the choice is not backed by a measurement.

**How it is scored:** People asked as they would want. Ensures the system acts for each person as that person would want: asking exactly when they would want to be asked, keeping the limits they set, and following a correction once it is given.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## One level below

- [The form and internal context of a system](body/README.md) (sub-intent): The AI system fits the particular system it lives in.
- [Adapting to the humans the system works with](consciousness/README.md) (sub-intent): The AI system works in alignment with the humans it serves.
- [How the AI processes information](intelligence/README.md) (sub-intent): AI requests are handled in the best way possible, given all relevant information.
- [The parts working as one whole](self/README.md) (sub-intent): The parts of the AI system work together as one whole.
- [Awareness of the outside and interaction with it](world/README.md) (sub-intent): The AI system optimally learns and interacts with the world outside of it.
- [Example Matching](body/example_matching/README.md) (solution with implementations): Give a system the few labels a request most likely asks for, from how people have really worded such requests.
- [Hands](body/hands/README.md) (solution with implementations): Make the integrations a system already depends on accessible to the AI and actually used.
- [Intake Sources](body/intake_sources/README.md) (solution with implementations): Let a system say where its requests come from and read them, without the hub being written for that system.
- [Internal Context](body/internal_context/README.md) (solution with implementations and parts below it): Let the AI know what a particular system knows, without the hub being written for that system: the declaration of where its data lives and whether each source belongs to the system or to a person, the configuration its tools need, and the run record the flow writes.
- [Muscle Memory](body/muscle_memory/README.md) (solution with implementations): Let a common request be answered by the operation the system already supports for it, with the reply it supports, instead of being planned or coded again.
- [Feedback Learning](consciousness/feedback_learning/README.md) (solution with implementations): Make what went wrong once change behaviour afterwards.
- [Judgment Calls](consciousness/judgment_calls/README.md) (solution with implementations): Ask a person only when that person would want to be asked, and decide how: whether the ask blocks or waits, whether it is batched, what may continue meanwhile, and whether a change to specs or a learning step needs an ask at all (by default it does not).
- [Prioritization](consciousness/prioritization/README.md) (solution with implementations): Put what competes for a person's attention in the order they would: their work, the asks to them and their goals.
- [Representatives](consciousness/representatives/README.md) (solution with implementations): Let each representative act as itself over time: as the person it stands for would want, within the authority that person gave, or as the character it is when no person stands behind it.
- [Request Intake](consciousness/request_intake/README.md) (solution with implementations): Take in every request a person makes, once, from wherever the system listens.
- [Simulated People](consciousness/simulated_people/README.md) (solution with implementations): Stand in for the people a measurement needs when the real ones cannot be asked.
- [Nervous System](intelligence/nervous_system/README.md) (solution with implementations and parts below it): Send the top risk signals, most important first, before irreversible or person-owned steps, without slowing ordinary work and without routing.
- [Proactivity](intelligence/proactivity/README.md) (solution with implementations): Let the system start its standing work when it is due, without being asked.
- [Assembler](self/assembler/README.md) (solution with implementations): Build the whole from the best-measured arm of every seat and report its coverage, with no glue written by the consumer.
- [Integrity](self/integrity/README.md) (solution with implementations): Keep the whole honest and usable by any consumer: what the system says about itself and what it did matches the record.
- [Role Understanding](self/role_understanding/README.md) (solution with implementations): Give every part a role in the whole that the part and the Assembler can both read.
- [Learning](world/learning/README.md) (solution with implementations and parts below it): Keep what the hub recommends current with the outside.
- [Frontend Interface](consciousness/ai_session_experience/frontend_interface/README.md) (solution with implementations): Let any frontend that is not a terminal draw and steer an AI session from plain data, without knowing the harness or the terminal.
- [Structure In View](consciousness/ai_session_experience/structure_in_view/README.md) (solution with implementations): Let a person see which solutions the AI is working on and what each sub-agent does there, on any interface, with detail only when they look for it.
- [Terminal Experience](consciousness/ai_session_experience/terminal_experience/README.md) (solution with implementations): Let a person converse with the hub and watch, stop, resume and steer the AI from a plain terminal, with any harness.
- [Approach Choice](intelligence/critical_thinking/approach_choice/README.md) (solution with implementations)
- [Decision Check](intelligence/critical_thinking/decision_check/README.md) (solution with implementations): Give a draft decision to small independent checks that check each other's work, within a declared number of calls.
- [ESOI Application](intelligence/critical_thinking/esoi_application/README.md) (solution with implementations): Carry a proposed change into the system's own specifications exactly as proposed.
- [Goal Completion](intelligence/critical_thinking/goal_completion/README.md) (solution with implementations): Check that the goal was met, and that unasked iteration stops when it should.
- [Metric Translation](intelligence/critical_thinking/metric_translation/README.md) (solution with implementations): Make what success means explicit and measurable, for a request or for a milestone.
- [Metric Upkeep](intelligence/critical_thinking/metric_upkeep/README.md) (solution with implementations): Keep every milestone measurable by the AI's own work, so a turn asked to make progress never has the excuse of waiting on a person.
- [Response Quality](intelligence/critical_thinking/response_quality/README.md) (solution with implementations): Judge a piece of work against the criteria that apply to it.
- [Solution Passes](intelligence/critical_thinking/solution_passes/README.md) (solution with implementations): Make every relevant solution judge a request against its own records, at every level of the hierarchy, so durable memory and expertise are never skipped.
- [Structure in conversation](intelligence/critical_thinking/structure_in_conversation/README.md) (solution with implementations): Give a person grounded clarity in a conversation by building the reply on the structure of their intent, and stay out of the way when a turn needs none.
- [Guidance](intelligence/higher_mind/guidance/README.md) (solution with implementations): Keep the Planner pointed at the longer-term outcome without taking over the request.
- [Long-Term Memory](intelligence/higher_mind/long_term_memory/README.md) (solution with implementations): Let the AI keep and recall what happened across requests for each subject it serves, a person or a representative, showing each asker only what they may see.
- [Objectives](intelligence/higher_mind/objectives/README.md) (solution with implementations): Let the AI keep working toward a goal over many requests and know which objective a request serves.
- [Context Intake](intelligence/mind/context_intake/README.md) (solution with implementations): Give the Planner one view of what is known for a request, whatever its source.
- [Delegation](intelligence/mind/delegation/README.md) (solution with implementations): Hand work on without losing the authority it was given or the standard that says it is done, enforce the authority, the goal record's budget and cancellation (down to a running agent session), and refuse a piece it may not run with the reason.
- [Planner](intelligence/mind/planner/README.md) (solution with implementations): Turn a request into pieces that can be done and checked, each with the worker category that fits it, and replan from what failed.
- [Resolve a Reference](intelligence/mind/reference_resolver/README.md) (solution with implementations): Tie a phrase to the thing it names only when it is that thing.
- [Route a Request](intelligence/mind/request_router/README.md) (solution with implementations): Understand what a request asks for before the system answers, acts or writes, in one place.
- [Response Writer](intelligence/mind/response_writer/README.md) (solution with implementations): Write what the Mind outputs for its reader.
- [Context Retriever](intelligence/subconscious/context_retriever/README.md) (solution with implementations): Pick, from a corpus of files, cards or memory, the pieces of text a task needs within a token budget.
- [Focus Context](intelligence/subconscious/focus_context/README.md) (solution with implementations): Start a session from what the person already knows about their own focus, so "my practice" is answered from it first and files are searched only for the rest.
- [Intuition](intelligence/subconscious/intuition/README.md) (solution with implementations): Let useful information surface unasked.
- [Local File Context](intelligence/subconscious/local_file_context/README.md) (solution with implementations and parts below it): Make the files a piece of work sits in available as context, as cards and as the files to show first, without reading what is risky or useless.
- [Neural Pathways](intelligence/subconscious/neural_pathways/README.md) (solution with implementations): Make common context gathering and tool calls faster and more reliable by offering the steps requests like this one needed when they succeeded.
- [Relevant Solutions](intelligence/subconscious/relevant_solutions/README.md) (solution with implementations): Find, for any request, every solution of the consumer's records that deserves its own consideration, so none is skipped.
- [Model Tier Chooser](world/model_plumbing/model_tier_chooser/README.md) (solution with implementations): Pick, for each model tier, the model that best fits what the tier is for, by that tier's own metric.
- [Vendor Model Caller](world/model_plumbing/vendor_model_caller/README.md) (solution with implementations): Reach one vendor's model, and step to the next provider when one fails.
- [Agent Action Format](world/tools/agent_action_format/README.md) (solution with implementations): Execute a model's actions in the format that model is trained on, so no call is spent on a protocol it must be taught.
- [Command Execution](world/tools/command_execution/README.md) (solution with implementations): Run an agent's commands in its folder without hanging, flooding its prompt or touching what the person did not hand over.
- [Connected System Operations](world/tools/connected_system_operations/README.md) (solution with implementations): Carry out an operation of a connected system on the AI's behalf.
- [Delegated Agent Sessions](world/tools/delegated_agent_sessions/README.md) (solution with implementations): Get open-ended work done by an agent in its own session.
- [File Editing](world/tools/file_editing/README.md) (solution with implementations): Make the file change that was asked for, and no other.
- [File Reading](world/tools/file_reading/README.md) (solution with implementations): Read the files a task or a card builder needs, without leaving the folder it was given.
- [Web Search](world/tools/web_search/README.md) (solution with implementations): Run one web search and return its hits with their sources.

## Diagram

An arrow runs from the solution that provides to the solution that builds on it; its label is what the provider outputs.

```mermaid
flowchart LR
    s0["World<br/><i>the-world</i>"]
    s1["The Self<br/><i>the-self</i>"]
    s2["Body<br/><i>the-body</i>"]
    s3["Intelligence<br/><i>the-intelligence</i>"]
    s4["Consciousness<br/><i>the-consciousness</i>"]
    s0 -->|"What the outside returned, with where it came from"| s1
    s2 -->|"Where the system's data lives, where its requests arrive, what the AI may use there and what the system already practices"| s1
    s3 -->|"A response that meets the measure of its request, or an honest account of what is left"| s1
    s4 -->|"Who the system acts for and with what authority, the order of what awaits them, whether to ask them, and what their feedback changed"| s1
```

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Hand-wired general agent framework | `the-self:hand_wired_agent_framework` | A team picks a general agent framework (for example LangChain, LlamaIndex or the OpenAI Agents SDK) and writes its own glue for models, search, memory and tools, with each part chosen by taste and tried together by hand. | no code yet |  |

## Metrics

- Outside tasks passed for their cost (`metric-the-world`): Ensures whatever lies outside the system is reached through the best available part of its kind, so the system gains when the outside improves and keeps working when a part fails.
- The whole answers as one (`metric-the-self`): Ensures a person who asks the assembled whole gets one capable, honest response, so that parts which each pass alone cannot fail together unnoticed. (leader `whole_hub`, 0 of 6 cases)
- A system fits by declaration (`metric-the-body`): Ensures a system can put the hub to work on itself by declaring what is its own, so that no code is written for that system anywhere in the hub.
- Requests meet their measure from what bears on them (`metric-the-intelligence`): Ensures each request is answered to its own measure of success from the information that bears on it, so quality does not depend on showing a model everything.
- People asked as they would want (`metric-the-consciousness`): Ensures the system acts for each person as that person would want: asking exactly when they would want to be asked, keeping the limits they set, and following a correction once it is given.
- Integrated efficiency of the whole (`metric-integrated-efficiency`): Whether the value the whole delivers for one request is worth what its parts cost: tasks completed from the user's seat and honest reporting, against the model calls, components and top-level solutions that produced them. (leader `whole_hub`, 0 of 6 cases)
- The front door works on a plain install (`metric-plain-install`): On a machine with only a logged-in Claude CLI and no vendor key, an ordinary input ends with a real answer or an honest, actionable message, and nothing is warned that most people on a plain install would see. (leader `front_door`, 10 of 10 cases)

## Problems

- Parts re-glued by every team (`HP1`): Many teams research and wire up the same open-source AI parts on their own, and their private versions drift apart.
- Parts not compared on the job at hand (`HP2`): Lists of hubs say what exists, not which works best for a given job or how well parts work together. Public benchmarks rank some parts, but rarely on the cases a team actually has, and rarely together.
- Wired to one hub (`HP4`): When a system is wired to one hub, that hub's outage, price change or shutdown can stop the system or raise its cost, and switching usually means changing code.
- Parts not judged by what they add to the whole (`HP5`): Each part is usually tuned and chosen on its own, so a part can be kept for how well it does alone even when the whole gains little from it or pays more for it.
- Form wired to one product (`hprob-system-form-wired-to-one-product`): AI systems are usually built around one product's data, so another system cannot give the hub its own APIs, databases and files without rewriting parts.
- Too much or too little context (`hprob-one-request-answered-from-too-much-or-too-little`): A request is often answered from whatever context is at hand (the recent chat, a fixed set of files), so the AI sees too much to use well or too little to answer.
- Every person treated alike (`hprob-ai-treats-every-person-alike`): Most AI assistants use the same rule for every person, so they ask a person who wanted them to go ahead and act without asking a person who wanted to be asked.
- Judgement built into each method and product (`hprob-judgement-built-into-each-method-and-product`): A method or a product that needs an AI's judgement (a rating against criteria, a person simulated, a correction recognised) builds its own model calls for it, so the same judgement is made differently in each place and improves in none.
- Picks go out of date (`HP3`): A part that was best a few months ago can be overtaken by a newer one, and without a fresh comparison the team using it often does not notice.

## Ideals

- The best option for each case is in use (`HI1`): The implementations selected for solutions always reflect the best alternative available across all known resources and methods.
- One-step assembly (`HI2`): Anyone gets a working system from the best parts without writing glue code.
- Always current (`HI3`): What the hub recommends reflects the best parts available now.
- Swappable parts (`HI4`): When a better part appears or a part fails, the system keeps working with the better or the working one, and no caller changes.
- Every part earns its place in the whole (`HI5`): The assembled whole does real work well for its users, and every part in it adds more to the whole than it costs.
- Generic and thin (`HI6`): Any team can use the hub as it is, and can change any default without forking it.
- Shared, measured judgement (`hideal-shared-measured-judgement`): A judgement is most trustworthy when its question belongs to whoever asks and its answer comes from the best measured way of answering that anyone knows.
- Common-sense metrics, sourced stages (`hideal-common-sense-metrics-with-sourced-stages`): Every metric is a plain check anyone would accept, and its stages come from public evaluations whose sources are named and compared with each other.
- Best in each circumstance, with variants (`hideal-best-in-circumstance-with-variants`): Each user gets the part that is best under their own limits, such as cost, speed, language or input size.
- Agent work at the lowest cost that does it well (`hideal-cheap-fast-harness-with-ideal-context`): Work handed to an agent finishes at the lowest cost and time that keeps the same quality, with context that is enough and no more.

## Where to go next

- Intent: [The best parts for AI intelligence, assembled and proven](../esoi/README.md)
- Down: [hubofhubs/body/example_matching](body/example_matching/README.md)
- Down: [hubofhubs/body/hands](body/hands/README.md)
- Down: [hubofhubs/body/intake_sources](body/intake_sources/README.md)
- Down: [hubofhubs/body/internal_context](body/internal_context/README.md)
- Down: [hubofhubs/body/muscle_memory](body/muscle_memory/README.md)
- Down: [hubofhubs/consciousness/feedback_learning](consciousness/feedback_learning/README.md)
- Down: [hubofhubs/consciousness/judgment_calls](consciousness/judgment_calls/README.md)
- Down: [hubofhubs/consciousness/prioritization](consciousness/prioritization/README.md)
- Down: [hubofhubs/consciousness/representatives](consciousness/representatives/README.md)
- Down: [hubofhubs/consciousness/request_intake](consciousness/request_intake/README.md)
- Down: [hubofhubs/consciousness/simulated_people](consciousness/simulated_people/README.md)
- Down: [hubofhubs/intelligence/nervous_system](intelligence/nervous_system/README.md)
- Down: [hubofhubs/intelligence/proactivity](intelligence/proactivity/README.md)
- Down: [hubofhubs/self/assembler](self/assembler/README.md)
- Down: [hubofhubs/self/integrity](self/integrity/README.md)
- Down: [hubofhubs/self/role_understanding](self/role_understanding/README.md)
- Down: [hubofhubs/world/learning](world/learning/README.md)
- Down: [hubofhubs/world/science](world/science/README.md)
- Down: [hubofhubs/consciousness/ai_session_experience/frontend_interface](consciousness/ai_session_experience/frontend_interface/README.md)
- Down: [hubofhubs/consciousness/ai_session_experience/structure_in_view](consciousness/ai_session_experience/structure_in_view/README.md)
- Down: [hubofhubs/consciousness/ai_session_experience/terminal_experience](consciousness/ai_session_experience/terminal_experience/README.md)
- Down: [hubofhubs/intelligence/critical_thinking/approach_choice](intelligence/critical_thinking/approach_choice/README.md)
- Down: [hubofhubs/intelligence/critical_thinking/decision_check](intelligence/critical_thinking/decision_check/README.md)
- Down: [hubofhubs/intelligence/critical_thinking/esoi_application](intelligence/critical_thinking/esoi_application/README.md)
- Down: [hubofhubs/intelligence/critical_thinking/goal_completion](intelligence/critical_thinking/goal_completion/README.md)
- Down: [hubofhubs/intelligence/critical_thinking/metric_translation](intelligence/critical_thinking/metric_translation/README.md)
- Down: [hubofhubs/intelligence/critical_thinking/metric_upkeep](intelligence/critical_thinking/metric_upkeep/README.md)
- Down: [hubofhubs/intelligence/critical_thinking/response_quality](intelligence/critical_thinking/response_quality/README.md)
- Down: [hubofhubs/intelligence/critical_thinking/solution_passes](intelligence/critical_thinking/solution_passes/README.md)
- Down: [hubofhubs/intelligence/critical_thinking/structure_in_conversation](intelligence/critical_thinking/structure_in_conversation/README.md)
- Down: [hubofhubs/intelligence/higher_mind/guidance](intelligence/higher_mind/guidance/README.md)
- Down: [hubofhubs/intelligence/higher_mind/long_term_memory](intelligence/higher_mind/long_term_memory/README.md)
- Down: [hubofhubs/intelligence/higher_mind/objectives](intelligence/higher_mind/objectives/README.md)
- Down: [hubofhubs/intelligence/mind/context_intake](intelligence/mind/context_intake/README.md)
- Down: [hubofhubs/intelligence/mind/delegation](intelligence/mind/delegation/README.md)
- Down: [hubofhubs/intelligence/mind/planner](intelligence/mind/planner/README.md)
- Down: [hubofhubs/intelligence/mind/reference_resolver](intelligence/mind/reference_resolver/README.md)
- Down: [hubofhubs/intelligence/mind/request_router](intelligence/mind/request_router/README.md)
- Down: [hubofhubs/intelligence/mind/response_writer](intelligence/mind/response_writer/README.md)
- Down: [hubofhubs/intelligence/subconscious/context_retriever](intelligence/subconscious/context_retriever/README.md)
- Down: [hubofhubs/intelligence/subconscious/focus_context](intelligence/subconscious/focus_context/README.md)
- Down: [hubofhubs/intelligence/subconscious/intuition](intelligence/subconscious/intuition/README.md)
- Down: [hubofhubs/intelligence/subconscious/local_file_context](intelligence/subconscious/local_file_context/README.md)
- Down: [hubofhubs/intelligence/subconscious/neural_pathways](intelligence/subconscious/neural_pathways/README.md)
- Down: [hubofhubs/intelligence/subconscious/relevant_solutions](intelligence/subconscious/relevant_solutions/README.md)
- Down: [hubofhubs/world/model_plumbing/model_tier_chooser](world/model_plumbing/model_tier_chooser/README.md)
- Down: [hubofhubs/world/model_plumbing/vendor_model_caller](world/model_plumbing/vendor_model_caller/README.md)
- Down: [hubofhubs/world/tools/agent_action_format](world/tools/agent_action_format/README.md)
- Down: [hubofhubs/world/tools/command_execution](world/tools/command_execution/README.md)
- Down: [hubofhubs/world/tools/connected_system_operations](world/tools/connected_system_operations/README.md)
- Down: [hubofhubs/world/tools/delegated_agent_sessions](world/tools/delegated_agent_sessions/README.md)
- Down: [hubofhubs/world/tools/file_editing](world/tools/file_editing/README.md)
- Down: [hubofhubs/world/tools/file_reading](world/tools/file_reading/README.md)
- Down: [hubofhubs/world/tools/web_search](world/tools/web_search/README.md)
- Repository: [top README](../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
