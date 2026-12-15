# Route a Request

**Purpose:** Understand what a request asks for before the system answers, acts or writes, in one place.

Breadcrumb: [Top](../../../../esoi/README.md) > [How the AI processes information](../../README.md) > [What the Mind sees and does for one request](../README.md) > Route a Request

Part of [What the Mind sees and does for one request](../README.md)

## Route a Request (`route-a-request`)

- Out of scope: Choosing the worker for each piece (the Planner does that), whether an action is allowed (Judgment Calls) and writing the reply (the Response Writer).
- Delegates to: planner, model-plumbing
- Entry call: `hubofhubs.run("route-a-request", ...)`
- Selected implementation: One cheap classifier call (`single_classifier`)
- Metric: Requests routed to what they ask for
- Implemented by: [`hubofhubs/intelligence/__init__.py`](../../__init__.py), [`hubofhubs/intelligence/critical_thinking/__init__.py`](../../critical_thinking/__init__.py), [`hubofhubs/intelligence/critical_thinking/decision_check/__init__.py`](../../critical_thinking/decision_check/__init__.py), [`hubofhubs/intelligence/critical_thinking/decision_check/agreement.py`](../../critical_thinking/decision_check/agreement.py), [`hubofhubs/intelligence/critical_thinking/decision_check/checks.py`](../../critical_thinking/decision_check/checks.py), [`hubofhubs/intelligence/critical_thinking/decision_check/interface.py`](../../critical_thinking/decision_check/interface.py), [`hubofhubs/intelligence/critical_thinking/decision_check/mistakes.py`](../../critical_thinking/decision_check/mistakes.py), [`hubofhubs/intelligence/critical_thinking/decision_check/remainder.py`](../../critical_thinking/decision_check/remainder.py) and 329 more

### Top implementations of Route a Request

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | One cheap classifier call (`single_classifier`) | 100% (57 of 57 cases) | $0.0000 | selected |
| 2 | Always information (`majority_floor`) | 28% (16 of 57 cases) | free |  |
| 3 | Route read off the plan (`plan_derived`) | 28% (16 of 57 cases) | free |  |

**How it is scored:** Requests routed to what they ask for. Each request goes to the route a reader says it asks for: information, act, draft or clarify.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| One cheap classifier call | `route-a-request:single_classifier` | One model call through Model Plumbing, at the cheap tier, is asked which of information, act, draft or clarify the request is, reading the request and what the Mind can already see; a reply outside the list raises. | [`routing.py`](routing.py) | selected |
| Route read off the plan | `route-a-request:plan_derived` | The route is read off the plan the Planner already made: a plan that needs more from the person is clarify, a text deliverable is draft, a plan with a worker that changes something is act, any other plan is information. | [`routing.py`](routing.py) |  |
| Always information | `route-a-request:majority_floor` | Says information for every request. | [`routing.py`](routing.py) |  |
| One call with the nearest labelled requests | `route-a-request:examples_classifier` | One cheap model call chooses the path from the request, where it came from, the message before it, the table of paths and the labelled requests nearest in meaning (recalled by embedding through Example Matching's embedded search); the path is decided once and no other judge decides it after. | [`routing.py`](routing.py) |  |
| Vote of the nearest labelled requests | `route-a-request:nearest_vote` | No model call: the paths of the labelled requests nearest in meaning vote, each by its closeness. | [`routing.py`](routing.py) |  |

## Metrics

- Requests routed to what they ask for (`metric-route-a-request`): Each request goes to the route a reader says it asks for: information, act, draft or clarify. (leader `single_classifier`, 57 of 57 cases)

## Problems

- The route of a request is decided in many places (`hprob-request-route-decided-in-many-places`): What a request asks of the system (to be told something, something done, text written, or not yet understood) is decided by several parts that each read the request their own way: an analyser, the plan itself, a cue check, a draft flag and guards after the plan.

## Ideals

- A request goes where it asks (`hideal-a-request-goes-where-it-asks`): Each request is understood once, as what it asks for, and every later part works from that one reading.

## Where to go next

- Up: [hubofhubs](../../../README.md)
- Intent: [What the Mind sees and does for one request](../README.md)
- Repository: [top README](../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
