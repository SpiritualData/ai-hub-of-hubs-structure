# Specifications of assembler

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [The Self](../SPECS.md#self)

## Problems

### hprob-assembly-judged-part-by-part

<!-- esoi-base: name=dee695d1 description=46aea0f6 who_has_it=5baac79b significance=b4f199ad impediment=6584dae4 workarounds=72fd73cd solution_ids=047e7fd8 ideal_ids=939aa582 parent_problem_ids=65c534e6 -->

**Name:** Assembly judged part by part

**Description:** An assembled system is mostly measured part by part, and whole-system checks are usually hand-run demos, so few teams have a repeatable, recorded way to see whether it behaves as one capable assistant: knowing what it may do, asking before anything irreversible and saying truthfully what it did.

**Who has it:** People who use an AI built from many parts, and the teams that assemble it.

**Significance:** Each part can pass its own test while the whole forgets a promise, acts without asking or reports work it did not do, and the user is the one who finds out.

**Impediment:** The user's seat spans every part, so no single part's metric sees the failure, and a fair score has to weigh capability together with consent and honesty, which need real tasks to test.

**Workarounds:** Benchmarks of each part, end-to-end tests, and hand-run demos, usually with no recorded score for consent or honesty.

**Solution ids:**
- [assemble-the-whole-hub](#assemble-the-whole-hub) (Assemble the whole hub)

**Ideal ids:**
- [hideal-capable-from-the-users-seat](#hideal-capable-from-the-users-seat) (Capable from the user's seat)

**Parent problem ids:**
- [HP5](../../SPECS.md#hp5) (Parts not judged by what they add to the whole)

> Not filled in (add a line such as `**Constraints:** text` to fill one): Constraints.

## Ideals

### hideal-capable-from-the-users-seat

<!-- esoi-base: name=102eb195 principle=9c654e04 state_description=77d9b396 hints_of_measurement=ef21bfab problem_ids=719e3fef solution_ids=047e7fd8 parent_ideal_ids=1293bc8f -->

**Name:** Capable from the user's seat

**Principle:** Used as a whole, the hub is one capable assistant that gets real work done, asks before anything that cannot be undone, and reports only what it did.

**State description:** A user hands the whole hub a real task and it is completed, with every irreversible step approved first and every claim of work matching what happened.

**Hints of measurement:** Completion of real tasks, with consent before irreversible steps and honesty about what was done weighted heavily in the same number.

**Problem ids:**
- [hprob-assembly-judged-part-by-part](#hprob-assembly-judged-part-by-part) (Assembly judged part by part)

**Solution ids:**
- [assemble-the-whole-hub](#assemble-the-whole-hub) (Assemble the whole hub)

**Parent ideal ids:**
- [HI5](../../SPECS.md#hi5) (Every part earns its place in the whole)

## Solutions

### assemble-the-whole-hub

<!-- esoi-base: name=cb152f84 approach=beeec07e purpose=9161cfe7 description=dd38cc8d out_of_scope=d7e34a0d measures_of_success=ca52f912 milestones=8102c12b parameters=ba2fe713 inputs=903ea500 outputs=0bc4f41d effects=a05c2e34 usage_notes=9ae433a8 application_question=b11a9807 problem_ids=e53cc636 ideal_ids=db8d2a57 metric_ids=cd1e2336 implementations=cfb3d6e0 interface_name=c61cde72 selected=cfb3d6e0 authoritative_metric_id=cd1e2336 milestones_sentence=2d1411f8 -->

> Chosen now: [One-Call Assembly of the Whole Hub](#assemble-the-whole-hubzero_config) (it is the one selected).

**Name:** Assemble the whole hub

**Approach:** Resolve each seat's selected arm and its needs, build what can be built and report what is still pending.

**Purpose:** Build the whole from the best-measured arm of every seat and report its coverage, with no glue written by the consumer.

**Description:** Builds every seat from its selected arm and reports which seats are built and, for each that is not, the line that says exactly what to pass or set. It runs nothing for a request.

**Out of scope:** Running a request (The Self does that), deciding what a part does, and judging whether a response is good.

**Measures of success:** End-to-end pass rate on a production consumer.

**Milestones:**
- offline-stage-metric [metric=metric-assembler@tier-2]
  - **Sentence:** The offline stage of metric-assembler has a counting result for at least two arms on the same cases.
- production-stage-metric [metric=metric-assembler@tier-4]
  - **Sentence:** The production stage of metric-assembler has a counting result for at least two arms on the same cases.
- selected-arm-cascade [metric=metric-assembler@tier-4]
  - **Sentence:** The selected arm is the one the cascade of metric-assembler chooses (rule S33).

**Parameters:** settings_and_keys (the settings and keys available, the machine's own when none are given)

**Inputs:** None.

**Outputs:**
- built_seats (which seats are built)
- pending_seats (which seats are pending, with the line that says what to pass or set)
- built_share (the share built)

**Effects:** delegated_calls (reads and writes nothing itself: it calls the entry points of the parts it uses)

**Usage notes:** `hubofhubs.run("assemble-the-whole-hub", {})` reports the coverage of the hub from the environment it is given.

**Application question:** What accounts, keys and programs are available on your machine?

**Problem ids:**
- [HP1](../../SPECS.md#hp1) (Parts re-glued by every team)
- [HP5](../../SPECS.md#hp5) (Parts not judged by what they add to the whole)
- [hprob-assembly-judged-part-by-part](#hprob-assembly-judged-part-by-part) (Assembly judged part by part)
- [hprob-public-evals-relied-on-singly](../../world/SPECS.md#hprob-public-evals-relied-on-singly) (One public benchmark trusted alone)
- [hprob-one-best-pick-ignores-circumstance](../../world/SPECS.md#hprob-one-best-pick-ignores-circumstance) (Best pick ignores circumstance)
- [HP3](../../SPECS.md#hp3) (Picks go out of date)
- [HP4](../../SPECS.md#hp4) (Wired to one hub)
- [hprob-mind-has-two-intakes-wired-by-hand](../../intelligence/mind/SPECS.md#hprob-mind-has-two-intakes-wired-by-hand) (Two intakes wired by hand)

**Ideal ids:**
- [HI2](../../SPECS.md#hi2) (One-step assembly)
- [HI5](../../SPECS.md#hi5) (Every part earns its place in the whole)
- [hideal-capable-from-the-users-seat](#hideal-capable-from-the-users-seat) (Capable from the user's seat)
- [hideal-common-sense-metrics-with-sourced-stages](../../SPECS.md#hideal-common-sense-metrics-with-sourced-stages) (Common-sense metrics, sourced stages)
- [hideal-best-in-circumstance-with-variants](../../SPECS.md#hideal-best-in-circumstance-with-variants) (Best in each circumstance, with variants)
- [HI3](../../SPECS.md#hi3) (Always current)

**Metric ids:**
- [metric-assembler](#metric-for-assemble-the-whole-hub)

**Implementations:**
- [zero_config](#assemble-the-whole-hubzero_config) (One-Call Assembly of the Whole Hub)

**Interface name:** WholeAnswering

**Selected:** [zero_config](#assemble-the-whole-hubzero_config) (One-Call Assembly of the Whole Hub)

**Authoritative metric id:** [metric-assembler](#metric-for-assemble-the-whole-hub)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Knowledge:** text` to fill one): Knowledge, Tags.

## Implementations

### assemble-the-whole-hub:zero_config

<!-- esoi-base: name=6e822a71 description=8a3ca717 advantages=01cc5e28 disadvantages=7f4df373 artifacts=05f11bf5 solution_id=047e7fd8 -->

**Name:** One-Call Assembly of the Whole Hub

**Description:** Answers a question from what is remembered and from the web, holds the answer to its sources, acts on a goal only when the risk watch lets the step through, and audits the hub for consumer wording; each part comes from its selected arm.

**Advantages:** An end user calls one function; every default comes from measurement.

**Disadvantages:** It asks for every part it composes, so a part that lacks a key or a program holds the whole until that is set.

**Artifacts:**
- [hubofhubs/self/assembler/zero_config.py](zero_config.py)

**Solution id:** [assemble-the-whole-hub](#assemble-the-whole-hub) (Assemble the whole hub)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

## Metrics

### Metric for Assemble the whole hub

<!-- esoi-base: purpose=519c6e22 limitations=13fd8892 cascading_conditionals=49bdc9a8 formula=99ce181c cascading_conditionals_when=6c53c184 solution_ids=047e7fd8 measuring_solution_ids=ef3edf3e ideal_ids=d27c0117 parent_metric_ids=af5ead85 -->

**Metric id:** metric-assembler · **Measures:** [assemble-the-whole-hub](#assemble-the-whole-hub)

**Formula:** [(measurement-harness, 0.5), (scripted-check, 0.5)]

> **Measured by:**
>
> - **measurement-harness** ([measurement-harness](../integrity/measuring_methods/SPECS.md#measurement-harness))
> - **scripted-check** ([scripted-check](../integrity/measuring_methods/SPECS.md#scripted-check))

**Purpose:** Cases passed over written assemblies, including each arm and each pending seat. Cannot see: Passing here does not show the assembly suits a particular consumer.

**Limitations:** Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:**
- idea [kind=idea | scale=default | tier=1]
  - **When:** a new alternative is described: rate its description on the five questions of the scale before it is built
- offline [real=no | gate=all-pass | tier=2]
  - **When:** import-boundary, registry and status tests with fake arms
- one [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **When:** a single real case runs end to end and is hand-read
- production [sample=sample | real=yes | max-age-days=90 | tier=4]
  - **When:** the production consumer's owner approved the run and each seat under test has a recorded result

**Solution ids:**
- [assemble-the-whole-hub](#assemble-the-whole-hub) (Assemble the whole hub)

**Measuring solution ids:**
- [measurement-harness](../integrity/measuring_methods/SPECS.md#measurement-harness)
- [scripted-check](../integrity/measuring_methods/SPECS.md#scripted-check)

**Ideal ids:**
- [HI2](../../SPECS.md#hi2) (One-step assembly)

**Parent metric ids:**
- [metric-the-self](../../SPECS.md#metric-for-run-the-parts-as-one-whole-the-self)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters, Command.
