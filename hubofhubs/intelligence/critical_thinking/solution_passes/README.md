# Pass requests through every relevant solution

**Purpose:** Make every relevant solution judge a request against its own records, at every level of the hierarchy, so durable memory and expertise are never skipped.

Breadcrumb: [Top](../../../../esoi/README.md) > [Intelligence](../../README.md) > [Critical Thinking](../README.md) > Pass requests through every relevant solution

Part of [Critical Thinking](../README.md)

## [Pass requests through every relevant solution](README.md) ([`pass-requests-through-every-relevant-solution`](SPECS.md#pass-requests-through-every-relevant-solution))

**Approach:** Run one pass per relevant solution in parallel on its generated prompt, climb the scopes above one level at a time until a scope finds no effect on how its children combine, ask each dependent whether what it relies on still holds, and cap depth and calls without ever cutting a relevant solution's own pass.

**Out of scope:** Choosing which solutions are relevant and forming their prompts (Relevant Solutions and the Subconscious do that), turning findings into the goal's target (Metric Translation does that), checking the work (Goal Completion does that) and writing records (ESOI Application does that).

- **Problems:**
  - **[Solution skipped or judged broadly](../SPECS.md#hprob-solution-skipped-or-judged-broadly):** Work that touches several solutions is judged in one broad pass from general knowledge, or a relevant solution, a scope above it or a solution relying on it is never considered at all.
- **Ideals:**
  - **[Each solution considered on its own records](../SPECS.md#hideal-each-solution-considered-on-its-own-records):** Every relevant solution, every scope above it that the change affects and every solution relying on it gets its own consideration, reading its own records first.
- **Uses:** [Send model calls through one path](../../../world/SPECS.md#send-model-calls-through-one-path)
- **Used by:** [Think critically about a request](../../SPECS.md#think-critically-about-a-request)
- **Entry call:** `hubofhubs.run("pass-requests-through-every-relevant-solution", ...)`
- **Selected implementation:** **[Network Passes](SPECS.md#pass-requests-through-every-relevant-solutionnetwork_passes):** One cheap pass per relevant solution in parallel on its generated prompt, then parent passes one level at a time that stop at the first scope with no effect on its children's combination, and one narrow pass per dependent; a consumer's own pass replaces the model pass for a solution it names.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-pass-requests-through-every-relevant-solution-solution-passes):** Per arm and knowledge mode (retrieved, all, none), the share of flow cases (evaluation/solution_passes) whose deciding record is in a considered solution's prompt (free) and whose pass cites it and reaches the expected verdict (real), with calls per case. Cannot see: The cases are written on the hub's own public records; a consumer's records may hold the deciding fact in a shape no case has.
  - **Formula:** [(measurement-harness, 0.3333), (reference-set-check, 0.3333), (when-metrics-are-run, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[reference-set-check](../../../self/integrity/measuring_methods/SPECS.md#reference-set-check)**
    - **[when-metrics-are-run](../../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)**
- **Metric:** **[Judge response quality](SPECS.md#metric-for-pass-requests-through-every-relevant-solution-solution-passes-work-outcome):** Judge a piece of work against the criteria that apply to it.
  - **Formula:** [(measurement-harness, 0.2), (judge-response-quality, 0.2), (check-a-decision-with-independent-views, 0.2), (resource-metering, 0.2), (when-metrics-are-run, 0.2)]
  - **Measured by:**
    - **[measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[Judge response quality](../response_quality/README.md):** Judge a piece of work against the criteria that apply to it.
    - **[Check a decision with independent views](../decision_check/README.md):** Give a draft decision to small independent checks that check each other's work, within a declared number of calls.
    - **[resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)**
    - **[when-metrics-are-run](../../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)**
- Implemented by: [`hubofhubs/intelligence/critical_thinking/solution_passes/__init__.py`](__init__.py), [`hubofhubs/intelligence/critical_thinking/solution_passes/approach_choice.py`](approach_choice.py), [`hubofhubs/intelligence/critical_thinking/solution_passes/depth.py`](depth.py), [`hubofhubs/intelligence/critical_thinking/solution_passes/interface.py`](interface.py), [`hubofhubs/intelligence/critical_thinking/solution_passes/passes.py`](passes.py), [`hubofhubs/intelligence/critical_thinking/solution_passes/solution_run.py`](solution_run.py), [`hubofhubs/intelligence/critical_thinking/solution_passes/tests/test_approach_choice.py`](tests/test_approach_choice.py), [`hubofhubs/intelligence/critical_thinking/solution_passes/tests/test_solution_passes.py`](tests/test_solution_passes.py) and 417 more

### Top implementations of Pass requests through every relevant solution

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Network Passes (`network_passes`) | 91% (10 of 11 cases) | free | selected |

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-pass-requests-through-every-relevant-solution-solution-passes)**. Per arm and knowledge mode (retrieved, all, none), the share of flow cases (evaluation/solution_passes) whose deciding record is in a considered solution's prompt (free) and whose pass cites it and reaches the expected verdict (real), with calls per case.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Network Passes](SPECS.md#pass-requests-through-every-relevant-solutionnetwork_passes)** | `pass-requests-through-every-relevant-solution:network_passes` | One cheap pass per relevant solution in parallel on its generated prompt, then parent passes one level at a time that stop at the first scope with no effect on its children's combination, and one narrow pass per dependent; a consumer's own pass replaces the model pass for a solution it names. | [`passes.py`](passes.py) | selected | [Send model calls through one path](../../../world/SPECS.md#send-model-calls-through-one-path) |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-pass-requests-through-every-relevant-solution-solution-passes):** Per arm and knowledge mode (retrieved, all, none), the share of flow cases (evaluation/solution_passes) whose deciding record is in a considered solution's prompt (free) and whose pass cites it and reaches the expected verdict (real), with calls per case. Cannot see: The cases are written on the hub's own public records; a consumer's records may hold the deciding fact in a shape no case has. (leader `network_passes`, 10 of 11 cases)
- **[Judge response quality](SPECS.md#metric-for-pass-requests-through-every-relevant-solution-solution-passes-work-outcome):** Judge a piece of work against the criteria that apply to it. (leader `network_passes`, 10 of 11 cases)

## Where to go next

- Up: [hubofhubs](../../../README.md)
- Intent: [Critical Thinking](../README.md)
- Repository: [top README](../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
