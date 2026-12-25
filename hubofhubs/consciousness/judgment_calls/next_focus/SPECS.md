# Specifications of next_focus

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Consciousness](../../SPECS.md#consciousness)

## Solutions

### understand-next-focus

<!-- esoi-base: name=ac3abcb3 implementations=dbd7acbd interface_name=c59127f1 selected=dbd7acbd adopts=fa06dc63 -->

> Chosen now: [Compare Then Recommend](#understand-next-focuscompare_then_recommend) (it is the one selected).

**Name:** Understand next focus

**Approach:**

**Purpose:**

**Description:**

**Measures of success:**

**Milestones:**

**Implementations:**
- [compare_then_recommend](#understand-next-focuscompare_then_recommend) (Compare Then Recommend)

**Interface name:** FocusJudging

**Selected:** [compare_then_recommend](#understand-next-focuscompare_then_recommend) (Compare Then Recommend)

**Adopts:** @esoi/understand-next-focus

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Out of scope:** text` to fill one): Out of scope, Knowledge, Tags, Parameters, Inputs, Outputs, Effects, Usage notes, Application question, Problem ids, Ideal ids, Metric ids, Authoritative metric id, Specializes.

## Implementations

### understand-next-focus:compare_then_recommend

<!-- esoi-base: name=eb230aae description=32d84eb2 advantages=aac0f9b6 disadvantages=80f18a76 artifacts=fa29e094 solution_id=5bb54ed3 uses_solution_ids=8e83ac33 -->

**Name:** Compare Then Recommend

**Description:** Choose first, apply second. Gathers options from ESOI's open steps, drafted lines, the most applicable library solutions, another way of the leading ones and new ideas that each differ in kind; removes repeats; compares the strongest with each other and every other with the leader, each pair both ways round, by small fast-tier questions; recommends one with its reason, the second, the count, the best few and at most one question; records the owner's choice with their words and hands that one alone to apply; asked again says why; looks back. AI gathers and compares, an automation shows, the owner chooses unless they handed over the choice within stated limits, AI drafts the answers of apply.

**Advantages:** The order options arrive in does not decide. A new option alone never reopens a choice. Without a model call ESOI's order stands and the result says it was not compared.

**Disadvantages:** Many small calls for one recommendation (about sixty for fifteen options). Its comparing rests on what is written about the person.

**Artifacts:**
- [hubofhubs/consciousness/judgment_calls/next_focus/choosing.py::CompareThenRecommend](choosing.py)

**Solution id:** [understand-next-focus](#understand-next-focus) (Understand next focus)

**Uses solution ids:**
- [ask-the-question-that-matters-most](../next_question/SPECS.md#ask-the-question-that-matters-most) (Ask the question that matters most)
- @esoi/evolve-python-code

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent, Baseline.
