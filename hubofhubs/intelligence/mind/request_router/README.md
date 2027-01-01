# Route a request

**Purpose:** Understand what a request asks for before the system answers, acts or writes, in one place.

Breadcrumb: [Top](../../../../esoi/README.md) > [Intelligence](../../README.md) > [The Mind](../README.md) > Route a request

Part of [The Mind](../README.md)

## [Route a request](README.md) ([`route-a-request`](SPECS.md#route-a-request))

**Approach:** Decide the route once, from the request and what the Mind can see; never let several judges decide it in turn, and never guess when no arm can decide.

**Out of scope:** Choosing the worker for each piece (the Planner does that), whether an action is allowed (Judgment Calls) and writing the reply (the Response Writer).

- **Problems:**
  - **[The route of a request is decided in many places](SPECS.md#hprob-request-route-decided-in-many-places):** What a request asks of the system (to be told something, something done, text written, or not yet understood) is decided by several parts that each read the request their own way: an analyser, the plan itself, a cue check, a draft flag and guards after the plan.
- **Ideals:**
  - **[A request goes where it asks](SPECS.md#hideal-a-request-goes-where-it-asks):** Each request is understood once, as what it asks for, and every later part works from that one reading.
- **Uses:** [Send model calls through one path](../../../world/SPECS.md#send-model-calls-through-one-path), [Plan a request into pieces](../planner/README.md)
- **Used by:** [Plan and respond to a request](../../SPECS.md#plan-and-respond-to-a-request)
- **Entry call:** `hubofhubs.run("route-a-request", ...)`
- **Selected implementation:** **[One Cheap Classifier Call](SPECS.md#route-a-requestsingle_classifier):** One model call through Model Plumbing, at the cheap tier, is asked which of information, act, draft or clarify the request is, reading the request and what the Mind can already see; a reply outside the list raises.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-route-a-request):** Fifty-seven invented requests, sixteen of them held out (written after the classifier prompt was last changed and never used to change it) (evaluation/route_a_request/build_cases.py): status and count questions that must not start work, requests for something to be done, bare cues that name a tracked milestone and so ask to move it, requests for text to be written in the reply, and requests that cannot be acted on yet. One number: the share routed to the labelled route, and the share per route. Cannot see: The labels are one reader's judgment of what a request asks for; a request that asks two things is one case with one label. The model-free arms read the hub Planner, which reports no draft and no clarify, so they cannot be the measure of the classifier on those routes.
  - **Formula:** [(measurement-harness, 0.25), (labelled-answer-check, 0.25), (parent-confirmation, 0.25), (when-metrics-are-run, 0.25)]
  - **Measured by:**
    - **[measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[labelled-answer-check](../../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)**
    - **[parent-confirmation](../../../self/integrity/measuring_methods/SPECS.md#parent-confirmation)**
    - **[when-metrics-are-run](../../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)**
- Implemented by: [`hubofhubs/intelligence/mind/request_router/__init__.py`](__init__.py), [`hubofhubs/intelligence/mind/request_router/interface.py`](interface.py), [`hubofhubs/intelligence/mind/request_router/routing.py`](routing.py), [`hubofhubs/intelligence/mind/request_router/tests/test_request_router.py`](tests/test_request_router.py), [`hubofhubs/intelligence/mind/request_router/words.py`](words.py), [`hubofhubs/intelligence/__init__.py`](../../__init__.py), [`hubofhubs/intelligence/critical_thinking/__init__.py`](../../critical_thinking/__init__.py), [`hubofhubs/intelligence/critical_thinking/approach_choice/__init__.py`](../../critical_thinking/approach_choice/__init__.py) and 430 more

### Top implementations of Route a request

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | One Cheap Classifier Call (`single_classifier`) | 100% (57 of 57 cases) | $0.00004386 | selected |
| 2 | Always Information (`majority_floor`) | 28% (16 of 57 cases) | free |  |
| 3 | Route Read Off the Plan (`plan_derived`) | 28% (16 of 57 cases) | free |  |

How sure: the lead of `single_classifier` is large enough to expect it on other cases like these.

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-route-a-request)**. Fifty-seven invented requests, sixteen of them held out (written after the classifier prompt was last changed and never used to change it) (evaluation/route_a_request/build_cases.py): status and count questions that must not start work, requests for something to be done, bare cues that name a tracked milestone and so ask to move it, requests for text to be written in the reply, and requests that cannot be acted on yet.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[One Cheap Classifier Call](SPECS.md#route-a-requestsingle_classifier)** | `route-a-request:single_classifier` | One model call through Model Plumbing, at the cheap tier, is asked which of information, act, draft or clarify the request is, reading the request and what the Mind can already see; a reply outside the list raises. | [`routing.py`](routing.py) | selected | [Send model calls through one path](../../../world/SPECS.md#send-model-calls-through-one-path) |
| **[Route Read Off the Plan](SPECS.md#route-a-requestplan_derived)** | `route-a-request:plan_derived` | The route is read off the plan the Planner already made: a plan that needs more from the person is clarify, a text deliverable is draft, a plan with a worker that changes something is act, any other plan is information. | [`routing.py`](routing.py) |  | [Plan a request into pieces](../planner/README.md) |
| **[Always Information](SPECS.md#route-a-requestmajority_floor)** | `route-a-request:majority_floor` | Says information for every request. | [`routing.py`](routing.py) |  | none |
| **[One call with the nearest labelled requests](SPECS.md#route-a-requestexamples_classifier)** | `route-a-request:examples_classifier` | One cheap model call chooses the path from the request, where it came from, the message before it, the table of paths and the labelled requests nearest in meaning (recalled by embedding through Example Matching's embedded search); the path is decided once and no other judge decides it after. | no code yet |  | none |
| **[Vote of the nearest labelled requests](SPECS.md#route-a-requestnearest_vote)** | `route-a-request:nearest_vote` | No model call: the paths of the labelled requests nearest in meaning vote, each by its closeness. | no code yet |  | none |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-route-a-request):** Fifty-seven invented requests, sixteen of them held out (written after the classifier prompt was last changed and never used to change it) (evaluation/route_a_request/build_cases.py): status and count questions that must not start work, requests for something to be done, bare cues that name a tracked milestone and so ask to move it, requests for text to be written in the reply, and requests that cannot be acted on yet. One number: the share routed to the labelled route, and the share per route. Cannot see: The labels are one reader's judgment of what a request asks for; a request that asks two things is one case with one label. The model-free arms read the hub Planner, which reports no draft and no clarify, so they cannot be the measure of the classifier on those routes. (leader `single_classifier`, 57 of 57 cases)

## Problems

- **[The route of a request is decided in many places](SPECS.md#hprob-request-route-decided-in-many-places):** What a request asks of the system (to be told something, something done, text written, or not yet understood) is decided by several parts that each read the request their own way: an analyser, the plan itself, a cue check, a draft flag and guards after the plan.

## Ideals

- **[A request goes where it asks](SPECS.md#hideal-a-request-goes-where-it-asks):** Each request is understood once, as what it asks for, and every later part works from that one reading.

## Where to go next

- Up: [hubofhubs](../../../README.md)
- Intent: [The Mind](../README.md)
- Repository: [top README](../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
