# Declare and read request sources

**Purpose:** Let a system say where its requests come from and read them, without the hub being written for that system.

Breadcrumb: [Top](../../../esoi/README.md) > [The Body](../README.md) > Declare and read request sources

Part of [The Body](../README.md)

## [Declare and read request sources](README.md) ([`declare-and-read-request-sources`](SPECS.md#declare-and-read-request-sources))

**Approach:** Offer one adapter shape for a source of requests (list the sources, pull what waits at one, each handed over once) and let a system declare its own adapter; the hub ships a folder queue.

**Out of scope:** Deciding who a request is from and what to do with it (Request Intake and the flow do that) and reading or writing the system's other data (Internal Context does that).

- **Problems:**
  - **[Requests from unseen places](../../consciousness/SPECS.md#hprob-requests-come-from-places-the-system-cannot-see):** People make requests where they already work (a chat, a task list, the action items of a meeting), and a system that only answers one input cannot take them in, so requests are lost, answered twice or answered to the wrong person.
  - **[System context not declared](../SPECS.md#hprob-system-context-not-declared):** A system's own knowledge, in its internal APIs, databases and local files, cannot be offered to the AI without code written for that system.
- **Ideals:**
  - **[Every request taken in once](../../consciousness/SPECS.md#hideal-every-request-is-taken-in-once):** A request made anywhere the system listens is taken in once and attached to the person who made it.
- **Used by:** [Take in requests once](../../consciousness/request_intake/README.md), [Fit the hub to a system](../../README.md)
- **Entry call:** `hubofhubs.run("declare-and-read-request-sources", {'source': '', 'limit': 10})`
- **Selected implementation:** **[Folder of Queued Requests](SPECS.md#declare-and-read-request-sourcesfolder_queue):** Requests queued as JSON files in one folder, taken oldest first and removed once taken so each is handed over once.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-declare-and-read-request-sources):** Conformance cases written here over a folder of queued requests. A second consumer's adapter scored by that consumer's code is needed to measure how little code a new source takes. Cannot see: One adapter shape (a folder of files); a chat or a task list is a researched candidate with no arm yet.
  - **Formula:** [(measurement-harness, 0.5), (scripted-check, 0.5)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
- Implemented by: [`hubofhubs/body/intake_sources/__init__.py`](__init__.py), [`hubofhubs/body/intake_sources/context_update_state.py`](context_update_state.py), [`hubofhubs/body/intake_sources/drive_comments.py`](drive_comments.py), [`hubofhubs/body/intake_sources/interface.py`](interface.py), [`hubofhubs/body/intake_sources/managed_blocks.py`](managed_blocks.py), [`hubofhubs/body/intake_sources/queue.py`](queue.py), [`hubofhubs/body/intake_sources/tests/test_context_update_state.py`](tests/test_context_update_state.py), [`hubofhubs/body/intake_sources/tests/test_drive_comments.py`](tests/test_drive_comments.py) and 111 more

### Top implementations of Declare and read request sources

| Implementation | Result | In use |
|---|---|---|
| Folder of Queued Requests (`folder_queue`) | not measured | selected |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-declare-and-read-request-sources)**. Conformance cases written here over a folder of queued requests.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Folder of Queued Requests](SPECS.md#declare-and-read-request-sourcesfolder_queue)** | `declare-and-read-request-sources:folder_queue` | Requests queued as JSON files in one folder, taken oldest first and removed once taken so each is handed over once. | [`queue.py`](queue.py) | selected | none |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-declare-and-read-request-sources):** Conformance cases written here over a folder of queued requests. A second consumer's adapter scored by that consumer's code is needed to measure how little code a new source takes. Cannot see: One adapter shape (a folder of files); a chat or a task list is a researched candidate with no arm yet.

## Where to go next

- Up: [hubofhubs](../../README.md)
- Intent: [The Body](../README.md)
- Repository: [top README](../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
