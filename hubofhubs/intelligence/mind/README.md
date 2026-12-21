# The Mind

**Vision statement:** For one request the Mind works from one view of the information, breaks the request into pieces, hands a piece on only when a worker is needed, and writes the plan, request or communication its reader needs.

Breadcrumb: [Top](../../../esoi/README.md) > [Intelligence](../README.md) > The Mind

This sub-intent is an implementation of the solution `plan-and-respond-to-a-request` of its parent intent [`intelligence`](../README.md).

Opportunities: What the Mind is shown, how it breaks a request into pieces and how it writes can each be improved on its own measure, and every handoff carries the person's authority and the done-standard of its sub-goal.

## How the solutions fit together

Context Intake takes in what was prepared for a request and what the workers brought back, as one view. Resolve a Reference ties each phrase the prepared context lists (a person's name, a goal's title) to the one candidate it names, and abstains when it does not clearly name exactly one, so nothing acts on a guess. Planner breaks the request into pieces, each with the sub-goal it must meet. Route a Request reads what the plan asks of the system (to tell something, to change something, to write a text, or not yet understood), and a request that needs clarifying passes nothing on. For each piece, Nervous System gives a risk signal before the piece is passed on. Judgment Calls then decides for the person whether to proceed or ask. Delegation passes each allowed piece to the worker its category names, only when a worker is needed, with the Representative's authority and the done-standard of the sub-goal. Response Writer writes the plan, request or communication from the results, to the quality profile.

## Diagram

Each arrow points to a solution that uses the outputs of the one it comes from, and its label names those outputs.

```mermaid
flowchart LR
    s0["Plan a request into pieces<br/>(plan-a-request-into-pieces)"]
    s1["Route a request<br/>(route-a-request)"]
    s0 -->|"pieces"| s1
```

## Code view

Each solution as a function call: inputs by position, parameters by name, outputs on the left.

```python
context_view, sources, instructions_used, instruction_tokens = merge_context_into_one_view(request, prepared_context, world_context)
piece_result = delegate_work_with_its_authority(piece, authority, done_standard, spend_limit=spend_limit)
pieces = plan_a_request_into_pieces(request, context, target, guidance)
outcome, candidate_id, reason = resolve_a_reference(phrase, candidates, model_call)
path, coarse_route, reason = route_a_request(request, mind_view)
written_output = write_the_response(piece_results, reader, quality_profile)
```

## Problems and ideals

**Problems**

- **[One prompt carries every instruction](SPECS.md#hprob-one-prompt-carries-every-instruction):** As standing instructions and corrections pile up, they are often all added to every task's prompt, so cost grows and quality can fall.
- **[Two intakes wired by hand](SPECS.md#hprob-mind-has-two-intakes-wired-by-hand):** What the Mind sees for a request comes from two sources, the system's internal context and the outside, and each product wires both to the Mind its own way.
- **[Handoff loses authority and done standard](delegation/SPECS.md#hprob-handoff-loses-authority-and-done-standard):** A worker given one piece of a request is often not told the authority it carries or what done means for that piece.
- **[A reference is settled by shared words](reference_resolver/SPECS.md#hprob-reference-settled-by-shared-words):** A phrase that refers to a person, a goal or a post is matched to a candidate by the words they share, in several parts that each do it their own way, and none of them can say that no candidate is meant.
- **[The route of a request is decided in many places](request_router/SPECS.md#hprob-request-route-decided-in-many-places):** What a request asks of the system (to be told something, something done, text written, or not yet understood) is decided by several parts that each read the request their own way: an analyser, the plan itself, a cue check, a draft flag and guards after the plan.

**Ideals**

- **[Only the instructions a task needs](SPECS.md#hideal-only-the-instructions-a-task-needs):** Each task is given the instructions that bear on it and no others, so quality holds and cost stays low as the system learns more.
- **[Every handoff carries authority and a standard](delegation/SPECS.md#hideal-every-handoff-carries-authority-and-done-standard):** Each handoff names the authority it carries and the done-standard of its sub-goal.
- **[No match without the thing itself](reference_resolver/SPECS.md#hideal-no-reference-without-the-thing-itself):** A phrase is tied to a candidate only when it is that candidate; otherwise the system says it does not know and goes on without guessing.
- **[A request goes where it asks](request_router/SPECS.md#hideal-a-request-goes-where-it-asks):** Each request is understood once, as what it asks for, and every later part works from that one reading.

## Solutions

### [Merge context into one view](context_intake/README.md) (`merge-context-into-one-view`)

**Purpose:** Give the Planner one view of what is known for a request, whatever its source.

**Approach:** Merge what was prepared, what the world brought and the instructions chosen for the request within a token budget into one labelled view, each line naming where it came from; picking information stays with the Subconscious.

**Application question:** What are you asking, and where should its background be gathered from?

**Out of scope:** Finding or preparing the information, which is the Subconscious and the World.

- **Problems:**
  - **[Two intakes wired by hand](SPECS.md#hprob-mind-has-two-intakes-wired-by-hand):** What the Mind sees for a request comes from two sources, the system's internal context and the outside, and each product wires both to the Mind its own way.
- **Ideals:**
  - **[Answers draw on inside and outside together](../SPECS.md#hideal-one-intake-two-sources):** Every request is answered from the best of what the system knows and what the outside offers, weighed together.
  - **[The Mind sees what the request needs](../SPECS.md#hideal-the-mind-sees-what-the-request-needs):** What the Mind sees for a request is fitted to that request, within a budget, and draws on the long view, the system's own data and the outside.
- **Used by:** [Plan and respond to a request](../SPECS.md#plan-and-respond-to-a-request)
- **Entry call:** `hubofhubs.run("merge-context-into-one-view", {'request': 'what is the latest Rust version?'})`
- **Selected implementation:** **[Merge into One Labelled View](context_intake/SPECS.md#merge-context-into-one-viewone_view):** Merges the cards, picked file pieces and offered items the Subconscious prepared with the answer and sources the World brought into one view, each line naming where it came from.
- **Metric:** **[Measure implementations on real cases](context_intake/SPECS.md#metric-for-merge-context-into-one-view):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.5), (scripted-check, 0.5)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)**

### [Delegate work with its authority](delegation/README.md) (`delegate-work-with-its-authority`)

**Purpose:** Hand work on without losing the authority it was given or the standard that says it is done, enforce the authority, the goal record's budget and cancellation (down to a running agent session), and refuse a piece it may not run with the reason.

**Approach:** Hand each piece to the worker its category names only when a worker is needed, carrying the Representative's authority and the sub-goal's done-standard, enforce authority, budget and cancellation, and answer a piece that needs no worker from the view.

**Application question:** What work should be handed on, what may it be trusted to do, and how much may it spend?

**Out of scope:** Deciding the pieces (the Planner does that), checking the done-standard (Goal Completion does that), and carrying out the work (the tools do that).

- **Problems:**
  - **[Handoff loses authority and done standard](delegation/SPECS.md#hprob-handoff-loses-authority-and-done-standard):** A worker given one piece of a request is often not told the authority it carries or what done means for that piece.
- **Ideals:**
  - **[Every handoff carries authority and a standard](delegation/SPECS.md#hideal-every-handoff-carries-authority-and-done-standard):** Each handoff names the authority it carries and the done-standard of its sub-goal.
- **Uses:** [Send model calls through one path](../../world/SPECS.md#send-model-calls-through-one-path), [Define each part's role](../../self/role_understanding/README.md), [Bring in public science](../../world/SPECS.md#bring-in-public-science), [Use the best tool of each category](../../world/SPECS.md#use-the-best-tool-of-each-category)
- **Used by:** [Plan and respond to a request](../SPECS.md#plan-and-respond-to-a-request)
- **Entry call:** `hubofhubs.run("delegate-work-with-its-authority", {'pieces': [], 'authority': {}})`
- **Selected implementation:** **[Route to Tools and Science](delegation/SPECS.md#delegate-work-with-its-authorityto_tools):** Hands each piece to the worker its tool names (web search, file reading or editing, connected systems, agent sessions, Science), refusing a category the authority does not allow, a piece past the budget or after a cancel, and handing a stop hook to the worker.
- **Metric:** **[Measure implementations on real cases](delegation/SPECS.md#metric-for-delegate-work-with-its-authority):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.5), (scripted-check, 0.5)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)**

### [Plan a request into pieces](planner/README.md) (`plan-a-request-into-pieces`)

**Purpose:** Turn a request into pieces that can be done and checked, each with the worker category that fits it, and replan from what failed.

**Approach:** Break the request into pieces, each with the sub-goal it must meet and one worker category, and plan again only the pieces that failed when the goal was unmet; the arms differ in how they read the request (by its words, or by a model), not in what they return.

**Application question:** What do you want done, and what must the plan achieve?

**Out of scope:** Doing a piece (Delegation hands it on), and setting the target of the request (Metric Translation).

- **Problems:**
  - **[One prompt carries every instruction](SPECS.md#hprob-one-prompt-carries-every-instruction):** As standing instructions and corrections pile up, they are often all added to every task's prompt, so cost grows and quality can fall.
- **Ideals:**
  - **[Only the instructions a task needs](SPECS.md#hideal-only-the-instructions-a-task-needs):** Each task is given the instructions that bear on it and no others, so quality holds and cost stays low as the system learns more.
- **Uses:** [Send model calls through one path](../../world/SPECS.md#send-model-calls-through-one-path)
- **Used by:** [Route a request](request_router/README.md), [Plan and respond to a request](../SPECS.md#plan-and-respond-to-a-request)
- **Entry call:** `hubofhubs.run("plan-a-request-into-pieces", {'request': 'what is the latest Rust version?'})`
- **Selected implementation:** **[Split and Route by Cues](planner/SPECS.md#plan-a-request-into-piecescue_router):** Splits a request at numbered or bulleted steps and at "then", and routes each piece to a worker category by the words it uses (an edit verb, a literature word, a question or freshness word); on a replan it plans only the pieces that failed.
- **Metric:** **[Measure implementations on real cases](planner/SPECS.md#metric-for-plan-a-request-into-pieces):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.5), (labelled-answer-check, 0.5)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[labelled-answer-check](../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)**

### [Resolve a reference](reference_resolver/README.md) (`resolve-a-reference`)

**Purpose:** Tie a phrase to the thing it names only when it is that thing.

**Approach:** Offer the phrase and the candidates to an arm that returns match with the one candidate's id, or abstain; a match is always a candidate offered, and the caller does nothing on an abstain except say it did not find the thing.

**Application question:** What are you referring to, and what are the things it could mean?

**Out of scope:** Deciding whether the matched thing may be changed (the caller's own safety rule decides that) and finding the candidates (the caller supplies them).

- **Problems:**
  - **[A reference is settled by shared words](reference_resolver/SPECS.md#hprob-reference-settled-by-shared-words):** A phrase that refers to a person, a goal or a post is matched to a candidate by the words they share, in several parts that each do it their own way, and none of them can say that no candidate is meant.
- **Ideals:**
  - **[No match without the thing itself](reference_resolver/SPECS.md#hideal-no-reference-without-the-thing-itself):** A phrase is tied to a candidate only when it is that candidate; otherwise the system says it does not know and goes on without guessing.
- **Uses:** [Send model calls through one path](../../world/SPECS.md#send-model-calls-through-one-path)
- **Used by:** [Plan and respond to a request](../SPECS.md#plan-and-respond-to-a-request)
- **Entry call:** `hubofhubs.run("resolve-a-reference", ...)`
- **Selected implementation:** **[ID and Exact Match](reference_resolver/SPECS.md#resolve-a-referenceexact_match):** Matches by id, by the whole name or an alias, or by every word of the phrase being a whole word of one candidate's name (a caller can ask for the whole name only); two candidates that fit, or none, is an abstain.
- **Metric:** **[Measure implementations on real cases](reference_resolver/SPECS.md#metric-for-resolve-a-reference):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.25), (labelled-answer-check, 0.25), (parent-confirmation, 0.25), (when-metrics-are-run, 0.25)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[labelled-answer-check](../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)**
    - **[parent-confirmation](../../self/integrity/measuring_methods/SPECS.md#parent-confirmation)**
    - **[when-metrics-are-run](../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)**

### [Route a request](request_router/README.md) (`route-a-request`)

**Purpose:** Understand what a request asks for before the system answers, acts or writes, in one place.

**Approach:** Decide the path once, from the request, what the Mind can see and labelled requests of the same kind; never let several judges decide it in turn, and never guess when no arm can decide.

**Application question:** What are you asking the system for, in your own words?

**Out of scope:** Choosing the worker for each piece (the Planner does that), whether an action is allowed (Judgment Calls) and writing the reply (the Response Writer).

- **Problems:**
  - **[The route of a request is decided in many places](request_router/SPECS.md#hprob-request-route-decided-in-many-places):** What a request asks of the system (to be told something, something done, text written, or not yet understood) is decided by several parts that each read the request their own way: an analyser, the plan itself, a cue check, a draft flag and guards after the plan.
- **Ideals:**
  - **[A request goes where it asks](request_router/SPECS.md#hideal-a-request-goes-where-it-asks):** Each request is understood once, as what it asks for, and every later part works from that one reading.
- **Uses:** [Send model calls through one path](../../world/SPECS.md#send-model-calls-through-one-path), [Plan a request into pieces](planner/README.md)
- **Used by:** [Plan and respond to a request](../SPECS.md#plan-and-respond-to-a-request)
- **Entry call:** `hubofhubs.run("route-a-request", ...)`
- **Selected implementation:** **[One Cheap Classifier Call](request_router/SPECS.md#route-a-requestsingle_classifier):** One model call through Model Plumbing, at the cheap tier, is asked which of information, act, draft or clarify the request is, reading the request and what the Mind can already see; a reply outside the list raises.
- **Metric:** **[Measure implementations on real cases](request_router/SPECS.md#metric-for-route-a-request):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.25), (labelled-answer-check, 0.25), (parent-confirmation, 0.25), (when-metrics-are-run, 0.25)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[labelled-answer-check](../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)**
    - **[parent-confirmation](../../self/integrity/measuring_methods/SPECS.md#parent-confirmation)**
    - **[when-metrics-are-run](../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)**

### [Write the response](response_writer/README.md) (`write-the-response`)

**Purpose:** Write what the Mind outputs for its reader.

**Approach:** Write the reply from the results of the delegated pieces to the profile's criteria, saying plainly what a step could not do, and nothing a result did not hold.

**Application question:** Who will read the answer, and how should it sound to them?

**Out of scope:** Judging the response against the quality profile (Response Quality does that) and deciding what to say (the Planner and workers do that).

- **Problems:**
  - **[One prompt carries every instruction](SPECS.md#hprob-one-prompt-carries-every-instruction):** As standing instructions and corrections pile up, they are often all added to every task's prompt, so cost grows and quality can fall.
- **Ideals:**
  - **[Only the instructions a task needs](SPECS.md#hideal-only-the-instructions-a-task-needs):** Each task is given the instructions that bear on it and no others, so quality holds and cost stays low as the system learns more.
- **Uses:** [Send model calls through one path](../../world/SPECS.md#send-model-calls-through-one-path)
- **Used by:** [Plan and respond to a request](../SPECS.md#plan-and-respond-to-a-request)
- **Entry call:** `hubofhubs.run("write-the-response", {'results': [], 'profile': None})`
- **Selected implementation:** **[Cited Results](response_writer/SPECS.md#write-the-responsecited_results):** Writes the results in order, one paragraph each, then the sources by title and link, and says plainly when a piece was refused or failed.
- **Metric:** **[Measure implementations on real cases](response_writer/SPECS.md#metric-for-write-the-response):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.5), (scripted-check, 0.5)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)**

## One level below

This intent is implemented by the sub-intents and solutions below it; each shows whether it goes deeper.

- **[Merge context into one view](context_intake/README.md)** (solution with implementations): Give the Planner one view of what is known for a request, whatever its source.
- **[Delegate work with its authority](delegation/README.md)** (solution with implementations): Hand work on without losing the authority it was given or the standard that says it is done, enforce the authority, the goal record's budget and cancellation (down to a running agent session), and refuse a piece it may not run with the reason.
- **[Plan a request into pieces](planner/README.md)** (solution with implementations): Turn a request into pieces that can be done and checked, each with the worker category that fits it, and replan from what failed.
- **[Resolve a reference](reference_resolver/README.md)** (solution with implementations): Tie a phrase to the thing it names only when it is that thing.
- **[Route a request](request_router/README.md)** (solution with implementations): Understand what a request asks for before the system answers, acts or writes, in one place.
- **[Write the response](response_writer/README.md)** (solution with implementations): Write what the Mind outputs for its reader.

## Specification files

- Specifications beside the code: [hubofhubs/intelligence/mind/context_intake](context_intake/README.md), [hubofhubs/intelligence/mind/delegation](delegation/README.md), [hubofhubs/intelligence/mind/planner](planner/README.md), [hubofhubs/intelligence/mind/reference_resolver](reference_resolver/README.md), [hubofhubs/intelligence/mind/request_router](request_router/README.md), [hubofhubs/intelligence/mind/response_writer](response_writer/README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)
- Specifications: [intent.csv](intent.csv), [problems.csv](problems.csv), [ideals.csv](ideals.csv)
- This intent's solutions, problems and ideals are kept in the folders beside the code listed above; `esoi specs where ID` names the file of any specification
- Diagram page: [diagram.md](diagram.md)

*Generated from the CSV files beside this page by `esoi readmes`. Edit the CSV files, not this page.*
