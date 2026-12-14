# The hub map

The hub is organised as a being: a Self that holds it together, a Body, an Intelligence, the World it perceives and acts in, and a
Consciousness of the people it serves. The Mind is one part of Intelligence, not the whole. The grouping is for people; the interfaces do not depend on it, and a call such as
`hubofhubs.run("card-store", "rust")` never mentions it.

The picture is one request. The Mind is a stream of consciousness focused on the goal of that request: what the planning and responding
AI can see for it, and how it outputs plans, requests and communications. The Subconscious finds and prepares information for the Mind,
the Body holds the system's own internal context, and the World is everything outside the system.

## Five containers

Each container is named for the kind of change that moves its metrics, and each is a solution whose implementation composes its parts. Every
solution states its role: what it is responsible for, what it is not, and which sibling owns that.

- **The Self** keeps the parts working as one whole. Integrity keeps the hub generic, with claims that match evidence and specifications that match code,
  and audits what the system says about itself and what it did against the run record. Role Understanding says what each part is for. The
  Assembler builds the whole from configuration in one call. Its metric is Integrated Efficiency: is the system's total value justified by the
  cost of its components, found by taking out LLM calls, components and top-level solutions one at a time. It weighs completion, honest reporting
  and cost; keeping consent is not its job but Consciousness's.
- **Body** is the AI system's form and internal context, and its metrics change with the system's data model or code. Every Body solution is
  specified to expect adaptation to a particular system. Internal Context declares where the system's data lives and which World tool reads it:
  local files in a folder the system names, read through File Reading by default, or the system's own tool. The Subconscious reads the system's
  context only through Internal Context, which holds the Card Store and keeps each run's record in a run store apart from the cards. Intake
  Sources declares where requests come from. Hands makes sure the system's enduring integrations, such as an enterprise system's own AI tool
  registry, LLM platform and guardrails, are accessible to the AI and used by it. The models and guardrails themselves come from World.
- **Intelligence** is how information is processed, and its metrics change with machine learning task accuracy. Four of its solutions have parts
  of their own. The Mind takes context in through Context Intake (what the Subconscious prepared, what the World brought and the instructions
  that apply to the request, chosen within a token budget), breaks the request into pieces with the Planner, hands each piece to the right worker
  through Delegation only when that is necessary (carrying the Representative's authority and a sub-goal done-standard), and outputs plans,
  requests and communications through the Response Writer. Higher Mind keeps the long view across requests: Long-Term Memory, Objectives and
  Guidance. The Subconscious finds and prepares information for the Mind: Cards From Files builds cards, the Context Retriever picks what bears on
  the request and Intuition offers what comes to mind unasked. Critical Thinking turns a request into a metric with a target through Metric
  Translation, applies ESOI through ESOI Application, and checks the result with Goal Completion and Response Quality, which are separate
  solutions. The Nervous System raises its top risk signals, most important first, each with a severity and a reason, and Proactivity says what is due without being asked.
- **World** is awareness of the outside and interaction with it, and its metrics change with outside systems. Science returns observations a
  reader can cite. Tools groups what the AI can use by category, and every implementation of a category does the same job: Web Search, File
  Reading, File Editing, Connected System Operations and Delegated Agent Sessions. Model Plumbing is the one way every part asks a model (the Model
  Tier Chooser picks the model, the Vendor Model Caller reaches the vendor), and Learning reports which of the hub's research is out of date.
- **Consciousness** is the humans who interact with the system, and its metrics change with alignment to humans or policies. Representatives are
  AI personas that carry a person's authority and data scope. Request Intake takes in what people ask, from the sources Body declares. Judgment
  Calls decides, for each person, whether to ask, proceed or decline, and the decision may go to a human, another agent or a delegate. It also
  holds the consent the person has set: a step that needs the person never proceeds without a decision. Feedback Learning applies a person's
  feedback to specs and metrics. Prioritization translates the priorities a person states or implies into ESOI. Their metrics are separate and
  their implementation may be shared.

## The flow

The Self responds to one request in this order. Consciousness gives the Representative. Body says where the system's data lives. Intelligence
reads the long view, translates the request into a target, has the Subconscious prepare from what Internal Context returns, and runs the Mind
with the Nervous System signal and Judgment Calls before a risky piece. Then Critical Thinking checks the goal and judges the response against a
quality profile; an unmet goal returns to the Planner within the request's budget, and when the budget or the authority runs out it goes to
Judgment Calls. Body keeps the run record and Integrity audits it, and Feedback Learning applies feedback when there is some. The flow is code
(`respond` in The Self and the `flow.py` of each container), every step calls the entry point of its solution, and a step whose solution has no
arm yet is reported as pending with the reason and not faked.

Response Quality judges against a profile: a named set of criteria with weights and targets, resolved for each request from the Representative,
Guidance and Prioritization, with a researched default profile as the fallback.

## Every name is an analogy with a check

The whole is an analogy too. A being, not a mind, because the Mind is only the part of Intelligence that plans and responds;
the Self, Body, World and Consciousness are not inside it. Two containers depart from a living being on purpose:

| What a living being has | What this container is | Same or different, and why |
|---|---|---|
| A self that keeps it one whole | The Self: integrity, roles, assembly | Same |
| A body, its own form | Body: the system's own data, request sources and integrations | Same |
| Intelligence that understands, plans and checks | Intelligence: Mind, Higher Mind, Subconscious, Critical Thinking, Nervous System, Proactivity | Same |
| A world it perceives and acts in, outside itself | World: models, tools, science, learning | Same: World is the hub's awareness of the outside and its reach into it, not part of its body |
| Consciousness, its own awareness | Consciousness: the people the AI works for and acts as | Different. An AI that acts for people takes its authority, priorities and consent from them, so the awareness that steers it is theirs |

The names of the parts (Mind, Subconscious, Higher Mind, Nervous System and the rest) are analogies on purpose. Each is a check that the part does its job and a way for everyone to know what to expect of it. Where a part does not do what its analogy does, the reason is written down. The Nervous System has the first such table: [the Nervous System and its analogy](the-nervous-system-and-its-analogy.md). The other parts follow the same form.

## Two contracts between containers

The Nervous System and Judgment Calls share one report contract. For each piece of work the Mind asks the Nervous System for a risk report (the person's risk weights, which their Representative holds, order it
most important for that person first, each signal with a risk class, a severity and a reason) and hands the whole report to Judgment Calls, which works down it for the person: ask, proceed or decline. Feedback
adjusts the two separately: a risk weight (how bad a kind of risk is for them) changes the order, and a threshold (how much they accept unasked) changes the decision, so the two never drift apart.

The Mind has one intake with three sources. What the Subconscious prepares from the system's internal context, what World brings in through
Science and Tools, and the instructions that apply to the request reach the Mind the same way, through Context Intake.

```mermaid
flowchart TB
  SELF["The Self"]
  BODY["Body"]
  WORLD["World"]
  CON["Consciousness"]
  subgraph INT["Intelligence"]
    MIND["Mind"]
    HIGHER["Higher Mind"]
    SUB["Subconscious"]
    CRIT["Critical Thinking"]
    NERV["Nervous System"]
    PRO["Proactivity"]
  end
  SELF --> BODY & INT & WORLD & CON
  CON -- "authority, priorities, quality profile" --> MIND
  BODY -- "the system's data and integrations" --> SUB
  WORLD -- "outside knowledge, tools and models" --> MIND
  SUB -- "prepared context" --> MIND
  HIGHER -- "long view, objectives, guidance" --> MIND
  PRO -- "what is due, with the cost of waiting" --> CON
  CRIT -- "what success means, and whether it was reached" --> MIND
  NERV -- "risk report for each piece of work" --> MIND
  MIND -- "the whole report, to decide for the person" --> CON
```

## The parts

The table below is generated from the specifications. Names lead, each part says what it is inside, and the id is the handle a call uses.

<!-- seats:start -->
| Part | Inside | Areas | Built on now | Candidates researched | Oldest research | Call with |
|---|---|---|---|---|---|---|
| The Self | the hub | 0 | 0 | 0 | none | `the-self` |
| Integrity | The Self | 3 | 2 | 12 | 2026-10-30 | `system-integrity` |
| Role Understanding | The Self | 0 | 0 | 0 | none | `role-understanding` |
| Assembler | The Self | 3 | 1 | 6 | 2026-10-30 | `assembler` |
| Body | the hub | 0 | 0 | 0 | none | `the-body` |
| Internal Context | Body | 0 | 0 | 0 | none | `internal-context` |
| Card Store | Internal Context | 0 | 0 | 0 | none | `card-store` |
| Intake Sources | Body | 0 | 0 | 0 | none | `intake-sources` |
| Hands | Body | 0 | 0 | 0 | none | `hands` |
| Muscle Memory | Body | 0 | 0 | 0 | none | `muscle-memory` |
| Intelligence | the hub | 0 | 0 | 0 | none | `the-intelligence` |
| Mind | Intelligence | 7 | 1 | 58 | 2026-10-30 | `the-mind` |
| Context Intake | Mind | 0 | 0 | 0 | none | `context-intake` |
| Planner | Mind | 0 | 0 | 0 | none | `planner` |
| Delegation | Mind | 1 | 0 | 11 | 2026-10-30 | `delegation` |
| Response Writer | Mind | 0 | 0 | 0 | none | `response-writer` |
| Route a Request | Mind | 0 | 0 | 0 | none | `route-a-request` |
| Resolve a Reference | Mind | 0 | 0 | 0 | none | `resolve-a-reference` |
| Higher Mind | Intelligence | 0 | 0 | 0 | none | `higher-mind` |
| Long-Term Memory | Higher Mind | 0 | 0 | 0 | none | `long-term-memory` |
| Objectives | Higher Mind | 0 | 0 | 0 | none | `live-objectives` |
| Guidance | Higher Mind | 0 | 0 | 0 | none | `guidance` |
| Subconscious | Intelligence | 11 | 8 | 79 | 2026-10-30 | `the-subconscious` |
| Intuition | Subconscious | 0 | 0 | 0 | none | `intuition` |
| Cards From Files | Local File Context | 0 | 0 | 0 | none | `cards-from-files` |
| Context Retriever | Subconscious | 0 | 0 | 0 | none | `context-retriever` |
| Relevant Solutions | Subconscious | 0 | 0 | 0 | none | `relevant-solutions` |
| Local File Context | Subconscious | 0 | 0 | 0 | none | `local-file-context` |
| Folder View | Local File Context | 0 | 0 | 0 | none | `folder-view` |
| Focus Context | Subconscious | 0 | 0 | 0 | none | `focus-context` |
| Neural Pathways | Subconscious | 1 | 1 | 2 | 2026-12-08 | `neural-pathways` |
| Critical Thinking | Intelligence | 0 | 0 | 0 | none | `critical-thinking` |
| ESOI Application | Critical Thinking | 0 | 0 | 0 | none | `esoi-application` |
| Metric Translation | Critical Thinking | 0 | 0 | 0 | none | `metric-translation` |
| Goal Completion | Critical Thinking | 0 | 0 | 0 | none | `goal-completion` |
| Response Quality | Critical Thinking | 5 | 5 | 32 | 2026-10-30 | `response-quality` |
| Decision Check | Critical Thinking | 0 | 0 | 0 | none | `decision-check` |
| Metric Upkeep | Critical Thinking | 0 | 0 | 0 | none | `metric-upkeep` |
| Solution Passes | Critical Thinking | 0 | 0 | 0 | none | `solution-passes` |
| Structure in conversation | Critical Thinking | 0 | 0 | 0 | none | `structure-in-conversation` |
| Nervous System | Intelligence | 4 | 4 | 26 | 2026-10-30 | `nervous-system` |
| Structure Watch | Nervous System | 0 | 0 | 0 | none | `structure-watch` |
| Proactivity | Intelligence | 0 | 0 | 0 | none | `proactivity` |
| World | the hub | 7 | 1 | 38 | 2026-10-30 | `the-world` |
| Science | World | 10 | 2 | 74 | 2026-10-30 | `the-science` |
| Tools | World | 0 | 0 | 0 | none | `the-tools` |
| Web Search | Tools | 0 | 0 | 0 | none | `web-search` |
| File Reading | Tools | 0 | 0 | 0 | none | `read-files` |
| File Editing | Tools | 2 | 2 | 10 | 2026-10-30 | `file-editing` |
| Connected System Operations | Tools | 10 | 2 | 62 | 2026-10-30 | `connected-system-operations` |
| Delegated Agent Sessions | Tools | 7 | 1 | 64 | 2026-10-30 | `delegated-agent-sessions` |
| Command Execution | Tools | 1 | 0 | 7 | 2026-10-30 | `command-execution` |
| Agent Action Format | Tools | 1 | 1 | 6 | 2026-11-10 | `agent-action-format` |
| Model Plumbing | World | 0 | 0 | 0 | none | `model-plumbing` |
| Model Tier Chooser | Model Plumbing | 0 | 0 | 0 | none | `model-tier-chooser` |
| Vendor Model Caller | Model Plumbing | 0 | 0 | 0 | none | `vendor-model-caller` |
| Learning | World | 3 | 2 | 17 | 2026-10-30 | `learning` |
| Research Freshness Reader | Learning | 0 | 0 | 0 | none | `research-freshness-reader` |
| Consciousness | the hub | 0 | 0 | 0 | none | `the-consciousness` |
| Representatives | Consciousness | 0 | 0 | 0 | none | `representatives` |
| Simulated People | Consciousness | 0 | 0 | 0 | none | `simulated-people` |
| Judgment Calls | Consciousness | 1 | 1 | 4 | 2026-10-30 | `judgment-calls` |
| Feedback Learning | Consciousness | 0 | 0 | 0 | none | `feedback-learning` |
| Prioritization | Consciousness | 0 | 0 | 0 | none | `prioritization` |
| Request Intake | Consciousness | 0 | 0 | 0 | none | `request-intake` |
| AI Session Experience | Consciousness | 0 | 0 | 0 | none | `ai-session-experience` |
| Terminal Experience | AI Session Experience | 2 | 2 | 24 | 2026-11-11 | `terminal-session` |
| Frontend Interface | AI Session Experience | 0 | 0 | 0 | none | `frontend-interface` |
| Structure In View | AI Session Experience | 0 | 0 | 0 | none | `structure-in-view` |

79 areas and 532 researched candidates in all; every area is listed in [../reference/registry.md](../reference/registry.md).
<!-- seats:end -->
