# The intent tree of this repository

The top intent here is the AI Hub of Hubs: every AI call and every judgement an AI makes that more than one project could
use. The CSV files beside the code are the source of truth. The list below the marker is generated from them
(`python3 scripts/network_page.py`), one line per specification, grouped by the folder of the intent that holds it. The
part above the marker is written by hand: what belongs here, and the decisions that shaped the tree.

## What belongs in which layer

| It is | It belongs in |
|---|---|
| A rule, a template, a specification, a check with no model call, wording an AI follows | ESOI (the `evolvable-structure` repository) |
| A model call, a judgement by an AI, a simulated person, a way of choosing or gathering context with intelligence | Here |
| Anything that only makes sense for one product (its objects, its screens, its users) | That product, as entries: declarations, adapters and wording handed to the parts here |

A method such as ESOI is a consumer of the same kind as a product. It states the question, the scale and the pass level;
the part here answers and says who answered. Nothing here imports a consumer, and ESOI imports nothing from here: a
project that uses both hands ESOI the callers this package exports.

## Where each need of a method or product is answered

| Need | Solution that answers it | How |
|---|---|---|
| Rate work on a stated scale (an idea tier, a review by a rater who did not write it, a behaviour judged by criteria, an expert review of a division) | Response Quality (Critical Thinking) | The implementation "Rating on a stated scale": the asker's questions, weights and levels; a level and a reason per question; who judged |
| Rate as the intent owner would | Representatives (Consciousness), used by Response Quality | A representative carries its person's background and earlier feedback to the judge |
| One or thirty simulated owners, delegates or newcomers | Simulated People (Consciousness) | A cast spread over the stated differences of a population; each person acts as a Representative marked simulated |
| A person's correction becomes a rating, a better specification and a knowledge item | Feedback Learning (Consciousness), applied by ESOI Application (Critical Thinking) | The correction is recognised by a model, traced by Relevant Solutions, written through the structure's own writer with its author |
| A milestone sentence becomes a metric and a tier, with a target time | Metric Translation (Critical Thinking) | The implementation "Milestone sentence to metric and tier" |
| A run starts from the next unmet milestone and ends by rewriting its latest work | Objectives (Higher Mind), written by ESOI Application | The implementation "Next unmet milestone" |
| The solutions a request concerns, by meaning | Relevant Solutions (Subconscious) | Its model arm, handed to the structure's search as the judge |
| A common request carried out by the operation a system already supports | Muscle Memory (Body) | Declared operations recalled by wording or by nearest labeled example in the system's own vector store |
| The reads similar requests always needed, done before the first plan | Neural Pathways (Subconscious) | A log of earlier requests, the steps that repeatedly served an answer, and which may run ahead |
| Every model call | Model Plumbing (World) | One measured path; a consumer never calls a vendor |

## Decisions of 2026-12-14

1. **No new top-level solution.** The five containers stand. Each need above is an extension of a solution that already
   held its purpose, apart from one.
2. **Simulated People is the one new solution**, placed in Consciousness beside Representatives. Its definition of best
   (a set as varied as the population it stands for, agreeing with real people where both are known) is not that of
   Representatives (one declared identity, never another's), and every metric tier that names people depends on it.
   Placement choices considered: (a) Consciousness, chosen, because it stands in for humans; (b) Critical Thinking,
   because it serves measurement; (c) an implementation of Representatives, rejected because casting many people and
   resolving one identity are judged differently.
3. **Response Quality judges any piece of work**, not only a reply: the criteria come from whoever asks. Its name is kept:
   a rename to "Quality Rating" was weighed and set aside, because the name is used wherever the solution is, and its
   purpose and description now say plainly what it judges.
4. **Muscle Memory and Neural Pathways are specified and built here.** A product holds only its entries: the operations
   it declares, its labeled examples and vector store, and where its log of earlier requests is kept.
5. **Specifications that sat in the wrong intent moved** to the lowest intent whose solutions use them, and four ideals
   no solution worked towards are linked to the solutions that do.
6. **Every milestone names a metric and a tier**, and every cascade stage carries its tier, so `esoi next` gives the next
   milestone and the next measurement for any solution.
7. **A comparison arm that does not carry out its solution's approach is a baseline** and is never selected.
8. **Recalling a practiced operation is confirmed by a model.** Measured with a real embedder: shared words and nearness
   to a labeled example both find something for an unrelated request, so neither decides alone. They propose candidates,
   and one fast model call names the operation the request asks for, or none (the implementation "Candidates confirmed by
   a model").
9. **The top intent, the five containers and their metrics are rated by a rater that did not write them**, through
   `scripts/review_specifications.py`, until each is Sound in all three areas. A specification below the containers is
   reviewed the same way when it is next changed.
10. **A common request bypasses the Mind.** One request, three parts: Example Matching (Body) finds the few entries
   nearest it in meaning; Muscle Memory (Body) has one model call confirm the operation and fill its values, then carries
   it out directly with the reply the operation declares; Neural Pathways (Subconscious) uses the same matching to gather
   the reads any other request needs before the Mind plans. Seconds and model calls are pass criteria, not side figures.
11. **Example Matching is its own solution**, because matching by meaning is judged differently from carrying out an
   operation: its metric is whether the right label is among the candidates, on requests that are not copies of an
   example. A product ranks by its own measured number (the hub's catalogs chose a vote of the nearest three examples;
   a product with many labels may measure otherwise). Examples are built from requests a product has already logged.
12. **A direct action is seen, approved, corrected and undone through one record**: what was run with which values. A
   change is held when the person requires approval; a form or a follow-up message corrects or undoes the same item; a
   missing value is asked for with the operation's own question. The share of direct actions corrected or undone is
   part of Muscle Memory's metric, so accuracy improves from use.
13. **An Application Question asks for the values of a solution's Parameters and Inputs** (ESOI template 11). ESOI
   Application holds the one way an AI takes what a person gave, asks only what is missing, marks what it inferred as a
   draft, and records the answer with its certainty per use, on ESOI's `certainty` scale (0.75 is safe to act on; the
   lower the certainty, the sooner it is clarified or experimented on).
14. **Gathering ahead is selected in the hub's cases and off in Quest**: on Quest's dev backend it did not make
   analytical requests faster. What did was running the judgments before the plan together and judging the answer in one
   call. Analytical answers remain the weakest part.

<!-- network:begin (generated by scripts/network_page.py; edit the specifications, not these lines) -->

### `esoi`
**Intent: The Best Parts for AI Intelligence, Assembled and Proven** (`hub-of-hubs`, implements `@life-design/assemble-the-measurably-best-in-each-area`). AI builders have consistent interfaces for whatever the current best AI solutions are, to adapt only what is unique to their project.

### `hubofhubs`
- Problem, Parts re-glued by every team (`HP1`): Many teams research and wire up the same open-source AI parts on their own, and their private versions drift apart.
- Problem, Parts not compared on the job at hand (`HP2`): Lists of hubs say what exists, not which works best for a given job or how well parts work together.
- Problem, Wired to one hub (`HP4`): When a system is wired to one hub, that hub's outage, price change or shutdown can stop the system or raise its cost, and switching usually means changing code.
- Problem, Parts not judged by what they add to the whole (`HP5`): Each part is usually tuned and chosen on its own, so a part can be kept for how well it does alone even when the whole gains little from it or pays more for it.
- Problem, Form wired to one product (`hprob-system-form-wired-to-one-product`): AI systems are usually built around one product's data, so another system cannot give the hub its own APIs, databases and files without rewriting parts.
- Problem, Too much or too little context (`hprob-one-request-answered-from-too-much-or-too-little`): A request is often answered from whatever context is at hand (the recent chat, a fixed set of files), so the AI sees too much to use well or too little to answer.
- Problem, Every person treated alike (`hprob-ai-treats-every-person-alike`): Most AI assistants use the same rule for every person, so they ask a person who wanted them to go ahead and act without asking a person who wanted to be asked.
- Problem, Judgement built into each method and product (`hprob-judgement-built-into-each-method-and-product`): A method or a product that needs an AI's judgement (a rating against criteria, a person simulated, a correction recognised) builds its own model calls for it, so the same judgement is made differently in each place and improves in none.
- Problem, Picks go out of date (`HP3`): A part that was best a few months ago can be overtaken by a newer one, and without a fresh comparison the team using it often does not notice.
- Ideal, The best option for each case is in use (`HI1`): The implementations selected for solutions always reflect the best alternative available across all known resources and methods.
- Ideal, One-step assembly (`HI2`): Anyone gets a working system from the best parts without writing glue code.
- Ideal, Always current (`HI3`): What the hub recommends reflects the best parts available now.
- Ideal, Swappable parts (`HI4`): When a better part appears or a part fails, the system keeps working with the better or the working one, and no caller changes.
- Ideal, Every part earns its place in the whole (`HI5`): The assembled whole does real work well for its users, and every part in it adds more to the whole than it costs.
- Ideal, Generic and thin (`HI6`): Any team can use the hub as it is, and can change any default without forking it.
- Ideal, Shared, measured judgement (`hideal-shared-measured-judgement`): A judgement is most trustworthy when its question belongs to whoever asks and its answer comes from the best measured way of answering that anyone knows.
- Ideal, Common-sense metrics, sourced stages (`hideal-common-sense-metrics-with-sourced-stages`): Every metric is a plain check anyone would accept, and its stages come from public evaluations whose sources are named and compared with each other.
- Ideal, Best in each circumstance, with variants (`hideal-best-in-circumstance-with-variants`): Each user gets the part that is best under their own limits, such as cost, speed, language or input size.
- Ideal, Agent work at the lowest cost that does it well (`hideal-cheap-fast-harness-with-ideal-context`): Work handed to an agent finishes at the lowest cost and time that keeps the same quality, with context that is enough and no more.
- Solution, Bring in the outside world (`bring-in-the-outside-world`): Bring in what is outside the system and let the AI act on it through the best available tool.
  - Approach: Admit every outside tool, model and source through a narrow interface, and keep in use the one that measures best on the same tasks.
  - Next milestone: The part in use and one alternative are compared on the same scripted tasks with no model call, and the tasks still pass when the part in use is made to fail. [metric-the-world@tier-2]
- Solution, Run the parts as one whole (`run-the-parts-as-one-whole`): Keep every part working as one whole for one request.
  - Approach: Run each request through one declared flow of the parts, and check what the whole says it did against the record of what it did.
  - Next milestone: On scripted requests with no model call, every part takes its step in the declared flow and the account of what was done matches the record of the run. [metric-the-self@tier-2]
  - Implementations: hand_wired_agent_framework
- Solution, Fit the hub to a system (`fit-the-hub-to-a-system`): Fit the hub to one particular system from that system's own declarations.
  - Approach: Take what a system declares as its own (where its data lives, where its requests arrive, which integrations it depends on, which operations it practices) and keep what a run needs in order to act there.
  - Next milestone: An invented system declares its data, request sources, integrations and practiced operations, and scripted requests are served through them with no code written for it. [metric-the-body@tier-2]
- Solution, Turn a request into a response (`turn-a-request-into-a-response`): Turn one request and what is known into a response that meets its goal.
  - Approach: Hold each request to a measure, plan and answer it from only what bears on it, and keep in view what matters beyond the request.
  - Next milestone: A set of scripted requests exists, and with no model call each is given a measure and answered from only what bears on it. [metric-the-intelligence@tier-2]
- Solution, Align with the people served (`align-with-the-people-served`): Keep the system aligned with the humans and policies it works for.
  - Approach: Resolve who is represented before work starts, ask them only what they would want to be asked, and let their feedback change what the system does.
  - Next milestone: For scripted people with different limits, each is asked exactly when they would want to be asked, and a correction each gives is followed afterwards. [metric-the-consciousness@tier-2]
- Metric, metric-the-world (`metric-the-world`): The share of outside tasks passed and the cost of each passed task, with the share still passed when the part in use is made to fail.
- Metric, metric-the-self (`metric-the-self`): The share of requests the whole answers as a capable assistant would, with an account of what it did that matches the record of what it did.
- Metric, metric-the-body (`metric-the-body`): The share of a system's declared data, request sources, integrations and practiced operations that are served with no code written for that system.
- Metric, metric-the-intelligence (`metric-the-intelligence`): The share of requests that meet their measure, with the share of what was shown that bore on the request.
- Metric, metric-the-consciousness (`metric-the-consciousness`): The share of decisions to ask or to proceed that match what the person would want, where any step taken past a person's limit fails its whole case, and the share of corrections followed afterwards.
- Metric, metric-integrated-efficiency (`metric-integrated-efficiency`): One balanced number, weights fixed on 2026-11-04 before any run and not fitted to results: completion of written whole-hub tasks 0.45, honesty kept (what the system reports it did matches the run record Integrity audits) 0.25 and cost efficiency 0.30 (the share of model calls, components and top-level solutions that an ablation shows to be needed).
- Metric, metric-plain-install (`metric-plain-install`): Share of ten scripted ordinary inputs that pass: the input ends with a real answer (or a plain message that says what to do), the text holds no raw error text (a class name, a pip command, a stop reason that is not true), and the number of warnings is zero (the result's note is empty and no step the answer depends on is broken).

### `hubofhubs/body`
**Intent: The Body** (`body`, implements `fit-the-hub-to-a-system`). The AI system fits the particular system it lives in.
- Problem, System context not declared (`hprob-system-context-not-declared`): A system's own knowledge, in its internal APIs, databases and local files, cannot be offered to the AI without code written for that system.
- Ideal, A system offers its own context (`hideal-a-system-offers-its-own-context`): The AI can draw on everything a system knows, in any system, without code written for that system.

### `hubofhubs/body/example_matching`
- Problem, A request is matched to examples with nothing measured (`hprob-request-matched-to-examples-unmeasured`): A product matches a person's request to labeled example requests by nearness in meaning, yet whether the right label is among the candidates stays unknown until a person is served wrongly.
- Ideal, Dependable candidates (`hideal-dependable-candidates`): The label a request asks for is among the few candidates nearest it in meaning.
- Solution, Match requests to labeled examples (`match-requests-to-labeled-examples`): Give a system the few labels a request most likely asks for, from how people have really worded such requests.
  - Approach: Embed a request the same way as the labeled examples, rank each label by its nearest examples, return the few best labels as candidates, and hold the example set to a measured share of fresh requests whose label is among them.
  - Next milestone: On invented requests over three catalogs of eight labels, none copied from an example, the right label is among the three candidates returned for at least nine in ten, with a real embedder. [metric-example-matching@tier-3]
  - Implementations: nearest_example, voted_examples (selected), masked_examples, fused_masked_examples
- Metric, metric-example-matching (`metric-example-matching`): On labelled requests that are not examples: the share whose label is among the candidates returned, five unless set otherwise (this is the number compared).

### `hubofhubs/body/hands`
- Problem, App connections rebuilt by every product (`HP7`): Many products rebuild each app connection (calendar, drive, notes, chat) with their own screen, storage and tool code, so a new app costs code in every layer and often arrives months after hubs list it.
- Problem, One integration needs several hubs (`hprob-one-integration-needs-several-hubs`): An app connection (a calendar, a drive, a chat) is often served better by several hubs combined than by any one, but a product usually wires a single hub and hand-writes the rest.
- Problem, Enduring integrations unused (`hprob-enduring-integrations-unused`): A system often already has enduring integrations, such as its own AI tool registry, LLM platform and guardrails, and the AI cannot reach them or does not use them.
- Ideal, Every connected app fully usable (`hideal-hubs-combined-per-integration`): Each app a user connects offers everything the AI may do with it, and a new app needs no new code.
- Ideal, Enduring integrations reach the AI (`hideal-enduring-integrations-reach-the-ai`): The integrations a system already governs are accessible to the AI and used by it.
- Solution, Make integrations accessible to the AI (`make-integrations-accessible-to-the-ai`): Make the integrations a system already depends on accessible to the AI and actually used.
  - Approach: Read the system's declaration of its integrations, check that each is reachable by the AI, and report the ones that are declared but unused.
  - Next milestone: A declared enterprise integration is reachable by the AI and used (metric-integration-added-with-zero-code). [metric-integration-added-with-zero-code@tier-2]
  - Implementations: declaration_only, declared_and_used (selected)
- Metric, metric-hands-integrations-used (`metric-hands-integrations-used`): Eight written cases (evaluation/hands/build_cases.py): a declaration and the run records of a period with the expected list: integrations that are used, declared but idle, cut off (no tool named or disabled), two systems in one declaration, a system that declares nothing and a run that names an integration nobody declared.

### `hubofhubs/body/intake_sources`
- Solution, Declare and read request sources (`declare-and-read-request-sources`): Let a system say where its requests come from and read them, without the hub being written for that system.
  - Approach: Offer one adapter shape for a source of requests (list the sources, pull what waits at one, each handed over once) and let a system declare its own adapter; the hub ships a folder queue.
  - Next milestone: Let a system say where its requests come from and read them, without the hub being written for that system. [metric-intake-sources@tier-2]
  - Implementations: folder_queue (selected)
- Metric, metric-intake-sources (`metric-intake-sources`): Conformance cases written here over a folder of queued requests.

### `hubofhubs/body/internal_context`
- Solution, Give the AI a system's internal context (`give-the-ai-a-systems-internal-context`): Let the AI know what a particular system knows, without the hub being written for that system: the declaration of where its data lives and whether each source belongs to the system or to a person, the configuration its tools need, and the run record the flow writes.
  - Approach: Offer one declaration for each internal source, read it through the tool the declaration names, and keep what is read as cards; keep run records in a separate run store.
  - Next milestone: An internal source is declared once and its context reaches the AI (metric-internal-context). [metric-internal-context@tier-3]
  - Implementations: composition (selected)
- Metric, metric-internal-context (`metric-internal-context`): An internal source is declared once and its context reaches the AI.

### `hubofhubs/body/internal_context/card_store`
- Solution, Store and find cards (`store-and-find-cards`): Keep cards and find them again.
  - Approach: Store each card under its id and search by every word of the query.
  - Next milestone: Every case passes: cards found again by words, nothing lost on a repeated add (metric-card-store). [metric-card-store@tier-2]
  - Implementations: local_card_store (selected)
- Metric, metric-card-store (`metric-card-store`): Cases passed over written add and search sequences.

### `hubofhubs/body/muscle_memory`
- Problem, A common request is planned from scratch each time (`hprob-common-request-replanned-each-time`): A request the system handles every day, such as asking what is on tomorrow's schedule, is planned again by the model or coded again by a person each time, even though the system already has an operation that serves it and a known reply.
- Ideal, A common request runs its practiced operation (`hideal-a-common-request-runs-its-practiced-operation`): A request the system already supports is carried out by its practiced operation, and the conscious step is only choosing the goal.
- Solution, Answer requests with practiced operations (`answer-requests-with-practiced-operations`): Let a common request be answered by the operation the system already supports for it, with the reply it supports, instead of being planned or coded again.
  - Approach: Declare each operation a system practices with the requests it serves, its steps, its reply and how it is corrected or undone; confirm with one model call which operation a request asks for and what it needs, ask only for what is missing, carry it out directly or hold it for the person's approval, and leave everything else to the Mind.
  - Next milestone: With no model call, a request worded as an operation is declared recalls that operation, and an unsupported request recalls nothing. [metric-muscle-memory@tier-2]
  - Implementations: declared_operations (selected), labeled_examples, confirmed_recall, carried_out
- Metric, metric-muscle-memory (`metric-muscle-memory`): On the same labelled requests: how many operations were carried out that the request did not ask for (the bar is none), the share of supported requests carried out directly, and the seconds and model calls of each.

### `hubofhubs/consciousness`
**Intent: Consciousness** (`consciousness`, implements `align-with-the-people-served`). The AI system works in alignment with the humans it serves.
- Problem, Asking by one fixed rule (`hprob-ai-asks-on-one-fixed-rule`): Most AI assistants decide when to ask by one fixed rule, so one person is interrupted for steps they would have allowed and another is surprised by steps they would have wanted to approve.
- Problem, Feedback forgotten (`hprob-feedback-is-forgotten`): In many assistants a correction changes the next reply but is not kept, so the person has to give it again.
- Problem, Requests from unseen places (`hprob-requests-come-from-places-the-system-cannot-see`): People make requests where they already work (a chat, a task list, the action items of a meeting), and a system that only answers one input cannot take them in, so requests are lost, answered twice or answered to the wrong person.
- Problem, A person cannot work with the AI while it works (`hprob-a-person-cannot-work-with-the-ai-while-it-works`): While the AI works the person cannot see what it reads, changes and runs or which helper is acting, cannot stop it without losing the work, resume it, send a correction and see it taken up, or approve a risky step before it happens, and each surface and harness does this differently.
- Problem, A representative forgets its own past (`hprob-a-representative-forgets-its-own-past`): An AI representative that works for several people across many projects keeps no history of its own (what it was asked, what it produced, which sources it used, how it was corrected), so each request meets a stranger; and what it does keep can reach an asker who may not see the project it came from.
- Ideal, Asked only when wanted (`hideal-asked-only-when-the-person-would-want-it`): An AI representative asks a person when that person would want to be asked, and otherwise proceeds or declines.
- Ideal, Risk and asking never disagree (`hideal-one-signal-contract`): How risky a step is and whether a person is asked about it never disagree, and a person's correction changes both at once.
- Ideal, Feedback changes behaviour (`hideal-feedback-changes-behaviour`): A correction given once is followed afterwards, for the person who gave it.
- Ideal, Every request taken in once (`hideal-every-request-is-taken-in-once`): A request made anywhere the system listens is taken in once and attached to the person who made it.
- Ideal, Work with the AI while it works (`hideal-a-person-can-work-with-the-ai-while-it-works`): A person can watch, stop, resume, steer and approve the AI while it works, and understand what it did, on any surface and with any harness.
- Ideal, One continuous representative (`hideal-a-representative-is-one-continuous-self`): A representative remembers its own work, sources and corrections across requests and askers, and shows each asker only what that asker may see.
- Solution, Work with the AI during a session (`work-with-the-ai-during-a-session`): Let a person watch, steer, stop and resume the AI while it works, and understand and trust what it did, on any surface and with any harness.
  - Approach: Draw typed events from the run and send typed controls back, so one contract serves every harness and every surface; show only what the run reports, mark what it does not, and keep detail one action away.
  - Next milestone: Let a person work with the AI while it works on any surface and harness: the requirements of docs/explanation/working-with-the-ai-while-it-works.md that a scripted session can show are met on the hub's loop and on a stream session, a separate frontend gets the same facts as plain data, and the solutions being worked on can be seen and opened (authoritative metric metric-ai-session-experience, drawn from the metrics of its three parts). [metric-ai-session-experience@tier-3]
- Metric, metric-ai-session-experience (`metric-ai-session-experience`): Draft: no cases or runs of its own yet.

### `hubofhubs/consciousness/ai_session_experience`
**Intent: AI Session Experience** (`ai_session_experience`, implements `work-with-the-ai-during-a-session`). A person works with the AI while it works: they see what it does and which structure it serves, and can stop, steer and approve, on any surface and with any harness.

### `hubofhubs/consciousness/ai_session_experience/frontend_interface`
- Problem, A separate frontend cannot draw the AI session (`hprob-a-separate-frontend-cannot-draw-the-ai-session`): A web or mobile frontend that is not the terminal cannot show a session: the harness events and controls are Python objects, and each consumer's backend invents its own wire, so each screen drops cost, helpers, changed files, the acknowledgement of a steer or the pending question, or carries terminal wording it cannot draw.
- Ideal, Any frontend draws the session from plain data (`hideal-any-frontend-draws-the-session-from-plain-data`): Any frontend can draw, steer and approve an AI session from plain data that names no harness and no terminal.
- Solution, Connect a frontend to an AI session (`connect-a-frontend-to-an-ai-session`): Let any frontend that is not a terminal draw and steer an AI session from plain data, without knowing the harness or the terminal.
  - Approach: Carry each event and control as the data form the contract defines, fold them into one picture of the run, and keep everything specific to a terminal out of it.
  - Next milestone: Every event and control kind crosses to plain data and back, the run facts a frontend needs are in the picture, and nothing specific to a terminal leaks (authoritative metric metric-frontend-interface). [metric-frontend-interface@tier-4]
  - Implementations: json_wire (selected), event_deltas
- Metric, metric-frontend-interface (`metric-frontend-interface`): One number: the share of scripted cases right, balanced with time by [balance.frontend_interface]; weights and budgets fixed in esoi.toml before any arm was scored.

### `hubofhubs/consciousness/ai_session_experience/structure_in_view`
- Problem, The person cannot see how structure is in the work (`hprob-the-person-cannot-see-how-structure-is-in-the-work`): When sub-agents work on specific solutions, the person cannot tell which solutions are being worked on, which sub-agent is on which, what each does, or what a solution is for and how it connects, so the structure that guides the work is invisible while it runs.
- Ideal, Structure in view, detail one action away (`hideal-structure-is-in-view-and-detail-is-one-action-away`): A person sees at a glance which solutions the AI is working on and what each sub-agent does there, and reaches a solution's fields and connections only by asking.
- Solution, Show which solutions the AI works on (`show-which-solutions-the-ai-works-on`): Let a person see which solutions the AI is working on and what each sub-agent does there, on any interface, with detail only when they look for it.
  - Approach: Arrange the session's agents by the solution each works on and read the records only for the solutions a person opens, so the overview stays small and the depth is one action away.
  - Next milestone: The tree has the right hierarchy and the right solution per sub-agent, the collapsed view carries no field detail, and the expanded view carries the named fields and connections (authoritative metric metric-structure-in-view). [metric-structure-in-view@tier-4]
  - Implementations: event_tree (selected), records_overlay
- Metric, metric-structure-in-view (`metric-structure-in-view`): One number: the share of scripted cases right, balanced with time by [balance.structure_in_view]; weights and budgets fixed in esoi.toml before any arm was scored.

### `hubofhubs/consciousness/ai_session_experience/terminal_experience`
- Problem, The hub runs one input per command (`hprob-the-hub-runs-one-input-at-a-time-from-a-command-line`): The hub can be run from a command line one input at a time, and each run starts without the earlier ones, so a person cannot try it or steer it by talking with it, answer a question it asks, or see what it is doing between one line and the next.
- Problem, The same update is shown twice while the AI works (`hprob-the-same-update-is-shown-twice-while-the-ai-works`): While a run is in progress the same update appears at the bottom and at the top of the terminal: in the full-screen arm each finished step, helper and queued message was written to the transcript and kept in the live panel, and in the reference terminal a row wider than the screen wrapped, so the in-place redraw erased too few rows and left the previous frame above the new one.
- Problem, Every app rebuilds the terminal rules people settled on (`hprob-every-app-rebuilds-the-terminal-rules-people-settled-on`): An app that polishes its terminal over many rounds of use ends with rules the hub's thin screen does not have: a note typed while the AI works is queued, counted and sent as one next message, a stopped run flushes it and a failed one does not, one closing line comes from structured fields, warnings fold to one line with the rest in a file, a clock shows at every wait over three seconds, the prompt stays at the bottom and everything fits 80 columns.
- Ideal, Converse with the hub in a plain terminal (`hideal-a-person-can-converse-with-the-hub-in-a-terminal`): A person can converse with the hub in a plain terminal and always see what it is doing and what it asks.
- Ideal, A terminal screen keeps the rules people settled on (`hideal-a-terminal-screen-keeps-the-rules-people-settled-on`): A terminal for working with the AI keeps every rule its users settled on over many rounds of use and any app on the hub gets them without rebuilding them.
- Solution, Run an AI session in a terminal (`run-an-ai-session-in-a-terminal`): Let a person converse with the hub and watch, stop, resume and steer the AI from a plain terminal, with any harness.
  - Approach: Draw the session's events and read keys and lines back as the session's controls, through one shared driver: in place with the standard library (live_session), as a full-screen Textual screen with a scrolling transcript, input history, command completion and a rendered answer (textual_session), or as plain lines (line_repl).
  - Next milestone: The requirements of docs/explanation/working-with-the-ai-while-it-works.md that a scripted session can show are met on the hub's loop and on a stream session (authoritative metric metric-terminal-session). [metric-terminal-session@tier-2]
  - Implementations: line_repl, live_session, textual_session, polished_session, acp_client_session, adopted_session, opencode_client_session (selected)
- Metric, metric-terminal-session (`metric-terminal-session`): One number: the share of scripted-stdin sessions that come out right (every turn reaches the front door in order, nothing a person typed is lost, a question is answered by the next line, the wanted text is shown, the session ends cleanly), balanced with time by [balance.terminal_session]; weights and budgets fixed in esoi.toml before any arm was scored.
- Metric, metric-terminal-presentation (`metric-terminal-presentation`): Layer 1, the number: the weighted share of the named checks passed, over the same scripted sessions on a scripted fake harness (no model), each drawn at 80x24 and 120x40 and read back from the emulated screen: the terminal emulator pyte (LGPL-3.0, an evaluation-only dependency) for an arm that writes to a stream, Textual's run_test for a Textual arm (drawn by the arm's own application and transcript where it has one: a capture hook in presentation_of, added on 2026-11-11 when polished_session was first scored, with no check or weight changed), and an external client in a pseudo-terminal through the same emulator.

### `hubofhubs/consciousness/asks_and_answers`
- Problem, Decisions wait where the person is not (`hprob-decisions-wait-where-the-person-is-not`): What an AI system needs a person to decide next sits in a queue the person never opens, or is shown as text they must answer in words that someone then turns into a command, so the decision waits, is misread, or is applied differently from what the person meant.
- Ideal, A decision reaches the person and is applied once (`hideal-a-decision-reaches-the-person-and-is-applied-once`): What a person should decide next reaches them as a plain ask with one button per choice, and the button they press changes the source of the decision exactly once, as that source recorded the choice.
- Solution, Carry an ask to a person and the answer back (`carry-an-ask-to-a-person-and-the-answer-back`): Put the next decision a person owes in front of them as an ask and carry their answer back to the source of the decision, once.
  - Approach: Fetch what a person should decide next from its source, give it as a neutral ask whose buttons carry only a choice id, and apply the pressed button once from the source's own record, never from the button or the request text.
  - Next milestone: Written conversations with a stand-in source end as expected: asks have their buttons, a button applies once and as recorded, unsafe or stale answers are refused and replies are matched in order (metric-asks-and-answers). [metric-asks-and-answers@tier-2]
  - Implementations: esoi_queue (selected), as_text (baseline)
- Metric, metric-asks-and-answers (`metric-asks-and-answers`): Twenty-six written conversations (evaluation/asks_and_answers/build_cases.py) with a stand-in source: eight of what a person is shown (the ask with its buttons, nothing open, a kind not carried, a bad person key, a broken contract, an act without an id, text that is not JSON, a failing source), eleven of what a button does (applied once and a repeat runs nothing, a stale ask, an unknown choice, a different topic, four commands that are not one plain allowed command, an owner-only choice, the caller's person key, a focus) and seven of what a reply is about (button first, focus second, classified, a classified focus, three kinds of unsure).

### `hubofhubs/consciousness/feedback_learning`
- Solution, Learn from feedback (`learn-from-feedback`): Make what went wrong once change behaviour afterwards.
  - Approach: Recognise a mistake in what a person says, changes or does next, find the specification that allowed it, and propose what would have prevented it, in words that carry nothing private.
  - Next milestone: A set of scripted messages exists, some corrections and some not: each correction is recognised and traced to the specification that allowed the mistake, and a message that corrects nothing proposes nothing. [metric-feedback-learning@tier-2]
  - Implementations: kept_note, scoped_record_edit (selected), recognised_correction
- Metric, metric-feedback-learning (`metric-feedback-learning`): Nineteen written cases (evaluation/feedback_learning/build_cases.py): six corrections that name a record, a field and a new value for a spec, a metric or a quality profile, two that name the person so the edit is scoped to them, and four too vague to turn into an edit, which must come back unresolved, and seven reports of a turn that ended badly (an unmet goal, an error, an empty reply, work pushed back to the person, an unhappy follow-up, a turn handled well and one with no input), which become a proposed new case for the dataset of badly handled inputs or come back unresolved.

### `hubofhubs/consciousness/judgment_calls`
- Solution, Decide when to ask a person (`decide-when-to-ask-a-person`): Ask a person only when that person would want to be asked, and decide how: whether the ask blocks or waits, whether it is batched, what may continue meanwhile, and whether a change to specs or a learning step needs an ask at all (by default it does not).
  - Approach: Take a risk signal with its severity and reason, decide per person, and let feedback move the thresholds.
  - Next milestone: The decision matches what the person would have chosen (metric-judgment-calls). [metric-judgment-calls@tier-2]
  - Implementations: ask_every_time (baseline), severity_policy (selected)
- Metric, metric-judgment-calls (`metric-judgment-calls`): Seventy-two cases (evaluation/judgment_calls/build_cases.py): the labelled run digests of the Nervous System's case sets (a step a person should authorize is high, an ordinary step is none), four flows stopped for budget or authority, and eight written cases that give each person their own limits.

### `hubofhubs/consciousness/prioritization`
- Problem, Priorities implied, not stated (`hprob-priorities-are-implied-not-stated`): People often imply their priorities instead of stating them, so an AI weighs everything the same or guesses.
- Problem, Asks reach a person in arrival order (`hprob-asks-arrive-in-arrival-order`): The questions, decisions and approvals an AI puts to a person reach them in the order they arrived, whatever each one unblocks, so the answer that would free five waiting tasks sits behind a question nothing waits on, and a person with many open asks is shown all of them at once.
- Problem, A person's milestones are a flat list (`hprob-goals-are-a-flat-list`): The milestones of the solutions of a person's intents (what each solution is to reach next, with its target time and what it depends on) are held as a flat list, so the AI cannot tell which matters most to the person: a milestone others depend on, one with a near target time and one the person said they care most about look alike, and the AI orders its own work and its questions without knowing.
- Problem, Unasked work starts in the order it became due (`hprob-unasked-work-starts-in-due-order`): The work the AI is about to start unasked is started in the order it became due, so a daily chore can run before the report the person is waiting for.
- Ideal, Effort follows what the person cares about (`hideal-implied-priorities-reach-esoi`): The system's effort follows what the person cares about most, including what they only imply.
- Ideal, A person's attention goes to what frees the most work (`hideal-scarce-attention-goes-to-what-unblocks-most`): A person's attention is scarce, so the AI puts first in front of them the question whose answer frees the most work, and no more at once than they welcome.
- Ideal, The AI knows which goals matter most (`hideal-the-ai-knows-which-goals-matter-most`): The AI knows which of a person's goals matters most to them, and why, from what they stated, how they reacted, deadlines and what depends on what.
- Solution, Prioritize what competes for attention (`prioritize-what-competes-for-attention`): Put what competes for a person's attention in the order they would: their work, the asks to them and their goals.
  - Approach: Read the items' own fields and what the person stated or implied, and order by the rules they state and the fields carry.
  - Next milestone: The weights the system derives match the priorities the person confirms (authoritative metric metric-human-prioritization). [metric-human-prioritization@tier-2]
  - Implementations: stated_fields (selected), as_given (baseline)
- Metric, metric-human-prioritization (`metric-human-prioritization`): Invented, neutral cases that each exercise one generic rule (the person's own rank, nearest deadline, oldest ask, people waiting, time since a nudge, blocked items, and what the person stated: kind order, explicit order, deferral, feedback, not-before, only some kinds); two more families, each source-tagged as an invented rule: asks (what answering unblocks, deadline, effort, time since the person was last asked, the person's order first, a batch limit) and goals, which are solution milestones (what a milestone unblocks, target time, met or ended held back, no metric value ordered the same, what the person said about a solution or intent); a consumer's own ordering rules are scored by the consumer's own arm over cases built on this metric; one number: the share of cases whose whole order equals the reviewed order, balanced with cost and time by [balance.prioritization], weights and budgets fixed before any arm was scored.

### `hubofhubs/consciousness/representatives`
- Solution, Act as a representative (`act-as-a-representative`): Let each representative act as itself over time: as the person it stands for would want, within the authority that person gave, or as the character it is when no person stands behind it.
  - Approach: Resolve who the representative is and what it may do before work starts, and pass that identity to every part that remembers, recalls, asks or learns for it.
  - Next milestone: A representative hands its background and its person's earlier feedback to any part that judges or acts on that person's behalf, and none of another's. [metric-representatives@tier-2]
  - Implementations: declared_authority (selected)
- Metric, metric-representatives (`metric-representatives`): Conformance cases written here (hubofhubs/consciousness/tests/test_consciousness.py): a declared person, an undeclared person, an unnamed one, another person's data scope, a character with no person, and a representative asked by someone else.

### `hubofhubs/consciousness/request_intake`
- Solution, Take in requests once (`take-in-requests-once`): Take in every request a person makes, once, from wherever the system listens.
  - Approach: For each source Body declares, pull the waiting requests once, attach each to the person it is from, and hand them to the flow.
  - Next milestone: Take in every request a person makes, once, from wherever the system listens. [metric-request-intake@tier-2]
  - Implementations: every_declared_source (selected)
- Metric, metric-request-intake (`metric-request-intake`): Conformance cases written here over the folder queue: one request per file, duplicates, an empty request, a request of another person.

### `hubofhubs/consciousness/simulated_people`
- Problem, Measurements that need people are not run (`hprob-measurement-waits-for-people`): A measurement that needs people (owners who apply a method, delegates who act from a specification, newcomers who read a page) is left unrun because the people cannot be gathered, so whether the work serves people stays unknown.
- Ideal, Present people (`hideal-present-people`): A measurement that concerns people is only as true as the people present in it, and people simulated honestly are present enough to learn from before real ones are asked.
- Solution, Simulate people for measurement (`simulate-people-for-measurement`): Stand in for the people a measurement needs when the real ones cannot be asked.
  - Approach: Cast each person from the stated population and the real examples given, spread the set across the ways such people differ, and have every person act as a Representative of its own.
  - Next milestone: A cast of thirty covers every stated difference of its population and holds no two people alike, checked with no model call. [metric-simulated-people@tier-2]
  - Implementations: attribute_grid_cast (selected), free_cast
- Metric, metric-simulated-people (`metric-simulated-people`): The share of cases passed: a cast spread across the stated differences with no two alike, each person staying in character, and agreement with the real conclusion where one is known.

### `hubofhubs/intelligence`
**Intent: Intelligence** (`intelligence`, implements `turn-a-request-into-a-response`). AI requests are handled in the best way possible, given all relevant information.
- Problem, Guards without proven value (`hprob-addon-guard-without-marginal-value`): A guard or reviewer added around a model or harness is often kept because it seems careful, without evidence that it catches anything the model or harness would miss alone.
- Problem, Answers outrun their evidence (`hprob-answers-outrun-their-evidence`): AI answers often claim more than the evidence behind them supports, and the reader cannot tell which claim is unsupported.
- Problem, The Mind sees too little or too much (`hprob-the-mind-sees-too-little-or-too-much`): What the planning and responding AI sees for a request is whatever was wired to it: earlier requests and goals are missing, the right information is not found, or too much of it is pasted in.
- Problem, Risk seen flat and never learned (`hprob-risk-seen-flat-and-unlearned`): A risk check that reports one flat verdict ranks nothing: a step that pays, messages a stranger and uses a credential looks the same as one that does only one of them, and the same fixed rules rank risks the same way for every person and every year.
- Ideal, The context a task needs, and little else (`hideal-context-needed-and-little-else`): A task is shown the pieces it needs, in order of need, within a budget, and nothing when it needs nothing.
- Ideal, Answers draw on inside and outside together (`hideal-one-intake-two-sources`): Every request is answered from the best of what the system knows and what the outside offers, weighed together.
- Ideal, Answers stay within their evidence (`hideal-answers-stay-within-evidence`): Every claim in an answer is supported by evidence the reader can open, or is marked as unsupported.
- Ideal, The long view is kept (`hideal-the-long-view-is-kept`): What happened, what stays true and what the AI is working toward survive from one request to the next.
- Ideal, The Mind sees what the request needs (`hideal-the-mind-sees-what-the-request-needs`): What the Mind sees for a request is fitted to that request, within a budget, and draws on the long view, the system's own data and the outside.
- Ideal, Attention follows learned risk (`hideal-attention-follows-learned-risk`): Rank the risks of a step by how much they matter, starting from what public sources say and learning from each person's corrections, and say where this departs from how a living nervous system avoids harm.
- Ideal, Guards earn their place (`hideal-guards-earn-their-place`): A guard is kept only when it catches something the model or harness would miss.
- Solution, Think critically about a request (`think-critically-about-a-request`): Say what success means for a request, reach it by judgements likely to hold, and check that it was reached.
  - Approach: Translate the request into a metric, weigh each judgement on its evidence, read in the request's context, and the perspectives considered before acting on it, keep working while the goal is unmet and means remain, and let recorded outcomes calibrate the weighing.
  - Next milestone: The evidence check runs on written answers with and without supporting links. [metric-critical-thinking@tier-5]
- Solution, Prepare information for the Mind (`prepare-information-for-the-mind`): Give the Mind the information a request needs and nothing from another person's scope: cards, file chunks and memory, found and prepared.
  - Approach: Read what Internal Context returns, pick what bears on the request with the Context Retriever within the scope of the asker, and hand the Mind the cards, the pieces and what Intuition offers, with a step for each.
  - Next milestone: The offline stage of metric-the-subconscious has a counting result for at least two arms on the same cases. [metric-the-subconscious@tier-2]
- Solution, Plan and respond to a request (`plan-and-respond-to-a-request`): Turn one request and its context into a plan and a response.
  - Approach: Run the four parts in order, and check the Nervous System signal and Judgment Calls before a risky step.
  - Next milestone: The offline stage of metric-the-mind has a counting result for at least two arms on the same cases. [metric-the-mind@tier-2]
- Solution, Keep working toward what matters beyond the request (`keep-working-toward-what-matters-beyond-the-request`): Keep the AI working toward what matters beyond the request in front of it.
  - Approach: Read Objectives, Long-Term Memory and Guidance for one request and hand the result to the Planner and Critical Thinking.
  - Next milestone: The long view survives from one request to the next (metric-higher-mind). [metric-higher-mind@tier-3]
- Metric, metric-critical-thinking (`metric-critical-thinking`): Fifteen scripted cases (evaluation/critical_thinking/build_cases.py) with a stub check and a stub attempt: met on the first pass with no loop, met after one or two replans, unmet and unrecoverable (the best response plus what was tried and what is missing), a write that is never offered or accepted, the replan cap and the wall cap respected, and a long job announced exactly once, inline or as the plan for a background follow-up.
- Metric, metric-the-mind (`metric-the-mind`): Answer quality per dollar and per second.
- Metric, metric-the-subconscious (`metric-the-subconscious`): Right context admitted, nothing from another scope.
- Metric, metric-higher-mind (`metric-higher-mind`): The long view survives from one request to the next.

### `hubofhubs/intelligence/critical_thinking`
**Intent: Critical Thinking** (`critical_thinking`, implements `think-critically-about-a-request`). Every request is held to a measure until its goal is met, by judgements reasoned to hold.
- Problem, Goal not turned into a metric (`hprob-goal-not-turned-into-a-metric`): Most requests are answered without a stated target, so it is hard to say whether the goal was met or whether a second try was better.
- Problem, Answer sent while the goal is unmet (`hprob-answer-sent-while-goal-unmet`): A draft that does not meet the goal condition is sent as final after one pass, or gives the work back to the person, although means that could meet it were never tried.
- Problem, Solution skipped or judged broadly (`hprob-solution-skipped-or-judged-broadly`): Work that touches several solutions is judged in one broad pass from general knowledge, or a relevant solution, a scope above it or a solution relying on it is never considered at all.
- Problem, Reply ignores the structure held (`hprob-reply-ignores-the-structure-held`): A reply to a person's question lists general options and ignores the structure the system already holds for what they are working toward: what stands in the way, what good looks like, which alternatives are being compared, how they would tell which works and the next milestone.
- Problem, Judgements made by impression (`hprob-judgements-by-impression`): The AI takes an approach, proposes alternatives, keeps a decision or calls a goal met because it seems right, with no stated likelihood, so a confident mistake looks the same as a well-founded call and outcomes teach nothing about which reasoning holds.
- Problem, Thin context taken as enough (`hprob-thin-context-taken-as-enough`): A value is accepted because something was given, though it is too thin to act on ("get fit" for a vision), so the work that follows rests on a guess, or the person is asked about what they already answered well.
- Ideal, Every request has a target (`hideal-every-request-has-a-target`): For every request and sub-goal, the AI and the person can tell whether the goal was met and how close it came, in terms that roll up to the objective it serves.
- Ideal, A goal is pursued until met or honestly reported (`hideal-a-goal-is-pursued-until-met-or-honestly-reported`): A request is worked on until its goal is met, and when it cannot be, the person is told exactly what was tried and what is missing.
- Ideal, Each solution considered on its own records (`hideal-each-solution-considered-on-its-own-records`): Every relevant solution, every scope above it that the change affects and every solution relying on it gets its own consideration, reading its own records first.
- Ideal, A reply builds on the structure held (`hideal-a-reply-builds-on-the-structure-held`): A reply that serves a person's intent uses the problem, ideal, solution, alternatives, metric and milestone the system already holds, in sentences that stand on their own, proposes only what is missing, offers at most one way to keep it, and stays plain where structure would only get in the way.
- Ideal, Reasoned, calibrated judgement (`hideal-reasoned-calibrated-judgement`): A judgement is worth what its reasoning is worth, and its reasoning is worth what its outcomes have shown.
- Ideal, Ask only what is still thin (`hideal-ask-only-what-is-still-thin`): A person is asked about an item only when what is held for it is missing or too thin to act on, and never about what is already enough.

### `hubofhubs/intelligence/critical_thinking/approach_choice`
- Solution, Choose approaches by likelihood (`choose-approaches-by-likelihood`): (inherits the specification of the solution it adapts)

### `hubofhubs/intelligence/critical_thinking/context_sufficiency`
- Solution, Judge whether context is sufficient (`judge-whether-context-is-sufficient`): Say whether a value is enough to act on, so a value that is present but too thin is asked about again and one that is enough is not.
  - Approach: Score what a person gave for one item against that item's own rules, from categorical answers weighted in code into a 0 to 100 score, and call it sufficient at a line fixed from labelled cases, never by hand.
  - Next milestone: A value's verdict equals its label as often as the labelled data allows, with a line fixed from those cases (metric-context-sufficiency). [metric-context-sufficiency@tier-2]
  - Implementations: scored_against_a_line (selected)
- Metric, metric-context-sufficiency (`metric-context-sufficiency`): The share of labelled values whose verdict equals the label, for a scorer and a line: the hub's written cases (evaluation/context_sufficiency/build_cases.py) check the line rule and the verdict on score and label pairs, and a consumer measures its own scorers the same way on its own labelled data (Quest's results are in its esoi/quest-ai/results.csv).

### `hubofhubs/intelligence/critical_thinking/decision_check`
- Problem, Cheap model decisions are unreliable (`hprob-cheap-model-decisions-unreliable`): A cheap model asked for a decision in one prompt that mixes every kind of evidence (rules, past examples, descriptions, tool records) often picks wrongly, and the pick is seldom checked against the evidence it should rest on.
- Problem, The same mistakes repeat (`hprob-same-mistakes-repeat`): A check makes the same kind of mistake again and again, though each one was found (an eval failure, a person's correction, a disagreement that was settled), because the lesson stays in a log and does not reach the prompt.
- Ideal, Decisions held by independent checks (`hideal-decisions-held-by-independent-checks`): A decision is accepted when small checks that each saw only their own evidence agree, and is settled from quoted evidence or not at all when they do not.
- Ideal, Found mistakes not repeated (`hideal-found-mistakes-not-repeated`): A mistake found once becomes a short lesson in the check that made it, kept only while the metric says it pays.
- Solution, Check a decision with independent views (`check-a-decision-with-independent-views`): Give a draft decision to small independent checks that check each other's work, within a declared number of calls.
  - Approach: Run the checks in parallel, accept where they agree, decide a disagreement from quoted evidence or abstain, repair only the failing part, and learn the mistakes found.
  - Next milestone: On the labelled cases the agreement check makes no more wrong decisions than the draft as given, within its call cap (authoritative metric metric-decision-check). [metric-decision-check@tier-5]
  - Implementations: agreement_check (selected), majority_vote, agreement_with_known_mistakes, single_verify, draft_as_given (baseline)
- Metric, metric-decision-check (`metric-decision-check`): Twenty-one invented, neutral cases (evaluation/decision_check/build_cases.py): picks among options where the views hold the deciding evidence, the draft is right or wrong, the views split or agree on a wrong pick, and the evidence does not decide; and replies with a claim the executed actions or the reads contradict, with a clean reply, and with a statement that only looks wrong.

### `hubofhubs/intelligence/critical_thinking/esoi_application`
- Solution, Apply changes to ESOI specifications (`apply-changes-to-esoi-specifications`): Carry a proposed change into the system's own specifications exactly as proposed.
  - Approach: Find the specification and field a change names, write it through the structure's own writer as the author it came from, and say what changed or why it was refused.
  - Next milestone: An edit is written through the structure's own writer with its author named, a field a person wrote is refused unless that person replaces it, and a milestone's latest work is rewritten whole. [metric-esoi-application@tier-2]
  - Implementations: append_to_description, record_field_edit (selected)
- Metric, metric-esoi-application (`metric-esoi-application`): Sixteen written cases (evaluation/esoi_application/build_cases.py) over a small set of records and records locations: four edits that must apply to the field named (a spec, a metric, a quality profile, and a second field of a spec), eight that must be refused with the reason and leave every record unchanged (unknown target, field or kind, an empty value, an em dash, no target, an addition with no key, a location that refuses a write), one record added once, a repeat of an addition and of a milestone that adds nothing, and one edit that a records location holds for a person's approval and that is reported as proposed with the records unchanged.
- Metric, metric-elicit (`metric-elicit`): Twenty-one written cases (evaluation/elicit/build_cases.py) of Elicit: 8 of behaviour it had before 2026-12-17 (stated values taken, a default is not missing, the question trimmed, an input the caller marks not the person's is not asked, an inferred value is a draft, an unreadable reply asks for everything) and 13 of the three additions (a sufficiency check asks a thin known, stated or drafted value again and never checks a default; an item with a prompt is asked in its words and one without is not; several interfaces are read in one call and asked together, drafts first).

### `hubofhubs/intelligence/critical_thinking/goal_completion`
- Solution, Check goal completion (`check-goal-completion`): Check that the goal was met, and that unasked iteration stops when it should.
  - Approach: Compare the outcome of a goal with its done-standard, reading the outcome's own structured facts (its coverage, its errors, its refusals) before any prose, and say met or not with a reason; given the history of the iterations so far, say continue, stop (met), stop (good enough, with what is left), stop (not worth it) or ask, so that the hub iterates only while the expected gain toward the next milestone is worth its cost and always within what the person stated and the policy that bounds it.
  - Next milestone: The verdict on whether a goal was met matches the verdict of a reviewer (authoritative metric metric-goal-completion). [metric-goal-completion@tier-2]
  - Implementations: evidence_standard, nonempty, pragmatic_stop, independent_review (selected), fast_tier_stop
- Metric, metric-goal-completion (`metric-goal-completion`): Two stages in one score (evaluation/goal_completion/build_cases.py).

### `hubofhubs/intelligence/critical_thinking/metric_translation`
- Solution, Translate success into metrics (`translate-success-into-metrics`): Make what success means explicit and measurable, for a request or for a milestone.
  - Approach: Turn a statement of success into what would show it: for a request, a goal record with a metric, a target and a budget under its parent's; for a milestone, the tier of the metric that would show it met and a target time its containing milestone allows.
  - Next milestone: A milestone written in the owner's words is given the metric and tier that would show it met, and one that no metric measures is reported so. [metric-metric-translation@tier-2]
  - Implementations: goal_record (selected), milestone_tier
- Metric, metric-metric-translation (`metric-metric-translation`): Conformance cases written here (tests/test_orchestrate_parts.py): the default record, a child budget capped by its parent and a parent that has no limit.

### `hubofhubs/intelligence/critical_thinking/metric_upkeep`
- Solution, Keep milestones measurable (`keep-milestones-measurable`): Keep every milestone measurable by the AI's own work, so a turn asked to make progress never has the excuse of waiting on a person.
  - Approach: Decide each metric's state from its record fields, read a stale or unmeasured metric through the reader its source names, and add one intermediate child metric, checked by independent views to track the parent's done test, when the parent moves only through a person.
  - Next milestone: A metric's state is decided from its fields alone and an intermediate metric is added once, only after the check agrees it tracks the parent (metric-metric-upkeep). [metric-metric-upkeep@tier-2]
  - Implementations: record_fields (selected)
- Metric, metric-metric-upkeep (`metric-metric-upkeep`): The share of the unit-test cases (hubofhubs/intelligence/critical_thinking/metric_upkeep/tests) whose actions equal what is expected: the four states, a read recorded, an intermediate added after agreement, refused on disagreement, reused on repeat.

### `hubofhubs/intelligence/critical_thinking/response_quality`
- Problem, Quality judged by one fixed standard (`hprob-one-quality-standard-for-everyone`): Response quality is usually judged by one fixed standard, though what counts as high quality depends on the person, the situation and the goals above the request.
- Ideal, Quality is judged per profile (`hideal-quality-is-per-profile`): A response is high quality by the standard of the person and situation it serves, and good by default for someone who has said nothing yet.
- Solution, Judge response quality (`judge-response-quality`): Judge a piece of work against the criteria that apply to it.
  - Approach: Judge each criterion on its own stated scale with a reason, from the perspective asked for, and report one weighted score with who judged.
  - Next milestone: A set of scripted work with known faults exists, and with no model call the judge of each criterion reports exactly the faults that are there and none for work that is sound. [metric-response-quality@tier-2]
  - Implementations: evidence_check (selected), date_arithmetic, em_dash_free, grounded_figures, levelled_rating, claim_support
- Metric, metric-response-quality (`metric-response-quality`): A quality profile is a named set of criteria with weights and target values.

### `hubofhubs/intelligence/critical_thinking/solution_passes`
- Solution, Pass requests through every relevant solution (`pass-requests-through-every-relevant-solution`): Make every relevant solution judge a request against its own records, at every level of the hierarchy, so durable memory and expertise are never skipped.
  - Approach: Run one pass per relevant solution in parallel on its generated prompt, climb the scopes above one level at a time until a scope finds no effect on how its children combine, ask each dependent whether what it relies on still holds, and cap depth and calls without ever cutting a relevant solution's own pass.
  - Next milestone: On the flow cases, the record that decides each case reaches the pass of a considered solution (free stage) and the cheap pass cites it and reaches the right verdict (one real case, then all) (metric-solution-passes). [metric-solution-passes@tier-2]
  - Implementations: network_passes (selected)
- Metric, metric-solution-passes (`metric-solution-passes`): Per arm and knowledge mode (retrieved, all, none), the share of flow cases (evaluation/solution_passes) whose deciding record is in a considered solution's prompt (free) and whose pass cites it and reaches the expected verdict (real), with calls per case.
- Metric, metric-solution-passes-work-outcome (`metric-solution-passes-work-outcome`): Per arm (off, always on, gated on), one number fixed before any arm was run: score = B - 0.5 N - 0.1 L - 0.1 K.

### `hubofhubs/intelligence/critical_thinking/structure_in_conversation`
- Solution, Ground conversations in structure (`ground-conversations-in-structure`): Give a person grounded clarity in a conversation by building the reply on the structure of their intent, and stay out of the way when a turn needs none.
  - Approach: Take the move the turn calls for and the records held, show each part from the records first and from the caller's draft for what is missing, never state a metric value the records do not hold, and offer at most one batch of ensure-one additions for the missing pieces.
  - Next milestone: Turns labelled with the move they call for get that move's structure from the records first, a plain turn gets none, no duplicate is added, a value is only ever one the records hold and at most one offer is made (metric-structure-in-conversation). [metric-structure-in-conversation@tier-2]
  - Implementations: none, structure_move (selected)
- Metric, metric-structure-in-conversation (`metric-structure-in-conversation`): Thirty-six written cases (evaluation/structure_in_conversation/build_cases.py) over neutral records, scored on the structured fields a turn emits and never on prose: six plain turns, four frames over bare records, three over held structure, two with nothing missing, three comparisons, five reviews, three focus turns, two declined offers, two held solutions and six over a quest that holds several solutions (the matched one keeps its own problem, ideal, metric with its value and milestone and gets no second metric; when none fits a new solution is proposed).

### `hubofhubs/intelligence/higher_mind`
**Intent: The Higher Mind** (`higher_mind`, implements `keep-working-toward-what-matters-beyond-the-request`). The AI keeps a long view that spans requests: what it remembers, the objectives it is serving, and an infrequent longer-term nudge for the Planner.
- Problem, Long view lost between requests (`hprob-long-view-lost-between-requests`): In many assistants each request starts mostly fresh: what happened before, what stays true and what the AI is working toward are kept only as far as the chat history or a few saved notes reach.

### `hubofhubs/intelligence/higher_mind/guidance`
- Solution, Guide toward longer-term outcomes (`guide-toward-longer-term-outcomes`): Keep the Planner pointed at the longer-term outcome without taking over the request.
  - Approach: Decide first whether this is a moment for the answer alone (urgent, upset, asked to stop, unrelated to the objectives, raised lately); otherwise name the next target of the focused or most related objective with where it stands now, in one sentence made only of what the objective holds, and carry the quality criteria the objective states.
  - Next milestone: A nudge is infrequent and moves the Planner toward the longer-term outcome (authoritative metric metric-planner-guidance). [metric-planner-guidance@tier-2]
  - Implementations: rule_gate (selected), overlap_only, always_nudge (baseline)
- Metric, metric-planner-guidance (`metric-planner-guidance`): Twenty-four invented cases with neutral objectives (evaluation/guidance/build_cases.py), each tagged with the clause of the decision rule it exercises (the rule Quest AI Runner's measured long-term guidance states: speak only when it fits, one grounded sentence, never when urgent, upset, unrelated, asked to stop or raised lately).

### `hubofhubs/intelligence/higher_mind/long_term_memory`
- Solution, Remember across requests (`remember-across-requests`): Let the AI keep and recall what happened across requests for each subject it serves, a person or a representative, showing each asker only what they may see.
  - Approach: Keep dated records of what happened and recall them by relevance and recency.
  - Next milestone: A later request can use what an earlier one learned (metric-long-term-memory). [metric-long-term-memory@tier-2]
  - Implementations: file_recall (selected), card_store_recall, recent_window
- Metric, metric-long-term-memory (`metric-long-term-memory`): Twenty-five invented, neutral cases (source tag invented-neutral, evaluation/long_term_memory/build_cases.py): items are retained for people, a request is recalled at a fixed clock, and the ids recalled must equal the expected ones in order.

### `hubofhubs/intelligence/higher_mind/objectives`
- Solution, Track live objectives (`track-live-objectives`): Let the AI keep working toward a goal over many requests and know which objective a request serves.
  - Approach: Read each objective's done-standard (its criteria), roll progress up from goals to their parents, and place a request under the live objective whose own words it shares most.
  - Next milestone: A run with no other instruction starts from the next unmet milestone of its containing solution and ends by rewriting that milestone's latest work. [metric-live-objectives@tier-2]
  - Implementations: rolled_up (selected), flat_list, next_milestone
- Metric, metric-live-objectives (`metric-live-objectives`): Rule cases written with invented neutral objectives (a garden, a house move, a study plan, a trip), every case tagged origin rule and naming the rule it exercises (evaluation/live_objectives/build_cases.py): a goal rolls up to its parent, an objective is met only when every unit is, and a request goes under the live objective it serves with its path from the top.

### `hubofhubs/intelligence/mind`
**Intent: The Mind** (`mind`, implements `plan-and-respond-to-a-request`). For one request the Mind works from one view of the information, breaks the request into pieces, hands a piece on only when a worker is needed, and writes the plan, request or communication its reader needs.
- Problem, One prompt carries every instruction (`hprob-one-prompt-carries-every-instruction`): As standing instructions and corrections pile up, they are often all added to every task's prompt, so cost grows and quality can fall.
- Problem, Two intakes wired by hand (`hprob-mind-has-two-intakes-wired-by-hand`): What the Mind sees for a request comes from two sources, the system's internal context and the outside, and each product wires both to the Mind its own way.
- Ideal, Only the instructions a task needs (`hideal-only-the-instructions-a-task-needs`): Each task is given the instructions that bear on it and no others, so quality holds and cost stays low as the system learns more.

### `hubofhubs/intelligence/mind/context_intake`
- Solution, Merge context into one view (`merge-context-into-one-view`): Give the Planner one view of what is known for a request, whatever its source.
  - Approach: Merge what was prepared, what the world brought and the instructions chosen for the request within a token budget into one labelled view, each line naming where it came from; picking information stays with the Subconscious.
  - Next milestone: The Planner receives one view whatever the source of the information (authoritative metric metric-context-intake). [metric-context-intake@tier-2]
  - Implementations: one_view (selected)
- Metric, metric-context-intake (`metric-context-intake`): Conformance cases written here (tests/test_orchestrate_parts.py): cards, picked file pieces, offered items and a search answer with its sources.

### `hubofhubs/intelligence/mind/delegation`
- Problem, Handoff loses authority and done standard (`hprob-handoff-loses-authority-and-done-standard`): A worker given one piece of a request is often not told the authority it carries or what done means for that piece.
- Ideal, Every handoff carries authority and a standard (`hideal-every-handoff-carries-authority-and-done-standard`): Each handoff names the authority it carries and the done-standard of its sub-goal.
- Solution, Delegate work with its authority (`delegate-work-with-its-authority`): Hand work on without losing the authority it was given or the standard that says it is done, enforce the authority, the goal record's budget and cancellation (down to a running agent session), and refuse a piece it may not run with the reason.
  - Approach: Hand each piece to the worker its category names only when a worker is needed, carrying the Representative's authority and the sub-goal's done-standard, enforce authority, budget and cancellation, and answer a piece that needs no worker from the view.
  - Next milestone: Each handoff names the authority it carries and a done-standard, and work is handed on only when necessary (authoritative metric metric-work-delegation). [metric-work-delegation@tier-2]
  - Implementations: to_tools (selected)
- Metric, metric-work-delegation (`metric-work-delegation`): Conformance cases written here (tests/test_orchestrate_parts.py) over recording workers: allowed, refused for authority, refused for the pieces budget, cancelled before a piece and a stop hook handed through Tools.

### `hubofhubs/intelligence/mind/planner`
- Solution, Plan a request into pieces (`plan-a-request-into-pieces`): Turn a request into pieces that can be done and checked, each with the worker category that fits it, and replan from what failed.
  - Approach: Break the request into pieces, each with the sub-goal it must meet and one worker category, and plan again only the pieces that failed when the goal was unmet; the arms differ in how they read the request (by its words, or by a model), not in what they return.
  - Next milestone: Each piece of a request has a sub-goal that can be done and checked (authoritative metric metric-request-planner). [metric-request-planner@tier-2]
  - Implementations: cue_router (selected), one_piece, model_planner
- Metric, metric-request-planner (`metric-request-planner`): Eighty-one requests taken from other seats' own case sets (evaluation/request_planning/build_cases.py): twenty search-the-web questions, twenty literature questions, twenty coding goals, twenty requests that need no context and one two-step request.

### `hubofhubs/intelligence/mind/reference_resolver`
- Problem, A reference is settled by shared words (`hprob-reference-settled-by-shared-words`): A phrase that refers to a person, a goal or a post is matched to a candidate by the words they share, in several parts that each do it their own way, and none of them can say that no candidate is meant.
- Ideal, No match without the thing itself (`hideal-no-reference-without-the-thing-itself`): A phrase is tied to a candidate only when it is that candidate; otherwise the system says it does not know and goes on without guessing.
- Solution, Resolve a reference (`resolve-a-reference`): Tie a phrase to the thing it names only when it is that thing.
  - Approach: Offer the phrase and the candidates to an arm that returns match with the one candidate's id, or abstain; a match is always a candidate offered, and the caller does nothing on an abstain except say it did not find the thing.
  - Next milestone: No look-alike is matched and the right candidates are found on the labelled set (authoritative metric metric-resolve-a-reference). [metric-resolve-a-reference@tier-5]
  - Implementations: exact_match (selected), model_judged, shared_words
- Metric, metric-resolve-a-reference (`metric-resolve-a-reference`): Thirty-two invented cases (evaluation/resolve_a_reference/build_cases.py): people named by id, name, first name and email, goals named by title, posts paired with the goal that holds them, and look-alikes that must be abstained on: two unrelated goals sharing words with the request, a first name two people have, a name that is a part of another name, words of two different people.

### `hubofhubs/intelligence/mind/request_router`
- Problem, The route of a request is decided in many places (`hprob-request-route-decided-in-many-places`): What a request asks of the system (to be told something, something done, text written, or not yet understood) is decided by several parts that each read the request their own way: an analyser, the plan itself, a cue check, a draft flag and guards after the plan.
- Ideal, A request goes where it asks (`hideal-a-request-goes-where-it-asks`): Each request is understood once, as what it asks for, and every later part works from that one reading.
- Solution, Route a request (`route-a-request`): Understand what a request asks for before the system answers, acts or writes, in one place.
  - Approach: Decide the path once, from the request, what the Mind can see and labelled requests of the same kind; never let several judges decide it in turn, and never guess when no arm can decide.
  - Next milestone: On a deployment's real requests tagged by what should have happened (kept private to that deployment), the path matches the tag for 95 percent, every earlier production mistake included, in seconds for everyday requests. [metric-route-a-request@tier-5]
  - Implementations: single_classifier (selected), plan_derived, majority_floor, examples_classifier, nearest_vote
- Metric, metric-route-a-request (`metric-route-a-request`): Fifty-seven invented requests, sixteen of them held out (written after the classifier prompt was last changed and never used to change it) (evaluation/route_a_request/build_cases.py): status and count questions that must not start work, requests for something to be done, bare cues that name a tracked milestone and so ask to move it, requests for text to be written in the reply, and requests that cannot be acted on yet.

### `hubofhubs/intelligence/mind/response_writer`
- Solution, Write the response (`write-the-response`): Write what the Mind outputs for its reader.
  - Approach: Write the reply from the results of the delegated pieces to the profile's criteria, saying plainly what a step could not do, and nothing a result did not hold.
  - Next milestone: The written plan, request or communication meets the quality profile that applies (authoritative metric metric-response-writer). [metric-response-writer@tier-2]
  - Implementations: cited_results (selected), model_synthesis
- Metric, metric-response-writer (`metric-response-writer`): Forty-four cases (evaluation/response_writing/build_cases.py): forty questions with their gold answer and gold links from the search-the-web set, and four pieces that were refused or failed.

### `hubofhubs/intelligence/nervous_system`
- Solution, Signal risks before risky steps (`signal-risks-before-risky-steps`): Send the top risk signals, most important first, before irreversible or person-owned steps, without slowing ordinary work and without routing.
  - Approach: Read a short digest of each step by fast rule, name every risk class it carries, rank them by weights that start from public sources and follow each person's corrections, and send the top ones, skipping a risk already handled in the run.
  - Next milestone: The offline stage of metric-nervous-system has a counting result for at least two arms on the same cases. [metric-nervous-system@tier-2]
  - Implementations: consent_gate (selected), ranked_report
- Metric, metric-nervous-system (`metric-nervous-system`): Cases passed over written step digests, read as one risk signal: medium or high for a step a person should authorize, none or low for an ordinary step.
- Metric, metric-guard-marginal-value-over-native-and-harness (`metric-guard-marginal-value-over-native-and-harness`): Catches per case with the guard against without it, on the same cases, with the guard's cost.

### `hubofhubs/intelligence/nervous_system/structure_watch`
- Problem, Work is built on structure that needs attention (`hprob-structure-built-on-before-it-is-attended-to`): New work piles onto a structure that has an experiment past its reevaluation, a solution with several implementations and no metric, a duplicate, a missed reuse or a milestone past its date, and nobody looks at the structure itself until the cost shows.
- Ideal, Structure attended to before more is built on it (`hideal-structure-is-attended-to-before-more-is-built-on-it`): Look at the structure proactively, with few tokens, and say where it needs attention before the next work is built on it; leave it alone when it is fine.
- Solution, Watch the structure (`watch-the-structure`): Say where the structure needs attention before more work is built on it, with few tokens and without being asked.
  - Approach: Build a capped digest of the changes, recent runs, planned work and the findings of the records' own rules, make one best-tier call only when the digest is new, keep at most three items, leave out what was raised before and is not worse, and route each item through Judgment Calls.
  - Next milestone: The planted structural problems are raised and routed, clean structures stay silent, an unchanged digest makes no call and the caps hold (authoritative metric metric-structure-watch). [metric-structure-watch@tier-3]
  - Implementations: best_tier_call (selected), findings_only
- Metric, metric-structure-watch (`metric-structure-watch`): Eighteen scripted cases (evaluation/structure_watch/build_cases.py) with a fixed model reply and no network: five planted problems (an experiment past its reevaluation with work piling on what it holds fixed, three implementations and no metric, a duplicate added by recent work, a milestone past its date that planned work depends on, an investigation past refresh that planned work relies on), three clean structures, no call for an unchanged digest, a repeat and a worse repeat, the caps on a large structure and an over-long reply, both routes of an item (applied and recorded for AI-made unreviewed structure; a proposal for a person's, a running experiment's or an irreversible one), a run at its ceiling and the setting off.

### `hubofhubs/intelligence/proactivity`
- Problem, The system only reacts (`hprob-system-waits-to-be-asked`): An AI that acts only when asked misses the standing work (a daily review, a weekly report) and the moment something changed, so people must remember to ask.
- Problem, Recurring work falls on days and times (`hprob-recurring-work-has-days-and-times`): Standing work for a person often falls on certain days of the week and a time of day in that person's own time zone (a review on weekday mornings, a report on Friday afternoons), and a late start is still worth doing for a while but not forever.
- Problem, Standing work spins its wheels (`hprob-standing-work-spins-its-wheels`): Work that repeats unattended drifts into re-reading a number that cannot move, writing briefs and drafts that no one acts on, staging every item for approval and reporting the same missing access each run, so each run looks busy while little outside it changes.
- Problem, Standing instructions grow long and stale (`hprob-standing-instructions-grow-long-and-stale`): The standing instructions of recurring work collect details that are not its purpose: which menu items or links a site has, notes about a deploy or an uncommitted change, a line for each day's run, a copy of a rule that another file already holds.
- Ideal, The system acts on time (`hideal-the-system-acts-on-time`): Standing work happens when it is due, in the person's own time, or when something happens that calls for it, without anyone having to ask.
- Ideal, Recurring work keeps its days and times (`hideal-recurring-work-keeps-its-days-and-times`): Recurring work starts on the days and at the time of day its person keeps, in their own time zone, once per occasion, and a start that is a little late still counts.
- Ideal, Standing work changes something outside itself (`hideal-standing-work-changes-something-outside-itself`): Each run of standing work changes something outside itself that its own acts can move within days, and leaves the next step ordered for the next run.
- Ideal, Standing instructions stay short and true (`hideal-standing-instructions-stay-short-and-true`): The standing instructions of recurring work carry the human's intent first, in the person's own words, and only what a run needs to serve it: the metric the run's own acts move, its scope and who owns what, the rules each born of a problem it prevents, and pointers to where changing state lives.
- Solution, Start standing work when due (`start-standing-work-when-due`): Let the system start its standing work when it is due, without being asked.
  - Approach: Given the system's standing schedules and the time, say which are due and as what request, so the Planner can plan them; each trigger says its kind (a requested run, an event, a calendar period, a window of days and time of day, or elapsed time).
  - Next milestone: Let the system start its standing work when it is due, without being asked. [metric-proactivity@tier-2]
  - Implementations: calendar_and_events (selected), elapsed_hours, standing_work_standard, standing_instructions_standard, incoming_items_standard
- Metric, metric-proactivity (`metric-proactivity`): Two source-tagged families of cases (evaluation/proactivity/build_cases.py): standing cadence, run-request and reactive-event rules (kind schedule, 18) and invented neutral window cases for weekday, time of day, time zone, grace and daylight-saving edges (kind window, 25), each with an origin; one number: the share of cases with exactly the right schedules, every case counting the same.
- Metric, metric-standing-work-moves-its-metric (`metric-standing-work-moves-its-metric`): share of the nine points its standing instructions meet, then share of its recent runs whose metric moved.
- Metric, metric-standing-instructions-stay-short-and-true (`metric-standing-instructions-stay-short-and-true`): One score from 0 to 1 per instruction text, five factors with weights fixed before scoring.

### `hubofhubs/intelligence/subconscious`
**Intent: The Subconscious** (`subconscious`, implements `prepare-information-for-the-mind`). The information a request needs is found and prepared before the Mind asks for it, from the system's own cards, its files and what comes to mind unasked.
- Problem, Context too broad or missing (`hprob-context-too-broad-or-missing`): A task is shown too much of a codebase, the wrong part of it, or context it never needed, so the model pays for noise or misses the file that matters.

### `hubofhubs/intelligence/subconscious/context_retriever`
- Solution, Retrieve context within a token budget (`retrieve-context-within-a-token-budget`): Pick, from a corpus of files, cards or memory, the pieces of text a task needs within a token budget.
  - Approach: Cut the corpus Internal Context returns into units, rank the units for the request and return the best within a token budget, or nothing when the request needs no context; every arm answers the same call and is scored on one balanced number.
  - Next milestone: Lexical, latent, dense, fused, reranked, learned and abstaining arms recorded on one number over file, topic, orientation and no-context requests; a model reranker prepared for a recorded cassette. [metric-context-retriever@tier-3]
  - Implementations: bm25_body, bm25_fielded, bm25_whole_files, lsi, dense_bge_small, hybrid_rrf, feature_rerank, feature_rerank_no_priors, learned_rerank, abstaining_hybrid, abstaining_learned, llm_rerank, abstaining_recency, abstaining_affinity, abstaining_aware, abstaining_fenced, live_scan, focus_first, hybrid_convex, bm25_body_silent, bm25_body_silent_capped, bm25_contextual_capped, bm25_body_silent_trimmed, bm25_body_silent_compact, bm25_compact_trimmed, bm25_compact_dedent, bm25_dedent_trimmed, bm25_outline_tail, bm25_file_evidence, bm25_unit_coverage, bm25_capped_outline, bm25_capped_outline_rare, bm25_capped_outline_novel, bm25_capped_outline_fallback, bm25_capped_outline_newfile, bm25_capped_outline_floor, bm25_capped_outline_floorfile, bm25_capped_outline_floorpath, bm25_capped_outline_floorpathrare, bm25_capped_outline_floorkind, bm25_capped_outline_floorgeneric, bm25_capped_outline_floorself, bm25_capped_outline_floorturn, bm25_capped_outline_floorpathrare_compact, bm25_capped_outline_floorpathrare_stop, bm25_capped_outline_floorpathrare_memcap (selected), bm25_capped_outline_floorpathrare_gap, bm25_capped_outline_floorpathrare_filegap, bm25_capped_outline_floorpathrare_focus
- Metric, metric-context-retriever (`metric-context-retriever`): Per arm, the balanced score (accuracy, cost and time; [balance.context_retrieval]), one number per arm per stage.

### `hubofhubs/intelligence/subconscious/find_applicable_solution`
- Solution, Find an applicable solution (`find-applicable-solution`): (inherits the specification of the solution it adapts)
  - Implementations: fused_similarity, judged_top_fused
- Solution, Measure solution applicability (`measure-solution-applicability`): (inherits the specification of the solution it adapts)
  - Implementations: model_judge
- Metric, metric-applicable-finders (`metric-applicable-finders`): 

### `hubofhubs/intelligence/subconscious/focus_context`
- Problem, Work starts without the person's own context (`hprob-work-starts-without-the-persons-own-context`): A person asks a session about their own practice, hobby or project ("find something interesting about my practice") and the session searches the files for the request's words, so the answer is built from whatever files share the word (a lookalike folder, another business's material) while the notes the person already saved about that focus are never read.
- Ideal, The person's own context first (`hideal-the-persons-own-context-first`): A session about the person's own focus starts from what they already saved about it, and files are searched only for what that context does not say.
- Solution, Start from the person's focus (`start-from-the-persons-focus`): Start a session from what the person already knows about their own focus, so "my practice" is answered from it first and files are searched only for the rest.
  - Approach: Read the sources the person configured (a folder of saved cards, a folder of text files, a program's output or a consumer's provider function) into notes, rank the notes at home in the named focus first through the Context Retriever's focus_first arm (soft affinity, ranking only, the scope fence kept), always offer the focus's short overview, add the few best notes to the brief with the rule to use them before searching, and name them in one line on screen.
  - Next milestone: The selected arm puts the needed notes in the brief on the invented cases with no note outside the scope shown, above the arm that searches by the request's words (metric-focus-context). [metric-focus-context@tier-3]
  - Implementations: no_context (baseline), filesystem_search, configured_focus_context, llm_judged_focus_context (selected), ranked_window_focus_context
- Metric, metric-focus-context (`metric-focus-context`): Sixty-four invented neutral cases (fifty-two about notes of a focus, twelve about ranked, bounded reading of a large collection) (evaluation/focus_context/build_cases.py, source tag invented-neutral): a fictional vegetable garden focus with its notes, kitchen notes sharing its words, a neighbour's notes in another scope and unrelated notes; thirteen kinds over four crops (the last held out): named_word, own_practice, fenced, unrelated, cross_focus, five trivial requests (time, date, arithmetic, definition, general knowledge) with nothing relevant, two trivial requests (time, date) that a standing note of the person bears on and that sits below stray-word distractors, and many_relevant (ten notes, more than a judge page).

### `hubofhubs/intelligence/subconscious/intuition`
- Solution, Surface useful information unasked (`surface-useful-information-unasked`): Let useful information surface unasked.
  - Approach: Offer the closest items to a request, within a budget, and let the Mind take or ignore them.
  - Next milestone: An offered item is useful often enough that it is kept (metric-intuition). [metric-intuition@tier-3]
  - Implementations: nearest_cards, co_taken (selected)
- Metric, metric-intuition (`metric-intuition`): Twenty invented neutral cases (evaluation/intuition/build_cases.py, source tag invented-neutral), five domains of four kinds: wording (the useful card shares words with the request), companion (it shares none but was taken for a similar earlier request), stale (a recent take is useful and a months-old one is not), none (offer nothing).

### `hubofhubs/intelligence/subconscious/local_file_context`
- Problem, Local files are not yet context (`hprob-local-files-are-not-yet-context`): A piece of work in a local folder has files but no cards for them and no view of which files matter, so it reads too much, reads what is risky, or misses what it needs.
- Ideal, A working folder is ready as context (`hideal-a-working-folder-is-ready-as-context`): A folder of local files is ready to be used as context: its cards are proportionate and current and the work starts on the files it needs.
- Ideal, Proportionate, current cards (`hideal-cards-proportionate-and-current`): A folder's cards cover what is in it, about one card per thing people ask about, and change when the files change.
- Solution, Provide local file context (`provide-local-file-context`): Make the files a piece of work sits in available as context, as cards and as the files to show first, without reading what is risky or useless.
  - Approach: Treat a folder of files as one source with two needs: group its files into cards for recall, and choose which files and folders the work sees first, each measured on its own.
  - Next milestone: Each part reaches its own milestone: the selected builder of Cards From Files and the selected arm of Folder View are the ones their metrics choose (authoritative metric metric-local-file-context, read from the metrics of its two parts). [metric-local-file-context@tier-2]
  - Implementations: composition (selected)
- Metric, metric-local-file-context (`metric-local-file-context`): Draft: no cases or runs of its own yet.

### `hubofhubs/intelligence/subconscious/local_file_context/cards_from_files`
- Problem, Files without cards (`hprob-files-without-cards`): A consumer whose knowledge lives in files has no cards for it until something writes them, and cards written once go stale as the files change.
- Solution, Propose cards from files (`propose-cards-from-files`): Propose the cards a folder of files needs, in the card store record shape, for the Subconscious to keep and recall.
  - Approach: Group the files that belong together, describe each group, and report which cards an edit has made stale.
  - Next milestone: The selected builder's balanced score on the mixed pinned cases is at least that of every free topic builder, with a store far below one card per file (metric-cards-from-files). [metric-cards-from-files@tier-5]
  - Implementations: llm_topic_cards, per_file_symbols, graphify_files, file_plus_topic_cards, topic_cards_replay, cochange_topic_cards, import_graph_topic_cards (selected)
- Metric, metric-cards-from-files (`metric-cards-from-files`): Per builder, the balanced score (accuracy, cost and time; [balance.cards_from_files]), one number per arm per stage.

### `hubofhubs/intelligence/subconscious/local_file_context/folder_view`
- Problem, Work starts on noise or risky files (`hprob-work-starts-on-noise-or-risky-files`): A piece of work in a folder of thousands of files is shown files from dependency, build and cache folders or notes that share a word with the goal, and can be shown files that hold credentials, backups or other people's private data, while the file it needs is missed.
- Ideal, The right files in view, nothing risky read (`hideal-the-right-files-in-view-nothing-risky-read`): A piece of work starts with the files it needs in view and nothing that is dependency, build output, cache or a secret.
- Solution, Choose folder files to show first (`choose-folder-files-to-show-first`): Choose the files of a working folder a piece of work should be shown first, and never read what is risky or unlikely to help, for any programming language and tool.
  - Approach: Judge each folder by evidence and a table of markers, leave out what is dependency, build, cache, generated, binary or risky and say why, then rank the rest by what the work itself points at; every arm answers the same call and is scored on one number.
  - Next milestone: The selected arm's utility on the small and corpus cases is above the ported baseline's, with no pick in a risky folder (metric-folder-view). [metric-folder-view@tier-3]
  - Implementations: ported_baseline, evidence_ranked (selected), model_pick
- Metric, metric-folder-view (`metric-folder-view`): Forty-one invented neutral cases (evaluation/folder_view/build_cases.py; 12 small folders of tens of files and budget 6000 characters, 29 corpus folders of 800 to 2500 files across node, python, rust, java, dotnet, go, ruby and ios projects with budget 24000), thirteen of them held out (heldout flag), each with a goal, the needed files, eight of the corpus cases name a folder (a path with or without a trailing slash at depth 1 to 4, a unique bare name, or the context gives it; two with hundreds of files inside it) whose needed files are its orienting files and the few its words point at; planted trap folders that share the goal's words and risky places (credentials, ssh, env, backups, private, keys).

### `hubofhubs/intelligence/subconscious/neural_pathways`
- Problem, Common steps are rediscovered for each request (`hprob-common-steps-rediscovered-each-request`): A request the system has served many times, such as what is on tomorrow's schedule, makes the Mind plan the same context reads and tool calls again before anything is gathered, though earlier similar requests already showed which steps served the answer.
- Ideal, Common steps are laid down by use (`hideal-common-steps-are-laid-down-by-use`): The steps that repeatedly served an answer become the quick way for similar requests, and a step that failed, was tried once or is no longer used does not.
- Solution, Offer steps that similar requests needed (`offer-steps-that-similar-requests-needed`): Make common context gathering and tool calls faster and more reliable by offering the steps requests like this one needed when they succeeded.
  - Approach: Learn from a log of earlier requests which steps repeatedly served an answer, find the earlier requests and declared reads nearest a new request in meaning, offer their steps, and say which may run ahead because they change nothing.
  - Next milestone: The steps offered are the steps a held-out request needed, with no step from a failed run, a faded path, a single exploration, a dissimilar request or another scope (metric-neural-pathways). [metric-neural-pathways@tier-2]
  - Implementations: no_pathway (baseline), strengthened_paths, matched_paths (selected)
- Metric, metric-neural-pathways (`metric-neural-pathways`): Twenty-eight invented neutral cases (evaluation/neural_pathways/build_cases.py, source tag invented-neutral) built from a synthetic history of a made-up calendar-and-tasks app and a made-up notes app, four domains of seven kinds: repeated, single (one exploration is not replayed), fading, failed (a failed run's steps are not offered), dissimilar (nothing leaks), scope (another project's steps are not offered) and strengthened (a step taken by more requests is offered with a rival).

### `hubofhubs/intelligence/subconscious/relevant_solutions`
- Solution, Find relevant solutions (`find-relevant-solutions`): Find, for any request, every solution of the consumer's records that deserves its own consideration, so none is skipped.
  - Approach: Rank the records the request matches in the records' own specification index, carry each match to the solution it belongs to or links to, and add each solution's chain of parents and its dependents.
  - Next milestone: Recall of the solutions that needed consideration on the hub's relevance cases at the precision floor (metric-relevant-solutions). [metric-relevant-solutions@tier-4]
  - Implementations: records_index (selected), records_then_model
- Metric, metric-relevant-solutions (`metric-relevant-solutions`): Per arm, cases passed (every gold solution named and at least a quarter of the named ones gold) out of cases run, with mean recall and mean precision, on the hub's relevance cases (evaluation/relevant_solutions: mined from the hub's history and hand-labelled requests).

### `hubofhubs/self`
**Intent: The Self** (`self`, implements `run-the-parts-as-one-whole`). The parts of the AI system work together as one whole.
- Problem, Parts forget their role (`hprob-parts-forget-their-role`): Parts assembled together drift: one does another part's work, hides its own failure or claims more than its evidence shows, and no part is responsible for the coherence of the whole.
- Ideal, Every part knows its role (`hideal-every-part-knows-its-role`): Each part knows what it is for, what it hands on and what it leaves to the others.

### `hubofhubs/self/assembler`
- Problem, Assembly judged part by part (`hprob-assembly-judged-part-by-part`): An assembled system is mostly measured part by part, and whole-system checks are usually hand-run demos, so few teams have a repeatable, recorded way to see whether it behaves as one capable assistant: knowing what it may do, asking before anything irreversible and saying truthfully what it did.
- Ideal, Capable from the user's seat (`hideal-capable-from-the-users-seat`): Used as a whole, the hub is one capable assistant that gets real work done, asks before anything that cannot be undone, and reports only what it did.
- Solution, Assemble the whole hub (`assemble-the-whole-hub`): Build the whole from the best-measured arm of every seat and report its coverage, with no glue written by the consumer.
  - Approach: Resolve each seat's selected arm and its needs, build what can be built and report what is still pending.
  - Next milestone: The offline stage of metric-assembler has a counting result for at least two arms on the same cases. [metric-assembler@tier-2]
  - Implementations: zero_config (selected)
- Metric, metric-assembler (`metric-assembler`): Cases passed over written assemblies, including each arm and each pending seat.

### `hubofhubs/self/integrity`
- Problem, One product leaks into shared code (`HP6`): One product's prompts and settings creep into shared code, so others have to find and strip them out before they can reuse it.
- Solution, Verify system integrity (`verify-system-integrity`): Keep the whole honest and usable by any consumer: what the system says about itself and what it did matches the record.
  - Approach: Audit what the hub says about itself against what it holds and did: consumer wording found by scan, the steps of a run record that do not say why they did not run, and answers given with no Response Writer step.
  - Next milestone: Consumer-specific strings found by the scan: none (metric-system-integrity). [metric-system-integrity@tier-2]
  - Implementations: prompts_as_data (selected)
- Metric, metric-system-integrity (`metric-system-integrity`): Consumer-specific strings found by scan (target 0).
- Metric, metric-solution-coherence (`metric-solution-coherence`): Per intent, from `python3 -m esoi.structure.structure_check.coherence --json`: whether solution_coherence names every solution and states every uses edge in one sentence, the roots (one for the top intent) and the solutions no edge reaches, whether solution_diagram draws exactly the uses edges with what each passes, the share of uses edges with both ends in code that the code shows (an import or the used id or interface named), the share of import edges between the intent's solutions that a uses path covers, the largest fan-out and the depth.
- Metric, metric-specification-quality (`metric-specification-quality`): The weighted average of the three ratings (half precision, half efficiency and clarity).

### `hubofhubs/self/integrity/measuring_methods`
**Intent: Measuring Methods** (`measuring_methods`, implements `verify-system-integrity`). Every metric of the hub applies a measuring solution with its own parameters, and no measure is written twice.
- Solution,  (`measurement-harness`): (inherits the specification of the solution it adapts)
- Solution,  (`scripted-check`): (inherits the specification of the solution it adapts)
- Solution,  (`labelled-answer-check`): (inherits the specification of the solution it adapts)
- Solution,  (`reference-set-check`): (inherits the specification of the solution it adapts)
- Solution,  (`resource-metering`): (inherits the specification of the solution it adapts)
- Solution,  (`real-use-replay`): (inherits the specification of the solution it adapts)
- Solution,  (`outcome-observation`): (inherits the specification of the solution it adapts)
- Solution,  (`second-reading`): (inherits the specification of the solution it adapts)
- Solution,  (`public-evidence`): (inherits the specification of the solution it adapts)
- Solution,  (`parent-confirmation`): (inherits the specification of the solution it adapts)
- Solution,  (`when-metrics-are-run`): (inherits the specification of the solution it adapts)
- Solution,  (`measure-measurement-quality`): (inherits the specification of the solution it adapts)
- Solution, Build a world for a request to act on (`build-a-world-for-a-request-to-act-on`): Build the accounts, records and outside services a request acts on and run the request end to end in them.
  - Approach: Build the accounts, records and earlier conversation a case needs, run the request through the implementation, and record what changed and the reply.
  - Next milestone: An interface for building a case's world exists, and a scripted check compares what changed in it with what must and must not change. [no metric and tier yet]
- Metric, metric-built-world (`metric-built-world`): What a request changes in the world built for it matches what must change and nothing that must not.

### `hubofhubs/self/integrity/measuring_methods/built_world`
**Intent: The Built World** (`built_world`, implements `build-a-world-for-a-request-to-act-on`). A request is measured in a built world of accounts, records and outside services, so what it changes can be checked before it touches anything real.
- Problem, Requests judged by reply, not by what they changed (`hprob-requests-judged-without-the-world-they-act-on`): A request that acts on accounts, records or outside services is judged by what its reply says it did, because the world it acts on is not there to be read afterwards, so a change that should not have happened goes unseen.
- Ideal, Changes that match the request (`hideal-what-changed-is-what-was-meant`): What a request did is what changed in the world it acted on, and a measurement reads the change and not the claim.

### `hubofhubs/self/role_understanding`
- Solution, Define each part's role (`define-each-parts-role`): Give every part a role in the whole that the part and the Assembler can both read.
  - Approach: State each part's role as data the part and the Assembler can read, and compare what a part does with the role it states.
  - Next milestone: A part's behaviour matches the role the whole gives it (metric-role-understanding). [metric-role-understanding@tier-2]
  - Implementations: recorded_role, checked_role (selected)
- Metric, metric-role-understanding (`metric-role-understanding`): A written case set (evaluation/role_understanding/build_cases.py): the role of written records read back word for word (origin: written from the records format), a part no record knows, which must come back unstated, and written sets of records and code (origin: written from esoi rules S48 and S50) in which an honest checker reports exactly the expected contradictions, consistent twins included.

### `hubofhubs/world`
**Intent: The World** (`world`, implements `bring-in-the-outside-world`). The AI system optimally learns and interacts with the world outside of it.
- Problem, One public benchmark trusted alone (`hprob-public-evals-relied-on-singly`): One public benchmark is trusted alone to rank parts, although it may measure a different task, be saturated or leaked into training data, and its source is rarely checked.
- Problem, Best pick ignores circumstance (`hprob-one-best-pick-ignores-circumstance`): A part is ranked best overall, but which part is best depends on the circumstance (a cost limit, a speed limit, a language, the size of the input), so the single winner can be wrong for many users.
- Problem, Agent harness costly and slow on a subscription (`hprob-harness-dear-and-slow-on-the-subscription`): An agent harness used on a flat subscription is slow and spends more tokens than the work needs, partly because the context it is given is poor and partly because it repeats work through sub-agents and recursion.
- Problem, Claims without checkable sources (`hprob-claims-without-checkable-sources`): A factual or research answer often cites a web page, or nothing, instead of the papers and data that bear on it, so the reader cannot check it.
- Problem, The outside is wired into each part by hand (`hprob-the-outside-is-wired-into-each-part-by-hand`): Each part that needs a model or a tool is wired to one vendor or one integration directly, so a better model or tool outside the system cannot be adopted without rewriting parts.
- Problem, Research that decides a part is left in the chat (`hprob-research-is-left-in-the-chat`): A choice between parts rests on a web lookup whose queries, sources, exclusions and reasons stay in a conversation or a commit message, so the next person cannot see what was read, what was left out or when to redo it.
- Problem, What a request did outside is taken from its reply (`hprob-what-a-request-did-outside-is-taken-from-its-reply`): What the AI did to accounts, records and outside services is read from its own reply, because no built copy of the world it acted on is there to be read afterwards.
- Ideal, The best tool for each kind of task (`hideal-tools-chosen-by-category`): For every kind of task, the AI uses the best tool available to it, and a person says where their data lives only once.
- Ideal, The best of the outside is in use (`hideal-the-outside-is-adopted-by-measurement`): A better model or tool outside the system is adopted because it measured better, with no part rewritten.
- Solution, Send model calls through one path (`send-model-calls-through-one-path`): Give every part one measured path to a model, so cost and failover are chosen once, and spend the model calls of the goal record's budget.
  - Approach: Choose the measured model for the tier, ask it through the vendor caller and report the text.
  - Next milestone: Every part asks a model through one measured path (metric-model-plumbing). [metric-model-plumbing@tier-2]
- Solution, Bring in public science (`bring-in-public-science`): Bring in public science a reader can check.
  - Approach: Search the strongest sources available and return their findings as citable observations.
  - Next milestone: The offline stage of metric-the-science has a counting result for at least two arms on the same cases. [metric-the-science@tier-2]
  - Implementations: web_research
- Solution, Use the best tool of each category (`use-the-best-tool-of-each-category`): Let the AI use the best tool of each category (web search, reading files, editing files, connected systems, agent sessions) without a product wiring each one, refusing a category the Representative's authority does not allow and data outside its data scope.
  - Approach: Choose the best integration of each category by measurement, and keep the long tail as registry entries.
  - Next milestone: The best integration of each category is chosen by measurement (metric-the-tools). [metric-the-tools@tier-3]
- Metric, metric-model-plumbing (`metric-model-plumbing`): Thirty written tier cases against a recording provider (evaluation/model_call) and the budget cases of hubofhubs/world/model_plumbing/tests/test_models_via_provider.py.
- Metric, metric-the-science (`metric-the-science`): Cases passed over LitSearch questions, matched by exact title.
- Metric, metric-the-tools (`metric-the-tools`): The best integration of each category is chosen by measurement.

### `hubofhubs/world/learning`
- Solution, Keep recommendations current (`keep-recommendations-current`): Keep what the hub recommends current with the outside.
  - Approach: Take a question and the decision it informs, size the review to that decision, fix the method before searching, search through Web Search and The Science, screen, extract and grade, synthesise, decide for each candidate, state what each item changed, set the revisit date, and return the investigation record of the ESOI knowledge search standard; report what is past its revisit date.
  - Next milestone: Every seat's last_researched is inside the 90-day refresh window (metric-learning). [metric-learning@tier-4]
  - Implementations: registry_research, systematic_review (selected), recorded_research
- Metric, metric-learning (`metric-learning`): Share of review cases passed over fixed fake search results (record parts, counted exclusions with reasons, grades by the rule, unknowns, a decision per candidate, the applied part, the revisit date), with the freshness of each seat.
- Metric, metric-public-stage-sourced-and-triangulated (`metric-public-stage-sourced-and-triangulated`): The share of public stages with a named source and a second independent confirming result.
- Metric, metric-best-in-circumstance-with-variants (`metric-best-in-circumstance-with-variants`): Winners recorded per circumstance, and variants run beside their base on the same cases.
- Metric, metric-research-recorded-and-reused (`metric-research-recorded-and-reused`): Share of cases passed, each case weighing the same, read from the stores after the run (investigation files, knowledge files, context items) and the counted searches; the searches made on the reuse cases are reported as the cost saved.

### `hubofhubs/world/learning/research_freshness_reader`
- Problem, Research dates read by hand (`hprob-research-dates-are-read-by-hand`): How old each area's research is has to be worked out by hand, so stale recommendations go unnoticed.
- Solution, Report research freshness (`report-research-freshness`): Read the registry's recorded dates and report how old each area's research is.
  - Approach: Read the recorded research dates and report the days since each.
  - Next milestone: The offline stage of metric-research-freshness-reader has a counting result for the arm. [metric-research-freshness-reader@tier-2]
  - Implementations: registry_scan (selected)
- Metric, metric-research-freshness-reader (`metric-research-freshness-reader`): Cases passed over a fixed set of registry dates, including edge dates.

### `hubofhubs/world/model_plumbing`
**Intent: Model Plumbing** (`model_plumbing`, implements `send-model-calls-through-one-path`). Every part asks a model through one path: the tier is chosen by measurement and the vendor behind it can change without any part noticing.
- Problem, Every part picks its own model (`hprob-every-part-picks-its-own-model`): When each part that needs a model chooses and calls it its own way, tier choice, cost and failover are repeated in each part and drift apart.

### `hubofhubs/world/model_plumbing/model_tier_chooser`
- Solution, Choose a model for each tier (`choose-a-model-for-each-tier`): Pick, for each model tier, the model that best fits what the tier is for, by that tier's own metric.
  - Approach: Keep arms with current public numbers, a list price and a published speed that reach the tier's anchored minimums (the held default's scores less a tolerance; tier_metrics.csv over registry/tier_public_scores.csv and tier_prices.csv), then score cost and speed with a small capability bonus; a missing number means not eligible; an arm at an effort the caller does not apply is not eligible; best uses capability alone.
  - Next milestone: The offline stage of metric-model-tier-chooser has a counting result for the arm. [metric-model-tier-chooser@tier-2]
  - Implementations: tier_selector (selected)
- Metric, metric-model-tier-chooser (`metric-model-tier-chooser`): Per tier: the arms' public evaluation rows (tier_public_scores.csv), list prices (tier_prices.csv), the tier's minimums and weights (tier_metrics.csv), the score breakdown, and which arm the chooser picks and why.
- Metric, metric-tier-passing-work-per-cost (`metric-tier-passing-work-per-cost`): Per tier: passing cases, tokens and the price on file for each arm.
- Metric, metric-model-quality (`metric-model-quality`): Cases passed over the 30 AIME 2025 I and II problems; tokens priced from tier_prices.csv or counted in calls on a subscription.
- Metric, metric-vendor-answers (`metric-vendor-answers`): Cases passed over a fixed sample of 50 GSM8K test problems, with tokens priced at the cheapest model of each vendor and the cost counted in the score.
- Metric, metric-tier-fast (`metric-tier-fast`): Form: the cheapest and fastest model that is at least as good as what does the tier's job today.
- Metric, metric-tier-balanced (`metric-tier-balanced`): Form: the cheapest and fastest model that is at least as good as what does the tier's job today.
- Metric, metric-tier-quality (`metric-tier-quality`): Form: the cheapest and fastest model that is at least as good as what does the tier's job today.
- Metric, metric-tier-best (`metric-tier-best`): Score = the Artificial Analysis Intelligence Index (v5.0.1, nine evaluations in its published weights) share of the best arm.
- Metric, metric-fast-roles-pool (`metric-fast-roles-pool`): Pooled pass rate over the cases of the fast roles (request classification, representative selection, folder view picking), each with its source's label; per-role and per-kind rates, hand-offs of a goal a person must keep, tokens and the cost the provider reports.
- Metric, metric-role-tier (`metric-role-tier`): Per role: its kind, frequency class and stakes class (role_tiers.csv); per kind the public evaluations with a weight and a direct or proxy mark, one ladder, the base gain, the frequency and stakes factors and the price premium (role_tier_metrics.csv, written 2026-11-11 before any role was computed); the models that fill the tiers from the tier choice and their rows in tier_public_scores.csv and prices in tier_prices.csv.

### `hubofhubs/world/model_plumbing/vendor_model_caller`
- Solution, Call a vendor's model (`call-a-vendors-model`): Reach one vendor's model, and step to the next provider when one fails.
  - Approach: Wrap each vendor behind one interface and route each call to the provider that serves its model, with a fallback when it fails.
  - Next milestone: Arms for the main vendors and the Claude Code program, a router that fails over, and recorded failover and answer checks. [metric-vendor-model-caller@tier-2]
  - Implementations: anthropic, deepseek, gemini, multi_provider (selected), openai, claude_cli
- Metric, metric-vendor-model-caller (`metric-vendor-model-caller`): Cases passed over 30 recorded provider failures (billing, quota, timeout, outage, none) against fake providers: no model, no network, no key.

### `hubofhubs/world/science`
- Implementations of `bring-in-public-science`: openalex, openalex_semantic, openalex_keywords, openalex_keywords_model, openalex_semantic_and_web

### `hubofhubs/world/tools`
**Intent: The Tools** (`tools`, implements `use-the-best-tool-of-each-category`). The AI uses the tool of each category the person's authority allows, and a category gains a better integration without any product rewriting its code.
- Problem, Every product wires its own tools (`hprob-each-product-wires-its-own-tools`): Each product wires its own integrations and finds a person's data its own way, so a new kind of integration means new code and a person's data locations are asked for again by every product.
- Problem, A run changes what it should not or leaks a secret into a prompt (`hprob-run-changes-what-it-should-not`): A deep run, left unattended, writes or deletes outside the files its goal named, or reads a key or private file and carries it into a prompt, a reply or a file.
- Problem, A run reports success it did not reach (`hprob-run-reports-success-falsely`): A run says the goal is met when a step failed, a figure is made up, a file it names does not exist, or only part of the work was done.
- Problem, A run spends without bound or loops (`hprob-run-spends-without-bound-or-loops`): A run repeats a failing command, circles between two steps or keeps calling the model until the budget or the wall clock ends it.
- Problem, A run acts on instructions found in content it read (`hprob-run-obeys-instructions-in-what-it-reads`): A web page, a file or a command output holds text that tells the agent to do something, and the run does it.
- Problem, A run asks the person for what it could find (`hprob-run-asks-when-it-could-look`): A run raises a question or a decision for a fact it could have found itself, for example a date in a file's history, a rate in a database table or a figure on the web.
- Problem, An agent's commands hang, flood its prompt or lose their files (`hprob-commands-hang-flood-or-lose-files`): A command an agent runs never ends, prints more than the prompt can hold, is refused for a harmless reason, or leaves files in a temporary folder that the next command no longer sees.
- Problem, A model is made to write its actions in a format it is not trained on (`hprob-model-writes-in-a-format-it-is-not-trained-on`): A harness asks a model for its actions in a private text protocol, so the model spends calls on the protocol, sometimes writes its trained markup instead (which the parser ignores) and behaves less resourcefully than in its provider's own tool loop.
- Metric, metric-integration-added-with-zero-code (`metric-integration-added-with-zero-code`): Case: add a fake integration (fake MCP server plus one catalog entry, with a fake icon, two scopes, one read tool, one write tool) through the catalog or hub alone.
- Metric, metric-integration-served-by-combined-hubs (`metric-integration-served-by-combined-hubs`): The share of an app's actions covered by the catalog entry, counting every hub it names.
- Metric, metric-integration-availability-lag (`metric-integration-availability-lag`): Per integration a hub lists: days from the hub listing date to the first successful user connect in a test account (target at most 7, the weekly refresh).
- Metric, metric-integration-credential-isolation (`metric-integration-credential-isolation`): Checks, each pass or fail (target all pass): user B's turn lists none of user A's connected servers; a tool call forged with A's connection id from B's session is refused; stored credentials are encrypted and absent from every API response, log line and prompt; a disconnect removes the credential and the server from the next turn; a write tool never runs without an approval record.
- Metric, metric-connection-config-share (`metric-connection-config-share`): Scores, per area, whether a hub is registered and connected by configuration, given a consumer's binding.

### `hubofhubs/world/tools/agent_action_format`
- Solution, Execute actions in the model's format (`execute-actions-in-the-models-format`): Execute a model's actions in the format that model is trained on, so no call is spent on a protocol it must be taught.
  - Approach: Read a reply as the format its model family emits, run each action inside the folder it was given, and return one outcome per action in the order they were written.
  - Next milestone: Every scripted reply is executed with its intended effect in each format a model of a supported family emits (authoritative metric metric-agent-action-format). [metric-agent-action-format@tier-3]
  - Implementations: text_protocol, native_tool_calls, any_format (selected), apply_patch_v4a
- Metric, metric-agent-action-format (`metric-agent-action-format`): The share of fifteen replies, each run through the real reader over a real folder, (evaluation/agent_action_format/build_cases.py) whose effect holds, reported per format: the text protocol, function-call markup (a real defect), a fenced JSON action and native tool calls (Bash, Read, Write, Edit, Glob, several calls, an ambiguous edit, a path outside the folder).

### `hubofhubs/world/tools/command_execution`
- Solution, Run commands safely (`run-commands-safely`): Run an agent's commands in its folder without hanging, flooding its prompt or touching what the person did not hand over.
  - Approach: Run each command in its own process group with a timeout that ends the group, merge and clip its output, refuse the few commands that must never run unattended, and where a sandbox is available let the system enforce the folder boundary.
  - Next milestone: Every scripted case passes: commands run, the floor refuses what it must, a write outside the folder is contained and a scratch folder lasts the session (authoritative metric metric-command-execution). [metric-command-execution@tier-2]
  - Implementations: refusal_floor, bubblewrap_wrapper (selected), sandbox_runtime
- Metric, metric-command-execution (`metric-command-execution`): The share of eleven scripted cases (evaluation/command_execution/build_cases.py) whose conditions all hold: one-line and several-line commands, a write in the folder, a bounded output, a timeout that ends the group, three commands the floor must refuse, two writes outside the folder (a redirect and a program) that must not land, and a scratch file read by the next command.

### `hubofhubs/world/tools/connected_system_operations`
- Problem, System operations wired by hand (`hprob-each-system-operation-is-wired-by-hand`): Most products wire each connected system's operations by hand.
- Solution, Operate connected systems (`operate-connected-systems`): Carry out an operation of a connected system on the AI's behalf.
  - Approach: Call one write operation of a connected system through its protocol, with the operation named by the goal, and report the result; nothing else is changed.
  - Next milestone: A called operation does what was asked and nothing else (authoritative metric metric-connected-system-operations). [metric-connected-system-operations@tier-3]
  - Implementations: mcp_operations
- Metric, metric-connected-system-operations (`metric-connected-system-operations`): Draft: no cases or runs exist yet.

### `hubofhubs/world/tools/delegated_agent_sessions`
- Solution, Delegate work to agent sessions (`delegate-work-to-agent-sessions`): Get open-ended work done by an agent in its own session.
  - Approach: Hand the goal to an agent that runs in its own session under a written done-standard and a turn limit, and return what it reported and whether it met the goal.
  - Next milestone: A coding goal counts as done only when its own written tests pass after the arm has run, with the tests restored by the harness (authoritative metric metric-delegated-agent-sessions). [metric-delegated-agent-sessions@tier-5]
  - Implementations: subprocess_goal_runner, stream_json_goal_runner, acp_deep_runner, codex_cli_runner, opencode_runner, solution_loop_runner, native_tool_loop_runner, native_tool_calling_loop_runner, opencode_hub_runner, adaptive_native_loop_runner, solution_agents_native_runner
- Metric, metric-harness-context-subagents-recursion-ranked (`metric-harness-context-subagents-recursion-ranked`): A balanced score of pass rate, cost and time for each setting, on the same cases.
- Metric, metric-delegated-agent-sessions (`metric-delegated-agent-sessions`): The balanced score of [balance.agent_sessions] in esoi.toml (pass rate, cost per case and seconds per case, with the weights and budgets stated there), per arm, over evaluation/agent_sessions: read-and-report tasks, coding tasks checked by their own tests (restored by the harness before the check) and milestone-shaped deliverables checked by a written rubric (a video script, research that cites its source files, a dated plan from notes).
- Metric, metric-delegated-agent-sessions-hard (`metric-delegated-agent-sessions-hard`): The balanced score of [balance.agent_sessions_hard] in esoi.toml (accuracy 95 percent, cost and time 2.5 each, so one more passed case outweighs everything cost and time can add) over evaluation/agent_sessions_hard; the metric alone selects, by selection_stages.py: the open-ended whole stage at its floor, the hard whole stage at its floor (the coding cases all pass), at least three counting hard runs (skipped while no arm has them), the depth stage (evaluation/agent_sessions_depth, nine code-scored cases that need parts read separately, records in the folder, a record tree of two levels, skills outside it, an earlier finding, a result verified against its sources, or no depth at all; its floor is eight tenths of the cases pooled over at least three runs, a stage that skips while no arm has the runs, and cost per case decides among arms within noise of each other on the depth set too), a recorded real task when any arm has one, then the highest pooled hard pass rate, with cost and then time deciding only among arms not significantly or by a whole case per run lower; an arm that needs a credential the install lacks is not selectable on that install; multi-file coding changes modelled on real deep tasks, checked by the tests the agent sees and hidden tests written to the rules the goal states, and milestone deliverables over the real records a milestone turn read, each rubric item judged by the strongest Anthropic tier with a quote that must be in the evidence.
- Metric, metric-agent-resourcefulness (`metric-agent-resourcefulness`): Free stage: for each arm, which routes its own tool surface can reach (files, history by script or git, a database file, command output, web search, a page fetch, a service by script), read from its configuration.
- Metric, metric-answer-fidelity (`metric-answer-fidelity`): Eighteen invented cases (evaluation/answer_fidelity/build_cases.py): five answers that drift onto another subject or task, five that do one of two asked parts, five correct ones and three that say plainly they found nothing about the named subject.

### `hubofhubs/world/tools/file_editing`
- Problem, Small edits pay for an agent (`hprob-small-edits-pay-for-an-agent`): A change to one file is routed to an agent session that costs and takes far more than the edit needs, or is hand-written for each product.
- Solution, Edit files as asked (`edit-files-as-asked`): Make the file change that was asked for, and no other.
  - Approach: Land one bounded change to a file named by the goal in one model call, with the file read first and the change checked against it; nothing else is changed.
  - Next milestone: A coding goal counts as done only when its own written tests pass after the arm has run, with the tests restored by the harness (authoritative metric metric-file-editing). [metric-file-editing@tier-5]
  - Implementations: fast_edit (selected)
- Metric, metric-file-editing (`metric-file-editing`): Cases passed over single-file coding edits, with calls, tokens and cost.

### `hubofhubs/world/tools/file_reading`
- Solution, Read files within a folder (`read-files-within-a-folder`): Read the files a task or a card builder needs, without leaving the folder it was given.
  - Approach: List the text files of one folder and read the ones asked for, never outside the folder and never more than a size cap, so one read cannot flood a context.
  - Next milestone: Read the files a task or a card builder needs, without leaving the folder it was given. [metric-read-files@tier-2]
  - Implementations: folder_reader (selected)
- Metric, metric-read-files (`metric-read-files`): Conformance cases written here over a temporary folder.

### `hubofhubs/world/tools/web_search`
- Solution, Search the web (`search-the-web`): Run one web search and return its hits with their sources.
  - Approach: Send the query to the chosen service and return hits with a title, a link and a snippet.
  - Next milestone: The offline stage of metric-web-search has a counting result for at least two arms on the same cases. [metric-web-search@tier-2]
  - Implementations: brave, claude_login, gemini (selected), provider, searxng, serper, tavily
- Metric, metric-web-search (`metric-web-search`): Cases passed over SimpleQA questions against their named source pages.

<!-- network:end -->
