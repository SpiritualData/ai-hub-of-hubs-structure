# Specifications of next_focus

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Consciousness](../../SPECS.md#consciousness)

## Solutions

### understand-next-focus

<!-- esoi-base: name=ac3abcb3 implementations=b07c8f56 interface_name=c59127f1 selected=b07c8f56 adopts=fa06dc63 -->

> Chosen now: [Rules Then Judgement](#understand-next-focusrules_then_judgement) (it is the one selected).

**Name:** Understand next focus

**Approach:**

**Purpose:**

**Description:**

**Measures of success:**

**Milestones:**

**Implementations:**
- [rules_then_judgement](#understand-next-focusrules_then_judgement) (Rules Then Judgement)

**Interface name:** FocusJudging

**Selected:** [rules_then_judgement](#understand-next-focusrules_then_judgement) (Rules Then Judgement)

**Adopts:** @esoi/understand-next-focus

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Out of scope:** text` to fill one): Out of scope, Knowledge, Tags, Parameters, Inputs, Outputs, Effects, Usage notes, Application question, Problem ids, Ideal ids, Metric ids, Authoritative metric id, Specializes.

## Implementations

### understand-next-focus:rules_then_judgement

<!-- esoi-base: name=20294108 description=b3fd8e33 advantages=91c67a08 disadvantages=afbcf185 artifacts=c924fd21 solution_id=5bb54ed3 uses_solution_ids=5136b5b3 -->

**Name:** Rules Then Judgement

**Description:** ESOI finds what could come next and orders it. This adds the two judgements its rules leave open. Whether something is worth interrupting this person for is weighed for one candidate at a time, in ESOI's order, by Ask the question that matters most, so it can keep quiet but never reorder. When several stand first together, one model call says which means most for what the person works toward; with no model given, ESOI's first stands.

**Advantages:** The order is the same for every product, since it is written once, in ESOI. No model is called unless there is a tie and the caller gives one. A person who passes one kind over is still asked the others.

**Disadvantages:** It takes the first worth asking and not the one worth most, so a less valuable need of the next priority comes before a more valuable one elsewhere. How well a model settles a tie isn't measured yet.

**Artifacts:**
- [hubofhubs/consciousness/judgment_calls/next_focus/judging.py::RulesThenJudgement](judging.py)

**Solution id:** [understand-next-focus](#understand-next-focus) (Understand next focus)

**Uses solution ids:**
- [ask-the-question-that-matters-most](../next_question/SPECS.md#ask-the-question-that-matters-most) (Ask the question that matters most)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent, Baseline.
