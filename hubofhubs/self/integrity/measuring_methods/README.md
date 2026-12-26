# Measuring Methods

**Vision statement:** Every metric of the hub applies a measuring solution with its own parameters, and no measure is written twice.

Breadcrumb: [Top](../../../../esoi/README.md) > [The Self](../../README.md) > Measuring Methods

This sub-intent is an implementation of the solution `verify-system-integrity` of its parent intent [`self`](../../README.md).

**Opportunities:** A measure improved once reaches every metric that applies it, and a measure that many metrics apply can be found by what it measures. A request that acts on accounts, records or outside services can be measured end to end in a built world with no real system touched.

**Description:** The measuring solutions the hub applies. The hub's measuring hierarchy, mirroring ESOI's Measuring Solutions: it adopts from ESOI each measuring solution that a metric of the hub applies, keeping the ESOI id as the local id, and holds the measuring solutions the hub defines for itself (Built World). The hub's other measuring solutions stay with the runtime parts whose code they are (Response Quality with its model judge and claim-support check, Decision Check) and are named here as the solutions this hierarchy uses.

**Advantages:** Every measure of the hub is found in one place, one definition per way of measuring, with each metric's own answers beside it in the metric's parameters.

**Disadvantages:** Response Quality and Decision Check guard answers at run time as well, so their records stay beside their code in Critical Thinking and this hierarchy refers to them instead of holding them.

**Artifacts:** [hubofhubs/self/integrity/measuring_methods/](.)

## How the solutions fit together

Measuring Solutions adopts, by reference to ESOI, the ways of measuring that the hub's metrics name: Measure implementations on real cases runs a metric's cases, Check promises with scripts, Check answers against labels and Check returned sets against references decide each case, Meter case resources counts what a case costs, Replay real use, Observe outcomes of results and Compare second readings read what people really asked and did, Grade public evidence pools others' results, Confirm against the parent metric holds a part to the whole it serves, Run metrics when they can change a decision bounds what a run may spend and Measure measurement quality rates a measure on a scale. Build a world for a request to act on is the hub's own measure: it builds the accounts, records and outside services a case acts on, so what a request changed can be read from the built state and judged by the scripted checks. Response Quality and Decision Check measure a piece of work and a decision with the judge and the independent checks the hub also uses to guard its answers. System integrity keeps them true to the metrics that name them.

## Code view

Each solution as a function call: inputs by position, parameters by name, outputs on the left.

```python
measurement_harness()
scripted_check()
labelled_answer_check()
reference_set_check()
resource_metering()
real_use_replay()
outcome_observation()
second_reading()
public_evidence()
parent_confirmation()
when_metrics_are_run()
measure_measurement_quality()
case_changes, case_reply = build_a_world_for_a_request_to_act_on(implementation, case_state=case_state, earlier_turns=earlier_turns, expected_changes=expected_changes, forbidden_changes=forbidden_changes, recorded_services=recorded_services, fixed_day=fixed_day)
measure_likelihood_calibration()
```

## Solutions

### [measurement-harness](SPECS.md#measurement-harness) ([`measurement-harness`](SPECS.md#measurement-harness))

- **Used by:** [Verify system integrity](../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** None selected

### [scripted-check](SPECS.md#scripted-check) ([`scripted-check`](SPECS.md#scripted-check))

- **Used by:** [Verify system integrity](../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** None selected

### [labelled-answer-check](SPECS.md#labelled-answer-check) ([`labelled-answer-check`](SPECS.md#labelled-answer-check))

- **Used by:** [Verify system integrity](../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** None selected

### [reference-set-check](SPECS.md#reference-set-check) ([`reference-set-check`](SPECS.md#reference-set-check))

- **Used by:** [Verify system integrity](../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** None selected

### [resource-metering](SPECS.md#resource-metering) ([`resource-metering`](SPECS.md#resource-metering))

- **Used by:** [Verify system integrity](../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** None selected

### [real-use-replay](SPECS.md#real-use-replay) ([`real-use-replay`](SPECS.md#real-use-replay))

- **Used by:** [Verify system integrity](../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** None selected

### [outcome-observation](SPECS.md#outcome-observation) ([`outcome-observation`](SPECS.md#outcome-observation))

- **Used by:** [Verify system integrity](../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** None selected

### [second-reading](SPECS.md#second-reading) ([`second-reading`](SPECS.md#second-reading))

- **Used by:** [Verify system integrity](../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** None selected

### [public-evidence](SPECS.md#public-evidence) ([`public-evidence`](SPECS.md#public-evidence))

- **Used by:** [Verify system integrity](../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** None selected

### [parent-confirmation](SPECS.md#parent-confirmation) ([`parent-confirmation`](SPECS.md#parent-confirmation))

- **Used by:** [Verify system integrity](../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** None selected

### [when-metrics-are-run](SPECS.md#when-metrics-are-run) ([`when-metrics-are-run`](SPECS.md#when-metrics-are-run))

- **Used by:** [Verify system integrity](../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** None selected

### [measure-measurement-quality](SPECS.md#measure-measurement-quality) ([`measure-measurement-quality`](SPECS.md#measure-measurement-quality))

- **Used by:** [Verify system integrity](../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** None selected

### [Build a world for a request to act on](SPECS.md#build-a-world-for-a-request-to-act-on) ([`build-a-world-for-a-request-to-act-on`](SPECS.md#build-a-world-for-a-request-to-act-on))

**Purpose:** Build the accounts, records and outside services a request acts on and run the request end to end in them.

**Approach:** Build the accounts, records and earlier conversation a case needs, run the request through the implementation, and record what changed and the reply.

**Out of scope:** Deciding whether the change was right (a scripted check does that), judging the reply, and reaching a real outside system.

- **Problems:**
  - **[Requests judged by reply, not by what they changed](built_world/SPECS.md#hprob-requests-judged-without-the-world-they-act-on):** A request that acts on accounts, records or outside services is judged by what its reply says it did, because the world it acts on is not there to be read afterwards, so a change that should not have happened goes unseen.
  - **[What a request did outside is taken from its reply](../../../world/SPECS.md#hprob-what-a-request-did-outside-is-taken-from-its-reply):** What the AI did to accounts, records and outside services is read from its own reply, because no built copy of the world it acted on is there to be read afterwards.
- **Ideals:**
  - **[Changes that match the request](built_world/SPECS.md#hideal-what-changed-is-what-was-meant):** What a request did is what changed in the world it acted on, and a measurement reads the change and not the claim.
- **Used by:** [Verify system integrity](../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** **[The Built World](built_world/README.md):** Standing in for the world a request acts on. Builds the accounts, records and outside services a request acts on and runs the request in them.
- **Latest result:** not measured yet
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-build-a-world-for-a-request-to-act-on):** What a request changes in the world built for it matches what must change and nothing that must not. Draft: no cases or runs exist yet. Cannot see: A request that needs a real outside system is measured only against recorded responses.
  - **Formula:** [(measurement-harness, 0.5), (scripted-check, 0.5)]
  - **Measured by:**
    - **[measurement-harness](SPECS.md#measurement-harness)**
      - **Parameters:** Draft, no cases or runs yet. Intended pass rule: what a request changes in the world built for it matches what must change and nothing that must not.
    - **[scripted-check](SPECS.md#scripted-check)**
      - **Parameters:** Promise: the changes the built state shows equal the expected changes and include no forbidden change. No scripts are written yet. A request that needs a real outside system is measured only against recorded responses.

### [Measure likelihood calibration](SPECS.md#measure-likelihood-calibration) ([`measure-likelihood-calibration`](SPECS.md#measure-likelihood-calibration))

- **Used by:** [Verify system integrity](../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** None selected

## One level below

This intent is implemented by the sub-intents and solutions below it; each shows whether it goes deeper. A link to SPECS.md goes to a solution with no page of its own: its full specification, with its implementations, is there.

- **[The Built World](built_world/README.md)** (sub-intent): A request is measured in a built world of accounts, records and outside services, so what it changes can be checked before it touches anything real.
- **[measurement-harness](SPECS.md#measurement-harness)**
- **[scripted-check](SPECS.md#scripted-check)**
- **[labelled-answer-check](SPECS.md#labelled-answer-check)**
- **[reference-set-check](SPECS.md#reference-set-check)**
- **[resource-metering](SPECS.md#resource-metering)**
- **[real-use-replay](SPECS.md#real-use-replay)**
- **[outcome-observation](SPECS.md#outcome-observation)**
- **[second-reading](SPECS.md#second-reading)**
- **[public-evidence](SPECS.md#public-evidence)**
- **[parent-confirmation](SPECS.md#parent-confirmation)**
- **[when-metrics-are-run](SPECS.md#when-metrics-are-run)**
- **[measure-measurement-quality](SPECS.md#measure-measurement-quality)**
- **[Measure likelihood calibration](SPECS.md#measure-likelihood-calibration)**

## Solutions from a library

- [Measure implementations on real cases](../../../../../evolvable-structure/implementations/python/esoi/optimization/README.md) (`measurement-harness`): A metric informs a choice only when its value comes from the implementation as it is truly used. Adopted from the library `esoi`.
- [Check promises with scripts](../../../../../evolvable-structure/implementations/python/esoi/optimization/README.md) (`scripted-check`): Gives a fast, free and repeatable pass or fail on whether a built thing keeps a written promise, with no AI model's judgement involved. Adopted from the library `esoi`.
- [Check answers against labels](../../../../../evolvable-structure/implementations/python/esoi/optimization/README.md) (`labelled-answer-check`): Gives an honest, repeatable accuracy figure for an implementation that answers questions with known correct answers. Adopted from the library `esoi`.
- [Check returned sets against references](../../../../../evolvable-structure/implementations/python/esoi/optimization/README.md) (`reference-set-check`): Gives a pass or fail for each case, so a step that returns a set is judged on what it returned instead of on a general impression. Adopted from the library `esoi`.
- [Meter case resources](../../../../../evolvable-structure/implementations/python/esoi/optimization/README.md) (`resource-metering`): Keeps every case within the time and money the owner accepts, and shows which results were cheap only by chance. Adopted from the library `esoi`.
- [Replay real use](../../../../../evolvable-structure/implementations/python/esoi/optimization/README.md) (`real-use-replay`): Judges a system on requests people really made, taken from a deployment's own record. Adopted from the library `esoi`.
- [Observe outcomes of results](../../../../../evolvable-structure/implementations/python/esoi/optimization/provide_measuring_solutions/measuring/metric_refinement/measurement-quality/likelihood_calibration/README.md) (`outcome-observation`): Gives every measure a ground truth from real use by linking each result to what the person did next: kept it, edited it, undid it or asked again. Adopted from the library `esoi`.
- [Compare second readings](../../../../../evolvable-structure/implementations/python/esoi/optimization/provide_measuring_solutions/measuring/metric_refinement/measurement-quality/README.md) (`second-reading`): Shows whether a reading is reproducible, not whether it is right, so no known correct answer is needed. Adopted from the library `esoi`.
- [Grade public evidence](../../../../../evolvable-structure/implementations/python/esoi/optimization/README.md) (`public-evidence`): Others have often already measured what is about to be paid for, and their findings are evidence once weighed for what they are. Adopted from the library `esoi`.
- [Confirm against the parent metric](../../../../../evolvable-structure/implementations/python/esoi/optimization/README.md) (`parent-confirmation`): Checks the leading implementations of a part against the whole it serves, because the part's own measure can rank them differently from the whole. Adopted from the library `esoi`.
- [Run metrics when they can change a decision](../../../../../evolvable-structure/implementations/python/esoi/optimization/README.md) (`when-metrics-are-run`): Measures only where what may be learned is worth more than the cost, so a measurement that cannot change a decision is declined: one whose outcome is already known, one of an implementation that cannot surpass a result already kept, or one that others have measured well enough. Adopted from the library `esoi`.
- [Measure measurement quality](../../../../../evolvable-structure/implementations/python/esoi/optimization/provide_measuring_solutions/measuring/metric_refinement/measurement-quality/README.md) (`measure-measurement-quality`): A measure is relied on only as far as its result shows whether the solution it measures fulfils its role, and that can be judged from the measure's written specification before anyone runs it. Adopted from the library `esoi`.
- [Measure likelihood calibration](../../../../../evolvable-structure/implementations/python/esoi/optimization/provide_measuring_solutions/measuring/metric_refinement/measurement-quality/likelihood_calibration/README.md) (`measure-likelihood-calibration`): Scores a metric's results against what later happened, so an owner can tell whether a result of 0.75 really is a three in four chance. Adopted from the library `esoi`.

## Specification files

- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)
- Specifications: [intent.csv](intent.csv), [solutions.csv](solutions.csv), [metrics.csv](metrics.csv)

*Generated from the CSV files beside this page by `esoi readmes`. Edit the CSV files, not this page.*
