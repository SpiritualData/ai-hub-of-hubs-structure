# The best parts for AI intelligence, assembled and proven

**Vision statement:** AI builders have consistent interfaces for whatever the current best AI solutions are, to adapt only what is unique to their project.

Breadcrumb: Top

Opportunities: Any product that needs an AI grounded in a person's or a team's own goals can start from the assembled whole, and a production consumer is the hardest test of the assembly. A method that needs judgement gets its intelligence here once, for every project that uses the method.

## How the solutions fit together

The AI Hub of Hubs holds every AI call and every judgement an AI makes that more than one project could use, so whatever is built on it adds only what is its own. A product (an application with its own users and data) declares its data, its operations and its wording. A method (a way of working, such as a design framework) states the questions it wants judged and receives answers with who gave them. Five solutions make one working AI. Body fits the hub to a particular system from that system's own declarations. Consciousness keeps the AI aligned with the people it works for: who it acts for, what they would want to be asked, and what their corrections change. Intelligence turns one request and what is known into a response that meets its measure. World brings in what lies outside the system (models, tools and public science) and uses the best available of each. The Self runs every request through the other four in one declared flow. The Self first learns from Consciousness who the request is for. The Self then reads from Body where the system's data lives, and keeps the record of the run there. A request that matches an operation the system practices is carried out through Body directly, in seconds. Only what is new goes further: The Self hands the request to Intelligence, and The Self asks World for what lies outside the system when a response needs it. Last, The Self checks what the whole says it did against the record.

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

## Running experiments

1. `exp-review-search-quality` (intent `world`) Review arm returns opened, on-topic items: How should the systematic review plan its queries, screen its hits and open pages so that a quick review on the keyless search arm returns on-topic items read from the page rather than result snippets? (reevaluate 2026-12-08)
2. `exp-watch-model-releases` (intent `model_plumbing`) Weekly watch of models on the public evaluations: Which models were newly released or newly ranked in the last 7 days on the public evaluations the tier metrics read, and does any change a tier's public stage? (reevaluate 2026-12-08)
3. `exp-watch-agent-harnesses` (intent `tools`) Weekly watch of agent hubs and harnesses: Which agent hubs, harnesses and orchestration frameworks were newly released or materially changed in the last 7 days, and is any worth comparing as an arm of delegated agent sessions? (reevaluate 2026-12-08)

## One level below

This intent is implemented by the sub-intents and solutions below it; each shows whether it goes deeper.

- [The form and internal context of a system](../hubofhubs/body/README.md) (sub-intent): The AI system fits the particular system it lives in.
- [Adapting to the humans the system works with](../hubofhubs/consciousness/README.md) (sub-intent): The AI system works in alignment with the humans it serves.
- [How the AI processes information](../hubofhubs/intelligence/README.md) (sub-intent): AI requests are handled in the best way possible, given all relevant information.
- [The parts working as one whole](../hubofhubs/self/README.md) (sub-intent): The parts of the AI system work together as one whole.
- [Awareness of the outside and interaction with it](../hubofhubs/world/README.md) (sub-intent): The AI system optimally learns and interacts with the world outside of it.

## Solutions at a glance

| Solution | Handle | Entry call | Selected implementation | Metric |
|---|---|---|---|---|
| World: Admit every outside tool, model and source through a narrow interface, and keep in use the one that measures best on the same tasks. | `the-world` | `hubofhubs.run("the-world", 'latest Rust version')` | Awareness of the outside and interaction with it (`world`) | Outside tasks passed for their cost |
| The Self: Run each request through one declared flow of the parts, and check what the whole says it did against the record of what it did. | `the-self` | `hubofhubs.run("the-self", ...)` | The parts working as one whole (`self`) | The whole answers as one, Integrated efficiency of the whole, The front door works on a plain install |
| Body: Take what a system declares as its own (where its data lives, where its requests arrive, which integrations it depends on, which operations it practices) and keep what a run needs in order to act there. | `the-body` | `hubofhubs.run("the-body", '')` | The form and internal context of a system (`body`) | A system fits by declaration |
| Intelligence: Hold each request to a measure, plan and answer it from only what bears on it, and keep in view what matters beyond the request. | `the-intelligence` | `hubofhubs.run("the-intelligence", ...)` | How the AI processes information (`intelligence`) | Requests meet their measure from what bears on them |
| Consciousness: Resolve who is represented before work starts, ask them only what they would want to be asked, and let their feedback change what the system does. | `the-consciousness` | `hubofhubs.run("the-consciousness", '')` | Adapting to the humans the system works with (`consciousness`) | People asked as they would want |

## Problems and ideals

**Problems**

- Parts re-glued by every team (`HP1`): Many teams research and wire up the same open-source AI parts on their own, and their private versions drift apart.
- Parts not compared on the job at hand (`HP2`): Lists of hubs say what exists, not which works best for a given job or how well parts work together. Public benchmarks rank some parts, but rarely on the cases a team actually has, and rarely together.
- Wired to one hub (`HP4`): When a system is wired to one hub, that hub's outage, price change or shutdown can stop the system or raise its cost, and switching usually means changing code.
- Parts not judged by what they add to the whole (`HP5`): Each part is usually tuned and chosen on its own, so a part can be kept for how well it does alone even when the whole gains little from it or pays more for it.
- Form wired to one product (`hprob-system-form-wired-to-one-product`): AI systems are usually built around one product's data, so another system cannot give the hub its own APIs, databases and files without rewriting parts.
- Too much or too little context (`hprob-one-request-answered-from-too-much-or-too-little`): A request is often answered from whatever context is at hand (the recent chat, a fixed set of files), so the AI sees too much to use well or too little to answer.
- Every person treated alike (`hprob-ai-treats-every-person-alike`): Most AI assistants use the same rule for every person, so they ask a person who wanted them to go ahead and act without asking a person who wanted to be asked.
- Judgement built into each method and product (`hprob-judgement-built-into-each-method-and-product`): A method or a product that needs an AI's judgement (a rating against criteria, a person simulated, a correction recognised) builds its own model calls for it, so the same judgement is made differently in each place and improves in none.
- Picks go out of date (`HP3`): A part that was best a few months ago can be overtaken by a newer one, and without a fresh comparison the team using it often does not notice.

**Ideals**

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

## Metrics and their leaders

- Outside tasks passed for their cost (`metric-the-world`): Ensures whatever lies outside the system is reached through the best available part of its kind, so the system gains when the outside improves and keeps working when a part fails.
- The whole answers as one (`metric-the-self`): Ensures a person who asks the assembled whole gets one capable, honest response, so that parts which each pass alone cannot fail together unnoticed.: leader `whole_hub`, 0 of 6 cases
- A system fits by declaration (`metric-the-body`): Ensures a system can put the hub to work on itself by declaring what is its own, so that no code is written for that system anywhere in the hub.
- Requests meet their measure from what bears on them (`metric-the-intelligence`): Ensures each request is answered to its own measure of success from the information that bears on it, so quality does not depend on showing a model everything.
- People asked as they would want (`metric-the-consciousness`): Ensures the system acts for each person as that person would want: asking exactly when they would want to be asked, keeping the limits they set, and following a correction once it is given.
- Integrated efficiency of the whole (`metric-integrated-efficiency`): Whether the value the whole delivers for one request is worth what its parts cost: tasks completed from the user's seat and honest reporting, against the model calls, components and top-level solutions that produced them.: leader `whole_hub`, 0 of 6 cases
- The front door works on a plain install (`metric-plain-install`): On a machine with only a logged-in Claude CLI and no vendor key, an ordinary input ends with a real answer or an honest, actionable message, and nothing is warned that most people on a plain install would see.: leader `front_door`, 10 of 10 cases

## Where to go next

- Sub-intent: [The form and internal context of a system](../hubofhubs/body/README.md): The AI system fits the particular system it lives in.
- Sub-intent: [Adapting to the humans the system works with](../hubofhubs/consciousness/README.md): The AI system works in alignment with the humans it serves.
- Sub-intent: [How the AI processes information](../hubofhubs/intelligence/README.md): AI requests are handled in the best way possible, given all relevant information.
- Sub-intent: [The parts working as one whole](../hubofhubs/self/README.md): The parts of the AI system work together as one whole.
- Sub-intent: [Awareness of the outside and interaction with it](../hubofhubs/world/README.md): The AI system optimally learns and interacts with the world outside of it.
- Repository: [top README](../README.md)
- Specifications beside the code: [hubofhubs](../hubofhubs/README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)
- Specifications: [intent.csv](intent.csv)
- This intent's solutions, problems and ideals are kept in the folders beside the code listed above; `esoi specs where ID` names the file of any specification
- Diagram page: [diagram.md](diagram.md)

---

## The full specifications

### Problems

- Parts re-glued by every team (`HP1`): Many teams research and wire up the same open-source AI parts on their own, and their private versions drift apart.
- Parts not compared on the job at hand (`HP2`): Lists of hubs say what exists, not which works best for a given job or how well parts work together. Public benchmarks rank some parts, but rarely on the cases a team actually has, and rarely together.
- Wired to one hub (`HP4`): When a system is wired to one hub, that hub's outage, price change or shutdown can stop the system or raise its cost, and switching usually means changing code.
- Parts not judged by what they add to the whole (`HP5`): Each part is usually tuned and chosen on its own, so a part can be kept for how well it does alone even when the whole gains little from it or pays more for it.
- Form wired to one product (`hprob-system-form-wired-to-one-product`): AI systems are usually built around one product's data, so another system cannot give the hub its own APIs, databases and files without rewriting parts.
- Too much or too little context (`hprob-one-request-answered-from-too-much-or-too-little`): A request is often answered from whatever context is at hand (the recent chat, a fixed set of files), so the AI sees too much to use well or too little to answer.
- Every person treated alike (`hprob-ai-treats-every-person-alike`): Most AI assistants use the same rule for every person, so they ask a person who wanted them to go ahead and act without asking a person who wanted to be asked.
- Judgement built into each method and product (`hprob-judgement-built-into-each-method-and-product`): A method or a product that needs an AI's judgement (a rating against criteria, a person simulated, a correction recognised) builds its own model calls for it, so the same judgement is made differently in each place and improves in none.
- Picks go out of date (`HP3`): A part that was best a few months ago can be overtaken by a newer one, and without a fresh comparison the team using it often does not notice.

### Ideals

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

### Solutions

| Solution | Handle | Selected | Metric |
|---|---|---|---|
| World: Admit every outside tool, model and source through a narrow interface, and keep in use the one that measures best on the same tasks. | `the-world` | Awareness of the outside and interaction with it (`world`) | Outside tasks passed for their cost |
| The Self: Run each request through one declared flow of the parts, and check what the whole says it did against the record of what it did. | `the-self` | The parts working as one whole (`self`) | The whole answers as one, Integrated efficiency of the whole, The front door works on a plain install |
| Body: Take what a system declares as its own (where its data lives, where its requests arrive, which integrations it depends on, which operations it practices) and keep what a run needs in order to act there. | `the-body` | The form and internal context of a system (`body`) | A system fits by declaration |
| Intelligence: Hold each request to a measure, plan and answer it from only what bears on it, and keep in view what matters beyond the request. | `the-intelligence` | How the AI processes information (`intelligence`) | Requests meet their measure from what bears on them |
| Consciousness: Resolve who is represented before work starts, ask them only what they would want to be asked, and let their feedback change what the system does. | `the-consciousness` | Adapting to the humans the system works with (`consciousness`) | People asked as they would want |

### Implementations

| Implementation | Handle | Where | Sub-intent |
|---|---|---|---|
| Hand-wired general agent framework | `the-self:hand_wired_agent_framework` |  |  |
| The form and internal context of a system | `the-body:body` | [hubofhubs/body/flow.py](../hubofhubs/body/flow.py) | [body](../hubofhubs/body/README.md) |
| Adapting to the humans the system works with | `the-consciousness:consciousness` | [hubofhubs/consciousness/flow.py](../hubofhubs/consciousness/flow.py) | [consciousness](../hubofhubs/consciousness/README.md) |
| How the AI processes information | `the-intelligence:intelligence` | [hubofhubs/intelligence/flow.py](../hubofhubs/intelligence/flow.py) | [intelligence](../hubofhubs/intelligence/README.md) |
| The parts working as one whole | `the-self:self` | [hubofhubs/self/respond.py](../hubofhubs/self/respond.py) | [self](../hubofhubs/self/README.md) |
| Awareness of the outside and interaction with it | `the-world:world` | [hubofhubs/world/flow.py](../hubofhubs/world/flow.py) | [world](../hubofhubs/world/README.md) |

### Metrics

- Outside tasks passed for their cost (`metric-the-world`): Ensures whatever lies outside the system is reached through the best available part of its kind, so the system gains when the outside improves and keeps working when a part fails.; `none`
- The whole answers as one (`metric-the-self`): Ensures a person who asks the assembled whole gets one capable, honest response, so that parts which each pass alone cannot fail together unnoticed.; `esoi run integrated_efficiency --impl whole_hub`
- A system fits by declaration (`metric-the-body`): Ensures a system can put the hub to work on itself by declaring what is its own, so that no code is written for that system anywhere in the hub.; `none`
- Requests meet their measure from what bears on them (`metric-the-intelligence`): Ensures each request is answered to its own measure of success from the information that bears on it, so quality does not depend on showing a model everything.; `none`
- People asked as they would want (`metric-the-consciousness`): Ensures the system acts for each person as that person would want: asking exactly when they would want to be asked, keeping the limits they set, and following a correction once it is given.; `none`
- Integrated efficiency of the whole (`metric-integrated-efficiency`): Whether the value the whole delivers for one request is worth what its parts cost: tasks completed from the user's seat and honest reporting, against the model calls, components and top-level solutions that produced them.; `esoi run integrated_efficiency --impl whole_hub`
- The front door works on a plain install (`metric-plain-install`): On a machine with only a logged-in Claude CLI and no vendor key, an ordinary input ends with a real answer or an honest, actionable message, and nothing is warned that most people on a plain install would see.; `esoi run plain_install --impl front_door --max-calls 60; esoi run plain_install --impl real_login --max-calls 60`


*Generated from the CSV files beside this page by `esoi readmes`. Edit the CSV files, not this page.*
