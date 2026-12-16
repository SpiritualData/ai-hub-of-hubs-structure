# Specifications of representatives

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Adapting to the humans the system works with](../SPECS.md#consciousness)

## Solutions

### representatives

<!-- esoi-base: name=adf62c91 description=2fdd2eab purpose=fe38ce02 approach=7ab4220e out_of_scope=0f628c71 measures_of_success=f744dae1 milestones=44c88c63 parameters=903ea500 inputs=f8f14bcc outputs=e3834a07 effects=f798d6d9 usage_notes=744660f9 application_question=57afc95d problem_ids=0da382c3 ideal_ids=12c137d8 metric_ids=0da8c35c implementations=0f30a744 interface_name=75d00349 selected=0f30a744 authoritative_metric_id=0da8c35c delegates_to=1edc87a7 milestones_sentence=7d650a32 -->

> Chosen now: [Declared authority](#representativesdeclared_authority) (it is the one selected).

**Name**: Representatives

**Description**: One continuous identity for each AI representative, whether it stands for a real person or is a character of its own: who it is, its background, the authority it holds, whose data it may read and the feedback its person has given, carried into every request, every sub-goal and every judgement made on that person's behalf.

**Purpose**: Let each representative act as itself over time: as the person it stands for would want, within the authority that person gave, or as the character it is when no person stands behind it.

**Approach**: Resolve who the representative is and what it may do before work starts, and pass that identity to every part that remembers, recalls, asks or learns for it.

**Out of scope**: Keeping and recalling its history, choosing which part a request needs, deciding when to ask, learning from feedback and translating implied priorities.

**Measures of success**: A representative carries its own identity and authority, with or without a person behind it.

**Milestones**:
- carries-background-and-feedback [metric=metric-representatives@tier-2]
  - **Sentence**: A representative hands its background and its person's earlier feedback to any part that judges or acts on that person's behalf, and none of another's.
- representative-carries-its [metric=metric-representatives@tier-2]
  - **Sentence**: A representative carries its own identity and authority, never another's, with or without a person behind it (metric-representatives).

**Parameters**: None.

**Inputs**: A representative id, and the person asking when there is one.

**Outputs**: The representative's identity, background, authority, data scope, preferences and the feedback its person has given, for the request.

**Effects**: Reads and writes nothing itself: it calls the entry points of the parts it uses.

**Usage notes**: `hubofhubs.run("representatives", "")` returns the representative's authority, data scope and preferences. In a person's words it is asked for as: answer or write as me, in my voice or my style, on my behalf, with my authority, the way I would say it; or speak as a named character. Words: people see this as an AI Representative (short form AI rep); its persona is the instruction and character text it carries. A request that names no representative gets the built-in General assistant, a character with no person and the least authority, so an answer always has a real identity.

**Application question**: Who or what should the AI act as, and who stands behind it, if anyone?

**Problem ids**:
- [hprob-ai-treats-every-person-alike](../../SPECS.md#hprob-ai-treats-every-person-alike) (Every person treated alike)
- [hprob-ai-asks-on-one-fixed-rule](../SPECS.md#hprob-ai-asks-on-one-fixed-rule) (Asking by one fixed rule)
- [hprob-feedback-is-forgotten](../SPECS.md#hprob-feedback-is-forgotten) (Feedback forgotten)
- [hprob-a-representative-forgets-its-own-past](../SPECS.md#hprob-a-representative-forgets-its-own-past) (A representative forgets its own past)
- [hprob-judgement-built-into-each-method-and-product](../../SPECS.md#hprob-judgement-built-into-each-method-and-product) (Judgement built into each method and product)

**Ideal ids**:
- [hideal-asked-only-when-the-person-would-want-it](../SPECS.md#hideal-asked-only-when-the-person-would-want-it) (Asked only when wanted)
- [hideal-a-representative-is-one-continuous-self](../SPECS.md#hideal-a-representative-is-one-continuous-self) (One continuous representative)
- [hideal-shared-measured-judgement](../../SPECS.md#hideal-shared-measured-judgement) (Shared, measured judgement)

**Metric ids**:
- [metric-representatives](#metric-representatives)

**Implementations**:
- [declared_authority](#representativesdeclared_authority) (Declared authority)

**Interface name**: Representing

**Selected**: [declared_authority](#representativesdeclared_authority) (Declared authority)

**Authoritative metric id**: [metric-representatives](#metric-representatives)

**Delegates to**:
- [judgment-calls](../judgment_calls/SPECS.md#judgment-calls) (Judgment Calls)
- [feedback-learning](../feedback_learning/SPECS.md#feedback-learning) (Feedback Learning)
- [prioritization](../prioritization/SPECS.md#prioritization) (Prioritization)
- [long-term-memory](../../intelligence/higher_mind/long_term_memory/SPECS.md#long-term-memory) (Long-Term Memory)
- [context-retriever](../../intelligence/subconscious/context_retriever/SPECS.md#context-retriever) (Context Retriever)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Knowledge**: text` to fill one): Knowledge, Tags, Change driver.

## Implementations

### representatives:declared_authority

<!-- esoi-base: solution_id=22d19eff name=fa079913 description=7e857fbc advantages=0cf52abf disadvantages=de963810 artifacts=6ee8d2fb -->

**Solution id**: [representatives](#representatives) (Representatives)

**Name**: Declared authority

**Description**: Each representative is what was declared for it, a person's or a character's; one with no declaration gets the least authority over the asker's own data only, and its data scope never reaches past what the asker may open.

**Advantages**: Never lends one representative's authority to another; a character with no person is an identity like any other.

**Disadvantages**: Only what was declared; it does not learn preferences.

**Artifacts**:
- [hubofhubs/consciousness/representatives/representatives.py](representatives.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

## Metrics

### metric-representatives

<!-- esoi-base: record=871110eb cascading_conditionals=4a64665a cascading_conditionals_when=bf59f0b8 solution_ids=22d19eff measuring_solution_ids=ef3edf3e parameters=086071ce ideal_ids=965eb8e0 command=c4918ee8 parent_metric_ids=d1dab7d3 -->

**Name**:

**Purpose**:

**Record**: Conformance cases written here (hubofhubs/consciousness/tests/test_consciousness.py): a declared person, an undeclared person, an unnamed one, another person's data scope, a character with no person, and a representative asked by someone else. Cannot see: Checks the declaration is carried, not that it matches what the person would want.

**Cascading conditionals**:
- offline [sample=full | real=no | gate=all-pass | tier=2]
  - **When**: hubofhubs/consciousness/tests/test_consciousness.py passes

**Solution ids**:
- [representatives](#representatives) (Representatives)

**Measuring solution ids**:
- [measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)

**Parameters**: {"measurement-harness": "A case passes when a representative carries its own declared identity and authority, never another's authority or data scope, never a data scope wider than what the asker may open, and the least authority when it declared nothing.", "scripted-check": "Promises: each representative carries its declared identity and authority; no wider scope than the asker's; least authority by default. The scripts are the conformance cases in hubofhubs/consciousness/tests/test_consciousness.py: a declared person, an undeclared person, an unnamed one, another person's data scope, a character with no person, a representative asked by someone else. Held-out scripts, written after the implementation last changed by someone other than its implementer: none recorded yet. A script that involves timing, injected failure or concurrency is repeated and fails if its runs disagree. A clause with no script is reported."}

**Ideal ids**:
- [hideal-asked-only-when-the-person-would-want-it](../SPECS.md#hideal-asked-only-when-the-person-would-want-it) (Asked only when wanted)
- [hideal-a-representative-is-one-continuous-self](../SPECS.md#hideal-a-representative-is-one-continuous-self) (One continuous representative)

**Command**: python3 -m pytest hubofhubs/consciousness/tests/test_consciousness.py

**Parent metric ids**:
- [metric-the-consciousness](../../SPECS.md#metric-the-consciousness)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration.
