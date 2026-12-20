# Report research freshness

**Purpose:** Read the registry's recorded dates and report how old each area's research is.

Breadcrumb: [Top](../../../../esoi/README.md) > [Awareness of the Outside and Interaction with It](../../README.md) > [Keep recommendations current](../README.md) > Report research freshness

Part of [Keep recommendations current](../README.md)

## [Report research freshness](README.md) (`research-freshness-reader`)

**Approach:** Read the recorded research dates and report the days since each.

**Application question:** What connections does your system use, and from what date should their research be judged?

**Out of scope:** Deciding which areas to research again (Learning does that) and doing the research.

- **Problems:**
  - **[Picks go out of date](../../../SPECS.md#hp3):** A part that was best a few months ago can be overtaken by a newer one, and without a fresh comparison the team using it often does not notice.
  - **[Research dates read by hand](SPECS.md#hprob-research-dates-are-read-by-hand):** How old each area's research is has to be worked out by hand, so stale recommendations go unnoticed.
- **Ideals:**
  - **[Always current](../../../SPECS.md#hi3):** What the hub recommends reflects the best parts available now.
- **Used by:** [Keep recommendations current](../README.md), [Bring in the outside world](../../../README.md)
- **Entry call:** `hubofhubs.run("research-freshness-reader", '2026-10-01')`
- **Selected implementation:** **[Registry Date Scan](SPECS.md#research-freshness-readerregistry_scan):** Reads the last researched date of each area in the registry and reports days since, with a 90 day staleness bar and the stale areas.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-report-research-freshness):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.3333), (scripted-check, 0.3333), (resource-metering, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)**
- Implemented by: [`docs/explanation/compared.md`](../../../../docs/explanation/compared.md), [`docs/explanation/glossary.md`](../../../../docs/explanation/glossary.md), [`docs/explanation/how-we-measure.md`](../../../../docs/explanation/how-we-measure.md), [`docs/explanation/layout-of-the-hub.md`](../../../../docs/explanation/layout-of-the-hub.md), [`docs/explanation/muscle-memory-and-its-analogy.md`](../../../../docs/explanation/muscle-memory-and-its-analogy.md), [`docs/explanation/neural-pathways-and-its-analogy.md`](../../../../docs/explanation/neural-pathways-and-its-analogy.md), [`docs/explanation/public-evidence.md`](../../../../docs/explanation/public-evidence.md), [`docs/explanation/resolution-design.md`](../../../../docs/explanation/resolution-design.md) and 297 more

### Top implementations of Report research freshness

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Registry Date Scan (`registry_scan`) | 100% (41 of 41 cases) | free | selected |

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-report-research-freshness)**. Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Registry Date Scan](SPECS.md#research-freshness-readerregistry_scan)** | `research-freshness-reader:registry_scan` | Reads the last researched date of each area in the registry and reports days since, with a 90 day staleness bar and the stale areas. | [`registry.py`](registry.py) | selected | none |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-report-research-freshness):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use. (leader `registry_scan`, 41 of 41 cases)

## Problems

- **[Research dates read by hand](SPECS.md#hprob-research-dates-are-read-by-hand):** How old each area's research is has to be worked out by hand, so stale recommendations go unnoticed.

## Where to go next

- Up: [hubofhubs/world/learning](../README.md)
- Intent: [Awareness of the Outside and Interaction with It](../../README.md)
- Repository: [top README](../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
