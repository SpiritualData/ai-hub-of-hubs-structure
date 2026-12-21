# Specifications of context_intake

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [The Mind](../SPECS.md#mind)

## Solutions

### merge-context-into-one-view

<!-- esoi-base: name=306e2d3d approach=1257f20f purpose=fd2a3fe5 description=6acc06fa out_of_scope=5fda0507 measures_of_success=24ac4676 milestones=0aad3131 parameters=903ea500 inputs=1fd414bf outputs=e8c01f50 effects=a05c2e34 usage_notes=739d02f2 application_question=6586d232 problem_ids=e4ec53e5 ideal_ids=54b0b62d metric_ids=fb670f20 implementations=a6c132ab interface_name=f56ea490 selected=a6c132ab authoritative_metric_id=fb670f20 milestones_sentence=9e726f37 -->

> Chosen now: [Merge into One Labelled View](#merge-context-into-one-viewone_view) (it is the one selected).

**Name:** Merge context into one view

**Approach:** Merge what was prepared, what the world brought and the instructions chosen for the request within a token budget into one labelled view, each line naming where it came from; picking information stays with the Subconscious.

**Purpose:** Give the Planner one view of what is known for a request, whatever its source.

**Description:** The one intake of the Mind. It takes what the Subconscious prepared from the system's internal context, what the World brought in and the instructions that apply to the request, and gives the Planner one view. Instructions are the third source: chosen for the request within a token budget so a task does not pay for rules it does not need, and counted in what the request costs.

**Out of scope:** Finding or preparing the information, which is the Subconscious and the World.

**Measures of success:** The Planner receives one view whatever the source of the information.

**Milestones:**
- planner-receives-view [metric=metric-context-intake@tier-2]
  - **Sentence:** The Planner receives one view whatever the source of the information (authoritative metric metric-context-intake).

**Parameters:** None.

**Inputs:**
- request (a request)
- prepared_context (what the Subconscious prepared)
- world_context (what the World brought)

**Outputs:**
- context_view (one view of the information for a request)
- sources (its sources)
- instructions_used (which instructions went in)
- instruction_tokens (how many tokens the instructions cost)

**Effects:** delegated_calls (reads and writes nothing itself: it calls the entry points of the parts it uses)

**Usage notes:** `hubofhubs.run("merge-context-into-one-view", {"request": ...})` returns the view; pass `instructions` (rules, a situation and a token budget) to add the third source.

**Application question:** What are you asking, and where should its background be gathered from?

**Problem ids:**
- [hprob-mind-has-two-intakes-wired-by-hand](../SPECS.md#hprob-mind-has-two-intakes-wired-by-hand) (Two intakes wired by hand)

**Ideal ids:**
- [hideal-one-intake-two-sources](../../SPECS.md#hideal-one-intake-two-sources) (Answers draw on inside and outside together)
- [hideal-the-mind-sees-what-the-request-needs](../../SPECS.md#hideal-the-mind-sees-what-the-request-needs) (The Mind sees what the request needs)

**Metric ids:**
- [metric-context-intake](#metric-for-merge-context-into-one-view)

**Implementations:**
- [one_view](#merge-context-into-one-viewone_view) (Merge into One Labelled View)

**Interface name:** ContextTaking

**Selected:** [one_view](#merge-context-into-one-viewone_view) (Merge into One Labelled View)

**Authoritative metric id:** [metric-context-intake](#metric-for-merge-context-into-one-view)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Knowledge:** text` to fill one): Knowledge, Tags.

## Implementations

### merge-context-into-one-view:one_view

<!-- esoi-base: name=6216120f description=eacccbd0 advantages=166e93a7 disadvantages=305ddb42 artifacts=1879ce41 solution_id=38b5ecac -->

**Name:** Merge into One Labelled View

**Description:** Merges the cards, picked file pieces and offered items the Subconscious prepared with the answer and sources the World brought into one view, each line naming where it came from.

**Advantages:** Free and exact: every line of the view says its source.

**Disadvantages:** It merges and labels; it does not judge what helps the plan.

**Artifacts:**
- [hubofhubs/intelligence/mind/context_intake/intake.py](intake.py)

**Solution id:** [merge-context-into-one-view](#merge-context-into-one-view) (Merge context into one view)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

## Metrics

### Metric for Merge context into one view

<!-- esoi-base: purpose=49c42f82 limitations=13fd8892 cascading_conditionals=4a64665a formula=99ce181c cascading_conditionals_when=bd11cc73 solution_ids=38b5ecac measuring_solution_ids=ef3edf3e ideal_ids=9bec5fe6 command=4be077bd parent_metric_ids=1660c6b4 -->

**Metric id:** metric-context-intake · **Measures:** [merge-context-into-one-view](#merge-context-into-one-view)

**Formula:** [(measurement-harness, 0.5), (scripted-check, 0.5)]

> **Measured by:**
>
> - **measurement-harness** ([measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness))
> - **scripted-check** ([scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check))

**Purpose:** Conformance cases written here (tests/test_orchestrate_parts.py): cards, picked file pieces, offered items and a search answer with its sources. Cannot see: Checks the merge and the labels, not whether the view helps the Planner.

**Limitations:** Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:**
- offline [sample=full | real=no | gate=all-pass | tier=2]
  - **When:** tests/test_orchestrate_parts.py passes

**Solution ids:**
- [merge-context-into-one-view](#merge-context-into-one-view) (Merge context into one view)

**Measuring solution ids:**
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)

**Ideal ids:**
- [hideal-one-intake-two-sources](../../SPECS.md#hideal-one-intake-two-sources) (Answers draw on inside and outside together)

**Command:** python3 -m pytest tests/test_orchestrate_parts.py

**Parent metric ids:**
- [metric-the-mind](../../SPECS.md#metric-for-plan-and-respond-to-a-request)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters.
