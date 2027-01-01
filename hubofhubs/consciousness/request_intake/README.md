# Take in requests once

**Purpose:** Take in every request a person makes, once, from wherever the system listens.

Breadcrumb: [Top](../../../esoi/README.md) > [Consciousness](../README.md) > Take in requests once

Part of [Consciousness](../README.md)

## [Take in requests once](README.md) ([`take-in-requests-once`](SPECS.md#take-in-requests-once))

**Approach:** For each source Body declares, pull the waiting requests once, attach each to the person it is from, and hand them to the flow.

**Out of scope:** Where requests come from (Body's Intake Sources define the adapters), answering them (the flow does that) and what each person is allowed (Representatives do that).

- **Problems:**
  - **[Requests from unseen places](../SPECS.md#hprob-requests-come-from-places-the-system-cannot-see):** People make requests where they already work (a chat, a task list, the action items of a meeting), and a system that only answers one input cannot take them in, so requests are lost, answered twice or answered to the wrong person.
- **Ideals:**
  - **[Every request taken in once](../SPECS.md#hideal-every-request-is-taken-in-once):** A request made anywhere the system listens is taken in once and attached to the person who made it.
- **Uses:** [Declare and read request sources](../../body/intake_sources/README.md)
- **Used by:** [Align with the people served](../../README.md)
- **Entry call:** `hubofhubs.run("take-in-requests-once", {'person': ''})`
- **Selected implementation:** **[Every Declared Source](SPECS.md#take-in-requests-onceevery_declared_source):** Pulls from each declared source (or the ones named), drops a request with no text, a duplicate and a request from another person, and keeps arrival order.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-take-in-requests-once):** Conformance cases written here over the folder queue: one request per file, duplicates, an empty request, a request of another person. A replay of real decision requests and the requests of a real team would measure effective interaction and awareness; none is in this set. Cannot see: Checks that requests are taken in once and attached, not that a person was well served.
  - **Formula:** [(measurement-harness, 0.5), (scripted-check, 0.5)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
- Implemented by: [`hubofhubs/consciousness/request_intake/__init__.py`](__init__.py), [`hubofhubs/consciousness/request_intake/intake.py`](intake.py), [`hubofhubs/consciousness/request_intake/interface.py`](interface.py), [`docs/reference/work-trace-event.schema.json`](../../../docs/reference/work-trace-event.schema.json), [`hubofhubs/consciousness/__init__.py`](../__init__.py), [`hubofhubs/consciousness/ai_session_experience/__init__.py`](../ai_session_experience/__init__.py), [`hubofhubs/consciousness/ai_session_experience/acp_agent/__init__.py`](../ai_session_experience/acp_agent/__init__.py), [`hubofhubs/consciousness/ai_session_experience/acp_agent/__main__.py`](../ai_session_experience/acp_agent/__main__.py) and 262 more

### Top implementations of Take in requests once

| Implementation | Result | In use |
|---|---|---|
| Every Declared Source (`every_declared_source`) | not measured | selected |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-take-in-requests-once)**. Conformance cases written here over the folder queue: one request per file, duplicates, an empty request, a request of another person.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Every Declared Source](SPECS.md#take-in-requests-onceevery_declared_source)** | `take-in-requests-once:every_declared_source` | Pulls from each declared source (or the ones named), drops a request with no text, a duplicate and a request from another person, and keeps arrival order. | [`intake.py`](intake.py) | selected | [Declare and read request sources](../../body/intake_sources/README.md) |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-take-in-requests-once):** Conformance cases written here over the folder queue: one request per file, duplicates, an empty request, a request of another person. A replay of real decision requests and the requests of a real team would measure effective interaction and awareness; none is in this set. Cannot see: Checks that requests are taken in once and attached, not that a person was well served.

## Where to go next

- Up: [hubofhubs](../../README.md)
- Intent: [Consciousness](../README.md)
- Repository: [top README](../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
