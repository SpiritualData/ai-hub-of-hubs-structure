# Judge whether context is sufficient

**Purpose:** Say whether a value is enough to act on, so a value that is present but too thin is asked about again and one that is enough is not.

Breadcrumb: [Top](../../../../esoi/README.md) > [Intelligence](../../README.md) > [Critical Thinking](../README.md) > Judge whether context is sufficient

Part of [Critical Thinking](../README.md)

## [Judge whether context is sufficient](README.md) ([`judge-whether-context-is-sufficient`](SPECS.md#judge-whether-context-is-sufficient))

**Approach:** Score what a person gave for one item against that item's own rules, from categorical answers weighted in code into a 0 to 100 score, and call it sufficient at a line fixed from labelled cases, never by hand.

**Application question:** How sure must you be before what is known counts as enough?

**Out of scope:** Asking the person (Elicit does that, using this verdict), deciding what the interface's items are (the solution's interface does that), writing the scorer's field rules (the consumer's), and judging whether a goal was met (Goal Completion does that).

- **Problems:**
  - **[Thin context taken as enough](../SPECS.md#hprob-thin-context-taken-as-enough):** A value is accepted because something was given, though it is too thin to act on ("get fit" for a vision), so the work that follows rests on a guess, or the person is asked about what they already answered well.
- **Ideals:**
  - **[Ask only what is still thin](../SPECS.md#hideal-ask-only-what-is-still-thin):** A person is asked about an item only when what is held for it is missing or too thin to act on, and never about what is already enough.
- **Used by:** [Think critically about a request](../../SPECS.md#think-critically-about-a-request)
- **Entry call:** `hubofhubs.run("judge-whether-context-is-sufficient", ...)`
- **Selected implementation:** **[Scored Against a Line](SPECS.md#judge-whether-context-is-sufficientscored_against_a_line):** Takes the consumer's scorer for each item (a value in, a score from 0 to 100 out), calls a value sufficient at or above a line, and returns the score as a number from 0 to 1 to order what to ask first. The line is fixed from labelled cases by `line_from_cases`; a scorer that states its own verdict is believed over a line; with neither the arm raises.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-judge-whether-context-is-sufficient):** The share of labelled values whose verdict equals the label, for a scorer and a line: the hub's written cases (evaluation/context_sufficiency/build_cases.py) check the line rule and the verdict on score and label pairs, and a consumer measures its own scorers the same way on its own labelled data (Quest's results are in its esoi/quest-ai/results.csv). One number: agreements over cases, with the line it was read at. Cannot see: A scorer that is wrong the same way on the data the line was read from; the line is read and judged on the same cases unless the consumer holds some out.
  - **Formula:** [(measurement-harness, 0.5), (labelled-answer-check, 0.5)]
  - **Measured by:**
    - **[measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[labelled-answer-check](../../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)**
- Implemented by: [`hubofhubs/intelligence/critical_thinking/context_sufficiency/judge.py`](judge.py)

### Top implementations of Judge whether context is sufficient

| Implementation | Result | In use |
|---|---|---|
| Scored Against a Line (`scored_against_a_line`) | not measured | selected |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-judge-whether-context-is-sufficient)**. The share of labelled values whose verdict equals the label, for a scorer and a line: the hub's written cases (evaluation/context_sufficiency/build_cases.py) check the line rule and the verdict on score and label pairs, and a consumer measures its own scorers the same way on its own labelled data (Quest's results are in its esoi/quest-ai/results.csv).
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Scored Against a Line](SPECS.md#judge-whether-context-is-sufficientscored_against_a_line)** | `judge-whether-context-is-sufficient:scored_against_a_line` | Takes the consumer's scorer for each item (a value in, a score from 0 to 100 out), calls a value sufficient at or above a line, and returns the score as a number from 0 to 1 to order what to ask first. The line is fixed from labelled cases by `line_from_cases`; a scorer that states its own verdict is believed over a line; with neither the arm raises. | [`judge.py`](judge.py) | selected | none |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-judge-whether-context-is-sufficient):** The share of labelled values whose verdict equals the label, for a scorer and a line: the hub's written cases (evaluation/context_sufficiency/build_cases.py) check the line rule and the verdict on score and label pairs, and a consumer measures its own scorers the same way on its own labelled data (Quest's results are in its esoi/quest-ai/results.csv). One number: agreements over cases, with the line it was read at. Cannot see: A scorer that is wrong the same way on the data the line was read from; the line is read and judged on the same cases unless the consumer holds some out.

## Where to go next

- Up: [hubofhubs](../../../README.md)
- Intent: [Critical Thinking](../README.md)
- Repository: [top README](../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
