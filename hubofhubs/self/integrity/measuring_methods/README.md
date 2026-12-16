# Naming the ways of measuring that the hub's metrics use

**Vision statement:** Each metric of the hub says how it is measured by naming the shared ways of measuring that carry it out and answering their questions, so no way of measuring is written again for each metric.

Breadcrumb: [Top](../../../../esoi/README.md) > [The parts working as one whole](../../README.md) > Naming the ways of measuring that the hub's metrics use

This sub-intent is an implementation of the solution `system-integrity` of its parent intent [`self`](../../README.md). Opportunities: A metric that scores cases, runs scripted checks or reads a set of returned items reuses the way of measuring that ESOI already defines for it, and a change to that way of measuring reaches every metric that names it.

## How the solutions fit together

Measuring Methods adopts, by reference to ESOI, the ways of measuring that the hub's metrics name: Real measurement runs a metric's cases, Scripted check, Labelled-answer check and Reference-set check decide each case, Resource metering counts what a case costs, Real-use replay, Outcome observation and Second reading read what people really asked and did, Public evidence pools others' results, Parent confirmation holds a part to the whole it serves, Measurement policy bounds what a run may spend and Measurement quality rates a measure on a scale. Integrity keeps them true to the metrics that name them.

## One level below

This intent is implemented by the sub-intents and solutions below it; each shows whether it goes deeper.

- measurement-harness (solution with no page of its own, its implementations are in this intent's specifications)
- scripted-check (solution with no page of its own, its implementations are in this intent's specifications)
- labelled-answer-check (solution with no page of its own, its implementations are in this intent's specifications)
- reference-set-check (solution with no page of its own, its implementations are in this intent's specifications)
- resource-metering (solution with no page of its own, its implementations are in this intent's specifications)
- real-use-replay (solution with no page of its own, its implementations are in this intent's specifications)
- outcome-observation (solution with no page of its own, its implementations are in this intent's specifications)
- second-reading (solution with no page of its own, its implementations are in this intent's specifications)
- public-evidence (solution with no page of its own, its implementations are in this intent's specifications)
- parent-confirmation (solution with no page of its own, its implementations are in this intent's specifications)
- when-metrics-are-run (solution with no page of its own, its implementations are in this intent's specifications)
- measure-measurement-quality (solution with no page of its own, its implementations are in this intent's specifications)

## Solutions at a glance

| Solution | Handle | Entry call | Selected implementation | Metric |
|---|---|---|---|---|
| measurement-harness | `measurement-harness` | no entry declared | none selected | none yet |
| scripted-check | `scripted-check` | no entry declared | none selected | none yet |
| labelled-answer-check | `labelled-answer-check` | no entry declared | none selected | none yet |
| reference-set-check | `reference-set-check` | no entry declared | none selected | none yet |
| resource-metering | `resource-metering` | no entry declared | none selected | none yet |
| real-use-replay | `real-use-replay` | no entry declared | none selected | none yet |
| outcome-observation | `outcome-observation` | no entry declared | none selected | none yet |
| second-reading | `second-reading` | no entry declared | none selected | none yet |
| public-evidence | `public-evidence` | no entry declared | none selected | none yet |
| parent-confirmation | `parent-confirmation` | no entry declared | none selected | none yet |
| when-metrics-are-run | `when-metrics-are-run` | no entry declared | none selected | none yet |
| measure-measurement-quality | `measure-measurement-quality` | no entry declared | none selected | none yet |

## Solutions from a library

- [Real measurement](../../../../../evolvable-structure/implementations/python/esoi/optimization/README.md) (`measurement-harness`): A metric informs a choice only when its value comes from the implementation as it is truly used. Adopted from the library `esoi`.
- [Scripted check](../../../../../evolvable-structure/implementations/python/esoi/optimization/README.md) (`scripted-check`): Decides, for each situation, whether what is run (a component, the workspace an agent finished, or the built world after a request has run) keeps its written promise (a contract, or a task's proof). Adopted from the library `esoi`.
- [Labelled-answer check](../../../../../evolvable-structure/implementations/python/esoi/optimization/README.md) (`labelled-answer-check`): Scores an implementation's answers against labelled cases and the answers the labellers accept, and, for one that learns from labelled cases, only on cases it did not learn from, so the result predicts new cases. Adopted from the library `esoi`.
- [Reference-set check](../../../../../evolvable-structure/implementations/python/esoi/optimization/README.md) (`reference-set-check`): Decides whether a returned set holds every item that was needed, nothing that is forbidden, and no more than can be used. Adopted from the library `esoi`.
- [Resource metering](../../../../../evolvable-structure/implementations/python/esoi/optimization/README.md) (`resource-metering`): Counts what each case costs in time, model calls and money, and fails a case that exceeds the bounds a person will wait and pay for. Adopted from the library `esoi`.
- [Real-use replay](../../../../../evolvable-structure/implementations/python/esoi/optimization/README.md) (`real-use-replay`): Judges a system's handling of what people really asked, request by request, without moving their words outside the deployment that holds them. Adopted from the library `esoi`.
- [Outcome observation](../../../../../evolvable-structure/implementations/python/esoi/optimization/metric_refinement/measurement-quality/likelihood_calibration/README.md) (`outcome-observation`): Records what a person actually did with a result (kept it, edited it, undid it, asked again), as the real-use ground truth a measure is tested against. Adopted from the library `esoi`.
- [Second reading](../../../../../evolvable-structure/implementations/python/esoi/optimization/metric_refinement/measurement-quality/README.md) (`second-reading`): Shows how far a reading (a label, a grade, a verdict) repeats, by how often a second, independent reader gives the same one. Adopted from the library `esoi`.
- [Public evidence](../../../../../evolvable-structure/implementations/python/esoi/optimization/README.md) (`public-evidence`): Others have often already measured what one is about to pay to measure, and what they found is evidence when it is weighed for what it is. Adopted from the library `esoi`.
- [Parent confirmation](../../../../../evolvable-structure/implementations/python/esoi/optimization/README.md) (`parent-confirmation`): Holds a part to the whole it serves, so a part's gain that costs the whole is never selected. Adopted from the library `esoi`.
- [Measurement policy](../../../../../evolvable-structure/implementations/python/esoi/optimization/README.md) (`when-metrics-are-run`): A measurement is worth making only where what may be learned from it is worth more than it costs, so whether and when each metric is run is itself decided with care. Adopted from the library `esoi`.
- [Measurement quality](../../../../../evolvable-structure/implementations/python/esoi/optimization/metric_refinement/measurement-quality/README.md) (`measure-measurement-quality`): Carries out metric-measurement-quality for measure-rating. Adopted from the library `esoi`.

## Where to go next

- Parent intent: [The parts working as one whole](../../README.md)
- Repository: [top README](../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)
- Specifications: [intent.csv](intent.csv), [solutions.csv](solutions.csv)

---

## The full specifications

### Solutions

| Solution | Handle | Selected | Metric |
|---|---|---|---|
| measurement-harness | `measurement-harness` | none selected | none yet |
| scripted-check | `scripted-check` | none selected | none yet |
| labelled-answer-check | `labelled-answer-check` | none selected | none yet |
| reference-set-check | `reference-set-check` | none selected | none yet |
| resource-metering | `resource-metering` | none selected | none yet |
| real-use-replay | `real-use-replay` | none selected | none yet |
| outcome-observation | `outcome-observation` | none selected | none yet |
| second-reading | `second-reading` | none selected | none yet |
| public-evidence | `public-evidence` | none selected | none yet |
| parent-confirmation | `parent-confirmation` | none selected | none yet |
| when-metrics-are-run | `when-metrics-are-run` | none selected | none yet |
| measure-measurement-quality | `measure-measurement-quality` | none selected | none yet |


*Generated from the CSV files beside this page by `esoi readmes`. Edit the CSV files, not this page.*
