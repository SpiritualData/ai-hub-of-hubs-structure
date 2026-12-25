# Specifications of research_freshness_reader

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [The World](../../SPECS.md#world)

## Problems

### hprob-research-dates-are-read-by-hand

<!-- esoi-base: name=67d99784 description=062bd14e who_has_it=12074c87 significance=76ae33e2 impediment=6ce952c9 workarounds=a2a794a9 solution_ids=1520e9a3 ideal_ids=6faded02 parent_problem_ids=727330a2 -->

**Name:** Research dates read by hand

**Description:** How old each area's research is has to be worked out by hand, so stale recommendations go unnoticed.

**Who has it:** Anyone who relies on the hub's recommendations.

**Significance:** A recommendation can be months out of date and still be followed.

**Impediment:** The dates sit in many rows and each area has its own bar.

**Workarounds:** Reading the registry by eye.

**Solution ids:**
- [report-research-freshness](#report-research-freshness) (Report research freshness)

**Ideal ids:**
- [HI3](../../../SPECS.md#hi3) (Always current)

**Parent problem ids:**
- [HP3](../../../SPECS.md#hp3) (Picks go out of date)

> Not filled in (add a line such as `**Constraints:** text` to fill one): Constraints.

## Solutions

### report-research-freshness

<!-- esoi-base: name=c24f9051 approach=7a139a88 purpose=42e0408b description=64323689 out_of_scope=9f264dbc measures_of_success=d8dcacaf milestones=910e48d0 parameters=ac816fde inputs=c3f1d4dd outputs=edbcd683 effects=903ea500 usage_notes=7894080d application_question=08deb39c operator=2ce0f271 problem_ids=cebe1797 ideal_ids=6faded02 metric_ids=dc18afbb implementations=8917e386 interface_name=19580f87 selected=8917e386 authoritative_metric_id=dc18afbb milestones_sentence=eacf94bc -->

> Chosen now: [Registry Date Scan](#report-research-freshnessregistry_scan) (it is the one selected and the metric determines it best, 41 of 41 cases).

**Name:** Report research freshness

**Approach:** Read the recorded research dates and report the days since each.

**Purpose:** Read the registry's recorded dates and report how old each area's research is.

**Description:** Reads the date each area of the registry was last researched and reports its age against a 90 day bar, naming the stale areas.

**Out of scope:** Deciding which areas to research again (Learning does that) and doing the research.

**Measures of success:** Every area's research age is read correctly.

**Milestones:**
- offline-stage-metric [metric=metric-research-freshness-reader@tier-2]
  - **Sentence:** The offline stage of metric-research-freshness-reader has a counting result for the arm.

**Parameters:** today (today's date, the current date when none is given)

**Inputs:**
- iso_date (an ISO date)
- registry_facts (the registry facts)
- consumer_connections (a consumer's connections, with the registry facts)

**Outputs:**
- days_since (days since the date)
- freshness_reading (the combined freshness reading with the stale areas named)

**Effects:** None.

**Usage notes:** The default arm needs nothing from the consumer.

**Application question:** What connections does your system use, and from what date should their research be judged?

**Operator:** registry scan (automation)

**Problem ids:**
- [HP3](../../../SPECS.md#hp3) (Picks go out of date)
- [hprob-research-dates-are-read-by-hand](#hprob-research-dates-are-read-by-hand) (Research dates read by hand)

**Ideal ids:**
- [HI3](../../../SPECS.md#hi3) (Always current)

**Metric ids:**
- [metric-research-freshness-reader](#metric-for-report-research-freshness)

**Implementations:**
- [registry_scan](#report-research-freshnessregistry_scan) (Registry Date Scan)

**Interface name:** FreshnessReading

**Selected:** [registry_scan](#report-research-freshnessregistry_scan) (Registry Date Scan)

**Authoritative metric id:** [metric-research-freshness-reader](#metric-for-report-research-freshness)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Knowledge:** text` to fill one): Knowledge, Tags.

## Implementations

### report-research-freshness:registry_scan

<!-- esoi-base: name=0912f9c8 description=24c484c1 advantages=6c125c6e disadvantages=83bab7d7 artifacts=7b4bb000 solution_id=1520e9a3 -->

**Name:** Registry Date Scan

**Description:** Reads the last researched date of each area in the registry and reports days since, with a 90 day staleness bar and the stale areas.

**Advantages:** Free, offline and deterministic.

**Disadvantages:** Reads the date someone recorded, not the quality of the research.

**Artifacts:**
- [hubofhubs/world/learning/research_freshness_reader/registry.py](registry.py)

**Solution id:** [report-research-freshness](#report-research-freshness) (Report research freshness)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

## Metrics

### Metric for Report research freshness

<!-- esoi-base: purpose=2d5b816f limitations=13fd8892 cascading_conditionals=4a64665a formula=1f00d1f7 cascading_conditionals_when=76c48baa solution_ids=1520e9a3 measuring_solution_ids=3fbb6d3b ideal_ids=6faded02 command=c1fbeea5 parent_metric_ids=5fd725ae -->

**Metric id:** metric-research-freshness-reader · **Measures:** [report-research-freshness](#report-research-freshness)

**Formula:** [(measurement-harness, 0.3333), (scripted-check, 0.3333), (resource-metering, 0.3333)]

> **Measured by:**
>
> - **measurement-harness** ([measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness))
> - **scripted-check** ([scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check))
> - **resource-metering** ([resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering))

**Purpose:** Cases passed over a fixed set of registry dates, including edge dates. Cannot see: Reads the recorded date, not whether the recommendation is still the best.

**Limitations:** Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:**
- offline [sample=full | real=no | gate=all-pass | tier=2]
  - **When:** tests/test_status.py and tests/test_registry.py pass on a fake registry

**Solution ids:**
- [report-research-freshness](#report-research-freshness) (Report research freshness)

**Measuring solution ids:**
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)
- [resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)

**Ideal ids:**
- [HI3](../../../SPECS.md#hi3) (Always current)

**Command:** esoi run stay_current --impl registry_scan

**Parent metric ids:**
- [metric-model-tier-chooser](../../model_plumbing/model_tier_chooser/SPECS.md#metric-for-choose-a-model-for-each-tier-model-tier-chooser)
- [metric-learning](../SPECS.md#metric-for-keep-recommendations-current-learning)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters.
