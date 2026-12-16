# Specifications of request_router

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [What the Mind sees and does for one request](../SPECS.md#mind)

## Problems

### hprob-request-route-decided-in-many-places

<!-- esoi-base: name=a9184b9e description=9b250548 who_has_it=8845ec0c significance=eeea1821 impediment=a64c0906 workarounds=c1109c46 solution_ids=961e9dfe ideal_ids=9e3d2474 parent_problem_ids=65c534e6 -->

**Name**: The route of a request is decided in many places

**Description**: What a request asks of the system (to be told something, something done, text written, or not yet understood) is decided by several parts that each read the request their own way: an analyser, the plan itself, a cue check, a draft flag and guards after the plan.

**Who has it**: Anyone who runs an AI that answers questions, does work and writes text from one chat.

**Significance**: When the parts disagree a status question starts a long run, a count is answered without reading anything, and a cue naming a tracked milestone is described instead of acted on.

**Impediment**: The same words can ask for different things, and each part sees a different slice of the request and its context.

**Workarounds**: A flag per failure, added where the failure was seen; guards that overturn the plan after it is made.

**Solution ids**:
- [route-a-request](#route-a-request) (Route a Request)

**Ideal ids**:
- [hideal-a-request-goes-where-it-asks](#hideal-a-request-goes-where-it-asks) (A request goes where it asks)

**Parent problem ids**:
- [HP5](../../../SPECS.md#hp5) (Parts not judged by what they add to the whole)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints.

## Ideals

### hideal-a-request-goes-where-it-asks

<!-- esoi-base: name=3122cc81 principle=ff54ab7d state_description=9133abc6 hints_of_measurement=60ca7f8f problem_ids=dfeb1373 solution_ids=961e9dfe parent_ideal_ids=38294d4e -->

**Name**: A request goes where it asks

**Principle**: Each request is understood once, as what it asks for, and every later part works from that one reading.

**State description**: A question is answered, a request for work is done, a request for text is written in the reply, and a request that is not yet understood is asked about.

**Hints of measurement**: The share of labelled requests routed to the route a reader says they ask for rises, and no part overturns the route afterwards.

**Problem ids**:
- [hprob-request-route-decided-in-many-places](#hprob-request-route-decided-in-many-places) (The route of a request is decided in many places)

**Solution ids**:
- [route-a-request](#route-a-request) (Route a Request)

**Parent ideal ids**:
- [HI1](../../../SPECS.md#hi1) (The best option for each case is in use)

## Solutions

### route-a-request

<!-- esoi-base: name=9aec2b96 description=4e01832e purpose=9e28e3e1 approach=e81c99f1 out_of_scope=036c544c measures_of_success=8c9808e4 milestones=ce1ecf81 knowledge=1bb7a5c4 parameters=903ea500 inputs=924400b2 outputs=9597f906 effects=523e6250 usage_notes=48443c5f application_question=06a526e6 problem_ids=dfeb1373 ideal_ids=9e3d2474 metric_ids=61b05dbc implementations=d17278de interface_name=c5341f85 selected=b635aa19 authoritative_metric_id=61b05dbc delegates_to=1dc8be33 milestones_sentence=ae194c16 -->

> Chosen now: [One cheap classifier call](#route-a-requestsingle_classifier) (it is the one selected and the metric determines it best, 57 of 57 cases).

**Name**: Route a Request

**Description**: Decides once which way a request is served: the cheapest path that fully serves it (no action, a direct reply, one practiced operation, a read of the person's own data, the product's documentation, a web search, an external environment, one question first, or a decline), and from it the coarse route (information, act, draft or clarify). The arms are one cheap classifier call, the route read off the plan the Planner made, labelled requests of the same kind recalled by Example Matching, and an always-information floor.

**Purpose**: Understand what a request asks for before the system answers, acts or writes, in one place.

**Approach**: Decide the path once, from the request, what the Mind can see and labelled requests of the same kind; never let several judges decide it in turn, and never guess when no arm can decide.

**Out of scope**: Choosing the worker for each piece (the Planner does that), whether an action is allowed (Judgment Calls) and writing the reply (the Response Writer).

**Measures of success**: The share of requests routed to the route a reader says they ask for.

**Milestones**:
- real-requests-served-the-cheapest-way [metric=metric-route-a-request@tier-5]
  - **Sentence**: On a deployment's real requests tagged by what should have happened (kept private to that deployment), the path matches the tag for 95 percent, every earlier production mistake included, in seconds for everyday requests.
- route-matches-reader [metric=metric-route-a-request@tier-5]
  - **Sentence**: The route matches a reader's label on the labelled request set (authoritative metric metric-route-a-request).

**Knowledge**: Prompt edits to the separate judges a turn passed through (a task detector, a reach judge, the planner) moved the path on one hundred tagged real requests only within run noise (57 to 63 across runs of the same code). | Wrong paths were about a fifth of real production failures; missing context, slowness, wrong writes, wording and untrue account facts were the rest, so the path alone cannot be a phase's measure of the whole turn. | Labelled examples recalled by meaning already choose practiced operations well (Example Matching), so the path is tried as the same kind of recall before more wording.

**Parameters**: None.

**Inputs**: A request and, optionally, the view of what the Mind can already see.

**Outputs**: The path (no_action, direct_reply, quick_operation, account_read, quest_docs, web_search, external_environment, ask_first or decline), the coarse route it implies (information, act, draft or clarify) and a one sentence reason.

**Effects**: Reads and writes nothing itself; the classifier arm makes one model call through Model Plumbing.

**Usage notes**: `hubofhubs.run("route-a-request", {"request": ...})` returns the route and reason. The selected arm is the classifier (one cheap model call); a consumer whose planner already reports drafts and unclear requests can choose `plan_derived` instead and make no extra call.

**Application question**: What are you asking the system for, in your own words?

**Problem ids**:
- [hprob-request-route-decided-in-many-places](#hprob-request-route-decided-in-many-places) (The route of a request is decided in many places)

**Ideal ids**:
- [hideal-a-request-goes-where-it-asks](#hideal-a-request-goes-where-it-asks) (A request goes where it asks)

**Metric ids**:
- [metric-route-a-request](#metric-route-a-request)

**Implementations**:
- [single_classifier](#route-a-requestsingle_classifier) (One cheap classifier call)
- [plan_derived](#route-a-requestplan_derived) (Route read off the plan)
- [majority_floor](#route-a-requestmajority_floor) (Always information)
- [examples_classifier](#route-a-requestexamples_classifier) (One call with the nearest labelled requests)
- [nearest_vote](#route-a-requestnearest_vote) (Vote of the nearest labelled requests)

**Interface name**: RequestRouting

**Selected**: [single_classifier](#route-a-requestsingle_classifier) (One cheap classifier call)

**Authoritative metric id**: [metric-route-a-request](#metric-route-a-request)

**Delegates to**:
- [planner](../planner/SPECS.md#planner) (Planner)
- [model-plumbing](../../../world/SPECS.md#model-plumbing) (Model Plumbing)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Tags**: text` to fill one): Tags, Change driver.

## Implementations

### route-a-request:single_classifier

<!-- esoi-base: solution_id=961e9dfe name=1c773d93 description=723e11c7 advantages=1ecada4e disadvantages=95545936 artifacts=11448619 uses_solution_ids=a154addd -->

**Solution id**: [route-a-request](#route-a-request) (Route a Request)

**Name**: One cheap classifier call

**Description**: One model call through Model Plumbing, at the cheap tier, is asked which of information, act, draft or clarify the request is, reading the request and what the Mind can already see; a reply outside the list raises.

**Advantages**: Reads what the person asks for, not the words they used; one call, whatever the request; independent of how the plan is made.

**Disadvantages**: Costs a call on every request and adds a step before the plan; it can disagree with the plan that follows.

**Artifacts**:
- [hubofhubs/intelligence/mind/request_router/routing.py](routing.py)

**Uses solution ids**:
- [model-plumbing](../../../world/SPECS.md#model-plumbing) (Model Plumbing)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent.

### route-a-request:plan_derived

<!-- esoi-base: solution_id=961e9dfe name=fd4f987f description=f8ef5eef advantages=ec45a3cd disadvantages=80ebcc67 artifacts=11448619 uses_solution_ids=244b8435 -->

**Solution id**: [route-a-request](#route-a-request) (Route a Request)

**Name**: Route read off the plan

**Description**: The route is read off the plan the Planner already made: a plan that needs more from the person is clarify, a text deliverable is draft, a plan with a worker that changes something is act, any other plan is information.

**Advantages**: No extra call; the route cannot disagree with the plan.

**Disadvantages**: Only as good as the plan; the hub Planner reports no draft or clarify, so a consumer whose planner does must supply the report.

**Artifacts**:
- [hubofhubs/intelligence/mind/request_router/routing.py](routing.py)

**Uses solution ids**:
- [planner](../planner/SPECS.md#planner) (Planner)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent.

### route-a-request:majority_floor

<!-- esoi-base: solution_id=961e9dfe name=8edf47bc description=5f773255 advantages=c49e8b91 disadvantages=3c6e1172 artifacts=11448619 -->

**Solution id**: [route-a-request](#route-a-request) (Route a Request)

**Name**: Always information

**Description**: Says information for every request.

**Advantages**: Free and instant.

**Disadvantages**: Routes every request that wants work or text to a plain answer: the bound the others have to beat.

**Artifacts**:
- [hubofhubs/intelligence/mind/request_router/routing.py](routing.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### route-a-request:examples_classifier

<!-- esoi-base: solution_id=961e9dfe name=f4c11251 description=561647a9 advantages=1c7e7b94 disadvantages=24c0d501 artifacts=11448619 -->

**Solution id**: [route-a-request](#route-a-request) (Route a Request)

**Name [human]**: One call with the nearest labelled requests

**Description [human]**: One cheap model call chooses the path from the request, where it came from, the message before it, the table of paths and the labelled requests nearest in meaning (recalled by embedding through Example Matching's embedded search); the path is decided once and no other judge decides it after.

**Advantages [human]**: Replaces a chain of judges that each decided a part of the path; learns from labelled requests of the same kind instead of more wording; one call.

**Disadvantages [human]**: Needs a labelled request set the consumer supplies and an embedder; the labels are one reader's judgment.

**Artifacts**:
- [hubofhubs/intelligence/mind/request_router/routing.py](routing.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### route-a-request:nearest_vote

<!-- esoi-base: solution_id=961e9dfe name=a8bfed66 description=6ea83b3b advantages=99319b28 disadvantages=edc270cf artifacts=11448619 -->

**Solution id**: [route-a-request](#route-a-request) (Route a Request)

**Name [human]**: Vote of the nearest labelled requests

**Description [human]**: No model call: the paths of the labelled requests nearest in meaning vote, each by its closeness.

**Advantages [human]**: Free apart from the embedding, instant, and the floor the model arm has to beat.

**Disadvantages [human]**: Cannot tell two requests apart that are close in meaning but differ in what they ask; weaker where a path has few examples.

**Artifacts**:
- [hubofhubs/intelligence/mind/request_router/routing.py](routing.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

## Metrics

### metric-route-a-request

<!-- esoi-base: record=fc30f9b4 cascading_conditionals=9d63bfe0 cascading_conditionals_when=eeef9659 solution_ids=961e9dfe measuring_solution_ids=fead4496 parameters=7be6ba6b ideal_ids=9e3d2474 command=74353992 parent_metric_ids=1660c6b4 -->

**Name**:

**Purpose**:

**Record**: Fifty-seven invented requests, sixteen of them held out (written after the classifier prompt was last changed and never used to change it) (evaluation/route_a_request/build_cases.py): status and count questions that must not start work, requests for something to be done, bare cues that name a tracked milestone and so ask to move it, requests for text to be written in the reply, and requests that cannot be acted on yet. One number: the share routed to the labelled route, and the share per route. Cannot see: The labels are one reader's judgment of what a request asks for; a request that asks two things is one case with one label. The model-free arms read the hub Planner, which reports no draft and no clarify, so they cannot be the measure of the classifier on those routes.

**Cascading conditionals**:
- idea [kind=idea | scale=default | tier=1]
  - **When**: a new alternative is described: rate its description on the five questions of the scale before it is built
- offline [sample=full | real=no | gate=competitive | tier=2]
  - **When**: the model-free arms and their rivals were recorded on the same cases
- one [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **When**: a single real case runs end to end through the paid arm and is hand-read
- staged [sample=sample | real=yes | gate=competitive | max-age-days=90 | tier=4]
  - **When**: a call budget is set and the spend is approved
- whole [sample=full | real=yes | max-age-days=90 | tier=5]
  - **When**: the staged sample did not decide

**Solution ids**:
- [route-a-request](#route-a-request) (Route a Request)

**Measuring solution ids**:
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [labelled-answer-check](../../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)
- [parent-confirmation](../../../self/integrity/measuring_methods/SPECS.md#parent-confirmation)
- [when-metrics-are-run](../../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)

**Parameters**: {"measurement-harness": "A case passes when the request is routed to the route a reader says it asks for: information, act, draft or clarify. Fifty-seven invented requests: status and count questions that must not start work, requests to do something, bare cues that name a tracked milestone, requests for text in the reply, requests that cannot be acted on yet. The share per route is recorded beside the number.", "labelled-answer-check": "The label of each request is one reader's judgment of what it asks for, fixed before scoring; sixteen of the cases are held out (written after the classifier prompt was last changed and never used to change it). A request that asks two things is one case with one label. Labels and the decisions the readers accept are fixed before any implementation is scored; an implementation that learns from labelled requests is scored only on requests it did not learn from. The staged and whole stages score the arm on the consumer's labelled requests; none is recorded yet. The model-free arms read the hub Planner, which reports no draft and no clarify, so they cannot measure the classifier on those routes.", "parent-confirmation": "Parent metric: metric-the-mind, a draft with no cases yet, so a confirmation of the leaders through it cannot run until it has cases. The setting that puts an arm in place is not yet defined.", "when-metrics-are-run": "The spend bound for one run is not set for this metric; paid arms are never run by `esoi run --stale` without `--include-paid`."}

**Ideal ids**:
- [hideal-a-request-goes-where-it-asks](#hideal-a-request-goes-where-it-asks) (A request goes where it asks)

**Command**: esoi run route_a_request --impl plan_derived; esoi run route_a_request --impl majority_floor; esoi run route_a_request --impl single_classifier --max-calls 41

**Parent metric ids**:
- [metric-the-mind](../../SPECS.md#metric-the-mind)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration.
