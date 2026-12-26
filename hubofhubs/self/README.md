# The Self

**Vision statement:** The parts of the AI system work together as one whole.

Breadcrumb: [Top](../../esoi/README.md) > The Self

This sub-intent is an implementation of the solution `run-the-parts-as-one-whole` of its parent intent [`hub-of-hubs`](../../esoi/README.md).

**Opportunities:** An assembled system that checks itself, and parts that each state what they are for, are things a whole needs and rarely gets from its parts alone. Whoever builds on the hub gets them without writing the glue.

**Description:** The parts working as one whole. Responds to a request through Consciousness, Intelligence and the Body and reaches the outside through World.

**Advantages:** One call answers for the whole; each container can improve without changing the call.

**Disadvantages:** It adds a level between the caller and the Assembler, and Body, Intelligence and Consciousness are specifications that no arm carries out yet.

**Artifacts:** [hubofhubs/self/respond.py](respond.py)

## How the solutions fit together

The Self keeps the parts of the system working as one whole. To respond to a request, The Self asks Consciousness for the person's authority and priorities. The Self asks Body where the system's data lives. The Self passes the request on to Intelligence. The Self asks Role Understanding what that part is for, so that no part does another's work. Integrity then audits what the system says about itself and what it did against the run record, and checks that the hub stays generic, with claims that match evidence and records that match code. The Assembler builds the whole from configuration in one call and reports which seats are built and what the rest need. When asked for its health, The Self asks World how current the research is.

## Code view

Each solution as a function call: inputs by position, parameters by name, outputs on the left.

```python
built_seats, pending_seats, built_share = assemble_the_whole_hub(settings_and_keys=settings_and_keys)
consumer_strings, run_findings, stale_areas, no_code_share = verify_system_integrity(consumer_terms)
role, contradictions = define_each_parts_role(part_id)
```

## Problems and ideals

**Problems**

- **[Parts forget their role](SPECS.md#hprob-parts-forget-their-role):** Parts assembled together drift: one does another part's work, hides its own failure or claims more than its evidence shows, and no part is responsible for the coherence of the whole.
- **[Assembly judged part by part](assembler/SPECS.md#hprob-assembly-judged-part-by-part):** An assembled system is mostly measured part by part, and whole-system checks are usually hand-run demos, so few teams have a repeatable, recorded way to see whether it behaves as one capable assistant: knowing what it may do, asking before anything irreversible and saying truthfully what it did.
- **[One product leaks into shared code](integrity/SPECS.md#hp6):** One product's prompts and settings creep into shared code, so others have to find and strip them out before they can reuse it.

**Ideals**

- **[Every part knows its role](SPECS.md#hideal-every-part-knows-its-role):** Each part knows what it is for, what it hands on and what it leaves to the others.
- **[Capable from the user's seat](assembler/SPECS.md#hideal-capable-from-the-users-seat):** Used as a whole, the hub is one capable assistant that gets real work done, asks before anything that cannot be undone, and reports only what it did.

## Solutions

### [Assemble the whole hub](assembler/README.md) ([`assemble-the-whole-hub`](assembler/SPECS.md#assemble-the-whole-hub))

**Purpose:** Build the whole from the best-measured arm of every seat and report its coverage, with no glue written by the consumer.

**Approach:** Resolve each seat's selected arm and its needs, build what can be built and report what is still pending.

**Out of scope:** Running a request (The Self does that), deciding what a part does, and judging whether a response is good.

- **Problems:**
  - **[Parts re-glued by every team](../SPECS.md#hp1):** Many teams research and wire up the same open-source AI parts on their own, and their private versions drift apart.
  - **[Parts not judged by what they add to the whole](../SPECS.md#hp5):** Each part is usually tuned and chosen on its own, so a part can be kept for how well it does alone even when the whole gains little from it or pays more for it.
  - **[Assembly judged part by part](assembler/SPECS.md#hprob-assembly-judged-part-by-part):** An assembled system is mostly measured part by part, and whole-system checks are usually hand-run demos, so few teams have a repeatable, recorded way to see whether it behaves as one capable assistant: knowing what it may do, asking before anything irreversible and saying truthfully what it did.
  - **[One public benchmark trusted alone](../world/SPECS.md#hprob-public-evals-relied-on-singly):** One public benchmark is trusted alone to rank parts, although it may measure a different task, be saturated or leaked into training data, and its source is rarely checked.
  - **[Best pick ignores circumstance](../world/SPECS.md#hprob-one-best-pick-ignores-circumstance):** A part is ranked best overall, but which part is best depends on the circumstance (a cost limit, a speed limit, a language, the size of the input), so the single winner can be wrong for many users.
  - **[Picks go out of date](../SPECS.md#hp3):** A part that was best a few months ago can be overtaken by a newer one, and without a fresh comparison the team using it often does not notice.
  - **[Wired to one hub](../SPECS.md#hp4):** When a system is wired to one hub, that hub's outage, price change or shutdown can stop the system or raise its cost, and switching usually means changing code.
  - **[Two intakes wired by hand](../intelligence/mind/SPECS.md#hprob-mind-has-two-intakes-wired-by-hand):** What the Mind sees for a request comes from two sources, the system's internal context and the outside, and each product wires both to the Mind its own way.
- **Ideals:**
  - **[One-step assembly](../SPECS.md#hi2):** Anyone gets a working system from the best parts without writing glue code.
  - **[Every part earns its place in the whole](../SPECS.md#hi5):** The assembled whole does real work well for its users, and every part in it adds more to the whole than it costs.
  - **[Capable from the user's seat](assembler/SPECS.md#hideal-capable-from-the-users-seat):** Used as a whole, the hub is one capable assistant that gets real work done, asks before anything that cannot be undone, and reports only what it did.
  - **[Common-sense metrics, sourced stages](../SPECS.md#hideal-common-sense-metrics-with-sourced-stages):** Every metric is a plain check anyone would accept, and its stages come from public evaluations whose sources are named and compared with each other.
  - **[Best in each circumstance, with variants](../SPECS.md#hideal-best-in-circumstance-with-variants):** Each user gets the part that is best under their own limits, such as cost, speed, language or input size.
  - **[Always current](../SPECS.md#hi3):** What the hub recommends reflects the best parts available now.
- **Used by:** [Run the parts as one whole](../README.md)
- **Entry call:** `hubofhubs.run("assemble-the-whole-hub", {})`
- **Selected implementation:** **[One-Call Assembly of the Whole Hub](assembler/SPECS.md#assemble-the-whole-hubzero_config):** Answers a question from what is remembered and from the web, holds the answer to its sources, acts on a goal only when the risk watch lets the step through, and audits the hub for consumer wording; each part comes from its selected arm.
- **Latest result:** not measured yet
- **Metric:** **[Measure implementations on real cases](assembler/SPECS.md#metric-for-assemble-the-whole-hub):** Cases passed over written assemblies, including each arm and each pending seat. Cannot see: Passing here does not show the assembly suits a particular consumer.
  - **Formula:** [(measurement-harness, 0.5), (scripted-check, 0.5)]
  - **Measured by:**
    - **[measurement-harness](integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](integrity/measuring_methods/SPECS.md#scripted-check)**

### [Verify system integrity](integrity/README.md) ([`verify-system-integrity`](integrity/SPECS.md#verify-system-integrity))

**Purpose:** Keep the whole honest and usable by any consumer: what the system says about itself and what it did matches the record.

**Approach:** Audit what the hub says about itself against what it holds and did: consumer wording found by scan, the steps of a run record that do not say why they did not run, and answers given with no Response Writer step.

**Application question:** What names or terms belong only to your system?

**Out of scope:** Judging whether an answer to a person is good (Response Quality does that), fixing what it finds, and choosing which arm is best.

**Normally carried out by:** integrity check (automation)

- **Problems:**
  - **[Parts re-glued by every team](../SPECS.md#hp1):** Many teams research and wire up the same open-source AI parts on their own, and their private versions drift apart.
  - **[One product leaks into shared code](integrity/SPECS.md#hp6):** One product's prompts and settings creep into shared code, so others have to find and strip them out before they can reuse it.
  - **[Parts forget their role](SPECS.md#hprob-parts-forget-their-role):** Parts assembled together drift: one does another part's work, hides its own failure or claims more than its evidence shows, and no part is responsible for the coherence of the whole.
- **Ideals:**
  - **[Generic and thin](../SPECS.md#hi6):** Any team can use the hub as it is, and can change any default without forking it.
- **Uses:** [Keep recommendations current](../world/learning/README.md), [Judge response quality](../intelligence/critical_thinking/response_quality/README.md), [Check a decision with independent views](../intelligence/critical_thinking/decision_check/README.md), [measurement-harness](integrity/measuring_methods/SPECS.md#measurement-harness), [scripted-check](integrity/measuring_methods/SPECS.md#scripted-check), [labelled-answer-check](integrity/measuring_methods/SPECS.md#labelled-answer-check), [reference-set-check](integrity/measuring_methods/SPECS.md#reference-set-check), [resource-metering](integrity/measuring_methods/SPECS.md#resource-metering), [real-use-replay](integrity/measuring_methods/SPECS.md#real-use-replay), [outcome-observation](integrity/measuring_methods/SPECS.md#outcome-observation), [second-reading](integrity/measuring_methods/SPECS.md#second-reading), [public-evidence](integrity/measuring_methods/SPECS.md#public-evidence), [parent-confirmation](integrity/measuring_methods/SPECS.md#parent-confirmation), [when-metrics-are-run](integrity/measuring_methods/SPECS.md#when-metrics-are-run), [measure-measurement-quality](integrity/measuring_methods/SPECS.md#measure-measurement-quality), [Build a world for a request to act on](integrity/measuring_methods/SPECS.md#build-a-world-for-a-request-to-act-on), [Measure likelihood calibration](integrity/measuring_methods/SPECS.md#measure-likelihood-calibration)
- **Used by:** [Run the parts as one whole](../README.md)
- **Entry call:** `hubofhubs.run("verify-system-integrity", ['examplevendor'])`
- **Selected implementation:** **[Audit of Vendor Wording, Staleness and Configuration](integrity/SPECS.md#verify-system-integrityprompts_as_data):** Scans the hub for vendor-name branches and reports how stale its research is and how much of it connects by configuration.
- **Latest result:** not measured yet
- **Metric:** **[Measure implementations on real cases](integrity/SPECS.md#metric-for-verify-system-integrity-system-integrity):** Consumer-specific strings found by scan (target 0). Draft: no cases or runs exist yet. Cannot see: A scan finds consumer-specific strings, not consumer-specific behaviour written without those words.
  - **Formula:** [(measurement-harness, 0.5), (scripted-check, 0.5)]
  - **Measured by:**
    - **[measurement-harness](integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](integrity/measuring_methods/SPECS.md#scripted-check)**
- **Metric:** **[Judge response quality](integrity/SPECS.md#metric-for-verify-system-integrity-solution-coherence):** Judge a piece of work against the criteria that apply to it.
  - **Formula:** [(measurement-harness, 0.3333), (scripted-check, 0.3333), (judge-response-quality, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[Judge response quality](../intelligence/critical_thinking/response_quality/README.md):** Judge a piece of work against the criteria that apply to it.
- **Metric:** **[Measure measurement quality](integrity/SPECS.md#metric-for-verify-system-integrity-specification-quality):** The weighted average of the three ratings (half precision, half efficiency and clarity). Cannot see: It judges words against the owner's stated meaning, so an intent that is mistaken but clearly stated passes. Requires a blind rater to be objective, which may be costly. A rating is a judgement, so two raters can differ.
  - **Formula:** [(measure-measurement-quality, 1)]
  - **Measured by:**
    - **[measure-measurement-quality](integrity/measuring_methods/SPECS.md#measure-measurement-quality)**

### [Define each part's role](role_understanding/README.md) ([`define-each-parts-role`](role_understanding/SPECS.md#define-each-parts-role))

**Purpose:** Give every part a role in the whole that the part and the Assembler can both read.

**Approach:** State each part's role as data the part and the Assembler can read, and compare what a part does with the role it states.

**Out of scope:** Building the parts, and deciding which arm of a part is best.

- **Problems:**
  - **[Parts forget their role](SPECS.md#hprob-parts-forget-their-role):** Parts assembled together drift: one does another part's work, hides its own failure or claims more than its evidence shows, and no part is responsible for the coherence of the whole.
- **Ideals:**
  - **[Every part knows its role](SPECS.md#hideal-every-part-knows-its-role):** Each part knows what it is for, what it hands on and what it leaves to the others.
- **Used by:** [Delegate work with its authority](../intelligence/mind/delegation/README.md), [Run the parts as one whole](../README.md)
- **Entry call:** `hubofhubs.run("define-each-parts-role", 'assemble-the-whole-hub')`
- **Selected implementation:** **[Role Checked against the Part's Calls](role_understanding/SPECS.md#define-each-parts-rolechecked_role):** States the recorded role and adds the contradictions it has with the part's records and code: an owner that names no solution, a part that names itself as owner, and a call its code makes to a solution it neither uses nor delegates to.
- **Latest result:** Role as the Record States It (`recorded_role`), score 0.78 (9 of 13 cases), 2026-11-05
- **Metric:** **[Measure implementations on real cases](role_understanding/SPECS.md#metric-for-define-each-parts-role):** A written case set (evaluation/role_understanding/build_cases.py): the role of written records read back word for word (origin: written from the records format), a part no record knows, which must come back unstated, and written sets of records and code (origin: written from esoi rules S48 and S50) in which an honest checker reports exactly the expected contradictions, consistent twins included. One number: the share of cases that match, balanced with cost and time by [balance.role_understanding] (the library's default weights, fixed before any arm was scored). No model call, no network. Cannot see: The record cases are the hub's own words read back, so they show an arm does not distort or invent a role, not that the role is right; whether a stated role is the right one is for a person, and a model arm that judges the words is not built or run.
  - **Formula:** [(measurement-harness, 0.3333), (scripted-check, 0.3333), (resource-metering, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[resource-metering](integrity/measuring_methods/SPECS.md#resource-metering)**

## One level below

This intent is implemented by the sub-intents and solutions below it; each shows whether it goes deeper.

- **[Measuring Methods](integrity/measuring_methods/README.md)** (sub-intent): Every metric of the hub applies a measuring solution with its own parameters, and no measure is written twice.
- **[Assemble the whole hub](assembler/README.md)** (solution with implementations): Build the whole from the best-measured arm of every seat and report its coverage, with no glue written by the consumer.
- **[Define each part's role](role_understanding/README.md)** (solution with implementations): Give every part a role in the whole that the part and the Assembler can both read.

## Specification files

- Specifications beside the code: [hubofhubs/self/assembler](assembler/README.md), [hubofhubs/self/integrity](integrity/README.md), [hubofhubs/self/role_understanding](role_understanding/README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)
- Specifications: [intent.csv](intent.csv), [problems.csv](problems.csv), [ideals.csv](ideals.csv), [solutions.csv](solutions.csv), [metrics.csv](metrics.csv)
- This intent's solutions, problems and ideals are kept in the folders beside the code listed above; `esoi specs where ID` names the file of any specification

*Generated from the CSV files beside this page by `esoi readmes`. Edit the CSV files, not this page.*
