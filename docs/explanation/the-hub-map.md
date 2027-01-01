# The hub map

The hub is organised as a being: a Self that holds it together, a Body, an Intelligence, the World it perceives and acts in, and a
Consciousness of the people it serves. The Mind is one part of Intelligence, not the whole. The grouping is for people; the interfaces do not depend on it, and a call such as
`hubofhubs.run("store-and-find-cards", "rust")` never mentions it.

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
- **Consciousness** is the awareness of the humans who interact with the system, and the place where the system meets it. Its metrics change with alignment to humans or policies. Representatives are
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
the Self, Body, World and Consciousness are not inside it. Solution names carry purpose, not the analogy: each container's solution is a verb phrase (Run the parts as one whole, Fit the hub to a system, and so on), and the analogy is the noun name of the sub-intent that implements it, so the table checks each implementation against what it is named after. Two containers depart from a living being on purpose:

| What a living being has | The implementation (the solution it carries out) | Same or different, and why |
|---|---|---|
| A self that keeps it one whole | The Self (Run the parts as one whole): integrity, roles, assembly | Same |
| A body, its own form | The Body (Fit the hub to a system): the system's own data, request sources and integrations | Same |
| Intelligence that understands, plans and checks | Intelligence (Turn a request into a response): Mind, Higher Mind, Subconscious, Critical Thinking, Nervous System, Proactivity | Same |
| A world it perceives and acts in, outside itself | The World (Bring in the outside world): models, tools, science, learning | Same: World is the hub's awareness of the outside and its reach into it, not part of its body |
| Consciousness, its own awareness | Consciousness (Align with the people served): the people the AI works for and acts as | Different. An AI that acts for people takes its authority, priorities and consent from them, so the awareness that steers it is theirs |

The names of the parts (Mind, Subconscious, Higher Mind, Nervous System and the rest) are analogies on purpose, carried by the implementations, never by the solutions' names or ids. Each is a check that the part does its job and a way for everyone to know what to expect of it. Where a part does not do what its analogy does, the reason is written down. The Nervous System has the first such table: [the Nervous System and its analogy](the-nervous-system-and-its-analogy.md); [Muscle Memory](muscle-memory-and-its-analogy.md) and [Neural Pathways](neural-pathways-and-its-analogy.md) follow the same form.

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
| Run the parts as one whole | the hub | 0 | 0 | 0 | none | `run-the-parts-as-one-whole` |
| Verify system integrity | Run the parts as one whole | 3 | 2 | 12 | 2026-10-30 | `verify-system-integrity` |
| Define each part's role | Run the parts as one whole | 0 | 0 | 0 | none | `define-each-parts-role` |
| Assemble the whole hub | Run the parts as one whole | 3 | 1 | 6 | 2026-10-30 | `assemble-the-whole-hub` |
| Fit the hub to a system | the hub | 0 | 0 | 0 | none | `fit-the-hub-to-a-system` |
| Give the AI a system's internal context | Fit the hub to a system | 0 | 0 | 0 | none | `give-the-ai-a-systems-internal-context` |
| Store and find cards | Give the AI a system's internal context | 0 | 0 | 0 | none | `store-and-find-cards` |
| Declare and read request sources | Fit the hub to a system | 0 | 0 | 0 | none | `declare-and-read-request-sources` |
| Make integrations accessible to the AI | Fit the hub to a system | 0 | 0 | 0 | none | `make-integrations-accessible-to-the-ai` |
| Answer requests with practiced operations | Fit the hub to a system | 0 | 0 | 0 | none | `answer-requests-with-practiced-operations` |
| Turn a request into a response | the hub | 0 | 0 | 0 | none | `turn-a-request-into-a-response` |
| Plan and respond to a request | Turn a request into a response | 7 | 1 | 59 | 2026-10-30 | `plan-and-respond-to-a-request` |
| Merge context into one view | Plan and respond to a request | 0 | 0 | 0 | none | `merge-context-into-one-view` |
| Plan a request into pieces | Plan and respond to a request | 0 | 0 | 0 | none | `plan-a-request-into-pieces` |
| Gate a piece before it is handed on | Plan and respond to a request | 0 | 0 | 0 | none | `gate-a-piece-before-it-is-handed-on` |
| Change a project's code | Plan and respond to a request | 0 | 0 | 0 | none | `change-a-projects-code` |
| Replan the pieces that did not deliver | Plan and respond to a request | 0 | 0 | 0 | none | `replan-the-pieces-that-did-not-deliver` |
| Continue a path from kept outputs | Plan and respond to a request | 0 | 0 | 0 | none | `continue-a-path-from-kept-outputs` |
| Delegate work with its authority | Plan and respond to a request | 1 | 0 | 11 | 2026-10-30 | `delegate-work-with-its-authority` |
| Write the response | Plan and respond to a request | 0 | 0 | 0 | none | `write-the-response` |
| Route a request | Plan and respond to a request | 0 | 0 | 0 | none | `route-a-request` |
| Resolve a reference | Plan and respond to a request | 0 | 0 | 0 | none | `resolve-a-reference` |
| Keep working toward what matters beyond the request | Turn a request into a response | 0 | 0 | 0 | none | `keep-working-toward-what-matters-beyond-the-request` |
| Remember across requests | Keep working toward what matters beyond the request | 0 | 0 | 0 | none | `remember-across-requests` |
| Track live objectives | Keep working toward what matters beyond the request | 0 | 0 | 0 | none | `track-live-objectives` |
| Guide toward longer-term outcomes | Keep working toward what matters beyond the request | 0 | 0 | 0 | none | `guide-toward-longer-term-outcomes` |
| Prepare information for the Mind | Turn a request into a response | 11 | 8 | 79 | 2026-10-30 | `prepare-information-for-the-mind` |
| Surface useful information unasked | Prepare information for the Mind | 0 | 0 | 0 | none | `surface-useful-information-unasked` |
| Propose cards from files | Provide local file context | 0 | 0 | 0 | none | `propose-cards-from-files` |
| Group overlapping topic cards | Provide local file context | 0 | 0 | 0 | none | `group-overlapping-topic-cards` |
| Retrieve context within a token budget | Prepare information for the Mind | 0 | 0 | 0 | none | `retrieve-context-within-a-token-budget` |
| Find relevant solutions | Prepare information for the Mind | 0 | 0 | 0 | none | `find-relevant-solutions` |
| Find the guide sections that answer a question | Prepare information for the Mind | 0 | 0 | 0 | none | `find-the-guide-sections-that-answer-a-question` |
| Provide local file context | Prepare information for the Mind | 0 | 0 | 0 | none | `provide-local-file-context` |
| Choose folder files to show first | Provide local file context | 0 | 0 | 0 | none | `choose-folder-files-to-show-first` |
| Start from the person's focus | Prepare information for the Mind | 0 | 0 | 0 | none | `start-from-the-persons-focus` |
| Offer steps that similar requests needed | Prepare information for the Mind | 1 | 1 | 2 | 2026-12-08 | `offer-steps-that-similar-requests-needed` |
| Think critically about a request | Turn a request into a response | 0 | 0 | 0 | none | `think-critically-about-a-request` |
| Apply changes to ESOI specifications | Think critically about a request | 0 | 0 | 0 | none | `apply-changes-to-esoi-specifications` |
| Translate success into metrics | Think critically about a request | 0 | 0 | 0 | none | `translate-success-into-metrics` |
| Check goal completion | Think critically about a request | 0 | 0 | 0 | none | `check-goal-completion` |
| Specify what work settles | Think critically about a request | 0 | 0 | 0 | none | `specify-what-work-settles` |
| Judge response quality | Think critically about a request | 5 | 5 | 32 | 2026-10-30 | `judge-response-quality` |
| Check a decision with independent views | Think critically about a request | 0 | 0 | 0 | none | `check-a-decision-with-independent-views` |
| Keep milestones measurable | Think critically about a request | 0 | 0 | 0 | none | `keep-milestones-measurable` |
| Pass requests through every relevant solution | Think critically about a request | 0 | 0 | 0 | none | `pass-requests-through-every-relevant-solution` |
| Ground conversations in structure | Think critically about a request | 0 | 0 | 0 | none | `ground-conversations-in-structure` |
| Signal risks before risky steps | Turn a request into a response | 4 | 4 | 27 | 2026-10-30 | `signal-risks-before-risky-steps` |
| Watch the structure | Signal risks before risky steps | 0 | 0 | 0 | none | `watch-the-structure` |
| Start standing work when due | Turn a request into a response | 0 | 0 | 0 | none | `start-standing-work-when-due` |
| Bring in the outside world | the hub | 7 | 1 | 38 | 2026-10-30 | `bring-in-the-outside-world` |
| Bring in public science | Bring in the outside world | 10 | 2 | 74 | 2026-10-30 | `bring-in-public-science` |
| Use the best tool of each category | Bring in the outside world | 0 | 0 | 0 | none | `use-the-best-tool-of-each-category` |
| Search the web | Use the best tool of each category | 0 | 0 | 0 | none | `search-the-web` |
| Read files within a folder | Use the best tool of each category | 0 | 0 | 0 | none | `read-files-within-a-folder` |
| Edit files as asked | Use the best tool of each category | 2 | 2 | 10 | 2026-10-30 | `edit-files-as-asked` |
| Operate connected systems | Use the best tool of each category | 10 | 2 | 64 | 2026-10-30 | `operate-connected-systems` |
| Delegate work to agent sessions | Use the best tool of each category | 7 | 1 | 66 | 2026-10-30 | `delegate-work-to-agent-sessions` |
| Run commands safely | Use the best tool of each category | 1 | 0 | 7 | 2026-10-30 | `run-commands-safely` |
| Execute actions in the model's format | Use the best tool of each category | 1 | 1 | 6 | 2026-11-10 | `execute-actions-in-the-models-format` |
| Send model calls through one path | Bring in the outside world | 0 | 0 | 0 | none | `send-model-calls-through-one-path` |
| Choose a model for each tier | Send model calls through one path | 0 | 0 | 0 | none | `choose-a-model-for-each-tier` |
| Call a vendor's model | Send model calls through one path | 0 | 0 | 0 | none | `call-a-vendors-model` |
| Keep recommendations current | Bring in the outside world | 3 | 2 | 19 | 2026-10-30 | `keep-recommendations-current` |
| Report research freshness | Keep recommendations current | 0 | 0 | 0 | none | `report-research-freshness` |
| Align with the people served | the hub | 0 | 0 | 0 | none | `align-with-the-people-served` |
| Act as a representative | Align with the people served | 0 | 0 | 0 | none | `act-as-a-representative` |
| Give each participant a part in a conversation | Align with the people served | 0 | 0 | 0 | none | `give-each-participant-a-part-in-a-conversation` |
| Coordinate requests that run at the same time | Align with the people served | 0 | 0 | 0 | none | `coordinate-requests-that-run-at-the-same-time` |
| Simulate people for measurement | Align with the people served | 0 | 0 | 0 | none | `simulate-people-for-measurement` |
| Decide when to ask a person | Align with the people served | 1 | 1 | 4 | 2026-10-30 | `decide-when-to-ask-a-person` |
| Learn from feedback | Align with the people served | 0 | 0 | 0 | none | `learn-from-feedback` |
| Prioritize what competes for attention | Align with the people served | 0 | 0 | 0 | none | `prioritize-what-competes-for-attention` |
| Take in requests once | Align with the people served | 0 | 0 | 0 | none | `take-in-requests-once` |
| Carry an ask to a person and the answer back | Align with the people served | 0 | 0 | 0 | none | `carry-an-ask-to-a-person-and-the-answer-back` |
| Choose who answers a pending input | Align with the people served | 0 | 0 | 0 | none | `choose-who-answers-a-pending-input` |
| Confirm or proceed on an AI answer | Decide when to ask a person | 0 | 0 | 0 | none | `confirm-or-proceed-on-an-ai-answer` |
| Limit confirmations along a path | Decide when to ask a person | 0 | 0 | 0 | none | `limit-confirmations-along-a-path` |
| Work with the AI during a session | Align with the people served | 0 | 0 | 0 | none | `work-with-the-ai-during-a-session` |
| Run an AI session in a terminal | Work with the AI during a session | 2 | 2 | 24 | 2026-11-11 | `run-an-ai-session-in-a-terminal` |
| Connect a frontend to an AI session | Work with the AI during a session | 0 | 0 | 0 | none | `connect-a-frontend-to-an-ai-session` |
| Show which solutions the AI works on | Work with the AI during a session | 0 | 0 | 0 | none | `show-which-solutions-the-ai-works-on` |
| Match requests to labeled examples | Answer requests with practiced operations | 0 | 0 | 0 | none | `match-requests-to-labeled-examples` |
| Index by meaning | Store and find cards | 0 | 0 | 0 | none | `index-by-meaning` |
| Choose approaches by likelihood | Think critically about a request | 0 | 0 | 0 | none | `choose-approaches-by-likelihood` |
| Judge whether context is sufficient | Think critically about a request | 0 | 0 | 0 | none | `judge-whether-context-is-sufficient` |
| Judge a claim against evidence | Check a decision with independent views | 0 | 0 | 0 | none | `judge-a-claim-against-evidence` |
| Read how sure a person is from their words | Apply changes to ESOI specifications | 0 | 0 | 0 | none | `read-how-sure-a-person-is-from-their-words` |
| Write search queries for a task | Retrieve context within a token budget | 0 | 0 | 0 | none | `write-search-queries-for-a-task` |
| Write keyword queries for a task | Retrieve context within a token budget | 0 | 0 | 0 | none | `write-keyword-queries-for-a-task` |
| Choose relevant candidates for a task | Retrieve context within a token budget | 0 | 0 | 0 | none | `choose-relevant-candidates-for-a-task` |
| Describe what a task touches | Retrieve context within a token budget | 0 | 0 | 0 | none | `describe-what-a-task-touches` |
| Find what records say about a need | Retrieve context within a token budget | 0 | 0 | 0 | none | `find-what-records-say-about-a-need` |
| Find an applicable solution | Find relevant solutions | 0 | 0 | 0 | none | `find-applicable-solution` |
| Measure solution applicability | Find relevant solutions | 0 | 0 | 0 | none | `measure-solution-applicability` |
|  | Verify system integrity | 0 | 0 | 0 | none | `measurement-harness` |
|  | Verify system integrity | 0 | 0 | 0 | none | `scripted-check` |
|  | Verify system integrity | 0 | 0 | 0 | none | `labelled-answer-check` |
|  | Verify system integrity | 0 | 0 | 0 | none | `reference-set-check` |
|  | Verify system integrity | 0 | 0 | 0 | none | `resource-metering` |
|  | Verify system integrity | 0 | 0 | 0 | none | `real-use-replay` |
|  | Verify system integrity | 0 | 0 | 0 | none | `outcome-observation` |
|  | Verify system integrity | 0 | 0 | 0 | none | `second-reading` |
|  | Verify system integrity | 0 | 0 | 0 | none | `public-evidence` |
|  | Verify system integrity | 0 | 0 | 0 | none | `parent-confirmation` |
|  | Verify system integrity | 0 | 0 | 0 | none | `when-metrics-are-run` |
|  | Verify system integrity | 0 | 0 | 0 | none | `measure-measurement-quality` |
| Measure likelihood calibration | Verify system integrity | 0 | 0 | 0 | none | `measure-likelihood-calibration` |
| Build a world for a request to act on | Verify system integrity | 0 | 0 | 0 | none | `build-a-world-for-a-request-to-act-on` |
| Form a prompt from its solution | Send model calls through one path | 0 | 0 | 0 | none | `form-a-prompt-from-its-solution` |
| Select knowledge for a slot | Send model calls through one path | 0 | 0 | 0 | none | `select-knowledge-for-a-slot` |
| Rate a prompt solution | Send model calls through one path | 0 | 0 | 0 | none | `rate-a-prompt-solution` |
| Write a prompt solution spec | Send model calls through one path | 0 | 0 | 0 | none | `write-a-prompt-solution-spec` |
|  | Send model calls through one path | 0 | 0 | 0 | none | `specification-writing` |
| Get the data for named slots | Send model calls through one path | 0 | 0 | 0 | none | `get-the-data-for-named-slots` |
| Migrate a prompt to a solution | Send model calls through one path | 0 | 0 | 0 | none | `migrate-a-prompt-to-a-solution` |
| Brief a worker session | Send model calls through one path | 0 | 0 | 0 | none | `brief-a-worker-session` |
| Form a compact prompt from its solution | Send model calls through one path | 0 | 0 | 0 | none | `form-a-compact-prompt-from-its-solution` |
| Read from a connected source | Operate connected systems | 0 | 0 | 0 | none | `read-from-a-connected-source` |
| Write through MCP | Operate connected systems | 0 | 0 | 0 | none | `write-through-mcp` |
| Carry out a system's operations | Operate connected systems | 0 | 0 | 0 | none | `carry-out-a-systems-operations` |
| Gather context for problems | Prepare information for the Mind | 0 | 0 | 0 | none | `gather-context-for-problems` |
| Offer one thing unasked | Surface useful information unasked | 0 | 0 | 0 | none | `offer-one-thing-unasked` |
| Ask the question that matters most | Decide when to ask a person | 0 | 0 | 0 | none | `ask-the-question-that-matters-most` |
| Understand next focus | Prioritize what competes for attention | 0 | 0 | 0 | none | `understand-next-focus` |

79 areas and 540 researched candidates in all; every area is listed in [../reference/registry.md](../reference/registry.md).
<!-- seats:end -->
