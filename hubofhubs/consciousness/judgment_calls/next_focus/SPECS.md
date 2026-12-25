# Specifications of next_focus

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Consciousness](../../SPECS.md#consciousness)

## Solutions

### understand-next-focus

<!-- esoi-base: name=ac3abcb3 knowledge=dbd15477 implementations=dbd7acbd interface_name=c59127f1 selected=dbd7acbd adopts=fa06dc63 -->

> Chosen now: [Compare Then Recommend](#understand-next-focuscompare_then_recommend) (it is the one selected).

**Name:** Understand next focus

**Approach:**

**Purpose:**

**Description:**

**Measures of success:**

**Milestones:**

**Knowledge:** Asking a fast model to read the whole list and put it in order, instead of comparing options two at a time, recommended worse (2026-12-24: 3 to 5 of 18 cases over three wordings, against 10 of 18 under the same judge). It favoured new ideas over what the person held, and once asked what must come first it put invented checks before real work. Make comparing faster by asking more of the small questions at the same time, not by asking fewer.

**Implementations:**
- [compare_then_recommend](#understand-next-focuscompare_then_recommend) (Compare Then Recommend)

**Interface name:** FocusJudging

**Selected:** [compare_then_recommend](#understand-next-focuscompare_then_recommend) (Compare Then Recommend)

**Adopts:** @esoi/understand-next-focus

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Out of scope:** text` to fill one): Out of scope, Tags, Parameters, Inputs, Outputs, Effects, Usage notes, Application question, Problem ids, Ideal ids, Metric ids, Authoritative metric id, Specializes.

## Implementations

### understand-next-focus:compare_then_recommend

<!-- esoi-base: name=eb230aae description=d0dd0f11 advantages=ed539e4d disadvantages=8f96b975 artifacts=fa29e094 solution_id=5bb54ed3 uses_solution_ids=61eb08a5 -->

**Name:** Compare Then Recommend

**Description:** The judgement of choosing what to do next, on ESOI's gather, compare and choose acts. Thinks of another way of the leading options and of new ideas that each differ in kind; takes repeats out; judges each option by itself and then against the strongest others, each pair both ways round, by small fast-tier questions; drafts why the first comes first and what would make each other one come first. Gives the file of esoi answer; ESOI keeps the options, the choice, the reasons and the look back. A choice that was handed to AI is made only within the limits the owner stated.

**Advantages:** The order options arrive in does not decide. It holds no record of its own, so what was chosen and why stand in one place. Without a model call nothing is claimed to have been compared.

**Disadvantages:** Many small calls for one comparison (about fifty for twelve options). Its comparing rests on what is written about the person. Whether its choices are better than ESOI's own order with one question is not settled by its metric.

**Artifacts:**
- [hubofhubs/consciousness/judgment_calls/next_focus/choosing.py::CompareThenRecommend](choosing.py)

**Solution id:** [understand-next-focus](#understand-next-focus) (Understand next focus)

**Uses solution ids:**
- @esoi/evolve-python-code

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent, Baseline.
