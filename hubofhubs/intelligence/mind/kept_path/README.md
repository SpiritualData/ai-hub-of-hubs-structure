# Continue a path from kept outputs

**Purpose:** Let a person take their time, change their mind or lose the connection without the AI paying twice, or doing twice, what it already did.

Breadcrumb: [Top](../../../../esoi/README.md) > [Intelligence](../../README.md) > [The Mind](../README.md) > Continue a path from kept outputs

Part of [The Mind](../README.md)

## [Continue a path from kept outputs](README.md) ([`continue-a-path-from-kept-outputs`](SPECS.md#continue-a-path-from-kept-outputs))

**Approach:** Keep each step's output under everything that fed it and each write under a claim made before it, so a path that stops goes on from there and a changed answer runs only what rests on it.

**Out of scope:** What the steps are and what they do, which answers to confirm, and showing the questions.

- **Problems:**
  - **[A retry forgets what already worked](../SPECS.md#hprob-a-retry-forgets-what-already-worked):** After an attempt that fell short, a plan is made again for the whole request, so work that succeeded is done twice or the failure is not told to the Planner.
- **Ideals:**
  - **[A retry does only what is left](../SPECS.md#hideal-a-retry-does-only-what-is-left):** A second attempt plans only the pieces the first did not deliver, and says why.
- **Uses:** [Limit confirmations along a path](../../../consciousness/judgment_calls/path_confirmations/README.md)
- **Used by:** [Plan and respond to a request](../../SPECS.md#plan-and-respond-to-a-request)
- **Entry call:** `hubofhubs.run("continue-a-path-from-kept-outputs", {'path': 'demo', 'steps': []})`
- **Selected implementation:** **[Outputs Kept by What Fed Them](SPECS.md#continue-a-path-from-kept-outputskept_by_digest):** Keeps each output under a digest of what fed it and each write under a claim, sweeps the path until only what waits is left, asks once and goes on with the answers. Digests and versions are ESOI's Reuse unchanged outputs; what it adds is the graph, the person's answers, the claims and a store that can be a database.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-continue-a-path-from-kept-outputs):** Thirty paths of four to eleven steps (evaluation/kept_path), each stopped for a person, continued, run again with nothing new and then given one changed answer, by a fresh arm over the same store each time. One number: the mean of the fewest model calls the path allows over the calls made, 0 for a path that makes a write twice or ends with other outputs than a fresh run with the final answers.
  - **Formula:** [(measurement-harness, 0.3333), (scripted-check, 0.3333), (resource-metering, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)**
- Implemented by: [`hubofhubs/intelligence/mind/kept_path/__init__.py`](__init__.py), [`hubofhubs/intelligence/mind/kept_path/continuing.py`](continuing.py), [`hubofhubs/intelligence/mind/kept_path/interface.py`](interface.py), [`hubofhubs/intelligence/mind/kept_path/stores.py`](stores.py), [`hubofhubs/intelligence/mind/kept_path/tests/test_kept_path.py`](tests/test_kept_path.py), [`hubofhubs/intelligence/__init__.py`](../../__init__.py), [`hubofhubs/intelligence/critical_thinking/__init__.py`](../../critical_thinking/__init__.py), [`hubofhubs/intelligence/critical_thinking/approach_choice/__init__.py`](../../critical_thinking/approach_choice/__init__.py) and 430 more

### Top implementations of Continue a path from kept outputs

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Outputs Kept by What Fed Them (`kept_by_digest`) | score 1.00 (30 of 30 cases) | free | selected |
| 2 | Start Over with the Answers (`start_over`) | score 0.30 (0 of 30 cases) | n/a |  |

How sure: the lead of `kept_by_digest` is large enough to expect it on other cases like these.

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-continue-a-path-from-kept-outputs)**. Thirty paths of four to eleven steps (evaluation/kept_path), each stopped for a person, continued, run again with nothing new and then given one changed answer, by a fresh arm over the same store each time.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Outputs Kept by What Fed Them](SPECS.md#continue-a-path-from-kept-outputskept_by_digest)** | `continue-a-path-from-kept-outputs:kept_by_digest` | Keeps each output under a digest of what fed it and each write under a claim, sweeps the path until only what waits is left, asks once and goes on with the answers. Digests and versions are ESOI's Reuse unchanged outputs; what it adds is the graph, the person's answers, the claims and a store that can be a database. | [`continuing.py`](continuing.py) | selected | [Limit confirmations along a path](../../../consciousness/judgment_calls/path_confirmations/README.md) |
| **[Start Over with the Answers](SPECS.md#continue-a-path-from-kept-outputsstart_over)** | `continue-a-path-from-kept-outputs:start_over` | Keeps only the person's answers and runs every step again each time. | [`continuing.py`](continuing.py) |  | none |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-continue-a-path-from-kept-outputs):** Thirty paths of four to eleven steps (evaluation/kept_path), each stopped for a person, continued, run again with nothing new and then given one changed answer, by a fresh arm over the same store each time. One number: the mean of the fewest model calls the path allows over the calls made, 0 for a path that makes a write twice or ends with other outputs than a fresh run with the final answers. (leader `kept_by_digest`, 30 of 30 cases)

## Where to go next

- Up: [hubofhubs](../../../README.md)
- Intent: [The Mind](../README.md)
- Repository: [top README](../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
