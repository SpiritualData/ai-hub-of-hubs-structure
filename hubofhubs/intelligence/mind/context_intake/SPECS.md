# Specifications of context_intake

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [What the Mind sees and does for one request](../SPECS.md#mind)

## Solutions

### context-intake

<!-- esoi-base: name=1c6d3b46 description=6acc06fa purpose=fd2a3fe5 approach=1257f20f out_of_scope=5fda0507 measures_of_success=24ac4676 milestones=0aad3131 parameters=903ea500 inputs=6c4a5276 outputs=ec5a9f8e effects=f798d6d9 usage_notes=b37534b5 application_question=6586d232 problem_ids=e4ec53e5 ideal_ids=54b0b62d metric_ids=fb670f20 implementations=a6c132ab interface_name=f56ea490 selected=a6c132ab authoritative_metric_id=fb670f20 delegates_to=65483b65 milestones_sentence=9e726f37 -->

> Chosen now: [Merge into one labelled view](#context-intakeone_view) (it is the one selected).

**Name**: Context Intake

**Description**: The one intake of the Mind. It takes what the Subconscious prepared from the system's internal context, what the World brought in and the instructions that apply to the request, and gives the Planner one view. Instructions are the third source: chosen for the request within a token budget so a task does not pay for rules it does not need, and counted in what the request costs.

**Purpose**: Give the Planner one view of what is known for a request, whatever its source.

**Approach**: Merge what was prepared, what the world brought and the instructions chosen for the request within a token budget into one labelled view, each line naming where it came from; picking information stays with the Subconscious.

**Out of scope**: Finding or preparing the information, which is the Subconscious and the World.

**Measures of success**: The Planner receives one view whatever the source of the information.

**Milestones**:
- planner-receives-view [metric=metric-context-intake@tier-2]
  - **Sentence**: The Planner receives one view whatever the source of the information (authoritative metric metric-context-intake).

**Parameters**: None.

**Inputs**: A request, what the Subconscious prepared and what the World brought.

**Outputs**: One view of the information for a request, its sources, and which instructions went in and how many tokens they cost.

**Effects**: Reads and writes nothing itself: it calls the entry points of the parts it uses.

**Usage notes**: `hubofhubs.run("context-intake", {"request": ...})` returns the view; pass `instructions` (rules, a situation and a token budget) to add the third source.

**Application question**: What are you asking, and where should its background be gathered from?

**Problem ids**:
- [hprob-mind-has-two-intakes-wired-by-hand](../SPECS.md#hprob-mind-has-two-intakes-wired-by-hand) (Two intakes wired by hand)

**Ideal ids**:
- [hideal-one-intake-two-sources](../../SPECS.md#hideal-one-intake-two-sources) (Answers draw on inside and outside together)
- [hideal-the-mind-sees-what-the-request-needs](../../SPECS.md#hideal-the-mind-sees-what-the-request-needs) (The Mind sees what the request needs)

**Metric ids**:
- [metric-context-intake](#metric-context-intake)

**Implementations**:
- [one_view](#context-intakeone_view) (Merge into one labelled view)

**Interface name**: ContextTaking

**Selected**: [one_view](#context-intakeone_view) (Merge into one labelled view)

**Authoritative metric id**: [metric-context-intake](#metric-context-intake)

**Delegates to**:
- [the-subconscious](../../SPECS.md#the-subconscious) (Subconscious)
- [the-world](../../../SPECS.md#the-world) (World)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Knowledge**: text` to fill one): Knowledge, Tags, Change driver.

## Implementations

### context-intake:one_view

<!-- esoi-base: solution_id=442c5a22 name=ea80dc67 description=eacccbd0 advantages=166e93a7 disadvantages=305ddb42 artifacts=1879ce41 -->

**Solution id**: [context-intake](#context-intake) (Context Intake)

**Name**: Merge into one labelled view

**Description**: Merges the cards, picked file pieces and offered items the Subconscious prepared with the answer and sources the World brought into one view, each line naming where it came from.

**Advantages**: Free and exact: every line of the view says its source.

**Disadvantages**: It merges and labels; it does not judge what helps the plan.

**Artifacts**:
- [hubofhubs/intelligence/mind/context_intake/intake.py](intake.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

## Metrics

### metric-context-intake

<!-- esoi-base: record=49c42f82 cascading_conditionals=4a64665a cascading_conditionals_when=bd11cc73 solution_ids=442c5a22 measuring_solution_ids=ef3edf3e parameters=c838e86d ideal_ids=9bec5fe6 command=4be077bd parent_metric_ids=1660c6b4 -->

**Name**:

**Purpose**:

**Record**: Conformance cases written here (tests/test_orchestrate_parts.py): cards, picked file pieces, offered items and a search answer with its sources. Cannot see: Checks the merge and the labels, not whether the view helps the Planner.

**Cascading conditionals**:
- offline [sample=full | real=no | gate=all-pass | tier=2]
  - **When**: tests/test_orchestrate_parts.py passes

**Solution ids**:
- [context-intake](#context-intake) (Context Intake)

**Measuring solution ids**:
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)

**Parameters**: {"measurement-harness": "A case passes when what the Subconscious prepared and what the World brought are merged into one view that names where each line came from.", "scripted-check": "Promises: the merge and the labels for cards, picked file pieces, offered items and a search answer with its sources. The scripts are the conformance cases in tests/test_orchestrate_parts.py. Held-out scripts, written after the implementation last changed by someone other than its implementer: none recorded yet. A script that involves timing, injected failure or concurrency is repeated and fails if its runs disagree. A clause with no script is reported."}

**Ideal ids**:
- [hideal-one-intake-two-sources](../../SPECS.md#hideal-one-intake-two-sources) (Answers draw on inside and outside together)

**Command**: python3 -m pytest tests/test_orchestrate_parts.py

**Parent metric ids**:
- [metric-the-mind](../../SPECS.md#metric-the-mind)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration.
