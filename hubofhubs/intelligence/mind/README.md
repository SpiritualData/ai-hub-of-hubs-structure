# What the Mind sees and does for one request

**Vision statement:** For one request the Mind works from one view of the information, breaks the request into pieces, hands a piece on only when a worker is needed, and writes the plan, request or communication its reader needs.

Breadcrumb: [Top](../../../esoi/README.md) > [How the AI processes information](../README.md) > What the Mind sees and does for one request

This sub-intent is an implementation of the solution `the-mind` of its parent intent [`intelligence`](../README.md). Opportunities: What the Mind is shown, how it breaks a request into pieces and how it writes can each be improved on its own measure, and every handoff carries the person's authority and the done-standard of its sub-goal.

## How the solutions fit together

Context Intake takes in what was prepared for a request and what the workers brought back, as one view. Resolve a Reference ties each phrase the prepared context lists (a person's name, a goal's title) to the one candidate it names, and abstains when it does not clearly name exactly one, so nothing acts on a guess. Planner breaks the request into pieces, each with the sub-goal it must meet. Route a Request reads what the plan asks of the system (to tell something, to change something, to write a text, or not yet understood), and a request that needs clarifying passes nothing on. For each piece, Nervous System gives a risk signal before the piece is passed on. Judgment Calls then decides for the person whether to proceed or ask. Delegation passes each allowed piece to the worker its category names, only when a worker is needed, with the Representative's authority and the done-standard of the sub-goal. Response Writer writes the plan, request or communication from the results, to the quality profile.

## Diagram

An arrow runs from the solution that provides to the solution that builds on it; its label is what the provider outputs.

```mermaid
flowchart LR
    s0["planner"]
    s1["Route a Request<br/><i>route-a-request</i>"]
    s0 -->|"The pieces of a request, each with the sub-goal it must meet"| s1
```

## One level below

This intent is implemented by the sub-intents and solutions below it; each shows whether it goes deeper.

- [Context Intake](context_intake/README.md) (solution with implementations): Give the Planner one view of what is known for a request, whatever its source.
- [Delegation](delegation/README.md) (solution with implementations): Hand work on without losing the authority it was given or the standard that says it is done, enforce the authority, the goal record's budget and cancellation (down to a running agent session), and refuse a piece it may not run with the reason.
- [Planner](planner/README.md) (solution with implementations): Turn a request into pieces that can be done and checked, each with the worker category that fits it, and replan from what failed.
- [Resolve a Reference](reference_resolver/README.md) (solution with implementations): Tie a phrase to the thing it names only when it is that thing.
- [Route a Request](request_router/README.md) (solution with implementations): Understand what a request asks for before the system answers, acts or writes, in one place.
- [Response Writer](response_writer/README.md) (solution with implementations): Write what the Mind outputs for its reader.

## Solutions at a glance

| Solution | Handle | Entry call | Selected implementation | Metric |
|---|---|---|---|---|
| Context Intake: Merge what was prepared, what the world brought and the instructions chosen for the request within a token budget into one labelled view, each line naming where it came from; picking information stays with the Subconscious. | `context-intake` | `hubofhubs.run("context-intake", {'request': 'what is the latest Rust version?'})` | Merge into one labelled view (`one_view`) | One view with every source named |
| Delegation: Hand each piece to the worker its category names only when a worker is needed, carrying the Representative's authority and the sub-goal's done-standard, enforce authority, budget and cancellation, and answer a piece that needs no worker from the view. | `delegation` | `hubofhubs.run("delegation", {'pieces': [], 'authority': {}})` | Route to Tools and Science (`to_tools`) | Handoffs keep authority, budget and cancellation |
| Planner: Break the request into pieces, each with the sub-goal it must meet and one worker category, and plan again only the pieces that failed when the goal was unmet; the arms differ in how they read the request (by its words, or by a model), not in what they return. | `planner` | `hubofhubs.run("planner", {'request': 'what is the latest Rust version?'})` | Split and route by cues (`cue_router`) | Requests routed to the right worker |
| Resolve a Reference: Offer the phrase and the candidates to an arm that returns match with the one candidate's id, or abstain; a match is always a candidate offered, and the caller does nothing on an abstain except say it did not find the thing. | `resolve-a-reference` | `hubofhubs.run("resolve-a-reference", ...)` | Id and exact match (`exact_match`) | References settled without a wrong match |
| Route a Request: Decide the path once, from the request, what the Mind can see and labelled requests of the same kind; never let several judges decide it in turn, and never guess when no arm can decide. | `route-a-request` | `hubofhubs.run("route-a-request", ...)` | One cheap classifier call (`single_classifier`) | Requests routed to what they ask for |
| Response Writer: Write the reply from the results of the delegated pieces to the profile's criteria, saying plainly what a step could not do, and nothing a result did not hold. | `response-writer` | `hubofhubs.run("response-writer", {'results': [], 'profile': None})` | Cited results (`cited_results`) | Responses that say what the results hold |

## Problems and ideals

**Problems**

- One prompt carries every instruction (`hprob-one-prompt-carries-every-instruction`): As standing instructions and corrections pile up, they are often all added to every task's prompt, so cost grows and quality can fall.
- Two intakes wired by hand (`hprob-mind-has-two-intakes-wired-by-hand`): What the Mind sees for a request comes from two sources, the system's internal context and the outside, and each product wires both to the Mind its own way.
- Handoff loses authority and done standard (`hprob-handoff-loses-authority-and-done-standard`): A worker given one piece of a request is often not told the authority it carries or what done means for that piece.
- A reference is settled by shared words (`hprob-reference-settled-by-shared-words`): A phrase that refers to a person, a goal or a post is matched to a candidate by the words they share, in several parts that each do it their own way, and none of them can say that no candidate is meant.
- The route of a request is decided in many places (`hprob-request-route-decided-in-many-places`): What a request asks of the system (to be told something, something done, text written, or not yet understood) is decided by several parts that each read the request their own way: an analyser, the plan itself, a cue check, a draft flag and guards after the plan.

**Ideals**

- Only the instructions a task needs (`hideal-only-the-instructions-a-task-needs`): Each task is given the instructions that bear on it and no others, so quality holds and cost stays low as the system learns more.
- Every handoff carries authority and a standard (`hideal-every-handoff-carries-authority-and-done-standard`): Each handoff names the authority it carries and the done-standard of its sub-goal.
- No match without the thing itself (`hideal-no-reference-without-the-thing-itself`): A phrase is tied to a candidate only when it is that candidate; otherwise the system says it does not know and goes on without guessing.
- A request goes where it asks (`hideal-a-request-goes-where-it-asks`): Each request is understood once, as what it asks for, and every later part works from that one reading.

## Metrics and their leaders

- One view with every source named (`metric-context-intake`): What the Subconscious prepared and what the World brought are merged into one view that names where each line came from.
- Handoffs keep authority, budget and cancellation (`metric-work-delegation`): A piece goes to its worker only with the authority, within the budget and while the request is not cancelled; otherwise it is refused with the reason, and a stop reaches the worker's own hook.
- Requests routed to the right worker (`metric-request-planner`): Each request goes to the worker category the seat that owns that kind of request measures on (web search, Science, file editing, or none).: leader `cue_router`, 67 of 105 cases
- References settled without a wrong match (`metric-resolve-a-reference`): A phrase is tied to the candidate it refers to, and to none when it refers to none of them.: leader `exact_match`, 28 of 32 cases
- Requests routed to what they ask for (`metric-route-a-request`): Each request goes to the route a reader says it asks for: information, act, draft or clarify.: leader `single_classifier`, 57 of 57 cases
- Responses that say what the results hold (`metric-response-writer`): The response contains the answer, names only links the results hold, names at least one of them, and says plainly when a piece was not done.: leader `cited_results`, 44 of 44 cases

## Where to go next

- Parent intent: [How the AI processes information](../README.md)
- Repository: [top README](../../../README.md)
- Specifications beside the code: [hubofhubs/intelligence/mind/context_intake](context_intake/README.md), [hubofhubs/intelligence/mind/delegation](delegation/README.md), [hubofhubs/intelligence/mind/planner](planner/README.md), [hubofhubs/intelligence/mind/reference_resolver](reference_resolver/README.md), [hubofhubs/intelligence/mind/request_router](request_router/README.md), [hubofhubs/intelligence/mind/response_writer](response_writer/README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)
- Specifications: [intent.csv](intent.csv), [problems.csv](problems.csv), [ideals.csv](ideals.csv)
- This intent's solutions, problems and ideals are kept in the folders beside the code listed above; `esoi specs where ID` names the file of any specification
- Diagram page: [diagram.md](diagram.md)

---

## The full specifications

### Problems

- One prompt carries every instruction (`hprob-one-prompt-carries-every-instruction`): As standing instructions and corrections pile up, they are often all added to every task's prompt, so cost grows and quality can fall.
- Two intakes wired by hand (`hprob-mind-has-two-intakes-wired-by-hand`): What the Mind sees for a request comes from two sources, the system's internal context and the outside, and each product wires both to the Mind its own way.
- Handoff loses authority and done standard (`hprob-handoff-loses-authority-and-done-standard`): A worker given one piece of a request is often not told the authority it carries or what done means for that piece.
- A reference is settled by shared words (`hprob-reference-settled-by-shared-words`): A phrase that refers to a person, a goal or a post is matched to a candidate by the words they share, in several parts that each do it their own way, and none of them can say that no candidate is meant.
- The route of a request is decided in many places (`hprob-request-route-decided-in-many-places`): What a request asks of the system (to be told something, something done, text written, or not yet understood) is decided by several parts that each read the request their own way: an analyser, the plan itself, a cue check, a draft flag and guards after the plan.

### Ideals

- Only the instructions a task needs (`hideal-only-the-instructions-a-task-needs`): Each task is given the instructions that bear on it and no others, so quality holds and cost stays low as the system learns more.
- Every handoff carries authority and a standard (`hideal-every-handoff-carries-authority-and-done-standard`): Each handoff names the authority it carries and the done-standard of its sub-goal.
- No match without the thing itself (`hideal-no-reference-without-the-thing-itself`): A phrase is tied to a candidate only when it is that candidate; otherwise the system says it does not know and goes on without guessing.
- A request goes where it asks (`hideal-a-request-goes-where-it-asks`): Each request is understood once, as what it asks for, and every later part works from that one reading.

### Solutions

| Solution | Handle | Selected | Metric |
|---|---|---|---|
| Context Intake: Merge what was prepared, what the world brought and the instructions chosen for the request within a token budget into one labelled view, each line naming where it came from; picking information stays with the Subconscious. | `context-intake` | Merge into one labelled view (`one_view`) | One view with every source named |
| Delegation: Hand each piece to the worker its category names only when a worker is needed, carrying the Representative's authority and the sub-goal's done-standard, enforce authority, budget and cancellation, and answer a piece that needs no worker from the view. | `delegation` | Route to Tools and Science (`to_tools`) | Handoffs keep authority, budget and cancellation |
| Planner: Break the request into pieces, each with the sub-goal it must meet and one worker category, and plan again only the pieces that failed when the goal was unmet; the arms differ in how they read the request (by its words, or by a model), not in what they return. | `planner` | Split and route by cues (`cue_router`) | Requests routed to the right worker |
| Resolve a Reference: Offer the phrase and the candidates to an arm that returns match with the one candidate's id, or abstain; a match is always a candidate offered, and the caller does nothing on an abstain except say it did not find the thing. | `resolve-a-reference` | Id and exact match (`exact_match`) | References settled without a wrong match |
| Route a Request: Decide the path once, from the request, what the Mind can see and labelled requests of the same kind; never let several judges decide it in turn, and never guess when no arm can decide. | `route-a-request` | One cheap classifier call (`single_classifier`) | Requests routed to what they ask for |
| Response Writer: Write the reply from the results of the delegated pieces to the profile's criteria, saying plainly what a step could not do, and nothing a result did not hold. | `response-writer` | Cited results (`cited_results`) | Responses that say what the results hold |

### Implementations

| Implementation | Handle | Where | Sub-intent |
|---|---|---|---|
| Merge into one labelled view | `context-intake:one_view` | [hubofhubs/intelligence/mind/context_intake/intake.py](context_intake/intake.py) |  |
| Route to Tools and Science | `delegation:to_tools` | [hubofhubs/intelligence/mind/delegation/delegation.py](delegation/delegation.py) |  |
| Split and route by cues | `planner:cue_router` | [hubofhubs/intelligence/mind/planner/planning.py](planner/planning.py) |  |
| One piece, no worker | `planner:one_piece` | [hubofhubs/intelligence/mind/planner/planning.py](planner/planning.py) |  |
| Plan by a model | `planner:model_planner` | [hubofhubs/intelligence/mind/planner/model_planner.py](planner/model_planner.py) |  |
| Id and exact match | `resolve-a-reference:exact_match` | [hubofhubs/intelligence/mind/reference_resolver/resolving.py](reference_resolver/resolving.py) |  |
| A model judges sameness | `resolve-a-reference:model_judged` | [hubofhubs/intelligence/mind/reference_resolver/resolving.py](reference_resolver/resolving.py) |  |
| Most shared words | `resolve-a-reference:shared_words` | [hubofhubs/intelligence/mind/reference_resolver/resolving.py](reference_resolver/resolving.py) |  |
| One cheap classifier call | `route-a-request:single_classifier` | [hubofhubs/intelligence/mind/request_router/routing.py](request_router/routing.py) |  |
| Route read off the plan | `route-a-request:plan_derived` | [hubofhubs/intelligence/mind/request_router/routing.py](request_router/routing.py) |  |
| Always information | `route-a-request:majority_floor` | [hubofhubs/intelligence/mind/request_router/routing.py](request_router/routing.py) |  |
| One call with the nearest labelled requests | `route-a-request:examples_classifier` | [hubofhubs/intelligence/mind/request_router/routing.py](request_router/routing.py) |  |
| Vote of the nearest labelled requests | `route-a-request:nearest_vote` | [hubofhubs/intelligence/mind/request_router/routing.py](request_router/routing.py) |  |
| Cited results | `response-writer:cited_results` | [hubofhubs/intelligence/mind/response_writer/writer.py](response_writer/writer.py) |  |
| Model synthesis | `response-writer:model_synthesis` | [hubofhubs/intelligence/mind/response_writer/writer.py](response_writer/writer.py) |  |

### Metrics

- One view with every source named (`metric-context-intake`): What the Subconscious prepared and what the World brought are merged into one view that names where each line came from.; `python3 -m pytest tests/test_orchestrate_parts.py`
- Handoffs keep authority, budget and cancellation (`metric-work-delegation`): A piece goes to its worker only with the authority, within the budget and while the request is not cancelled; otherwise it is refused with the reason, and a stop reaches the worker's own hook.; `python3 -m pytest tests/test_orchestrate_parts.py`
- Requests routed to the right worker (`metric-request-planner`): Each request goes to the worker category the seat that owns that kind of request measures on (web search, Science, file editing, or none).; `esoi run request_planning --impl cue_router; esoi run request_planning --impl one_piece`
- References settled without a wrong match (`metric-resolve-a-reference`): A phrase is tied to the candidate it refers to, and to none when it refers to none of them.; `esoi run resolve_a_reference --impl exact_match; esoi run resolve_a_reference --impl shared_words; esoi run resolve_a_reference --impl model_judged --max-calls 32`
- Requests routed to what they ask for (`metric-route-a-request`): Each request goes to the route a reader says it asks for: information, act, draft or clarify.; `esoi run route_a_request --impl plan_derived; esoi run route_a_request --impl majority_floor; esoi run route_a_request --impl single_classifier --max-calls 41`
- Responses that say what the results hold (`metric-response-writer`): The response contains the answer, names only links the results hold, names at least one of them, and says plainly when a piece was not done.; `esoi run response_writing --impl cited_results`


*Generated from the CSV files beside this page by `esoi readmes`. Edit the CSV files, not this page.*
