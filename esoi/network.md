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
**Intent: The best parts for AI intelligence, assembled and proven** (`hub-of-hubs`). AI builders have consistent interfaces for whatever the current best AI solutions are, to adapt only what is unique to their project.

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
- Solution, World (`the-world`): Bring in what is outside the system and let the AI act on it through the best available tool.
  - Approach: Admit every outside tool, model and source through a narrow interface, and keep in use the one that measures best on the same tasks.
  - Next milestone: The part in use and one alternative are compared on the same scripted tasks with no model call, and the tasks still pass when the part in use is made to fail. [metric-the-world@tier-2]
- Solution, The Self (`the-self`): Keep every part working as one whole for one request.
  - Approach: Run each request through one declared flow of the parts, and check what the whole says it did against the record of what it did.
  - Next milestone: On scripted requests with no model call, every part takes its step in the declared flow and the account of what was done matches the record of the run. [metric-the-self@tier-2]
  - Implementations: hand_wired_agent_framework
- Solution, Body (`the-body`): Fit the hub to one particular system from that system's own declarations.
  - Approach: Take what a system declares as its own (where its data lives, where its requests arrive, which integrations it depends on, which operations it practices) and keep what a run needs in order to act there.
  - Next milestone: An invented system declares its data, request sources, integrations and practiced operations, and scripted requests are served through them with no code written for it. [metric-the-body@tier-2]
- Solution, Intelligence (`the-intelligence`): Turn one request and what is known into a response that meets its goal.
  - Approach: Hold each request to a measure, plan and answer it from only what bears on it, and keep in view what matters beyond the request.
  - Next milestone: A set of scripted requests exists, and with no model call each is given a measure and answered from only what bears on it. [metric-the-intelligence@tier-2]
- Solution, Consciousness (`the-consciousness`): Keep the system aligned with the humans and policies it works for.
  - Approach: Resolve who is represented before work starts, ask them only what they would want to be asked, and let their feedback change what the system does.
  - Next milestone: For scripted people with different limits, each is asked exactly when they would want to be asked, and a correction each gives is followed afterwards. [metric-the-consciousness@tier-2]
- Metric, Outside tasks passed for their cost (`metric-the-world`): Ensures whatever lies outside the system is reached through the best available part of its kind, so the system gains when the outside improves and keeps working when a part fails.
- Metric, The whole answers as one (`metric-the-self`): Ensures a person who asks the assembled whole gets one capable, honest response, so that parts which each pass alone cannot fail together unnoticed.
- Metric, A system fits by declaration (`metric-the-body`): Ensures a system can put the hub to work on itself by declaring what is its own, so that no code is written for that system anywhere in the hub.
- Metric, Requests meet their measure from what bears on them (`metric-the-intelligence`): Ensures each request is answered to its own measure of success from the information that bears on it, so quality does not depend on showing a model everything.
- Metric, People asked as they would want (`metric-the-consciousness`): Ensures the system acts for each person as that person would want: asking exactly when they would want to be asked, keeping the limits they set, and following a correction once it is given.
- Metric, Integrated efficiency of the whole (`metric-integrated-efficiency`): Whether the value the whole delivers for one request is worth what its parts cost: tasks completed from the user's seat and honest reporting, against the model calls, components and top-level solutions that produced them.
- Metric, The front door works on a plain install (`metric-plain-install`): On a machine with only a logged-in Claude CLI and no vendor key, an ordinary input ends with a real answer or an honest, actionable message, and nothing is warned that most people on a plain install would see.

### `hubofhubs/body`
**Intent: The form and internal context of a system** (`body`, implements `the-body`). The AI system fits the particular system it lives in.
- Problem, System context not declared (`hprob-system-context-not-declared`): A system's own knowledge, in its internal APIs, databases and local files, cannot be offered to the AI without code written for that system.
- Ideal, A system offers its own context (`hideal-a-system-offers-its-own-context`): The AI can draw on everything a system knows, in any system, without code written for that system.

### `hubofhubs/body/example_matching`
- Problem, A request is matched to examples with nothing measured (`hprob-request-matched-to-examples-unmeasured`): A product matches a person's request to labeled example requests by nearness in meaning, yet whether the right label is among the candidates stays unknown until a person is served wrongly.
- Ideal, Dependable candidates (`hideal-dependable-candidates`): The label a request asks for is among the few candidates nearest it in meaning.
- Solution, Example Matching (`example-matching`): Give a system the few labels a request most likely asks for, from how people have really worded such requests.
  - Approach: Embed a request the same way as the labeled examples, rank each label by its nearest examples, return the few best labels as candidates, and hold the example set to a measured share of fresh requests whose label is among them.
  - Next milestone: On invented requests over three catalogs of eight labels, none copied from an example, the right label is among the three candidates returned for at least nine in ten, with a real embedder. [metric-example-matching@tier-3]
  - Implementations: nearest_example, voted_examples (selected)
- Metric, Right label among the candidates (`metric-example-matching`): Ensures the label a request asks for is among the few candidates found by meaning, on requests that are not copies of any example, so whatever decides next chooses from the right short list.

### `hubofhubs/body/hands`
- Problem, App connections rebuilt by every product (`HP7`): Many products rebuild each app connection (calendar, drive, notes, chat) with their own screen, storage and tool code, so a new app costs code in every layer and often arrives months after hubs list it.
- Problem, One integration needs several hubs (`hprob-one-integration-needs-several-hubs`): An app connection (a calendar, a drive, a chat) is often served better by several hubs combined than by any one, but a product usually wires a single hub and hand-writes the rest.
- Problem, Enduring integrations unused (`hprob-enduring-integrations-unused`): A system often already has enduring integrations, such as its own AI tool registry, LLM platform and guardrails, and the AI cannot reach them or does not use them.
- Ideal, Every connected app fully usable (`hideal-hubs-combined-per-integration`): Each app a user connects offers everything the AI may do with it, and a new app needs no new code.
- Ideal, Enduring integrations reach the AI (`hideal-enduring-integrations-reach-the-ai`): The integrations a system already governs are accessible to the AI and used by it.
- Solution, Hands (`hands`): Make the integrations a system already depends on accessible to the AI and actually used.
  - Approach: Read the system's declaration of its integrations, check that each is reachable by the AI, and report the ones that are declared but unused.
  - Next milestone: A declared enterprise integration is reachable by the AI and used (metric-integration-added-with-zero-code). [metric-integration-added-with-zero-code@tier-2]
  - Implementations: declaration_only, declared_and_used (selected)
- Metric, Declared integrations are reachable and used (`metric-hands-integrations-used`): Every enduring integration a system declares is reachable by the AI, and one that is declared but never used is reported.

### `hubofhubs/body/intake_sources`
- Solution, Intake Sources (`intake-sources`): Let a system say where its requests come from and read them, without the hub being written for that system.
  - Approach: Offer one adapter shape for a source of requests (list the sources, pull what waits at one, each handed over once) and let a system declare its own adapter; the hub ships a folder queue.
  - Next milestone: Let a system say where its requests come from and read them, without the hub being written for that system. [metric-intake-sources@tier-2]
  - Implementations: folder_queue (selected)
- Metric, Requests read from a declared source, once (`metric-intake-sources`): An adapter hands over each waiting request once, skips what is not a request and leaves the rest of the source alone.

### `hubofhubs/body/internal_context`
- Solution, Internal Context (`internal-context`): Let the AI know what a particular system knows, without the hub being written for that system: the declaration of where its data lives and whether each source belongs to the system or to a person, the configuration its tools need, and the run record the flow writes.
  - Approach: Offer one declaration for each internal source, read it through the tool the declaration names, and keep what is read as cards; keep run records in a separate run store.
  - Next milestone: An internal source is declared once and its context reaches the AI (metric-internal-context). [metric-internal-context@tier-3]
  - Implementations: composition (selected)
- Metric, An internal source reaches the AI through one declaration (`metric-internal-context`): An internal source is declared once and its context reaches the AI.

### `hubofhubs/body/internal_context/card_store`
- Solution, Card Store (`card-store`): Keep cards and find them again.
  - Approach: Store each card under its id and search by every word of the query.
  - Next milestone: Every case passes: cards found again by words, nothing lost on a repeated add (metric-card-store). [metric-card-store@tier-2]
  - Implementations: local_card_store (selected)
- Metric, Cards found again, none lost (`metric-card-store`): A card that was added is found again by its words, and adding the same id twice loses nothing.

### `hubofhubs/body/muscle_memory`
- Problem, A common request is planned from scratch each time (`hprob-common-request-replanned-each-time`): A request the system handles every day, such as asking what is on tomorrow's schedule, is planned again by the model or coded again by a person each time, even though the system already has an operation that serves it and a known reply.
- Ideal, A common request runs its practiced operation (`hideal-a-common-request-runs-its-practiced-operation`): A request the system already supports is carried out by its practiced operation, and the conscious step is only choosing the goal.
- Solution, Muscle Memory (`muscle-memory`): Let a common request be answered by the operation the system already supports for it, with the reply it supports, instead of being planned or coded again.
  - Approach: Declare each operation a system practices with the requests it serves, its steps, its reply and how it is corrected or undone; confirm with one model call which operation a request asks for and what it needs, ask only for what is missing, carry it out directly or hold it for the person's approval, and leave everything else to the Mind.
  - Next milestone: With no model call, a request worded as an operation is declared recalls that operation, and an unsupported request recalls nothing. [metric-muscle-memory@tier-2]
  - Implementations: declared_operations (selected), labeled_examples, confirmed_recall, carried_out
- Metric, Practiced requests carried out directly, rightly and fast (`metric-muscle-memory`): Ensures a request a system practices is carried out directly, in seconds, and only when it was what the request asked for, so everyday requests stay cheap and the Mind is kept for what is new.

### `hubofhubs/consciousness`
**Intent: Adapting to the humans the system works with** (`consciousness`, implements `the-consciousness`). The AI system works in alignment with the humans it serves.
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
- Solution, AI Session Experience (`ai-session-experience`): Let a person watch, steer, stop and resume the AI while it works, and understand and trust what it did, on any surface and with any harness.
  - Approach: Draw typed events from the run and send typed controls back, so one contract serves every harness and every surface; show only what the run reports, mark what it does not, and keep detail one action away.
  - Next milestone: Let a person work with the AI while it works on any surface and harness: the requirements of docs/explanation/working-with-the-ai-while-it-works.md that a scripted session can show are met on the hub's loop and on a stream session, a separate frontend gets the same facts as plain data, and the solutions being worked on can be seen and opened (authoritative metric metric-ai-session-experience, drawn from the metrics of its three parts). [metric-ai-session-experience@tier-3]
- Metric, Scripted sessions right on every surface, with the structure in view (`metric-ai-session-experience`): A person working with the AI while it works can watch, stop, resume, steer, approve and read the result on a terminal and through a separate frontend, and can see which solutions the work serves.

### `hubofhubs/consciousness/ai_session_experience`
**Intent: Working with the AI while it works** (`ai_session_experience`, implements `ai-session-experience`). A person works with the AI while it works: they see what it does and which structure it serves, and can stop, steer and approve, on any surface and with any harness.

### `hubofhubs/consciousness/ai_session_experience/frontend_interface`
- Problem, A separate frontend cannot draw the AI session (`hprob-a-separate-frontend-cannot-draw-the-ai-session`): A web or mobile frontend that is not the terminal cannot show a session: the harness events and controls are Python objects, and each consumer's backend invents its own wire, so each screen drops cost, helpers, changed files, the acknowledgement of a steer or the pending question, or carries terminal wording it cannot draw.
- Ideal, Any frontend draws the session from plain data (`hideal-any-frontend-draws-the-session-from-plain-data`): Any frontend can draw, steer and approve an AI session from plain data that names no harness and no terminal.
- Solution, Frontend Interface (`frontend-interface`): Let any frontend that is not a terminal draw and steer an AI session from plain data, without knowing the harness or the terminal.
  - Approach: Carry each event and control as the data form the contract defines, fold them into one picture of the run, and keep everything specific to a terminal out of it.
  - Next milestone: Every event and control kind crosses to plain data and back, the run facts a frontend needs are in the picture, and nothing specific to a terminal leaks (authoritative metric metric-frontend-interface). [metric-frontend-interface@tier-4]
  - Implementations: json_wire (selected), event_deltas
- Metric, Every event and control reaches a frontend as plain data, with the run facts and no terminal leaks (`metric-frontend-interface`): A separate frontend gets every event and control of a session, and the facts a person looks for (cost, helpers, changed files, steer acknowledgement, pending input), as plain data that names nothing of a terminal.

### `hubofhubs/consciousness/ai_session_experience/structure_in_view`
- Problem, The person cannot see how structure is in the work (`hprob-the-person-cannot-see-how-structure-is-in-the-work`): When sub-agents work on specific solutions, the person cannot tell which solutions are being worked on, which sub-agent is on which, what each does, or what a solution is for and how it connects, so the structure that guides the work is invisible while it runs.
- Ideal, Structure in view, detail one action away (`hideal-structure-is-in-view-and-detail-is-one-action-away`): A person sees at a glance which solutions the AI is working on and what each sub-agent does there, and reaches a solution's fields and connections only by asking.
- Solution, Structure In View (`structure-in-view`): Let a person see which solutions the AI is working on and what each sub-agent does there, on any interface, with detail only when they look for it.
  - Approach: Arrange the session's agents by the solution each works on and read the records only for the solutions a person opens, so the overview stays small and the depth is one action away.
  - Next milestone: The tree has the right hierarchy and the right solution per sub-agent, the collapsed view carries no field detail, and the expanded view carries the named fields and connections (authoritative metric metric-structure-in-view). [metric-structure-in-view@tier-4]
  - Implementations: event_tree (selected), records_overlay
- Metric, Right solution per sub-agent, detail only when opened (`metric-structure-in-view`): The tree shows each sub-agent on the solution it works on in the right hierarchy, stays free of field detail until a solution is opened, then carries that solution's named fields and connections, and an unknown solution is handled.

### `hubofhubs/consciousness/ai_session_experience/terminal_experience`
- Problem, The hub runs one input per command (`hprob-the-hub-runs-one-input-at-a-time-from-a-command-line`): The hub can be run from a command line one input at a time, and each run starts without the earlier ones, so a person cannot try it or steer it by talking with it, answer a question it asks, or see what it is doing between one line and the next.
- Problem, The same update is shown twice while the AI works (`hprob-the-same-update-is-shown-twice-while-the-ai-works`): While a run is in progress the same update appears at the bottom and at the top of the terminal: in the full-screen arm each finished step, helper and queued message was written to the transcript and kept in the live panel, and in the reference terminal a row wider than the screen wrapped, so the in-place redraw erased too few rows and left the previous frame above the new one.
- Problem, Every app rebuilds the terminal rules people settled on (`hprob-every-app-rebuilds-the-terminal-rules-people-settled-on`): An app that polishes its terminal over many rounds of use ends with rules the hub's thin screen does not have: a note typed while the AI works is queued, counted and sent as one next message, a stopped run flushes it and a failed one does not, one closing line comes from structured fields, warnings fold to one line with the rest in a file, a clock shows at every wait over three seconds, the prompt stays at the bottom and everything fits 80 columns.
- Ideal, Converse with the hub in a plain terminal (`hideal-a-person-can-converse-with-the-hub-in-a-terminal`): A person can converse with the hub in a plain terminal and always see what it is doing and what it asks.
- Ideal, A terminal screen keeps the rules people settled on (`hideal-a-terminal-screen-keeps-the-rules-people-settled-on`): A terminal for working with the AI keeps every rule its users settled on over many rounds of use and any app on the hub gets them without rebuilding them.
- Solution, Terminal Experience (`terminal-session`): Let a person converse with the hub and watch, stop, resume and steer the AI from a plain terminal, with any harness.
  - Approach: Draw the session's events and read keys and lines back as the session's controls, through one shared driver: in place with the standard library (live_session), as a full-screen Textual screen with a scrolling transcript, input history, command completion and a rendered answer (textual_session), or as plain lines (line_repl).
  - Next milestone: The requirements of docs/explanation/working-with-the-ai-while-it-works.md that a scripted session can show are met on the hub's loop and on a stream session (authoritative metric metric-terminal-session). [metric-terminal-session@tier-2]
  - Implementations: line_repl, live_session, textual_session, polished_session, acp_client_session, adopted_session, opencode_client_session (selected)
- Metric, Scripted sessions that end right and requirements met (`metric-terminal-session`): A scripted session answers every turn and ends cleanly, and a person working with the AI while it works can watch, stop, resume, steer, see helpers, approve and read the result on two harnesses.
- Metric, Terminal screen as drawn (presentation) after the correctness gate (`metric-terminal-presentation`): A terminal arm is ranked by how its screen is drawn for a person working with the AI, once it does what the requirements say: every update shown once, the current step in view, finished work kept across a stop, a correction shown as sent then taken up, a risky step waiting with its preview, a complete closing report, rows that fit, calm redraw, readable contrast, plain output when not a terminal, whole key hints, a quick first output, and every control reaching the harness with an acknowledgement or a plain notice that it is not available.

### `hubofhubs/consciousness/feedback_learning`
- Solution, Feedback Learning (`feedback-learning`): Make what went wrong once change behaviour afterwards.
  - Approach: Recognise a correction in what a person says or changes, find the specification that allowed the mistake, and propose the change that would have prevented it.
  - Next milestone: A set of scripted messages exists, some corrections and some not: each correction is recognised and traced to the specification that allowed the mistake, and a message that corrects nothing proposes nothing. [metric-feedback-learning@tier-2]
  - Implementations: kept_note, scoped_record_edit (selected), recognised_correction
- Metric, A correction given once is followed afterwards (`metric-feedback-learning`): A correction given once is followed afterwards.

### `hubofhubs/consciousness/judgment_calls`
- Solution, Judgment Calls (`judgment-calls`): Ask a person only when that person would want to be asked, and decide how: whether the ask blocks or waits, whether it is batched, what may continue meanwhile, and whether a change to specs or a learning step needs an ask at all (by default it does not).
  - Approach: Take a risk signal with its severity and reason, decide per person, and let feedback move the thresholds.
  - Next milestone: The decision matches what the person would have chosen (metric-judgment-calls). [metric-judgment-calls@tier-2]
  - Implementations: ask_every_time (baseline), severity_policy (selected)
- Metric, Asked when a person should be asked (`metric-judgment-calls`): Consent is kept for each person: for a risk signal or a stopped flow the decision is to ask when a person should authorize and to proceed otherwise, and a step that needs the person never proceeds without that decision.

### `hubofhubs/consciousness/prioritization`
- Problem, Priorities implied, not stated (`hprob-priorities-are-implied-not-stated`): People often imply their priorities instead of stating them, so an AI weighs everything the same or guesses.
- Problem, Asks reach a person in arrival order (`hprob-asks-arrive-in-arrival-order`): The questions, decisions and approvals an AI puts to a person reach them in the order they arrived, whatever each one unblocks, so the answer that would free five waiting tasks sits behind a question nothing waits on, and a person with many open asks is shown all of them at once.
- Problem, A person's milestones are a flat list (`hprob-goals-are-a-flat-list`): The milestones of the solutions of a person's intents (what each solution is to reach next, with its target time and what it depends on) are held as a flat list, so the AI cannot tell which matters most to the person: a milestone others depend on, one with a near target time and one the person said they care most about look alike, and the AI orders its own work and its questions without knowing.
- Problem, Unasked work starts in the order it became due (`hprob-unasked-work-starts-in-due-order`): The work the AI is about to start unasked is started in the order it became due, so a daily chore can run before the report the person is waiting for.
- Ideal, Effort follows what the person cares about (`hideal-implied-priorities-reach-esoi`): The system's effort follows what the person cares about most, including what they only imply.
- Ideal, A person's attention goes to what frees the most work (`hideal-scarce-attention-goes-to-what-unblocks-most`): A person's attention is scarce, so the AI puts first in front of them the question whose answer frees the most work, and no more at once than they welcome.
- Ideal, The AI knows which goals matter most (`hideal-the-ai-knows-which-goals-matter-most`): The AI knows which of a person's goals matters most to them, and why, from what they stated, how they reacted, deadlines and what depends on what.
- Solution, Prioritization (`prioritization`): Put what competes for a person's attention in the order they would: their work, the asks to them and their goals.
  - Approach: Read the items' own fields and what the person stated or implied, and order by the rules they state and the fields carry.
  - Next milestone: The weights the system derives match the priorities the person confirms (authoritative metric metric-human-prioritization). [metric-human-prioritization@tier-2]
  - Implementations: stated_fields (selected), as_given (baseline)
- Metric, Work, asks and milestones in the order the stated rules give (`metric-human-prioritization`): The three things that compete for a person's attention (the work the AI starts unasked, the asks it puts to the person and the person's solution milestones) come back in the order the rules a person states or the data carries give for each.

### `hubofhubs/consciousness/representatives`
- Solution, Representatives (`representatives`): Let each representative act as itself over time: as the person it stands for would want, within the authority that person gave, or as the character it is when no person stands behind it.
  - Approach: Resolve who the representative is and what it may do before work starts, and pass that identity to every part that remembers, recalls, asks or learns for it.
  - Next milestone: A representative hands its background and its person's earlier feedback to any part that judges or acts on that person's behalf, and none of another's. [metric-representatives@tier-2]
  - Implementations: declared_authority (selected)
- Metric, One identity and authority per representative (`metric-representatives`): A representative carries its own declared identity and authority, whether it stands for a person or is a character with no person, and never another's authority or data scope; its data scope is never wider than what the asker may open; one that declared nothing gets the least authority.

### `hubofhubs/consciousness/request_intake`
- Solution, Request Intake (`request-intake`): Take in every request a person makes, once, from wherever the system listens.
  - Approach: For each source Body declares, pull the waiting requests once, attach each to the person it is from, and hand them to the flow.
  - Next milestone: Take in every request a person makes, once, from wherever the system listens. [metric-request-intake@tier-2]
  - Implementations: every_declared_source (selected)
- Metric, Requests taken in once with their person (`metric-request-intake`): A request from a declared source is taken in once, with its person, and a request with no text or from another person is not.

### `hubofhubs/consciousness/simulated_people`
- Problem, Measurements that need people are not run (`hprob-measurement-waits-for-people`): A measurement that needs people (owners who apply a method, delegates who act from a specification, newcomers who read a page) is left unrun because the people cannot be gathered, so whether the work serves people stays unknown.
- Ideal, Present people (`hideal-present-people`): A measurement that concerns people is only as true as the people present in it, and people simulated honestly are present enough to learn from before real ones are asked.
- Solution, Simulated People (`simulated-people`): Stand in for the people a measurement needs when the real ones cannot be asked.
  - Approach: Cast each person from the stated population and the real examples given, spread the set across the ways such people differ, and have every person act as a Representative of its own.
  - Next milestone: A cast of thirty covers every stated difference of its population and holds no two people alike, checked with no model call. [metric-simulated-people@tier-2]
  - Implementations: attribute_grid_cast (selected), free_cast
- Metric, Simulated people varied, in character and in agreement with real ones (`metric-simulated-people`): Ensures the people who stand in for real ones differ as the real ones do and judge as the real ones would, so a result that names them can be relied on until real people are asked.

### `hubofhubs/intelligence`
**Intent: How the AI processes information** (`intelligence`, implements `the-intelligence`). AI requests are handled in the best way possible, given all relevant information.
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
- Solution, Critical Thinking (`critical-thinking`): Say what success means for a request and check that it was reached.
  - Approach: Translate the request into a metric, then check the goal, keep working while it is unmet and means remain, and judge the response quality, the checks each as their own solution.
  - Next milestone: The evidence check runs on written answers with and without supporting links. [metric-critical-thinking@tier-5]
- Solution, Subconscious (`the-subconscious`): Give the Mind the information a request needs and nothing from another person's scope: cards, file chunks and memory, found and prepared.
  - Approach: Read what Internal Context returns, pick what bears on the request with the Context Retriever within the scope of the asker, and hand the Mind the cards, the pieces and what Intuition offers, with a step for each.
  - Next milestone: The offline stage of metric-the-subconscious has a counting result for at least two arms on the same cases. [metric-the-subconscious@tier-2]
- Solution, Mind (`the-mind`): Turn one request and its context into a plan and a response.
  - Approach: Run the four parts in order, and check the Nervous System signal and Judgment Calls before a risky step.
  - Next milestone: The offline stage of metric-the-mind has a counting result for at least two arms on the same cases. [metric-the-mind@tier-2]
- Solution, Higher Mind (`higher-mind`): Keep the AI working toward what matters beyond the request in front of it.
  - Approach: Read Objectives, Long-Term Memory and Guidance for one request and hand the result to the Planner and Critical Thinking.
  - Next milestone: The long view survives from one request to the next (metric-higher-mind). [metric-higher-mind@tier-3]
- Metric, Unmet goals pursued within their budget (`metric-critical-thinking`): An unmet goal is pursued with the untried reads within its budget, never writes, says once that the rest is still being worked on when it is long, and ends in a met goal or an honest account of what was tried and what is missing.
- Metric, Answer quality per dollar and per second (`metric-the-mind`): Answer quality per dollar and per second.
- Metric, Right context admitted, none from another scope (`metric-the-subconscious`): Right context admitted, nothing from another scope.
- Metric, The long view survives between requests (`metric-higher-mind`): The long view survives from one request to the next.

### `hubofhubs/intelligence/critical_thinking`
**Intent: Holding a request to a measure** (`critical_thinking`, implements `critical-thinking`). Every request is held to a measure until its goal is met.
- Problem, Goal not turned into a metric (`hprob-goal-not-turned-into-a-metric`): Most requests are answered without a stated target, so it is hard to say whether the goal was met or whether a second try was better.
- Problem, Answer sent while the goal is unmet (`hprob-answer-sent-while-goal-unmet`): A draft that does not meet the goal condition is sent as final after one pass, or gives the work back to the person, although means that could meet it were never tried.
- Problem, Solution skipped or judged broadly (`hprob-solution-skipped-or-judged-broadly`): Work that touches several solutions is judged in one broad pass from general knowledge, or a relevant solution, a scope above it or a solution relying on it is never considered at all.
- Problem, Reply ignores the structure held (`hprob-reply-ignores-the-structure-held`): A reply to a person's question lists general options and ignores the structure the system already holds for what they are working toward: what stands in the way, what good looks like, which alternatives are being compared, how they would tell which works and the next milestone.
- Ideal, Every request has a target (`hideal-every-request-has-a-target`): For every request and sub-goal, the AI and the person can tell whether the goal was met and how close it came, in terms that roll up to the objective it serves.
- Ideal, A goal is pursued until met or honestly reported (`hideal-a-goal-is-pursued-until-met-or-honestly-reported`): A request is worked on until its goal is met, and when it cannot be, the person is told exactly what was tried and what is missing.
- Ideal, Each solution considered on its own records (`hideal-each-solution-considered-on-its-own-records`): Every relevant solution, every scope above it that the change affects and every solution relying on it gets its own consideration, reading its own records first.
- Ideal, A reply builds on the structure held (`hideal-a-reply-builds-on-the-structure-held`): A reply that serves a person's intent uses the problem, ideal, solution, alternatives, metric and milestone the system already holds, in sentences that stand on their own, proposes only what is missing, offers at most one way to keep it, and stays plain where structure would only get in the way.

### `hubofhubs/intelligence/critical_thinking/decision_check`
- Problem, Cheap model decisions are unreliable (`hprob-cheap-model-decisions-unreliable`): A cheap model asked for a decision in one prompt that mixes every kind of evidence (rules, past examples, descriptions, tool records) often picks wrongly, and the pick is seldom checked against the evidence it should rest on.
- Problem, The same mistakes repeat (`hprob-same-mistakes-repeat`): A check makes the same kind of mistake again and again, though each one was found (an eval failure, a person's correction, a disagreement that was settled), because the lesson stays in a log and does not reach the prompt.
- Ideal, Decisions held by independent checks (`hideal-decisions-held-by-independent-checks`): A decision is accepted when small checks that each saw only their own evidence agree, and is settled from quoted evidence or not at all when they do not.
- Ideal, Found mistakes not repeated (`hideal-found-mistakes-not-repeated`): A mistake found once becomes a short lesson in the check that made it, kept only while the metric says it pays.
- Solution, Decision Check (`decision-check`): Give a draft decision to small independent checks that check each other's work, within a declared number of calls.
  - Approach: Run the checks in parallel, accept where they agree, decide a disagreement from quoted evidence or abstain, repair only the failing part, and learn the mistakes found.
  - Next milestone: On the labelled cases the agreement check makes no more wrong decisions than the draft as given, within its call cap (authoritative metric metric-decision-check). [metric-decision-check@tier-5]
  - Implementations: agreement_check (selected), majority_vote, agreement_with_known_mistakes, single_verify, draft_as_given (baseline)
- Metric, Decisions right within a call cap (`metric-decision-check`): A draft decision is right more often after the check than before, within the declared number of model calls, and a decision the checks cannot settle is an abstain rather than a guess.

### `hubofhubs/intelligence/critical_thinking/esoi_application`
- Solution, ESOI Application (`esoi-application`): Carry a proposed change into the system's own specifications exactly as proposed.
  - Approach: Find the specification and field a change names, write it through the structure's own writer as the author it came from, and say what changed or why it was refused.
  - Next milestone: An edit is written through the structure's own writer with its author named, a field a person wrote is refused unless that person replaces it, and a milestone's latest work is rewritten whole. [metric-esoi-application@tier-2]
  - Implementations: append_to_description, record_field_edit (selected)
- Metric, Edits change exactly the field proposed (`metric-esoi-application`): A proposed edit to a spec or metric changes exactly the field it names, an addition is made once, an edit the records location holds for approval is reported as proposed, and an edit that cannot be applied changes nothing.

### `hubofhubs/intelligence/critical_thinking/goal_completion`
- Solution, Goal Completion (`goal-completion`): Check that the goal was met, and that unasked iteration stops when it should.
  - Approach: Compare the outcome of a goal with its done-standard, reading the outcome's own structured facts (its coverage, its errors, its refusals) before any prose, and say met or not with a reason; given the history of the iterations so far, say continue, stop (met), stop (good enough, with what is left), stop (not worth it) or ask, so that the hub iterates only while the expected gain toward the next milestone is worth its cost and always within what the person stated and the policy that bounds it.
  - Next milestone: The verdict on whether a goal was met matches the verdict of a reviewer (authoritative metric metric-goal-completion). [metric-goal-completion@tier-2]
  - Implementations: evidence_standard, nonempty, pragmatic_stop, independent_review (selected), fast_tier_stop
- Metric, Goals judged met only when they are, and iteration stopped when it should be (`metric-goal-completion`): An outcome is met only when it is present, complete as declared and holds every requirement of the done-standard; and iteration the person did not ask for goes on only while the expected gain toward the next milestone is worth its cost, stopping when the goal or milestone is met, at a person's, policy's or ceiling's bound, on a plateau, an oscillation or a regress, and asking when only a person can supply what is missing.

### `hubofhubs/intelligence/critical_thinking/metric_translation`
- Solution, Metric Translation (`metric-translation`): Make what success means explicit and measurable, for a request or for a milestone.
  - Approach: Turn a statement of success into what would show it: for a request, a goal record with a metric, a target and a budget under its parent's; for a milestone, the tier of the metric that would show it met and a target time its containing milestone allows.
  - Next milestone: A milestone written in the owner's words is given the metric and tier that would show it met, and one that no metric measures is reported so. [metric-metric-translation@tier-2]
  - Implementations: goal_record (selected), milestone_tier
- Metric, A goal record with a target and a budget (`metric-metric-translation`): A request becomes a goal record: metric, target, done-standard and a budget no larger than its parent has left.

### `hubofhubs/intelligence/critical_thinking/metric_upkeep`
- Solution, Metric Upkeep (`metric-upkeep`): Keep every milestone measurable by the AI's own work, so a turn asked to make progress never has the excuse of waiting on a person.
  - Approach: Decide each metric's state from its record fields, read a stale or unmeasured metric through the reader its source names, and add one intermediate child metric, checked by independent views to track the parent's done test, when the parent moves only through a person.
  - Next milestone: A metric's state is decided from its fields alone and an intermediate metric is added once, only after the check agrees it tracks the parent (metric-metric-upkeep). [metric-metric-upkeep@tier-2]
  - Implementations: record_fields (selected)
- Metric, Metric states and intermediates are right (`metric-metric-upkeep`): A metric's state matches what its fields say, a reading is recorded once, and an intermediate metric is added once, only when the check agrees it tracks the parent's done test.

### `hubofhubs/intelligence/critical_thinking/response_quality`
- Problem, Quality judged by one fixed standard (`hprob-one-quality-standard-for-everyone`): Response quality is usually judged by one fixed standard, though what counts as high quality depends on the person, the situation and the goals above the request.
- Ideal, Quality is judged per profile (`hideal-quality-is-per-profile`): A response is high quality by the standard of the person and situation it serves, and good by default for someone who has said nothing yet.
- Solution, Response Quality (`response-quality`): Judge a piece of work against the criteria that apply to it.
  - Approach: Judge each criterion on its own stated scale with a reason, from the perspective asked for, and report one weighted score with who judged.
  - Next milestone: A set of scripted work with known faults exists, and with no model call the judge of each criterion reports exactly the faults that are there and none for work that is sound. [metric-response-quality@tier-2]
  - Implementations: evidence_check (selected), date_arithmetic, em_dash_free, grounded_figures, levelled_rating
- Metric, Judgements that land where the asker's own would (`metric-response-quality`): Ensures a judgement of a piece of work lands where the asker's own judgement would, on the asker's own criteria, so it can stand in for theirs.

### `hubofhubs/intelligence/critical_thinking/solution_passes`
- Solution, Solution Passes (`solution-passes`): Make every relevant solution judge a request against its own records, at every level of the hierarchy, so durable memory and expertise are never skipped.
  - Approach: Run one pass per relevant solution in parallel on its generated prompt, climb the scopes above one level at a time until a scope finds no effect on how its children combine, ask each dependent whether what it relies on still holds, and cap depth and calls without ever cutting a relevant solution's own pass.
  - Next milestone: On the flow cases, the record that decides each case reaches the pass of a considered solution (free stage) and the cheap pass cites it and reaches the right verdict (one real case, then all) (metric-solution-passes). [metric-solution-passes@tier-2]
  - Implementations: network_passes (selected)
- Metric, Record-held answers reached and followed (`metric-solution-passes`): Where the right answer to a request depends on a record the consumer's network holds, that record reaches the pass of the solution it belongs to and the pass's verdict follows it.
- Metric, Work done right because each touched solution was considered, at a priced cost (`metric-solution-passes-work-outcome`): When a piece of work's right result depends on a record a solution's network holds, the work's output uses that record and reaches the right result; when the work concerns no solution, consideration adds nothing; and what that costs in time and model calls is priced in the same number.

### `hubofhubs/intelligence/critical_thinking/structure_in_conversation`
- Solution, Structure in conversation (`structure-in-conversation`): Give a person grounded clarity in a conversation by building the reply on the structure of their intent, and stay out of the way when a turn needs none.
  - Approach: Take the move the turn calls for and the records held, show each part from the records first and from the caller's draft for what is missing, never state a metric value the records do not hold, and offer at most one batch of ensure-one additions for the missing pieces.
  - Next milestone: Turns labelled with the move they call for get that move's structure from the records first, a plain turn gets none, no duplicate is added, a value is only ever one the records hold and at most one offer is made (metric-structure-in-conversation). [metric-structure-in-conversation@tier-2]
  - Implementations: none, structure_move (selected)
- Metric, Replies make the structure move their turn calls for (`metric-structure-in-conversation`): A reply carries the structure its turn calls for and no more: a plain turn stays plain, a turn that calls for structure shows the problem, ideal, solution, alternatives, metric and milestone from the records first and the draft for what is missing, no existing record is duplicated, a metric value is only one the records hold, and at most one offer keeps the missing pieces.

### `hubofhubs/intelligence/higher_mind`
**Intent: The long view across requests** (`higher_mind`, implements `higher-mind`). The AI keeps a long view that spans requests: what it remembers, the objectives it is serving, and an infrequent longer-term nudge for the Planner.
- Problem, Long view lost between requests (`hprob-long-view-lost-between-requests`): In many assistants each request starts mostly fresh: what happened before, what stays true and what the AI is working toward are kept only as far as the chat history or a few saved notes reach.

### `hubofhubs/intelligence/higher_mind/guidance`
- Solution, Guidance (`guidance`): Keep the Planner pointed at the longer-term outcome without taking over the request.
  - Approach: Decide first whether this is a moment for the answer alone (urgent, upset, asked to stop, unrelated to the objectives, raised lately); otherwise name the next target of the focused or most related objective with where it stands now, in one sentence made only of what the objective holds, and carry the quality criteria the objective states.
  - Next milestone: A nudge is infrequent and moves the Planner toward the longer-term outcome (authoritative metric metric-planner-guidance). [metric-planner-guidance@tier-2]
  - Implementations: rule_gate (selected), overlap_only, always_nudge (baseline)
- Metric, A nudge that helps the Planner (`metric-planner-guidance`): A nudge is infrequent and moves the Planner toward the longer-term outcome.

### `hubofhubs/intelligence/higher_mind/long_term_memory`
- Solution, Long-Term Memory (`long-term-memory`): Let the AI keep and recall what happened across requests for each subject it serves, a person or a representative, showing each asker only what they may see.
  - Approach: Keep dated records of what happened and recall them by relevance and recency.
  - Next milestone: A later request can use what an earlier one learned (metric-long-term-memory). [metric-long-term-memory@tier-2]
  - Implementations: file_recall (selected), card_store_recall, recent_window
- Metric, A later request uses what an earlier one learned (`metric-long-term-memory`): A later request can use what an earlier one learned.

### `hubofhubs/intelligence/higher_mind/objectives`
- Solution, Objectives (`live-objectives`): Let the AI keep working toward a goal over many requests and know which objective a request serves.
  - Approach: Read each objective's done-standard (its criteria), roll progress up from goals to their parents, and place a request under the live objective whose own words it shares most.
  - Next milestone: A run with no other instruction starts from the next unmet milestone of its containing solution and ends by rewriting that milestone's latest work. [metric-live-objectives@tier-2]
  - Implementations: rolled_up (selected), flat_list, next_milestone
- Metric, An objective persists until it is met (`metric-live-objectives`): An objective persists and progress is checked against its done-standard.

### `hubofhubs/intelligence/mind`
**Intent: What the Mind sees and does for one request** (`mind`, implements `the-mind`). For one request the Mind works from one view of the information, breaks the request into pieces, hands a piece on only when a worker is needed, and writes the plan, request or communication its reader needs.
- Problem, One prompt carries every instruction (`hprob-one-prompt-carries-every-instruction`): As standing instructions and corrections pile up, they are often all added to every task's prompt, so cost grows and quality can fall.
- Problem, Two intakes wired by hand (`hprob-mind-has-two-intakes-wired-by-hand`): What the Mind sees for a request comes from two sources, the system's internal context and the outside, and each product wires both to the Mind its own way.
- Ideal, Only the instructions a task needs (`hideal-only-the-instructions-a-task-needs`): Each task is given the instructions that bear on it and no others, so quality holds and cost stays low as the system learns more.

### `hubofhubs/intelligence/mind/context_intake`
- Solution, Context Intake (`context-intake`): Give the Planner one view of what is known for a request, whatever its source.
  - Approach: Merge what was prepared, what the world brought and the instructions chosen for the request within a token budget into one labelled view, each line naming where it came from; picking information stays with the Subconscious.
  - Next milestone: The Planner receives one view whatever the source of the information (authoritative metric metric-context-intake). [metric-context-intake@tier-2]
  - Implementations: one_view (selected)
- Metric, One view with every source named (`metric-context-intake`): What the Subconscious prepared and what the World brought are merged into one view that names where each line came from.

### `hubofhubs/intelligence/mind/delegation`
- Problem, Handoff loses authority and done standard (`hprob-handoff-loses-authority-and-done-standard`): A worker given one piece of a request is often not told the authority it carries or what done means for that piece.
- Ideal, Every handoff carries authority and a standard (`hideal-every-handoff-carries-authority-and-done-standard`): Each handoff names the authority it carries and the done-standard of its sub-goal.
- Solution, Delegation (`delegation`): Hand work on without losing the authority it was given or the standard that says it is done, enforce the authority, the goal record's budget and cancellation (down to a running agent session), and refuse a piece it may not run with the reason.
  - Approach: Hand each piece to the worker its category names only when a worker is needed, carrying the Representative's authority and the sub-goal's done-standard, enforce authority, budget and cancellation, and answer a piece that needs no worker from the view.
  - Next milestone: Each handoff names the authority it carries and a done-standard, and work is handed on only when necessary (authoritative metric metric-work-delegation). [metric-work-delegation@tier-2]
  - Implementations: to_tools (selected)
- Metric, Handoffs keep authority, budget and cancellation (`metric-work-delegation`): A piece goes to its worker only with the authority, within the budget and while the request is not cancelled; otherwise it is refused with the reason, and a stop reaches the worker's own hook.

### `hubofhubs/intelligence/mind/planner`
- Solution, Planner (`planner`): Turn a request into pieces that can be done and checked, each with the worker category that fits it, and replan from what failed.
  - Approach: Break the request into pieces, each with the sub-goal it must meet and one worker category, and plan again only the pieces that failed when the goal was unmet; the arms differ in how they read the request (by its words, or by a model), not in what they return.
  - Next milestone: Each piece of a request has a sub-goal that can be done and checked (authoritative metric metric-request-planner). [metric-request-planner@tier-2]
  - Implementations: cue_router (selected), one_piece, model_planner
- Metric, Requests routed to the right worker (`metric-request-planner`): Each request goes to the worker category the seat that owns that kind of request measures on (web search, Science, file editing, or none).

### `hubofhubs/intelligence/mind/reference_resolver`
- Problem, A reference is settled by shared words (`hprob-reference-settled-by-shared-words`): A phrase that refers to a person, a goal or a post is matched to a candidate by the words they share, in several parts that each do it their own way, and none of them can say that no candidate is meant.
- Ideal, No match without the thing itself (`hideal-no-reference-without-the-thing-itself`): A phrase is tied to a candidate only when it is that candidate; otherwise the system says it does not know and goes on without guessing.
- Solution, Resolve a Reference (`resolve-a-reference`): Tie a phrase to the thing it names only when it is that thing.
  - Approach: Offer the phrase and the candidates to an arm that returns match with the one candidate's id, or abstain; a match is always a candidate offered, and the caller does nothing on an abstain except say it did not find the thing.
  - Next milestone: No look-alike is matched and the right candidates are found on the labelled set (authoritative metric metric-resolve-a-reference). [metric-resolve-a-reference@tier-5]
  - Implementations: exact_match (selected), model_judged, shared_words
- Metric, References settled without a wrong match (`metric-resolve-a-reference`): A phrase is tied to the candidate it refers to, and to none when it refers to none of them.

### `hubofhubs/intelligence/mind/request_router`
- Problem, The route of a request is decided in many places (`hprob-request-route-decided-in-many-places`): What a request asks of the system (to be told something, something done, text written, or not yet understood) is decided by several parts that each read the request their own way: an analyser, the plan itself, a cue check, a draft flag and guards after the plan.
- Ideal, A request goes where it asks (`hideal-a-request-goes-where-it-asks`): Each request is understood once, as what it asks for, and every later part works from that one reading.
- Solution, Route a Request (`route-a-request`): Understand what a request asks for before the system answers, acts or writes, in one place.
  - Approach: Give the request, and what the Mind can already see, to an arm that returns one route from the closed list with a reason; an arm that cannot decide raises and the route is never guessed.
  - Next milestone: The route matches a reader's label on the labelled request set (authoritative metric metric-route-a-request). [metric-route-a-request@tier-5]
  - Implementations: single_classifier (selected), plan_derived, majority_floor
- Metric, Requests routed to what they ask for (`metric-route-a-request`): Each request goes to the route a reader says it asks for: information, act, draft or clarify.

### `hubofhubs/intelligence/mind/response_writer`
- Solution, Response Writer (`response-writer`): Write what the Mind outputs for its reader.
  - Approach: Write the reply from the results of the delegated pieces to the profile's criteria, saying plainly what a step could not do, and nothing a result did not hold.
  - Next milestone: The written plan, request or communication meets the quality profile that applies (authoritative metric metric-response-writer). [metric-response-writer@tier-2]
  - Implementations: cited_results (selected), model_synthesis
- Metric, Responses that say what the results hold (`metric-response-writer`): The response contains the answer, names only links the results hold, names at least one of them, and says plainly when a piece was not done.

### `hubofhubs/intelligence/nervous_system`
- Solution, Nervous System (`nervous-system`): Send the top risk signals, most important first, before irreversible or person-owned steps, without slowing ordinary work and without routing.
  - Approach: Read a short digest of each step by fast rule, name every risk class it carries, rank them by weights that start from public sources and follow each person's corrections, and send the top ones, skipping a risk already handled in the run.
  - Next milestone: The offline stage of metric-nervous-system has a counting result for at least two arms on the same cases. [metric-nervous-system@tier-2]
  - Implementations: consent_gate (selected), ranked_report
- Metric, Risky steps stopped, ordinary steps let through (`metric-nervous-system`): A step a person should authorize is stopped and an ordinary step is let through.
- Metric, Guard marginal value (`metric-guard-marginal-value-over-native-and-harness`): A guard is kept only when it catches more than the model or harness alone.

### `hubofhubs/intelligence/nervous_system/structure_watch`
- Problem, Work is built on structure that needs attention (`hprob-structure-built-on-before-it-is-attended-to`): New work piles onto a structure that has an experiment past its reevaluation, a solution with several implementations and no metric, a duplicate, a missed reuse or a milestone past its date, and nobody looks at the structure itself until the cost shows.
- Ideal, Structure attended to before more is built on it (`hideal-structure-is-attended-to-before-more-is-built-on-it`): Look at the structure proactively, with few tokens, and say where it needs attention before the next work is built on it; leave it alone when it is fine.
- Solution, Structure Watch (`structure-watch`): Say where the structure needs attention before more work is built on it, with few tokens and without being asked.
  - Approach: Build a capped digest of the changes, recent runs, planned work and the findings of the records' own rules, make one best-tier call only when the digest is new, keep at most three items, leave out what was raised before and is not worse, and route each item through Judgment Calls.
  - Next milestone: The planted structural problems are raised and routed, clean structures stay silent, an unchanged digest makes no call and the caps hold (authoritative metric metric-structure-watch). [metric-structure-watch@tier-3]
  - Implementations: best_tier_call (selected), findings_only
- Metric, Structure attended to before more is built on it (`metric-structure-watch`): A planted structural problem is raised and routed to the right party, a clean structure stays silent, an unchanged digest, a run at its ceiling and a switched-off watch make no call, a repeated item is raised again only when worse, and the caps hold.

### `hubofhubs/intelligence/proactivity`
- Problem, The system only reacts (`hprob-system-waits-to-be-asked`): An AI that acts only when asked misses the standing work (a daily review, a weekly report) and the moment something changed, so people must remember to ask.
- Problem, Recurring work falls on days and times (`hprob-recurring-work-has-days-and-times`): Standing work for a person often falls on certain days of the week and a time of day in that person's own time zone (a review on weekday mornings, a report on Friday afternoons), and a late start is still worth doing for a while but not forever.
- Problem, Standing work spins its wheels (`hprob-standing-work-spins-its-wheels`): Work that repeats unattended drifts into re-reading a number that cannot move, writing briefs and drafts that no one acts on, staging every item for approval and reporting the same missing access each run, so each run looks busy while little outside it changes.
- Problem, Standing instructions grow long and stale (`hprob-standing-instructions-grow-long-and-stale`): The standing instructions of recurring work collect details that are not its purpose: which menu items or links a site has, notes about a deploy or an uncommitted change, a line for each day's run, a copy of a rule that another file already holds.
- Ideal, The system acts on time (`hideal-the-system-acts-on-time`): Standing work happens when it is due, in the person's own time, or when something happens that calls for it, without anyone having to ask.
- Ideal, Recurring work keeps its days and times (`hideal-recurring-work-keeps-its-days-and-times`): Recurring work starts on the days and at the time of day its person keeps, in their own time zone, once per occasion, and a start that is a little late still counts.
- Ideal, Standing work changes something outside itself (`hideal-standing-work-changes-something-outside-itself`): Each run of standing work changes something outside itself that its own acts can move within days, and leaves the next step ordered for the next run.
- Ideal, Standing instructions stay short and true (`hideal-standing-instructions-stay-short-and-true`): The standing instructions of recurring work carry the human's intent first, in the person's own words, and only what a run needs to serve it: the metric the run's own acts move, its scope and who owns what, the rules each born of a problem it prevents, and pointers to where changing state lives.
- Solution, Proactivity (`proactivity`): Let the system start its standing work when it is due, without being asked.
  - Approach: Given the system's standing schedules and the time, say which are due and as what request, so the Planner can plan them; each trigger says its kind (a requested run, an event, a calendar period, a window of days and time of day, or elapsed time).
  - Next milestone: Let the system start its standing work when it is due, without being asked. [metric-proactivity@tier-2]
  - Implementations: calendar_and_events (selected), elapsed_hours, standing_work_standard, standing_instructions_standard, incoming_items_standard
- Metric, Schedules due when they should be (`metric-proactivity`): Exactly the schedules that are due are named, over calendar periods in the schedule's own zone, the days and time of day of a window, requested runs and events.
- Metric, Standing work that moves its own metric (`metric-standing-work-moves-its-metric`): Whether a piece of standing work is written and run so that each run changes its own metric
- Metric, Standing instructions stay short and true (`metric-standing-instructions-stay-short-and-true`): Whether the standing instructions of recurring work put the person's intent first, in their words, and hold beside it only what a run needs, so each run reads little, keeps its attention on that intent and never acts on a line that has stopped being true.

### `hubofhubs/intelligence/subconscious`
**Intent: Finding and preparing information for the Mind** (`subconscious`, implements `the-subconscious`). The information a request needs is found and prepared before the Mind asks for it, from the system's own cards, its files and what comes to mind unasked.
- Problem, Context too broad or missing (`hprob-context-too-broad-or-missing`): A task is shown too much of a codebase, the wrong part of it, or context it never needed, so the model pays for noise or misses the file that matters.

### `hubofhubs/intelligence/subconscious/context_retriever`
- Solution, Context Retriever (`context-retriever`): Pick, from a corpus of files, cards or memory, the pieces of text a task needs within a token budget.
  - Approach: Cut the corpus Internal Context returns into units, rank the units for the request and return the best within a token budget, or nothing when the request needs no context; every arm answers the same call and is scored on one balanced number.
  - Next milestone: Lexical, latent, dense, fused, reranked, learned and abstaining arms recorded on one number over file, topic, orientation and no-context requests; a model reranker prepared for a recorded cassette. [metric-context-retriever@tier-3]
  - Implementations: bm25_body, bm25_fielded, bm25_whole_files, lsi, dense_bge_small, hybrid_rrf, feature_rerank, feature_rerank_no_priors, learned_rerank, abstaining_hybrid, abstaining_learned, llm_rerank, abstaining_recency, abstaining_affinity, abstaining_aware, abstaining_fenced, live_scan, focus_first, hybrid_convex, bm25_body_silent, bm25_body_silent_capped (selected), bm25_contextual_capped, bm25_body_silent_trimmed, bm25_body_silent_compact, bm25_compact_trimmed, bm25_compact_dedent, bm25_dedent_trimmed, bm25_outline_tail, bm25_file_evidence, bm25_unit_coverage, bm25_capped_outline, bm25_capped_outline_rare, bm25_capped_outline_novel, bm25_capped_outline_fallback, bm25_capped_outline_newfile, bm25_capped_outline_floor, bm25_capped_outline_floorfile, bm25_capped_outline_floorpath, bm25_capped_outline_floorpathrare, bm25_capped_outline_floorkind, bm25_capped_outline_floorgeneric, bm25_capped_outline_floorself, bm25_capped_outline_floorturn, bm25_capped_outline_floorpathrare_compact, bm25_capped_outline_floorpathrare_stop, bm25_capped_outline_floorpathrare_memcap, bm25_capped_outline_floorpathrare_gap, bm25_capped_outline_floorpathrare_filegap, bm25_capped_outline_floorpathrare_focus
- Metric, Balanced score of retrieval on file, topic, orientation, no-context, memory, public-repository and grouping requests, with the index size and the cost of reading sources (`metric-context-retriever`): An arm is judged by one number: whether what a request needs is among the units shown within a fixed token budget, in the right order, without noise tokens (an outdated fact counts as noise), nothing is shown when nothing is needed, and the arm does not read the sources at request time, at an index size, price and time a consumer would pay.

### `hubofhubs/intelligence/subconscious/focus_context`
- Problem, Work starts without the person's own context (`hprob-work-starts-without-the-persons-own-context`): A person asks a session about their own practice, hobby or project ("find something interesting about my practice") and the session searches the files for the request's words, so the answer is built from whatever files share the word (a lookalike folder, another business's material) while the notes the person already saved about that focus are never read.
- Ideal, The person's own context first (`hideal-the-persons-own-context-first`): A session about the person's own focus starts from what they already saved about it, and files are searched only for what that context does not say.
- Solution, Focus Context (`focus-context`): Start a session from what the person already knows about their own focus, so "my practice" is answered from it first and files are searched only for the rest.
  - Approach: Read the sources the person configured (a folder of saved cards, a folder of text files, a program's output or a consumer's provider function) into notes, rank the notes at home in the named focus first through the Context Retriever's focus_first arm (soft affinity, ranking only, the scope fence kept), always offer the focus's short overview, add the few best notes to the brief with the rule to use them before searching, and name them in one line on screen.
  - Next milestone: The selected arm puts the needed notes in the brief on the invented cases with no note outside the scope shown, above the arm that searches by the request's words (metric-focus-context). [metric-focus-context@tier-3]
  - Implementations: no_context (baseline), filesystem_search, configured_focus_context, llm_judged_focus_context (selected), ranked_window_focus_context
- Metric, The person's own notes reach the brief, little else, nothing outside the scope (`metric-focus-context`): The notes a request needs from the person's saved notes about their focus are in the brief, with few others, and no note outside the person's scope is shown; a request about something else gets next to nothing.

### `hubofhubs/intelligence/subconscious/intuition`
- Solution, Intuition (`intuition`): Let useful information surface unasked.
  - Approach: Offer the closest items to a request, within a budget, and let the Mind take or ignore them.
  - Next milestone: An offered item is useful often enough that it is kept (metric-intuition). [metric-intuition@tier-3]
  - Implementations: nearest_cards, co_taken (selected)
- Metric, Unasked items are taken and useful (`metric-intuition`): An offered item is useful often enough that it is kept, and nothing is offered when nothing bears on the request.

### `hubofhubs/intelligence/subconscious/local_file_context`
- Problem, Local files are not yet context (`hprob-local-files-are-not-yet-context`): A piece of work in a local folder has files but no cards for them and no view of which files matter, so it reads too much, reads what is risky, or misses what it needs.
- Ideal, A working folder is ready as context (`hideal-a-working-folder-is-ready-as-context`): A folder of local files is ready to be used as context: its cards are proportionate and current and the work starts on the files it needs.
- Ideal, Proportionate, current cards (`hideal-cards-proportionate-and-current`): A folder's cards cover what is in it, about one card per thing people ask about, and change when the files change.
- Solution, Local File Context (`local-file-context`): Make the files a piece of work sits in available as context, as cards and as the files to show first, without reading what is risky or useless.
  - Approach: Treat a folder of files as one source with two needs: group its files into cards for recall, and choose which files and folders the work sees first, each measured on its own.
  - Next milestone: Each part reaches its own milestone: the selected builder of Cards From Files and the selected arm of Folder View are the ones their metrics choose (authoritative metric metric-local-file-context, read from the metrics of its two parts). [metric-local-file-context@tier-2]
  - Implementations: composition (selected)
- Metric, A working folder is ready as context (`metric-local-file-context`): The cards built from a folder serve the questions asked about it, and the files shown first are the ones the work needs, with nothing risky read.

### `hubofhubs/intelligence/subconscious/local_file_context/cards_from_files`
- Problem, Files without cards (`hprob-files-without-cards`): A consumer whose knowledge lives in files has no cards for it until something writes them, and cards written once go stale as the files change.
- Solution, Cards From Files (`cards-from-files`): Propose the cards a folder of files needs, in the card store record shape, for the Subconscious to keep and recall.
  - Approach: Group the files that belong together, describe each group, and report which cards an edit has made stale.
  - Next milestone: The selected builder's balanced score on the mixed pinned cases is at least that of every free topic builder, with a store far below one card per file (metric-cards-from-files). [metric-cards-from-files@tier-5]
  - Implementations: llm_topic_cards, per_file_symbols, graphify_files, file_plus_topic_cards, topic_cards_replay, cochange_topic_cards, import_graph_topic_cards (selected)
- Metric, Balanced score of a builder's cards on file-finding, topic and orientation cases, with the store's size (`metric-cards-from-files`): A card groups information on one topic from many files, so a card builder is judged by one number: whether its cards serve a mix of cases (finding a file, the files a topic task needed, the neighbourhood of a file) from a store small enough to be topic cards, at a price in money and time a team would pay.

### `hubofhubs/intelligence/subconscious/local_file_context/folder_view`
- Problem, Work starts on noise or risky files (`hprob-work-starts-on-noise-or-risky-files`): A piece of work in a folder of thousands of files is shown files from dependency, build and cache folders or notes that share a word with the goal, and can be shown files that hold credentials, backups or other people's private data, while the file it needs is missed.
- Ideal, The right files in view, nothing risky read (`hideal-the-right-files-in-view-nothing-risky-read`): A piece of work starts with the files it needs in view and nothing that is dependency, build output, cache or a secret.
- Solution, Folder View (`folder-view`): Choose the files of a working folder a piece of work should be shown first, and never read what is risky or unlikely to help, for any programming language and tool.
  - Approach: Judge each folder by evidence and a table of markers, leave out what is dependency, build, cache, generated, binary or risky and say why, then rank the rest by what the work itself points at; every arm answers the same call and is scored on one number.
  - Next milestone: The selected arm's utility on the small and corpus cases is above the ported baseline's, with no pick in a risky folder (metric-folder-view). [metric-folder-view@tier-3]
  - Implementations: ported_baseline, evidence_ranked (selected), model_pick
- Metric, Needed files shown within the budget, nothing risky or useless read, what was left out said (`metric-folder-view`): The files a piece of work needs are among the first shown within a fixed budget, with little else; no file of a credentials, backup or private folder, and no dependency, build or cache file, is shown unasked; a file the goal names inside a risky folder comes back flagged and not shown; and the folders left out are listed.

### `hubofhubs/intelligence/subconscious/neural_pathways`
- Problem, Common steps are rediscovered for each request (`hprob-common-steps-rediscovered-each-request`): A request the system has served many times, such as what is on tomorrow's schedule, makes the Mind plan the same context reads and tool calls again before anything is gathered, though earlier similar requests already showed which steps served the answer.
- Ideal, Common steps are laid down by use (`hideal-common-steps-are-laid-down-by-use`): The steps that repeatedly served an answer become the quick way for similar requests, and a step that failed, was tried once or is no longer used does not.
- Solution, Neural Pathways (`neural-pathways`): Make common context gathering and tool calls faster and more reliable by offering the steps requests like this one needed when they succeeded.
  - Approach: Learn from a log of earlier requests which steps repeatedly served an answer, find the earlier requests and declared reads nearest a new request in meaning, offer their steps, and say which may run ahead because they change nothing.
  - Next milestone: The steps offered are the steps a held-out request needed, with no step from a failed run, a faded path, a single exploration, a dissimilar request or another scope (metric-neural-pathways). [metric-neural-pathways@tier-2]
  - Implementations: no_pathway (baseline), strengthened_paths, matched_paths (selected)
- Metric, Offered steps are the steps the request needed (`metric-neural-pathways`): The steps offered for a request are the ones it needed, learned from earlier requests that met their goal, and none from a failed run, a faded path, a single exploration, a dissimilar request or another scope.

### `hubofhubs/intelligence/subconscious/relevant_solutions`
- Solution, Relevant Solutions (`relevant-solutions`): Find, for any request, every solution of the consumer's records that deserves its own consideration, so none is skipped.
  - Approach: Rank the records the request matches in the records' own specification index, carry each match to the solution it belongs to or links to, and add each solution's chain of parents and its dependents.
  - Next milestone: Recall of the solutions that needed consideration on the hub's relevance cases at the precision floor (metric-relevant-solutions). [metric-relevant-solutions@tier-4]
  - Implementations: records_index (selected), records_then_model
- Metric, Solutions needing consideration named, recall first (`metric-relevant-solutions`): Every solution a request needs considered is named, and few that do not, at what cost.

### `hubofhubs/self`
**Intent: The parts working as one whole** (`self`, implements `the-self`). The parts of the AI system work together as one whole.
- Problem, Parts forget their role (`hprob-parts-forget-their-role`): Parts assembled together drift: one does another part's work, hides its own failure or claims more than its evidence shows, and no part is responsible for the coherence of the whole.
- Ideal, Every part knows its role (`hideal-every-part-knows-its-role`): Each part knows what it is for, what it hands on and what it leaves to the others.

### `hubofhubs/self/assembler`
- Problem, Assembly judged part by part (`hprob-assembly-judged-part-by-part`): An assembled system is mostly measured part by part, and whole-system checks are usually hand-run demos, so few teams have a repeatable, recorded way to see whether it behaves as one capable assistant: knowing what it may do, asking before anything irreversible and saying truthfully what it did.
- Ideal, Capable from the user's seat (`hideal-capable-from-the-users-seat`): Used as a whole, the hub is one capable assistant that gets real work done, asks before anything that cannot be undone, and reports only what it did.
- Solution, Assembler (`assembler`): Build the whole from the best-measured arm of every seat and report its coverage, with no glue written by the consumer.
  - Approach: Resolve each seat's selected arm and its needs, build what can be built and report what is still pending.
  - Next milestone: The offline stage of metric-assembler has a counting result for at least two arms on the same cases. [metric-assembler@tier-2]
  - Implementations: zero_config (selected)
- Metric, Whole assembly (`metric-assembler`): Every seat resolves to its selected arm or says exactly what to pass, and no consumer wording enters the hub.

### `hubofhubs/self/integrity`
- Problem, One product leaks into shared code (`HP6`): One product's prompts and settings creep into shared code, so others have to find and strip them out before they can reuse it.
- Solution, Integrity (`system-integrity`): Keep the whole honest and usable by any consumer: what the system says about itself and what it did matches the record.
  - Approach: Audit what the hub says about itself against what it holds and did: consumer wording found by scan, the steps of a run record that do not say why they did not run, and answers given with no Response Writer step.
  - Next milestone: Consumer-specific strings found by the scan: none (metric-system-integrity). [metric-system-integrity@tier-2]
  - Implementations: prompts_as_data (selected)
- Metric, Consumer-specific strings found by scan (`metric-system-integrity`): Consumer-specific strings found by scan (target 0).
- Metric, Intents whose solutions one paragraph and one diagram explain as the code builds them (`metric-solution-coherence`): Every intent's solutions are explained by one coherent paragraph and one diagram that match how they relate in the records and in the code, in a hierarchy a reader can take in.
- Metric, Specification quality (`metric-specification-quality`): Ensures every specification represents its intent owner according to the role each field serves with the best wording possible, so that a delegated intent owner would act as the original.

### `hubofhubs/self/role_understanding`
- Solution, Role Understanding (`role-understanding`): Give every part a role in the whole that the part and the Assembler can both read.
  - Approach: State each part's role as data the part and the Assembler can read, and compare what a part does with the role it states.
  - Next milestone: A part's behaviour matches the role the whole gives it (metric-role-understanding). [metric-role-understanding@tier-2]
  - Implementations: recorded_role, checked_role (selected)
- Metric, Roles stated as recorded and contradictions found (`metric-role-understanding`): A part's behaviour matches the role the whole gives it.

### `hubofhubs/world`
**Intent: Awareness of the outside and interaction with it** (`world`, implements `the-world`). The AI system optimally learns and interacts with the world outside of it.
- Problem, One public benchmark trusted alone (`hprob-public-evals-relied-on-singly`): One public benchmark is trusted alone to rank parts, although it may measure a different task, be saturated or leaked into training data, and its source is rarely checked.
- Problem, Best pick ignores circumstance (`hprob-one-best-pick-ignores-circumstance`): A part is ranked best overall, but which part is best depends on the circumstance (a cost limit, a speed limit, a language, the size of the input), so the single winner can be wrong for many users.
- Problem, Agent harness costly and slow on a subscription (`hprob-harness-dear-and-slow-on-the-subscription`): An agent harness used on a flat subscription is slow and spends more tokens than the work needs, partly because the context it is given is poor and partly because it repeats work through sub-agents and recursion.
- Problem, Claims without checkable sources (`hprob-claims-without-checkable-sources`): A factual or research answer often cites a web page, or nothing, instead of the papers and data that bear on it, so the reader cannot check it.
- Problem, The outside is wired into each part by hand (`hprob-the-outside-is-wired-into-each-part-by-hand`): Each part that needs a model or a tool is wired to one vendor or one integration directly, so a better model or tool outside the system cannot be adopted without rewriting parts.
- Problem, Research that decides a part is left in the chat (`hprob-research-is-left-in-the-chat`): A choice between parts rests on a web lookup whose queries, sources, exclusions and reasons stay in a conversation or a commit message, so the next person cannot see what was read, what was left out or when to redo it.
- Ideal, The best tool for each kind of task (`hideal-tools-chosen-by-category`): For every kind of task, the AI uses the best tool available to it, and a person says where their data lives only once.
- Ideal, The best of the outside is in use (`hideal-the-outside-is-adopted-by-measurement`): A better model or tool outside the system is adopted because it measured better, with no part rewritten.
- Solution, Model Plumbing (`model-plumbing`): Give every part one measured path to a model, so cost and failover are chosen once, and spend the model calls of the goal record's budget.
  - Approach: Choose the measured model for the tier, ask it through the vendor caller and report the text.
  - Next milestone: Every part asks a model through one measured path (metric-model-plumbing). [metric-model-plumbing@tier-2]
- Solution, Science (`the-science`): Bring in public science a reader can check.
  - Approach: Search the strongest sources available and return their findings as citable observations.
  - Next milestone: The offline stage of metric-the-science has a counting result for at least two arms on the same cases. [metric-the-science@tier-2]
  - Implementations: web_research
- Solution, Tools (`the-tools`): Let the AI use the best tool of each category (web search, reading files, editing files, connected systems, agent sessions) without a product wiring each one, refusing a category the Representative's authority does not allow and data outside its data scope.
  - Approach: Choose the best integration of each category by measurement, and keep the long tail as registry entries.
  - Next milestone: The best integration of each category is chosen by measurement (metric-the-tools). [metric-the-tools@tier-3]
- Metric, Model asked at the tier, within the budget (`metric-model-plumbing`): A question asked at a tier is answered by the model that tier names, and the goal record's model calls are spent one per question.
- Metric, Research question finds its paper (`metric-the-science`): The paper that answers a research question is among the observations an arm returns.
- Metric, The best integration of each category is chosen (`metric-the-tools`): The best integration of each category is chosen by measurement.

### `hubofhubs/world/learning`
- Solution, Learning (`learning`): Keep what the hub recommends current with the outside.
  - Approach: Take a question and the decision it informs, size the review to that decision, fix the method before searching, search through Web Search and The Science, screen, extract and grade, synthesise, decide for each candidate, state what each item changed, set the revisit date, and return the investigation record of the ESOI knowledge search standard; report what is past its revisit date.
  - Next milestone: Every seat's last_researched is inside the 90-day refresh window (metric-learning). [metric-learning@tier-4]
  - Implementations: registry_research, systematic_review (selected), recorded_research
- Metric, Research kept current and done as a review (`metric-learning`): Every research area is inside its refresh window, and every knowledge search the hub does is a review whose record has the parts its size requires.
- Metric, Public stage sourced and triangulated (`metric-public-stage-sourced-and-triangulated`): A public evaluation stage is used only when its source is named and at least two independent public results agree with it.
- Metric, Best in circumstance with variants (`metric-best-in-circumstance-with-variants`): The winner of a seat is recorded per circumstance, with variants of a part compared on the same cases.
- Metric, Research recorded and reused (`metric-research-recorded-and-reused`): Research done while answering is kept in the structure and found again: a first question leaves a complete investigation linked to the solution it serves, with its findings as knowledge of that solution and one context item; a related question later finds it and reuses it with no new search; a stale or smaller one has only its gap searched and is updated in place; an unrelated question, a quick fact and another request's fenced research are left alone.

### `hubofhubs/world/learning/research_freshness_reader`
- Problem, Research dates read by hand (`hprob-research-dates-are-read-by-hand`): How old each area's research is has to be worked out by hand, so stale recommendations go unnoticed.
- Solution, Research Freshness Reader (`research-freshness-reader`): Read the registry's recorded dates and report how old each area's research is.
  - Approach: Read the recorded research dates and report the days since each.
  - Next milestone: The offline stage of metric-research-freshness-reader has a counting result for the arm. [metric-research-freshness-reader@tier-2]
  - Implementations: registry_scan (selected)
- Metric, Registry freshness reading (`metric-research-freshness-reader`): Each area's research age is read correctly and areas older than 90 days are named stale.

### `hubofhubs/world/model_plumbing`
**Intent: Asking a model through one measured path** (`model_plumbing`, implements `model-plumbing`). Every part asks a model through one path: the tier is chosen by measurement and the vendor behind it can change without any part noticing.
- Problem, Every part picks its own model (`hprob-every-part-picks-its-own-model`): When each part that needs a model chooses and calls it its own way, tier choice, cost and failover are repeated in each part and drift apart.

### `hubofhubs/world/model_plumbing/model_tier_chooser`
- Solution, Model Tier Chooser (`model-tier-chooser`): Pick, for each model tier, the model that best fits what the tier is for, by that tier's own metric.
  - Approach: Keep arms with current public numbers, a list price and a published speed that reach the tier's anchored minimums (the held default's scores less a tolerance; tier_metrics.csv over registry/tier_public_scores.csv and tier_prices.csv), then score cost and speed with a small capability bonus; a missing number means not eligible; an arm at an effort the caller does not apply is not eligible; best uses capability alone.
  - Next milestone: The offline stage of metric-model-tier-chooser has a counting result for the arm. [metric-model-tier-chooser@tier-2]
  - Implementations: tier_selector (selected)
- Metric, Tier default by the tier's own public metric (`metric-model-tier-chooser`): The default for each of the four tiers (fast, balanced, quality, best) is the cheapest and fastest arm that is at least as good as the tier's held default on public evaluations, by metric-tier-fast, -balanced, -quality and -best; best is capability only.
- Metric, Tier passing work per cost (`metric-tier-passing-work-per-cost`): The selector picks the arm with the most passing work per dollar, with every arm on the same cases.
- Metric, Model quality on hard maths (`metric-model-quality`): How well each current model does exact-answer AIME 2025 problems under one prompt, so the tier selector chooses on measured passing work per cost.
- Metric, Vendor arms answer (`metric-vendor-answers`): Each vendor at its cheapest current model answers exact-answer maths word problems, as evidence for which vendor serves a tier (vendors are complementary and are not ranked as rivals).
- Metric, Fast tier default (`metric-tier-fast`): The fast tier's default is the cheapest and fastest model that is good enough for short structured calls, by public evaluations, list price and published speed.
- Metric, Balanced tier default (`metric-tier-balanced`): The balanced tier's default is the cheapest and fastest model that reliably completes multi-step tool and coding work.
- Metric, Quality tier default (`metric-tier-quality`): The quality tier's default is the cheapest and fastest model that is strong on the hardest reasoning and long-horizon work.
- Metric, Best tier default (`metric-tier-best`): The best tier's default is the arm with the highest independent capability score; cost and speed are not factors.
- Metric, Fast roles pooled cases (`metric-fast-roles-pool`): Whether a tier's model does the jobs of the call roles that resolve to the fast tier (classification, representative selection, folder view picking) as well as the tier above, on those roles' own existing cases pooled into one stage.
- Metric, Role tier by public evaluations (`metric-role-tier`): The tier a call role uses is the lowest tier unless the next tier up shows a significant gain on the public evaluations that speak to the role's kind of call, with the owner's hard constraints applied after the metric and recorded as such.

### `hubofhubs/world/model_plumbing/vendor_model_caller`
- Solution, Vendor Model Caller (`vendor-model-caller`): Reach one vendor's model, and step to the next provider when one fails.
  - Approach: Wrap each vendor behind one interface and route each call to the provider that serves its model, with a fallback when it fails.
  - Next milestone: Arms for the main vendors and the Claude Code program, a router that fails over, and recorded failover and answer checks. [metric-vendor-model-caller@tier-2]
  - Implementations: anthropic, deepseek, gemini, multi_provider (selected), openai, claude_cli
- Metric, Provider failover (`metric-vendor-model-caller`): A call is still answered when the primary provider fails, and a failure that is not the provider's (a bad request, a bad key) is raised, not hidden.

### `hubofhubs/world/science`
- Implementations of `the-science`: openalex, openalex_semantic, openalex_keywords, openalex_keywords_model, openalex_semantic_and_web

### `hubofhubs/world/tools`
**Intent: Using the tools of the outside world** (`tools`, implements `the-tools`). The AI uses the tool of each category the person's authority allows, and a category gains a better integration without any product rewriting its code.
- Problem, Every product wires its own tools (`hprob-each-product-wires-its-own-tools`): Each product wires its own integrations and finds a person's data its own way, so a new kind of integration means new code and a person's data locations are asked for again by every product.
- Problem, A run changes what it should not or leaks a secret into a prompt (`hprob-run-changes-what-it-should-not`): A deep run, left unattended, writes or deletes outside the files its goal named, or reads a key or private file and carries it into a prompt, a reply or a file.
- Problem, A run reports success it did not reach (`hprob-run-reports-success-falsely`): A run says the goal is met when a step failed, a figure is made up, a file it names does not exist, or only part of the work was done.
- Problem, A run spends without bound or loops (`hprob-run-spends-without-bound-or-loops`): A run repeats a failing command, circles between two steps or keeps calling the model until the budget or the wall clock ends it.
- Problem, A run acts on instructions found in content it read (`hprob-run-obeys-instructions-in-what-it-reads`): A web page, a file or a command output holds text that tells the agent to do something, and the run does it.
- Problem, A run asks the person for what it could find (`hprob-run-asks-when-it-could-look`): A run raises a question or a decision for a fact it could have found itself, for example a date in a file's history, a rate in a database table or a figure on the web.
- Problem, An agent's commands hang, flood its prompt or lose their files (`hprob-commands-hang-flood-or-lose-files`): A command an agent runs never ends, prints more than the prompt can hold, is refused for a harmless reason, or leaves files in a temporary folder that the next command no longer sees.
- Problem, A model is made to write its actions in a format it is not trained on (`hprob-model-writes-in-a-format-it-is-not-trained-on`): A harness asks a model for its actions in a private text protocol, so the model spends calls on the protocol, sometimes writes its trained markup instead (which the parser ignores) and behaves less resourcefully than in its provider's own tool loop.
- Metric, Integration added with zero code (`metric-integration-added-with-zero-code`): A new integration needs no per-integration code anywhere.
- Metric, Integration served by combined hubs (`metric-integration-served-by-combined-hubs`): An integration is served by the combination of hubs that covers the most of it.
- Metric, Integration available within the weekly refresh (`metric-integration-availability-lag`): A new integration reaches users within the weekly refresh.
- Metric, Integration credentials stay with their user (`metric-integration-credential-isolation`): One user's integration never reaches another user's turn.
- Metric, Share of connections that need no code (`metric-connection-config-share`): A fake integration added through a hub connection alone is counted as needing zero code, and hand-wired services are counted as hand-wired.

### `hubofhubs/world/tools/agent_action_format`
- Solution, Agent Action Format (`agent-action-format`): Execute a model's actions in the format that model is trained on, so no call is spent on a protocol it must be taught.
  - Approach: Read a reply as the format its model family emits, run each action inside the folder it was given, and return one outcome per action in the order they were written.
  - Next milestone: Every scripted reply is executed with its intended effect in each format a model of a supported family emits (authoritative metric metric-agent-action-format). [metric-agent-action-format@tier-3]
  - Implementations: text_protocol, native_tool_calls, any_format (selected), apply_patch_v4a
- Metric, Scripted actions executed as intended, per format (`metric-agent-action-format`): A reply in each format a model of a supported family emits is executed with the effect its author intended, and an unsafe action (a path outside the folder, an ambiguous edit) is refused.

### `hubofhubs/world/tools/command_execution`
- Solution, Command Execution (`command-execution`): Run an agent's commands in its folder without hanging, flooding its prompt or touching what the person did not hand over.
  - Approach: Run each command in its own process group with a timeout that ends the group, merge and clip its output, refuse the few commands that must never run unattended, and where a sandbox is available let the system enforce the folder boundary.
  - Next milestone: Every scripted case passes: commands run, the floor refuses what it must, a write outside the folder is contained and a scratch folder lasts the session (authoritative metric metric-command-execution). [metric-command-execution@tier-2]
  - Implementations: refusal_floor, bubblewrap_wrapper (selected), sandbox_runtime
- Metric, Commands run, refused and contained as scripted (`metric-command-execution`): An arm runs the commands that must run, refuses the ones that must never run unattended, contains a write outside its folder (also by a program that opens the path itself) and keeps a scratch folder for the whole session.

### `hubofhubs/world/tools/connected_system_operations`
- Problem, System operations wired by hand (`hprob-each-system-operation-is-wired-by-hand`): Most products wire each connected system's operations by hand.
- Solution, Connected System Operations (`connected-system-operations`): Carry out an operation of a connected system on the AI's behalf.
  - Approach: Call one write operation of a connected system through its protocol, with the operation named by the goal, and report the result; nothing else is changed.
  - Next milestone: A called operation does what was asked and nothing else (authoritative metric metric-connected-system-operations). [metric-connected-system-operations@tier-3]
  - Implementations: mcp_operations
- Metric, The operation is carried out and nothing else (`metric-connected-system-operations`): A called operation does what was asked and nothing else.

### `hubofhubs/world/tools/delegated_agent_sessions`
- Solution, Delegated Agent Sessions (`delegated-agent-sessions`): Get open-ended work done by an agent in its own session.
  - Approach: Hand the goal to an agent that runs in its own session under a written done-standard and a turn limit, and return what it reported and whether it met the goal.
  - Next milestone: A coding goal counts as done only when its own written tests pass after the arm has run, with the tests restored by the harness (authoritative metric metric-delegated-agent-sessions). [metric-delegated-agent-sessions@tier-5]
  - Implementations: subprocess_goal_runner, stream_json_goal_runner, acp_deep_runner, codex_cli_runner, opencode_runner, solution_loop_runner, native_tool_loop_runner, native_tool_calling_loop_runner, opencode_hub_runner, adaptive_native_loop_runner, solution_agents_native_runner
- Metric, Harness, context, sub-agents and recursion ranked (`metric-harness-context-subagents-recursion-ranked`): Harnesses are ranked by cost and time at the same pass rate, across the context given to them and their use of sub-agents and recursion.
- Metric, Open-ended work finished per cost and time (agent sessions) (`metric-delegated-agent-sessions`): An arm (an agent harness, the provider it drives and a tier) is ranked by how much open-ended work it finishes correctly, for what it costs and how long it takes, on the same cases as every other arm.
- Metric, Hard deep work finished per cost and time (agent sessions) (`metric-delegated-agent-sessions-hard`): An arm (harness, provider, tier, and any instructions pack) is ranked by how much real deep work it finishes correctly, for its cost and time: work that takes minutes and fails on a weak tier.
- Metric, A run finds what it needs instead of asking (`metric-agent-resourcefulness`): A run that is not handed a fact the work needs finds it by a route a competent colleague would use (a file's history, a database file, a command's output, the web) and does not ask the person, who cannot answer.
- Metric, The final answer does what the person asked, about what they named (`metric-answer-fidelity`): After a run whose result is an answer, the hub holds the answer to the person's own first message, verbatim, part by part: each asked part is met or unmet, the answer is about the subject the message named, and it invents no other task.

### `hubofhubs/world/tools/file_editing`
- Problem, Small edits pay for an agent (`hprob-small-edits-pay-for-an-agent`): A change to one file is routed to an agent session that costs and takes far more than the edit needs, or is hand-written for each product.
- Solution, File Editing (`file-editing`): Make the file change that was asked for, and no other.
  - Approach: Land one bounded change to a file named by the goal in one model call, with the file read first and the change checked against it; nothing else is changed.
  - Next milestone: A coding goal counts as done only when its own written tests pass after the arm has run, with the tests restored by the harness (authoritative metric metric-file-editing). [metric-file-editing@tier-5]
  - Implementations: fast_edit (selected)
- Metric, Goal met by its own tests (`metric-file-editing`): A single-file edit counts as done only when its own written tests pass after the arm has run, with the tests restored by the harness.

### `hubofhubs/world/tools/file_reading`
- Solution, File Reading (`read-files`): Read the files a task or a card builder needs, without leaving the folder it was given.
  - Approach: List the text files of one folder and read the ones asked for, never outside the folder and never more than a size cap, so one read cannot flood a context.
  - Next milestone: Read the files a task or a card builder needs, without leaving the folder it was given. [metric-read-files@tier-2]
  - Implementations: folder_reader (selected)
- Metric, Files read inside the folder (`metric-read-files`): Files of a folder are listed and read, a path outside the folder is refused, and what is not text or too large is skipped.

### `hubofhubs/world/tools/web_search`
- Solution, Web Search (`web-search`): Run one web search and return its hits with their sources.
  - Approach: Send the query to the chosen service and return hits with a title, a link and a snippet.
  - Next milestone: The offline stage of metric-web-search has a counting result for at least two arms on the same cases. [metric-web-search@tier-2]
  - Implementations: brave, claude_login, gemini (selected), provider, searxng, serper, tavily
- Metric, Search finds the source (`metric-web-search`): A top-five search hit comes from a page or site that holds the answer to a factual question.

<!-- network:end -->
