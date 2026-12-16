# Specifications of research_freshness_reader

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Awareness of the outside and interaction with it](../../SPECS.md#world)

## Problems

### hprob-research-dates-are-read-by-hand

<!-- esoi-base: name=67d99784 description=062bd14e who_has_it=12074c87 significance=76ae33e2 impediment=6ce952c9 workarounds=a2a794a9 solution_ids=143c45b3 ideal_ids=6faded02 parent_problem_ids=727330a2 -->

**Name**: Research dates read by hand

**Description**: How old each area's research is has to be worked out by hand, so stale recommendations go unnoticed.

**Who has it**: Anyone who relies on the hub's recommendations.

**Significance**: A recommendation can be months out of date and still be followed.

**Impediment**: The dates sit in many rows and each area has its own bar.

**Workarounds**: Reading the registry by eye.

**Solution ids**:
- [research-freshness-reader](#research-freshness-reader) (Research Freshness Reader)

**Ideal ids**:
- [HI3](../../../SPECS.md#hi3) (Always current)

**Parent problem ids**:
- [HP3](../../../SPECS.md#hp3) (Picks go out of date)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints.

## Solutions

### research-freshness-reader

<!-- esoi-base: name=73a32341 description=64323689 purpose=42e0408b approach=7a139a88 out_of_scope=9f264dbc measures_of_success=d8dcacaf milestones=910e48d0 parameters=fc3adfc8 inputs=0b64294f outputs=8b51287c effects=903ea500 usage_notes=7894080d application_question=08deb39c problem_ids=cebe1797 ideal_ids=6faded02 metric_ids=dc18afbb implementations=8917e386 interface_name=19580f87 selected=8917e386 authoritative_metric_id=dc18afbb milestones_sentence=eacf94bc -->

> Chosen now: [Registry date scan](#research-freshness-readerregistry_scan) (it is the one selected and the metric determines it best, 41 of 41 cases).

**Name**: Research Freshness Reader

**Description**: Reads the date each area of the registry was last researched and reports its age against a 90 day bar, naming the stale areas.

**Purpose**: Read the registry's recorded dates and report how old each area's research is.

**Approach**: Read the recorded research dates and report the days since each.

**Out of scope**: Deciding which areas to research again (Learning does that) and doing the research.

**Measures of success**: Every area's research age is read correctly.

**Milestones**:
- offline-stage-metric [metric=metric-research-freshness-reader@tier-2]
  - **Sentence**: The offline stage of metric-research-freshness-reader has a counting result for the arm.

**Parameters**: Today's date (the current date when none is given).

**Inputs**: An ISO date, or the registry facts together with a consumer's connections.

**Outputs**: Days since the date, or the combined freshness reading with the stale areas named.

**Effects**: None.

**Usage notes**: The default arm needs nothing from the consumer.

**Application question**: What connections does your system use, and from what date should their research be judged?

**Problem ids**:
- [HP3](../../../SPECS.md#hp3) (Picks go out of date)
- [hprob-research-dates-are-read-by-hand](#hprob-research-dates-are-read-by-hand) (Research dates read by hand)

**Ideal ids**:
- [HI3](../../../SPECS.md#hi3) (Always current)

**Metric ids**:
- [metric-research-freshness-reader](#metric-research-freshness-reader)

**Implementations**:
- [registry_scan](#research-freshness-readerregistry_scan) (Registry date scan)

**Interface name**: FreshnessReading

**Selected**: [registry_scan](#research-freshness-readerregistry_scan) (Registry date scan)

**Authoritative metric id**: [metric-research-freshness-reader](#metric-research-freshness-reader)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Knowledge**: text` to fill one): Knowledge, Tags, Change driver, Delegates to.

## Implementations

### research-freshness-reader:registry_scan

<!-- esoi-base: solution_id=143c45b3 name=3c5a6d7d description=24c484c1 advantages=6c125c6e disadvantages=83bab7d7 artifacts=7b4bb000 -->

**Solution id**: [research-freshness-reader](#research-freshness-reader) (Research Freshness Reader)

**Name**: Registry date scan

**Description**: Reads the last researched date of each area in the registry and reports days since, with a 90 day staleness bar and the stale areas.

**Advantages**: Free, offline and deterministic.

**Disadvantages**: Reads the date someone recorded, not the quality of the research.

**Artifacts**:
- [hubofhubs/world/learning/research_freshness_reader/registry.py](registry.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

## Metrics

### metric-research-freshness-reader

<!-- esoi-base: record=2d5b816f cascading_conditionals=4a64665a cascading_conditionals_when=76c48baa solution_ids=143c45b3 measuring_solution_ids=3fbb6d3b parameters=1518338b ideal_ids=6faded02 command=c1fbeea5 parent_metric_ids=5fd725ae -->

**Name**:

**Purpose**:

**Record**: Cases passed over a fixed set of registry dates, including edge dates. Cannot see: Reads the recorded date, not whether the recommendation is still the best.

**Cascading conditionals**:
- offline [sample=full | real=no | gate=all-pass | tier=2]
  - **When**: tests/test_status.py and tests/test_registry.py pass on a fake registry

**Solution ids**:
- [research-freshness-reader](#research-freshness-reader) (Research Freshness Reader)

**Measuring solution ids**:
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)
- [resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)

**Parameters**: {"measurement-harness": "A case passes when each area's research age is read correctly and areas older than 90 days are named stale, over a fixed set of registry dates including edge dates.", "scripted-check": "Promise: the age read from the recorded date, and stale named after 90 days. One script per registry date, edge dates included. Held-out scripts, written after the implementation last changed by someone other than its implementer: none recorded yet. A script that involves timing, injected failure or concurrency is repeated and fails if its runs disagree. A clause with no script is reported.", "resource-metering": "Per case at most $0.001 and 1 seconds ([balance.stay_current] in esoi.toml); an arm that spends the whole of either gets zero for it."}

**Ideal ids**:
- [HI3](../../../SPECS.md#hi3) (Always current)

**Command**: esoi run stay_current --impl registry_scan

**Parent metric ids**:
- [metric-model-tier-chooser](../../model_plumbing/model_tier_chooser/SPECS.md#metric-model-tier-chooser)
- [metric-learning](../SPECS.md#metric-learning)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration.
