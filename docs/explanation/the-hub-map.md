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
| Run the parts as one whole | the hub | 0 | 0 | 0 | none | `the-self` |
| Verify system integrity | Run the parts as one whole | 3 | 2 | 12 | 2026-10-30 | `system-integrity` |
| Define each part's role | Run the parts as one whole | 0 | 0 | 0 | none | `role-understanding` |
| Assemble the whole hub | Run the parts as one whole | 3 | 1 | 6 | 2026-10-30 | `assembler` |
| Fit the hub to a system | the hub | 0 | 0 | 0 | none | `the-body` |
| Give the AI a system's internal context | Fit the hub to a system | 0 | 0 | 0 | none | `internal-context` |
| Store and find cards | Give the AI a system's internal context | 0 | 0 | 0 | none | `card-store` |
| Declare and read request sources | Fit the hub to a system | 0 | 0 | 0 | none | `intake-sources` |
| Make integrations accessible to the AI | Fit the hub to a system | 0 | 0 | 0 | none | `hands` |
| Answer requests with practiced operations | Fit the hub to a system | 0 | 0 | 0 | none | `muscle-memory` |
| Turn a request into a response | the hub | 0 | 0 | 0 | none | `the-intelligence` |
| Plan and respond to a request | Turn a request into a response | 7 | 1 | 58 | 2026-10-30 | `the-mind` |
| Merge context into one view | Plan and respond to a request | 0 | 0 | 0 | none | `context-intake` |
| Plan a request into pieces | Plan and respond to a request | 0 | 0 | 0 | none | `planner` |
| Delegate work with its authority | Plan and respond to a request | 1 | 0 | 11 | 2026-10-30 | `delegation` |
| Write the response | Plan and respond to a request | 0 | 0 | 0 | none | `response-writer` |
| Route a request | Plan and respond to a request | 0 | 0 | 0 | none | `route-a-request` |
| Resolve a reference | Plan and respond to a request | 0 | 0 | 0 | none | `resolve-a-reference` |
| Keep working toward what matters beyond the request | Turn a request into a response | 0 | 0 | 0 | none | `higher-mind` |
| Remember across requests | Keep working toward what matters beyond the request | 0 | 0 | 0 | none | `long-term-memory` |
| Track live objectives | Keep working toward what matters beyond the request | 0 | 0 | 0 | none | `live-objectives` |
| Guide toward longer-term outcomes | Keep working toward what matters beyond the request | 0 | 0 | 0 | none | `guidance` |
| Prepare information for the Mind | Turn a request into a response | 11 | 8 | 79 | 2026-10-30 | `the-subconscious` |
| Surface useful information unasked | Prepare information for the Mind | 0 | 0 | 0 | none | `intuition` |
| Propose cards from files | Provide local file context | 0 | 0 | 0 | none | `cards-from-files` |
| Retrieve context within a token budget | Prepare information for the Mind | 0 | 0 | 0 | none | `context-retriever` |
| Find relevant solutions | Prepare information for the Mind | 0 | 0 | 0 | none | `relevant-solutions` |
| Provide local file context | Prepare information for the Mind | 0 | 0 | 0 | none | `local-file-context` |
| Choose folder files to show first | Provide local file context | 0 | 0 | 0 | none | `folder-view` |
| Start from the person's focus | Prepare information for the Mind | 0 | 0 | 0 | none | `focus-context` |
| Offer steps that similar requests needed | Prepare information for the Mind | 1 | 1 | 2 | 2026-12-08 | `neural-pathways` |
| Think critically about a request | Turn a request into a response | 0 | 0 | 0 | none | `critical-thinking` |
| Apply changes to ESOI specifications | Think critically about a request | 0 | 0 | 0 | none | `esoi-application` |
| Translate success into metrics | Think critically about a request | 0 | 0 | 0 | none | `metric-translation` |
| Check goal completion | Think critically about a request | 0 | 0 | 0 | none | `goal-completion` |
| Judge response quality | Think critically about a request | 5 | 5 | 32 | 2026-10-30 | `response-quality` |
| Check a decision with independent views | Think critically about a request | 0 | 0 | 0 | none | `decision-check` |
| Keep milestones measurable | Think critically about a request | 0 | 0 | 0 | none | `metric-upkeep` |
| Pass requests through every relevant solution | Think critically about a request | 0 | 0 | 0 | none | `solution-passes` |
| Ground conversations in structure | Think critically about a request | 0 | 0 | 0 | none | `structure-in-conversation` |
| Signal risks before risky steps | Turn a request into a response | 4 | 4 | 26 | 2026-10-30 | `nervous-system` |
| Watch the structure | Signal risks before risky steps | 0 | 0 | 0 | none | `structure-watch` |
| Start standing work when due | Turn a request into a response | 0 | 0 | 0 | none | `proactivity` |
| Bring in the outside world | the hub | 7 | 1 | 38 | 2026-10-30 | `the-world` |
| Bring in public science | Bring in the outside world | 10 | 2 | 74 | 2026-10-30 | `the-science` |
| Use the best tool of each category | Bring in the outside world | 0 | 0 | 0 | none | `the-tools` |
| Search the web | Use the best tool of each category | 0 | 0 | 0 | none | `web-search` |
| Read files within a folder | Use the best tool of each category | 0 | 0 | 0 | none | `read-files` |
| Edit files as asked | Use the best tool of each category | 2 | 2 | 10 | 2026-10-30 | `file-editing` |
| Operate connected systems | Use the best tool of each category | 10 | 2 | 62 | 2026-10-30 | `connected-system-operations` |
| Delegate work to agent sessions | Use the best tool of each category | 7 | 1 | 64 | 2026-10-30 | `delegated-agent-sessions` |
| Run commands safely | Use the best tool of each category | 1 | 0 | 7 | 2026-10-30 | `command-execution` |
| Execute actions in the model's format | Use the best tool of each category | 1 | 1 | 6 | 2026-11-10 | `agent-action-format` |
| Send model calls through one path | Bring in the outside world | 0 | 0 | 0 | none | `model-plumbing` |
| Choose a model for each tier | Send model calls through one path | 0 | 0 | 0 | none | `model-tier-chooser` |
| Call a vendor's model | Send model calls through one path | 0 | 0 | 0 | none | `vendor-model-caller` |
| Keep recommendations current | Bring in the outside world | 3 | 2 | 17 | 2026-10-30 | `learning` |
| Report research freshness | Keep recommendations current | 0 | 0 | 0 | none | `research-freshness-reader` |
| Align with the people served | the hub | 0 | 0 | 0 | none | `the-consciousness` |
| Act as a representative | Align with the people served | 0 | 0 | 0 | none | `representatives` |
| Simulate people for measurement | Align with the people served | 0 | 0 | 0 | none | `simulated-people` |
| Decide when to ask a person | Align with the people served | 1 | 1 | 4 | 2026-10-30 | `judgment-calls` |
| Learn from feedback | Align with the people served | 0 | 0 | 0 | none | `feedback-learning` |
| Prioritize what competes for attention | Align with the people served | 0 | 0 | 0 | none | `prioritization` |
| Take in requests once | Align with the people served | 0 | 0 | 0 | none | `request-intake` |
| Work with the AI during a session | Align with the people served | 0 | 0 | 0 | none | `ai-session-experience` |
| Run an AI session in a terminal | Work with the AI during a session | 2 | 2 | 24 | 2026-11-11 | `terminal-session` |
| Connect a frontend to an AI session | Work with the AI during a session | 0 | 0 | 0 | none | `frontend-interface` |
| Show which solutions the AI works on | Work with the AI during a session | 0 | 0 | 0 | none | `structure-in-view` |

79 areas and 532 researched candidates in all; every area is listed in [../reference/registry.md](../reference/registry.md).
<!-- seats:end -->
