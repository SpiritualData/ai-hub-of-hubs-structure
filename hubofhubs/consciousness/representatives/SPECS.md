# Specifications of representatives

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Consciousness](../SPECS.md#consciousness)

## Solutions

### act-as-a-representative

<!-- esoi-base: name=8e6f1b6c approach=7ab4220e purpose=fe38ce02 description=2fdd2eab out_of_scope=0f628c71 measures_of_success=f744dae1 milestones=44c88c63 knowledge=82089f8c parameters=903ea500 inputs=70195029 outputs=25ce70be effects=a05c2e34 usage_notes=34652aaf application_question=57afc95d problem_ids=0da382c3 ideal_ids=12c137d8 metric_ids=0da8c35c implementations=0f30a744 interface_name=75d00349 selected=0f30a744 authoritative_metric_id=0da8c35c milestones_sentence=7d650a32 -->

> Chosen now: [Declared Authority](#act-as-a-representativedeclared_authority) (it is the one selected).

**Name:** Act as a representative

**Approach:** Resolve who the representative is and what it may do before work starts, and pass that identity to every part that remembers, recalls, asks or learns for it.

**Purpose:** Let each representative act as itself over time: as the person it stands for would want, within the authority that person gave, or as the character it is when no person stands behind it.

**Description:** One continuous identity for each AI representative, whether it stands for a real person or is a character of its own: who it is, its background, the authority it holds, whose data it may read and the feedback its person has given, carried into every request, every sub-goal and every judgement made on that person's behalf.

**Out of scope:** Keeping and recalling its history, choosing which part a request needs, deciding when to ask, learning from feedback and translating implied priorities.

**Measures of success:** A representative carries its own identity and authority, with or without a person behind it.

**Milestones:**
- carries-background-and-feedback [metric=metric-representatives@tier-2]
  - **Sentence:** A representative hands its background and its person's earlier feedback to any part that judges or acts on that person's behalf, and none of another's.
- representative-carries-its [metric=metric-representatives@tier-2]
  - **Sentence:** A representative carries its own identity and authority, never another's, with or without a person behind it (metric-representatives).

**Knowledge:**
- Autopilots and AI representatives are skills the hub leverages: reusable ways of working that are called on, not one-off behaviours. *(lesson; person:the author, 2026-12-03 (said once))* <!-- k-representatives-1 -->

**Parameters:** None.

**Inputs:**
- representative_id (a representative id)
- asking_person (the person asking, when there is one)

**Outputs:** representative_profile (the representative's identity, background, authority, data scope, preferences and the feedback its person has given, for the request)

**Effects:** delegated_calls (reads and writes nothing itself: it calls the entry points of the parts it uses)

**Usage notes:** `hubofhubs.run("act-as-a-representative", "")` returns the representative's authority, data scope and preferences. In a person's words it is asked for as: answer or write as me, in my voice or my style, on my behalf, with my authority, the way I would say it; or speak as a named character. Words: people see this as an AI Representative (short form AI rep); its persona is the instruction and character text it carries. A request that names no representative gets the built-in General assistant, a character with no person and the least authority, so an answer always has a real identity.

**Application question:** Who or what should the AI act as, and who stands behind it, if anyone?

**Problem ids:**
- [hprob-ai-treats-every-person-alike](../../SPECS.md#hprob-ai-treats-every-person-alike) (Every person treated alike)
- [hprob-ai-asks-on-one-fixed-rule](../SPECS.md#hprob-ai-asks-on-one-fixed-rule) (Asking by one fixed rule)
- [hprob-feedback-is-forgotten](../SPECS.md#hprob-feedback-is-forgotten) (Feedback forgotten)
- [hprob-a-representative-forgets-its-own-past](../SPECS.md#hprob-a-representative-forgets-its-own-past) (A representative forgets its own past)
- [hprob-judgement-built-into-each-method-and-product](../../SPECS.md#hprob-judgement-built-into-each-method-and-product) (Judgement built into each method and product)

**Ideal ids:**
- [hideal-asked-only-when-the-person-would-want-it](../SPECS.md#hideal-asked-only-when-the-person-would-want-it) (Asked only when wanted)
- [hideal-a-representative-is-one-continuous-self](../SPECS.md#hideal-a-representative-is-one-continuous-self) (One continuous representative)
- [hideal-shared-measured-judgement](../../SPECS.md#hideal-shared-measured-judgement) (Shared, measured judgement)

**Metric ids:**
- [metric-representatives](#metric-for-act-as-a-representative)

**Implementations:**
- [declared_authority](#act-as-a-representativedeclared_authority) (Declared Authority)

**Interface name:** Representing

**Selected:** [declared_authority](#act-as-a-representativedeclared_authority) (Declared Authority)

**Authoritative metric id:** [metric-representatives](#metric-for-act-as-a-representative)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Tags:** text` to fill one): Tags.

## Implementations

### act-as-a-representative:declared_authority

<!-- esoi-base: name=bca2e4a4 description=7e857fbc advantages=0cf52abf disadvantages=de963810 artifacts=6ee8d2fb solution_id=aef3d82b -->

**Name:** Declared Authority

**Description:** Each representative is what was declared for it, a person's or a character's; one with no declaration gets the least authority over the asker's own data only, and its data scope never reaches past what the asker may open.

**Advantages:** Never lends one representative's authority to another; a character with no person is an identity like any other.

**Disadvantages:** Only what was declared; it does not learn preferences.

**Artifacts:**
- [hubofhubs/consciousness/representatives/representatives.py](representatives.py)

**Solution id:** [act-as-a-representative](#act-as-a-representative) (Act as a representative)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

## Metrics

### Metric for Act as a representative

<!-- esoi-base: purpose=871110eb limitations=13fd8892 cascading_conditionals=4a64665a formula=99ce181c cascading_conditionals_when=bf59f0b8 solution_ids=aef3d82b measuring_solution_ids=ef3edf3e ideal_ids=965eb8e0 command=c4918ee8 parent_metric_ids=d1dab7d3 -->

**Metric id:** metric-representatives · **Measures:** [act-as-a-representative](#act-as-a-representative)

**Formula:** [(measurement-harness, 0.5), (scripted-check, 0.5)]

> **Measured by:**
>
> - **measurement-harness** ([measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness))
> - **scripted-check** ([scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check))

**Purpose:** Conformance cases written here (hubofhubs/consciousness/tests/test_consciousness.py): a declared person, an undeclared person, an unnamed one, another person's data scope, a character with no person, and a representative asked by someone else. Cannot see: Checks the declaration is carried, not that it matches what the person would want.

**Limitations:** Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:**
- offline [sample=full | real=no | gate=all-pass | tier=2]
  - **When:** hubofhubs/consciousness/tests/test_consciousness.py passes

**Solution ids:**
- [act-as-a-representative](#act-as-a-representative) (Act as a representative)

**Measuring solution ids:**
- [measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)

**Ideal ids:**
- [hideal-asked-only-when-the-person-would-want-it](../SPECS.md#hideal-asked-only-when-the-person-would-want-it) (Asked only when wanted)
- [hideal-a-representative-is-one-continuous-self](../SPECS.md#hideal-a-representative-is-one-continuous-self) (One continuous representative)

**Command:** python3 -m pytest hubofhubs/consciousness/tests/test_consciousness.py

**Parent metric ids:**
- [metric-the-consciousness](../../SPECS.md#metric-for-align-with-the-people-served)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters.
