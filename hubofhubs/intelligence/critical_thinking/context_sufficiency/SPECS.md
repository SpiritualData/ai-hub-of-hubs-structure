# Specifications of context_sufficiency

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Holding a Request to a Measure by Reasoned Judgement](../SPECS.md#critical_thinking)

## Solutions

### judge-whether-context-is-sufficient

<!-- esoi-base: name=33890ebb approach=29956388 purpose=cb1ea19d description=390e7802 out_of_scope=f90b7fcf measures_of_success=afd0b88f milestones=57f3f144 knowledge=642bcfc8 parameters=e91e88c7 inputs=81eaec02 outputs=ba7f16a1 effects=903ea500 usage_notes=c6e4948e application_question=7e63ea49 problem_ids=c2af4f5d ideal_ids=bdf35c56 metric_ids=1bd905b6 implementations=f42ae46c interface_name=3dfa2929 selected=f42ae46c authoritative_metric_id=1bd905b6 milestones_sentence=4e44d41f -->

> Chosen now: [Scored Against a Line](#judge-whether-context-is-sufficientscored_against_a_line) (it is the one selected).

**Name:** Judge whether context is sufficient

**Approach:** Score what a person gave for one item against that item's own rules, from categorical answers weighted in code into a 0 to 100 score, and call it sufficient at a line fixed from labelled cases, never by hand.

**Purpose:** Say whether a value is enough to act on, so a value that is present but too thin is asked about again and one that is enough is not.

**Description:** Takes one item of an interface and the value held for it (stated, known or drafted) and says, by the consumer's scorer for that item and a line fixed from labelled cases, whether the value is sufficient and how close it is, as the check ESOI Application's Elicit calls for every value it holds. It is the model implementation of ESOI's field rating (Rate a field against its definition, as proposed to ESOI: the field's question, its parts and what it is not, a likelihood for each part and the question for each part that fails), and its line is read from labelled cases.

**Out of scope:** Asking the person (Elicit does that, using this verdict), deciding what the interface's items are (the solution's interface does that), writing the scorer's field rules (the consumer's), and judging whether a goal was met (Goal Completion does that).

**Measures of success:** On a consumer's labelled values the verdict equals the label as often as the data allows, and the line is the one those cases support (cases and scorer in evaluation/context_sufficiency).

**Milestones:**
- verdict-matches-label [metric=metric-context-sufficiency@tier-2]
  - **Sentence:** A value's verdict equals its label as often as the labelled data allows, with a line fixed from those cases (metric-context-sufficiency).

**Knowledge:** Placed 2026-12-17 (/joshua): the definition of a field rated against its rules is foundational and belongs to ESOI as the measuring solution Rate a field against its definition; this solution implements it for values given for an interface's items, and a consumer's scorers (Quest's current state, preferences and goal domains) are further implementations whose labelled rows are its cases.

**Parameters:** line (the score from 0 to 100 at or above which a value is sufficient; no default, fixed from labelled cases with line_from_cases)

**Inputs:**
- item (the interface item the value is for: its name, what it is and its prompt)
- value (what the person gave or the system holds for the item)
- scorers (the consumer's scorer for each item: a value in, a score from 0 to 100 out)

**Outputs:** verdict (sufficient or not, and the score from 0 to 1 that orders what to ask first)

**Effects:** None.

**Usage notes:** Construct with the consumer's scorers by item name and a line; pass `judge` as the `sufficient` check of Elicit (`elicit`, `elicit_together`). A consumer measures its own scorers on its labelled data and fixes the line from those cases with `line_from_cases`; the hub fixes none. Justification against siblings: Elicit decides what is still to ask, Goal Completion judges that a goal was met, Decision Check checks a draft decision with independent views; none says whether a value given for an item is enough.

**Application question:** Which items need their context judged, and what makes a value enough for each?

**Problem ids:**
- [hprob-thin-context-taken-as-enough](../SPECS.md#hprob-thin-context-taken-as-enough) (Thin context taken as enough)

**Ideal ids:**
- [hideal-ask-only-what-is-still-thin](../SPECS.md#hideal-ask-only-what-is-still-thin) (Ask only what is still thin)

**Metric ids:**
- [metric-context-sufficiency](#metric-for-judge-whether-context-is-sufficient)

**Implementations:**
- [scored_against_a_line](#judge-whether-context-is-sufficientscored_against_a_line) (Scored Against a Line)

**Interface name:** ContextSufficiency

**Selected:** [scored_against_a_line](#judge-whether-context-is-sufficientscored_against_a_line) (Scored Against a Line)

**Authoritative metric id:** [metric-context-sufficiency](#metric-for-judge-whether-context-is-sufficient)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Tags:** text` to fill one): Tags.

## Implementations

### judge-whether-context-is-sufficient:scored_against_a_line

<!-- esoi-base: name=4bf64b91 description=dd1e7566 advantages=1680ddcd disadvantages=656a3bed artifacts=ab6343de solution_id=9b56499b -->

**Name:** Scored Against a Line

**Description:** Takes the consumer's scorer for each item (a value in, a score from 0 to 100 out), calls a value sufficient at or above a line, and returns the score as a number from 0 to 1 to order what to ask first. The line is fixed from labelled cases by `line_from_cases`; a scorer that states its own verdict is believed over a line; with neither the arm raises.

**Advantages:** The scoring stays the consumer's, with its own field rules and data, while the verdict, the line rule and the ordering are one thing for every consumer; no line is invented.

**Disadvantages:** The verdict is only as good as the consumer's scorer, and a line read from a few cases moves with them: the consumer's labelled results say how far to trust it.

**Artifacts:**
- [hubofhubs/intelligence/critical_thinking/context_sufficiency/judge.py](judge.py)

**Solution id:** [judge-whether-context-is-sufficient](#judge-whether-context-is-sufficient) (Judge whether context is sufficient)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

## Metrics

### Metric for Judge whether context is sufficient

<!-- esoi-base: purpose=c9468b1d limitations=13fd8892 cascading_conditionals=d0d53fab formula=16033b7b cascading_conditionals_when=fa5feb2b solution_ids=9b56499b measuring_solution_ids=cd4c6f6b ideal_ids=bdf35c56 command=e44ffde8 parent_metric_ids=22b78ed3 -->

**Metric id:** metric-context-sufficiency · **Measures:** [judge-whether-context-is-sufficient](#judge-whether-context-is-sufficient)

**Formula:** [(measurement-harness, 0.5), (labelled-answer-check, 0.5)]

> **Measured by:**
>
> - **measurement-harness** ([measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness))
> - **labelled-answer-check** ([labelled-answer-check](../../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check))

**Purpose:** The share of labelled values whose verdict equals the label, for a scorer and a line: the hub's written cases (evaluation/context_sufficiency/build_cases.py) check the line rule and the verdict on score and label pairs, and a consumer measures its own scorers the same way on its own labelled data (Quest's results are in its esoi/quest-ai/results.csv). One number: agreements over cases, with the line it was read at. Cannot see: A scorer that is wrong the same way on the data the line was read from; the line is read and judged on the same cases unless the consumer holds some out.

**Limitations:** Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:**
- free [sample=full | real=no | gate=competitive | tier=2]
  - **When:** a change to the arm or the line rule

**Solution ids:**
- [judge-whether-context-is-sufficient](#judge-whether-context-is-sufficient) (Judge whether context is sufficient)

**Measuring solution ids:**
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [labelled-answer-check](../../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)

**Ideal ids:**
- [hideal-ask-only-what-is-still-thin](../SPECS.md#hideal-ask-only-what-is-still-thin) (Ask only what is still thin)

**Command:** PYTHONPATH=.:../evolvable-structure/implementations/python python3 evaluation/context_sufficiency/run.py

**Parent metric ids:**
- [metric-critical-thinking](../../SPECS.md#metric-for-think-critically-about-a-request)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters.
