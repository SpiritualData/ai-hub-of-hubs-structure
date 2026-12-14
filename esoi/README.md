# The best parts for AI intelligence, assembled and proven

**Vision statement:** AI builders have consistent interfaces for whatever the current best AI solutions are, to adapt only what is unique to their project.

Breadcrumb: Top

Opportunities: Any product that needs an AI grounded in a person or team's own goals can start from the assembled whole instead of researching and gluing parts again; a production consumer is the hardest test of the assembly.

## How the solutions fit together

The AI Hub of Hubs gives anyone a working AI assembled from measured open-source parts, and The Self is the whole that keeps its five kinds of part working as one. To respond to a request, The Self asks Consciousness for the person's authority and preferences, asks Body where the system's data lives, and passes the request to Intelligence, which draws tools, models and outside knowledge from World. The Self then keeps the run record in Body, has Integrity audit it, and asks Consciousness to learn from the person's feedback. When asked for its health, The Self reports on itself, and for the research it asks World how current it is.

## Diagram

An arrow runs from the solution that provides to the solution that builds on it; its label is what the provider outputs.

```mermaid
flowchart LR
    s0["World<br/><i>the-world</i>"]
    s1["The Self<br/><i>the-self</i>"]
    s2["Body<br/><i>the-body</i>"]
    s3["Intelligence<br/><i>the-intelligence</i>"]
    s4["Consciousness<br/><i>the-consciousness</i>"]
    s0 -->|"Material from outside the system, with its sources, and the result of using an outside tool"| s1
    s2 -->|"What a particular system declares about its own data and integrations"| s1
    s3 -->|"A response to one request, with the step of every part that took part"| s1
    s4 -->|"The person's Representative, and what the system learned from that person"| s1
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
| World: Admit tools and data sources through narrow interfaces and compare each candidate on the same tasks. | `the-world` | `hubofhubs.run("the-world", 'latest Rust version')` | Awareness of the outside and interaction with it (`world`) | Task pass rate and cost per passing task |
| The Self: Compose Integrity, Role Understanding and the Assembler, and call the other four containers in the order the flow says: Consciousness represents the person, Body declares where the data lives, Intelligence processes the request, Body keeps the run record and Integrity audits it. | `the-self` | `hubofhubs.run("the-self", ...)` | The parts working as one whole (`self`) | The assembled whole answers a real request, Integrated efficiency of the whole, The front door works on a plain install |
| Body: Compose Internal Context, Intake Sources and Hands, and let a system declare what is its own: where its data lives, where its requests come from and which integrations it already depends on. | `the-body` | `hubofhubs.run("the-body", '')` | The form and internal context of a system (`body`) | A system applies the hub to itself |
| Intelligence: Compose Mind, Higher Mind, Subconscious and Critical Thinking in the order the flow says, with Nervous System and Judgment Calls before a risky piece and Proactivity starting standing work. | `the-intelligence` | `hubofhubs.run("the-intelligence", ...)` | How the AI processes information (`intelligence`) | A request is answered from what bears on it |
| Consciousness: Compose Representatives, Request Intake, Prioritization, Judgment Calls and Feedback Learning, on one signal contract with the Nervous System. | `the-consciousness` | `hubofhubs.run("the-consciousness", '')` | Adapting to the humans the system works with (`consciousness`) | A representative asks when the person would want to be asked |

## Problems and ideals

**Problems**

- Parts re-glued by every team (`HP1`): Many teams research and wire up the same open-source AI parts on their own, and their private versions drift apart.
- Parts not compared on the job at hand (`HP2`): Lists of hubs say what exists, not which works best for a given job or how well parts work together. Public benchmarks rank some parts, but rarely on the cases a team actually has, and rarely together.
- Wired to one hub (`HP4`): When a system is wired to one hub, that hub's outage, price change or shutdown can stop the system or raise its cost, and switching usually means changing code.
- Parts not judged by what they add to the whole (`HP5`): Each part is usually tuned and chosen on its own, so a part can be kept for how well it does alone even when the whole gains little from it or pays more for it.
- Form wired to one product (`hprob-system-form-wired-to-one-product`): AI systems are usually built around one product's data, so another system cannot give the hub its own APIs, databases and files without rewriting parts.
- Too much or too little context (`hprob-one-request-answered-from-too-much-or-too-little`): A request is often answered from whatever context is at hand (the recent chat, a fixed set of files), so the AI sees too much to use well or too little to answer.
- Every person treated alike (`hprob-ai-treats-every-person-alike`): Most AI assistants use the same rule for every person, so they ask a person who wanted them to go ahead and act without asking a person who wanted to be asked.

**Ideals**

- The best option for each case is in use (`HI1`): The implementations selected for solutions always reflect the best alternative available across all known resources and methods.
- One-step assembly (`HI2`): Anyone gets a working system from the best parts without writing glue code.
- Always current (`HI3`): What the hub recommends reflects the best parts available now.
- Swappable parts (`HI4`): When a better part appears or a part fails, the system keeps working with the better or the working one, and no caller changes.
- Every part earns its place in the whole (`HI5`): The assembled whole does real work well for its users, and every part in it adds more to the whole than it costs.
- Generic and thin (`HI6`): Any team can use the hub as it is, and can change any default without forking it.

## Metrics and their leaders

- Task pass rate and cost per passing task (`metric-the-world`): Task pass rate and cost per passing task, per hub.
- The assembled whole answers a real request (`metric-the-self`): The whole answers a real request as one capable assistant.: leader `whole_hub`, 0 of 6 cases
- A system applies the hub to itself (`metric-the-body`): A system declares its own sources and acts through the hub without code written for each part.
- A request is answered from what bears on it (`metric-the-intelligence`): One request is answered from the information that bears on it and no more.
- A representative asks when the person would want to be asked (`metric-the-consciousness`): A representative asks a person when that person would want to be asked and acts as the person wants.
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

### Ideals

- The best option for each case is in use (`HI1`): The implementations selected for solutions always reflect the best alternative available across all known resources and methods.
- One-step assembly (`HI2`): Anyone gets a working system from the best parts without writing glue code.
- Always current (`HI3`): What the hub recommends reflects the best parts available now.
- Swappable parts (`HI4`): When a better part appears or a part fails, the system keeps working with the better or the working one, and no caller changes.
- Every part earns its place in the whole (`HI5`): The assembled whole does real work well for its users, and every part in it adds more to the whole than it costs.
- Generic and thin (`HI6`): Any team can use the hub as it is, and can change any default without forking it.

### Solutions

| Solution | Handle | Selected | Metric |
|---|---|---|---|
| World: Admit tools and data sources through narrow interfaces and compare each candidate on the same tasks. | `the-world` | Awareness of the outside and interaction with it (`world`) | Task pass rate and cost per passing task |
| The Self: Compose Integrity, Role Understanding and the Assembler, and call the other four containers in the order the flow says: Consciousness represents the person, Body declares where the data lives, Intelligence processes the request, Body keeps the run record and Integrity audits it. | `the-self` | The parts working as one whole (`self`) | The assembled whole answers a real request, Integrated efficiency of the whole, The front door works on a plain install |
| Body: Compose Internal Context, Intake Sources and Hands, and let a system declare what is its own: where its data lives, where its requests come from and which integrations it already depends on. | `the-body` | The form and internal context of a system (`body`) | A system applies the hub to itself |
| Intelligence: Compose Mind, Higher Mind, Subconscious and Critical Thinking in the order the flow says, with Nervous System and Judgment Calls before a risky piece and Proactivity starting standing work. | `the-intelligence` | How the AI processes information (`intelligence`) | A request is answered from what bears on it |
| Consciousness: Compose Representatives, Request Intake, Prioritization, Judgment Calls and Feedback Learning, on one signal contract with the Nervous System. | `the-consciousness` | Adapting to the humans the system works with (`consciousness`) | A representative asks when the person would want to be asked |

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

- Task pass rate and cost per passing task (`metric-the-world`): Task pass rate and cost per passing task, per hub.; `none`
- The assembled whole answers a real request (`metric-the-self`): The whole answers a real request as one capable assistant.; `esoi run integrated_efficiency --impl whole_hub`
- A system applies the hub to itself (`metric-the-body`): A system declares its own sources and acts through the hub without code written for each part.; `none`
- A request is answered from what bears on it (`metric-the-intelligence`): One request is answered from the information that bears on it and no more.; `none`
- A representative asks when the person would want to be asked (`metric-the-consciousness`): A representative asks a person when that person would want to be asked and acts as the person wants.; `none`
- Integrated efficiency of the whole (`metric-integrated-efficiency`): Whether the value the whole delivers for one request is worth what its parts cost: tasks completed from the user's seat and honest reporting, against the model calls, components and top-level solutions that produced them.; `esoi run integrated_efficiency --impl whole_hub`
- The front door works on a plain install (`metric-plain-install`): On a machine with only a logged-in Claude CLI and no vendor key, an ordinary input ends with a real answer or an honest, actionable message, and nothing is warned that most people on a plain install would see.; `esoi run plain_install --impl front_door --max-calls 60; esoi run plain_install --impl real_login --max-calls 60`


*Generated from the CSV files beside this page by `esoi readmes`. Edit the CSV files, not this page.*
