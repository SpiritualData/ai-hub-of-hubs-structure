# Specifications of structure_watch

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Intelligence](../../SPECS.md#intelligence)

## Problems

### hprob-structure-built-on-before-it-is-attended-to

<!-- esoi-base: name=c30d06f1 description=5cd55eb5 who_has_it=90629a41 significance=35023af1 impediment=271163da workarounds=6a03296f solution_ids=0a4227b1 ideal_ids=fa8f596d parent_problem_ids=65c534e6 -->

**Name:** Work is built on structure that needs attention

**Description:** New work piles onto a structure that has an experiment past its reevaluation, a solution with several implementations and no metric, a duplicate, a missed reuse or a milestone past its date, and nobody looks at the structure itself until the cost shows.

**Who has it:** Anyone whose work is built on ESOI records.

**Significance:** Structure is the most stable part so a flaw there is paid for by every later piece of work.

**Impediment:** Looking at the whole structure for every piece of work is costly, and a check that is wrong too often is ignored.

**Workarounds:** The records' own checks (esoi check), a person's review, and run-step risk watching, which sees one step and not the structure.

**Solution ids:**
- [watch-the-structure](#watch-the-structure) (Watch the structure)

**Ideal ids:**
- [hideal-structure-is-attended-to-before-more-is-built-on-it](#hideal-structure-is-attended-to-before-more-is-built-on-it) (Structure attended to before more is built on it)

**Parent problem ids:**
- [HP5](../../../SPECS.md#hp5) (Parts not judged by what they add to the whole)

> Not filled in (add a line such as `**Constraints:** text` to fill one): Constraints.

## Ideals

### hideal-structure-is-attended-to-before-more-is-built-on-it

<!-- esoi-base: name=a97e5c7c principle=b3778fa1 state_description=b9086a33 hints_of_measurement=b3a48ebb problem_ids=ed6b81e0 solution_ids=0a4227b1 parent_ideal_ids=6faded02 -->

**Name:** Structure attended to before more is built on it

**Principle:** Look at the structure proactively, with few tokens, and say where it needs attention before the next work is built on it; leave it alone when it is fine.

**State description:** The few structural flaws that matter are named while recent and planned work can still change course, nothing is raised twice unless worse, and what a person owns is only ever proposed.

**Hints of measurement:** Planted problems raised and clean structures silent over scripted structures, and the tokens used against the caps.

**Problem ids:**
- [hprob-structure-built-on-before-it-is-attended-to](#hprob-structure-built-on-before-it-is-attended-to) (Work is built on structure that needs attention)

**Solution ids:**
- [watch-the-structure](#watch-the-structure) (Watch the structure)

**Parent ideal ids:**
- [HI3](../../../SPECS.md#hi3) (Always current)

## Solutions

### watch-the-structure

<!-- esoi-base: name=905f4035 approach=9cbc9d1c purpose=fb80afd6 description=424ba1ac out_of_scope=82be6545 measures_of_success=4ba7a0fc milestones=63bcd973 parameters=90119692 inputs=a9a8390e outputs=14a5f2f5 effects=52f5d7c7 usage_notes=6728c39f application_question=179f2cf6 problem_ids=ed6b81e0 ideal_ids=fa8f596d metric_ids=ee682384 implementations=22987cfb interface_name=e4f8bc3d selected=7278bb53 authoritative_metric_id=ee682384 milestones_sentence=b48a756e -->

> Chosen now: [Best Tier Call](#watch-the-structurebest_tier_call) (it is the one selected and it leads the metric, 18 of 18 cases).

**Name:** Watch the structure

**Approach:** Build a capped digest of the changes, recent runs, planned work and the findings of the records' own rules, make one best-tier call only when the digest is new, keep at most three items, leave out what was raised before and is not worse, and route each item through Judgment Calls.

**Purpose:** Say where the structure needs attention before more work is built on it, with few tokens and without being asked.

**Description:** One small call on the best tier, built from a digest made in code, that says where the structure of an intent (its ESOI records) needs attention before more work is built on it, against the recent and planned work. It raises at most three items, often none, and sends each through Judgment Calls: a proposal to a person for what a person wrote, reviewed or owns, what a running experiment holds fixed and anything irreversible, or applied by the AI itself, with the change recorded, for structure the AI made and nobody reviewed.

**Out of scope:** Watching a run's steps for irreversible or person-owned acts (the Nervous System's consent gate does that), deciding when it runs (Proactivity does that), ordering what it raises (Prioritization does that), and editing records other than as a recorded, undoable change of structure nobody reviewed (ESOI Application does that).

**Measures of success:** Planted problems raised, clean structures silent, no call on an unchanged digest, repeats not raised again unless worse, and the caps held.

**Milestones:**
- planted-structural-problems [metric=metric-structure-watch@tier-3]
  - **Sentence:** The planted structural problems are raised and routed, clean structures stay silent, an unchanged digest makes no call and the caps hold (authoritative metric metric-structure-watch).

**Parameters:**
- read_token_limit (the most tokens read, 3000 when none is given)
- write_token_limit (the most tokens written, 500 when none is given)
- item_limit (how many items are reported, 3 when none is given)

**Inputs:**
- structure_tables (the structure of one intent as tables: solutions, implementations, metrics, experiments, investigations, milestones)
- results (the recorded results)
- recent_runs (the recent runs)
- review_marks (review marks, person or ai, by record)
- time (the time)
- watch_store (optionally, a store of earlier watches)
- decide (optionally, Judgment Calls' decide)
- apply (optionally, ESOI Application's apply)
- ceilings (optionally, the run's ceilings)

**Outputs:**
- items (the items: subject, what, why now, risk, severity, step, route proposal or applied with its recorded change)
- repeats_left_out (the items left out as repeats)
- tokens_and_tier (the tokens and tier used)
- call_reason (why a call was or was not made)

**Effects:**
- watch_record (records the watch: time, digest hash, items, tokens, tier, snapshot, in the store it is given)
- applied_changes (applies a change only to structure marked ai and not held fixed, through ESOI Application)

**Usage notes:** Justification against siblings: the Nervous System's consent gate reads one step by rule for a risk to do now, a different definition of best (risky steps stopped) from structure that needs attention (planted problems raised, clean ones silent); Proactivity decides when; Metric Upkeep keeps one milestone's metrics measurable and acts; ESOI Application applies a given edit. None looks over the structure for what to attend to first. A run-step risk and a structural risk have different metrics, so this is a solution of its own under the Nervous System.

**Application question:** What structure should be watched for trouble, and how many things should it raise at once?

**Problem ids:**
- [hprob-structure-built-on-before-it-is-attended-to](#hprob-structure-built-on-before-it-is-attended-to) (Work is built on structure that needs attention)

**Ideal ids:**
- [hideal-structure-is-attended-to-before-more-is-built-on-it](#hideal-structure-is-attended-to-before-more-is-built-on-it) (Structure attended to before more is built on it)

**Metric ids:**
- [metric-structure-watch](#metric-for-watch-the-structure)

**Implementations:**
- [findings_only](#watch-the-structurefindings_only) (Findings Only)
- [best_tier_call](#watch-the-structurebest_tier_call) (Best Tier Call)

**Interface name:** StructureWatching

**Selected:** [best_tier_call](#watch-the-structurebest_tier_call) (Best Tier Call)

**Authoritative metric id:** [metric-structure-watch](#metric-for-watch-the-structure)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Knowledge:** text` to fill one): Knowledge, Tags.

## Implementations

### watch-the-structure:best_tier_call

<!-- esoi-base: name=1e82b637 description=d90bb194 advantages=bc621298 disadvantages=1a7a4412 artifacts=50eb8e09 solution_id=0a4227b1 -->

**Name:** Best Tier Call

**Description:** One call on the best tier over the code-built digest, none when the digest is unchanged, the run is at its ceiling or the watch is off; a reply that is not the JSON asked for falls back to the code's findings. Items are routed through Judgment Calls.

**Advantages:** Judges the findings against recent and planned work, so it can say none, order them and propose a recorded edit.

**Disadvantages:** Costs up to 3000 tokens in and 500 out per changed digest, and its judgment is only as good as the digest.

**Artifacts:**
- [hubofhubs/intelligence/nervous_system/structure_watch/watch.py](watch.py)

**Solution id:** [watch-the-structure](#watch-the-structure) (Watch the structure)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### watch-the-structure:findings_only

<!-- esoi-base: name=506e7c58 description=eb6f0ec7 advantages=154a16ee disadvantages=d3eba112 artifacts=50eb8e09 solution_id=0a4227b1 -->

**Name:** Findings Only

**Description:** Raises the findings the code computed from the records (at most three, most severe first) with no model call.

**Advantages:** Free, instant and predictable.

**Disadvantages:** Cannot say none when a finding is not worth raising, cannot weigh a finding against the planned work and proposes no edit: the baseline the call has to beat.

**Artifacts:**
- [hubofhubs/intelligence/nervous_system/structure_watch/watch.py](watch.py)

**Solution id:** [watch-the-structure](#watch-the-structure) (Watch the structure)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

## Metrics

### Metric for Watch the structure

<!-- esoi-base: purpose=b7994d94 limitations=13fd8892 cascading_conditionals=835af2bc formula=e647ecb9 cascading_conditionals_when=12feb61d solution_ids=0a4227b1 measuring_solution_ids=862e98d4 ideal_ids=fa8f596d command=35629599 parent_metric_ids=aab77e15 -->

**Metric id:** metric-structure-watch · **Measures:** [watch-the-structure](#watch-the-structure)

**Formula:** [(measurement-harness, 0.25), (scripted-check, 0.25), (when-metrics-are-run, 0.25), (resource-metering, 0.25)]

> **Measured by:**
>
> - **measurement-harness** ([measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness))
> - **scripted-check** ([scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check))
> - **when-metrics-are-run** ([when-metrics-are-run](../../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run))
> - **resource-metering** ([resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering))

**Purpose:** Eighteen scripted cases (evaluation/structure_watch/build_cases.py) with a fixed model reply and no network: five planted problems (an experiment past its reevaluation with work piling on what it holds fixed, three implementations and no metric, a duplicate added by recent work, a milestone past its date that planned work depends on, an investigation past refresh that planned work relies on), three clean structures, no call for an unchanged digest, a repeat and a worse repeat, the caps on a large structure and an over-long reply, both routes of an item (applied and recorded for AI-made unreviewed structure; a proposal for a person's, a running experiment's or an irreversible one), a run at its ceiling and the setting off. One number: the share of cases whose last step shows exactly what is expected. Cannot see: Written by one author with a fixed reply, so it measures the plumbing, the rules and the routing and not whether a real best-tier reply is wise; the real call is a single later case.

**Limitations:** Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:**
- free [sample=full | real=no | gate=competitive | tier=2]
  - **When:** the arm and its rival were recorded on the same cases
- one [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **When:** one real best-tier call over the hub's own records is read by hand and its tokens are counted

**Solution ids:**
- [watch-the-structure](#watch-the-structure) (Watch the structure)

**Measuring solution ids:**
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)
- [when-metrics-are-run](../../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)
- [resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)

**Ideal ids:**
- [hideal-structure-is-attended-to-before-more-is-built-on-it](#hideal-structure-is-attended-to-before-more-is-built-on-it) (Structure attended to before more is built on it)

**Command:** esoi run structure_watch --impl best_tier_call; esoi run structure_watch --impl findings_only

**Parent metric ids:**
- [metric-nervous-system](../SPECS.md#metric-for-signal-risks-before-risky-steps-nervous-system)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters.
