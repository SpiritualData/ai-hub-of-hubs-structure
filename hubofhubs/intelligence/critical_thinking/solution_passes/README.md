# Solution Passes

**Purpose:** Make every relevant solution judge a request against its own records, at every level of the hierarchy, so durable memory and expertise are never skipped.

Breadcrumb: [Top](../../../../esoi/README.md) > [How the AI processes information](../../README.md) > [Holding a request to a measure by reasoned judgement](../README.md) > Solution Passes

Part of [Holding a request to a measure by reasoned judgement](../README.md)

## Solution Passes (`solution-passes`)

- Out of scope: Choosing which solutions are relevant and forming their prompts (Relevant Solutions and the Subconscious do that), turning findings into the goal's target (Metric Translation does that), checking the work (Goal Completion does that) and writing records (ESOI Application does that).
- Delegates to: model-plumbing
- Entry call: `hubofhubs.run("solution-passes", ...)`
- Selected implementation: Network passes (`network_passes`)
- Metric: Record-held answers reached and followed, Work done right because each touched solution was considered, at a priced cost
- Implemented by: [`hubofhubs/intelligence/__init__.py`](../../__init__.py), [`hubofhubs/intelligence/critical_thinking/__init__.py`](../__init__.py), [`hubofhubs/intelligence/critical_thinking/decision_check/__init__.py`](../decision_check/__init__.py), [`hubofhubs/intelligence/critical_thinking/decision_check/agreement.py`](../decision_check/agreement.py), [`hubofhubs/intelligence/critical_thinking/decision_check/checks.py`](../decision_check/checks.py), [`hubofhubs/intelligence/critical_thinking/decision_check/interface.py`](../decision_check/interface.py), [`hubofhubs/intelligence/critical_thinking/decision_check/mistakes.py`](../decision_check/mistakes.py), [`hubofhubs/intelligence/critical_thinking/decision_check/remainder.py`](../decision_check/remainder.py) and 329 more

### Top implementations of Solution Passes

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Network passes (`network_passes`) | 91% (10 of 11 cases) | free | selected |

**How it is scored:** Record-held answers reached and followed. Where the right answer to a request depends on a record the consumer's network holds, that record reaches the pass of the solution it belongs to and the pass's verdict follows it.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Network passes | `solution-passes:network_passes` | One cheap pass per relevant solution in parallel on its generated prompt, then parent passes one level at a time that stop at the first scope with no effect on its children's combination, and one narrow pass per dependent; a consumer's own pass replaces the model pass for a solution it names. | [`passes.py`](passes.py) | selected |

## Metrics

- Record-held answers reached and followed (`metric-solution-passes`): Where the right answer to a request depends on a record the consumer's network holds, that record reaches the pass of the solution it belongs to and the pass's verdict follows it. (leader `network_passes`, 10 of 11 cases)
- Work done right because each touched solution was considered, at a priced cost (`metric-solution-passes-work-outcome`): When a piece of work's right result depends on a record a solution's network holds, the work's output uses that record and reaches the right result; when the work concerns no solution, consideration adds nothing; and what that costs in time and model calls is priced in the same number. (leader `network_passes`, 10 of 11 cases)

## Where to go next

- Up: [hubofhubs](../../../README.md)
- Intent: [Holding a request to a measure by reasoned judgement](../README.md)
- Repository: [top README](../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
