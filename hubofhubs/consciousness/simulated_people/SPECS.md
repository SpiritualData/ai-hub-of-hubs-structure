# Specifications of simulated_people

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Consciousness](../SPECS.md#consciousness)

## Problems

### hprob-measurement-waits-for-people

<!-- esoi-base: name=4de05364 description=fbdb8e8d who_has_it=caf1ded9 significance=136e5a08 impediment=4c67065d constraints=d6188f1f workarounds=789406c4 solution_ids=beb0fed6 ideal_ids=bdc7a251 -->

**Name:** Measurements that need people are not run

**Description:** A measurement that needs people (owners who apply a method, delegates who act from a specification, newcomers who read a page) is left unrun because the people cannot be gathered, so whether the work serves people stays unknown.

**Who has it:** Intent owners whose metrics name people, and those who build on results that were never measured.

**Significance:** At one extreme a solution is judged only by its author; at the other, real people's time is spent finding what a simulation would have caught.

**Impediment:** A person's judgement comes from a background nobody wrote down, and one imagined person repeats the view of whoever imagined them.

**Constraints:** Say that a person is simulated wherever their judgement is used. Let a real person's judgement override. Draw the set from a stated population, never from one invented example.

**Workarounds:** The author imagines the reader, one colleague is asked, real people are asked late and rarely.

**Solution ids:**
- [simulate-people-for-measurement](#simulate-people-for-measurement) (Simulate people for measurement)

**Ideal ids:**
- [hideal-present-people](#hideal-present-people) (Present people)

> Not filled in (add a line such as `**Parent problem ids:** text` to fill one): Parent problem ids.

## Ideals

### hideal-present-people

<!-- esoi-base: name=d3451578 principle=78e57328 state_description=c06eace3 hints_of_measurement=211eaf34 problem_ids=19a3f816 solution_ids=beb0fed6 -->

**Name:** Present people

**Principle:** A measurement that concerns people is only as true as the people present in it, and people simulated honestly are present enough to learn from before real ones are asked.

**State description:** Before I ask anyone for an hour of their time, people who differ as my real readers differ have already tried it, and I can read where each one stumbled. When the real people come, they find what the simulated ones could not.

**Hints of measurement:** The share of measurements naming people that hold a result rises, and simulated and real conclusions agree more often where both exist.

**Problem ids:**
- [hprob-measurement-waits-for-people](#hprob-measurement-waits-for-people) (Measurements that need people are not run)

**Solution ids:**
- [simulate-people-for-measurement](#simulate-people-for-measurement) (Simulate people for measurement)

> Not filled in (add a line such as `**Parent ideal ids:** text` to fill one): Parent ideal ids.

## Solutions

### simulate-people-for-measurement

<!-- esoi-base: name=a7efd35b approach=193d9979 purpose=d30014fd description=67ec54e2 out_of_scope=684497a4 measures_of_success=072a6b53 milestones=c7787e36 parameters=9bf3266b inputs=c17bbe37 outputs=cc46dd36 effects=f7090041 usage_notes=bc55486c application_question=ad6b79bf problem_ids=c06b74eb ideal_ids=5bfe3ee5 metric_ids=9605e797 implementations=f20457b9 interface_name=0c9e7b06 selected=76e23ec5 authoritative_metric_id=9605e797 milestones_sentence=d7c4dbd7 -->

> Chosen now: [Cast Spread over Stated Differences](#simulate-people-for-measurementattribute_grid_cast) (it is the one selected and the metric determines it best, 20 of 20 cases).

**Name:** Simulate people for measurement

**Approach:** Cast each person from the stated population and the real examples given, spread the set across the ways such people differ, and have every person act as a Representative of its own.

**Purpose:** Stand in for the people a measurement needs when the real ones cannot be asked.

**Description:** People who cannot be asked, or do not exist yet, take part in a measurement as believable characters: the owner of an intent, a delegate handed someone's specifications, a newcomer who has never seen the system. Each is drawn from a stated population and from real examples where the system has them, so a set of thirty differs the way thirty real people would.

**Out of scope:** Replacing a real person's judgement where one is available, estimating how many people want something, comparing groups of people, showing that there is no problem, holding an identity over time once a person is cast, and judging the work a simulated person produces.

**Measures of success:** A set of simulated people is as varied as the population it stands for, each one stays in character across what it is asked, and what the set concludes agrees with what real people of that kind concluded where both are known.

**Milestones:**
- cast-is-spread [metric=metric-simulated-people@tier-2]
  - **Sentence:** A cast of thirty covers every stated difference of its population and holds no two people alike, checked with no model call.
- one-owner-acts [metric=metric-simulated-people@tier-3]
  - **Sentence:** One simulated intent owner specifies a real intent from start to finish and stays in character, as read by the intent owner.
- thirty-agree-with-real [metric=metric-simulated-people@tier-4]
  - **Sentence:** Thirty simulated people reach the conclusion real people of that kind reached, on cases where the real conclusion is known.

**Parameters:**
- cast_size (how many people are cast, 1 when none is given)
- seed (a seed that casts the same people again, 0 when none is given)

**Inputs:**
- person_kind (the kind of person needed: the role, and the population it is drawn from with the ways its members differ)
- real_examples (real examples, when there are some)
- task (what each person is asked to do)

**Outputs:**
- cast (the cast: each person's background, intent and way of deciding as a Representative declaration marked as simulated)
- answers (each person's answer when asked)

**Effects:**
- model_calls (model calls to write each person and to answer as them)
- no_other_effects (reads and writes nothing else)

**Usage notes:** Use it for a metric tier that names people (one owner, thirty owners, delegates, newcomers). Every judgement a simulated person gives is recorded as simulated, and a real person's judgement overrides it.

**Application question:** How many people do you want to hear from?

**Problem ids:**
- [hprob-measurement-waits-for-people](#hprob-measurement-waits-for-people) (Measurements that need people are not run)
- [hprob-judgement-built-into-each-method-and-product](../../SPECS.md#hprob-judgement-built-into-each-method-and-product) (Judgement built into each method and product)

**Ideal ids:**
- [hideal-present-people](#hideal-present-people) (Present people)
- [hideal-shared-measured-judgement](../../SPECS.md#hideal-shared-measured-judgement) (Shared, measured judgement)

**Metric ids:**
- [metric-simulated-people](#metric-for-simulate-people-for-measurement)

**Implementations:**
- [attribute_grid_cast](#simulate-people-for-measurementattribute_grid_cast) (Cast Spread over Stated Differences)
- [free_cast](#simulate-people-for-measurementfree_cast) (Cast Written in One Pass)

**Interface name:** Casting

**Selected:** [attribute_grid_cast](#simulate-people-for-measurementattribute_grid_cast) (Cast Spread over Stated Differences)

**Authoritative metric id:** [metric-simulated-people](#metric-for-simulate-people-for-measurement)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Knowledge:** text` to fill one): Knowledge, Tags.

## Implementations

### simulate-people-for-measurement:attribute_grid_cast

<!-- esoi-base: name=c9e37937 description=f066d247 advantages=29a8bb15 disadvantages=95931529 artifacts=b608e088 solution_id=beb0fed6 uses_solution_ids=b6c95c58 -->

**Name:** Cast Spread over Stated Differences

**Description:** Lays the stated differences of the population out as a grid, gives each person a cell of their own, and has a model write that person's background, intent and way of deciding from the cell and the real examples given.

**Advantages:** The spread of the set is settled before any model call, so thirty people cannot collapse into one voice.

**Disadvantages:** A difference nobody stated is not represented.

**Artifacts:**
- [hubofhubs/consciousness/simulated_people/attribute_grid_cast.py](attribute_grid_cast.py)

**Solution id:** [simulate-people-for-measurement](#simulate-people-for-measurement) (Simulate people for measurement)

**Uses solution ids:**
- [send-model-calls-through-one-path](../../world/SPECS.md#send-model-calls-through-one-path) (Send model calls through one path)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

### simulate-people-for-measurement:free_cast

<!-- esoi-base: name=b8f4f517 description=51a4feca advantages=a191a55a disadvantages=1f109b23 solution_id=beb0fed6 -->

**Name:** Cast Written in One Pass

**Description:** One model call writes the whole set of people from the description of the population, asked to make them differ.

**Advantages:** Cheapest to run, and may find differences nobody stated.

**Disadvantages:** Nothing holds the set apart, so people tend toward one voice. Not built.

**Solution id:** [simulate-people-for-measurement](#simulate-people-for-measurement) (Simulate people for measurement)

> Not filled in (add a line such as `**Artifacts:** text` to fill one): Artifacts, Uses solution ids, Sub intent.

## Metrics

### Metric for Simulate people for measurement

<!-- esoi-base: purpose=0b22e794 limitations=13fd8892 cascading_conditionals=333984ef formula=644783bf cascading_conditionals_when=27d59730 solution_ids=beb0fed6 measuring_solution_ids=a2f110a0 ideal_ids=bdc7a251 command=de6d4658 -->

**Metric id:** metric-simulated-people · **Measures:** [simulate-people-for-measurement](#simulate-people-for-measurement)

**Formula:** [(measurement-harness, 0.25), (labelled-answer-check, 0.25), (when-metrics-are-run, 0.25), (resource-metering, 0.25)]

> **Measured by:**
>
> - **measurement-harness** ([measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness))
> - **labelled-answer-check** ([labelled-answer-check](../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check))
> - **when-metrics-are-run** ([when-metrics-are-run](../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run))
> - **resource-metering** ([resource-metering](../../self/integrity/measuring_methods/SPECS.md#resource-metering))

**Purpose:** The share of cases passed: a cast spread across the stated differences with no two alike, each person staying in character, and agreement with the real conclusion where one is known. Cannot see: Cannot show agreement where no real conclusion exists. A population described wrongly is simulated faithfully.

**Limitations:** Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:**
- idea [kind=idea | scale=default | tier=1]
  - **When:** a new way of casting is described: rate its specification before it is built
- offline [real=no | gate=all-pass | tier=2]
  - **When:** the arm exists: scripted populations with no model call
- one [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **When:** the offline cases pass: one simulated person does one real piece of work, read by the intent owner
- thirty [sample=sample:30 | real=yes | gate=competitive | tier=4]
  - **When:** one person passed and a metric tier that names thirty people is the next milestone of a solution

**Solution ids:**
- [simulate-people-for-measurement](#simulate-people-for-measurement) (Simulate people for measurement)

**Measuring solution ids:**
- [measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [labelled-answer-check](../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)
- [when-metrics-are-run](../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)
- [resource-metering](../../self/integrity/measuring_methods/SPECS.md#resource-metering)

**Ideal ids:**
- [hideal-present-people](#hideal-present-people) (Present people)

**Command:** esoi run simulated_people --impl attribute_grid_cast

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters, Parent metric ids.
