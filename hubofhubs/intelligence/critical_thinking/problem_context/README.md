# Gather context for problems

**Purpose:** Have the problems of an intent come from what happened to the people who have them.

Breadcrumb: [Top](../../../../esoi/README.md) > [Intelligence](../../README.md) > [Critical Thinking](../README.md) > Gather context for problems

Part of [Critical Thinking](../README.md)

## [Gather context for problems](README.md) ([`gather-context-for-problems`](SPECS.md#gather-context-for-problems))

**Approach:** Read what a person's own sources already hold before any problem is argued for, keep each real signal with its time and source, and name the problem that the leftover signals show.

**Out of scope:** Reaching into the sources (the consumer hands the items over, already limited to what the person may see), deciding the set of problems or their significance (the owner does), and writing a specification.

- **Problems:**
  - **[Problems named without looking](../SPECS.md#hprob-problems-named-without-looking):** When an AI helps define what an intent has to solve, it usually writes plausible problems from the goal alone, although the person's own notes, logs and feedback already show what goes wrong.
- **Ideals:**
  - **[Problems known from what happened](../SPECS.md#hideal-problems-known-from-what-happened):** What stands in the way is known from what happened, and it is the person's to share.
- **Used by:** [Think critically about a request](../../SPECS.md#think-critically-about-a-request)
- **Entry call:** `hubofhubs.run("gather-context-for-problems", ...)`
- **Selected implementation:** **[Signals First](SPECS.md#gather-context-for-problemssignals_first):** Leaves out what the person may not see and what they already decided on, takes the ranked items one source at a time up to a limit, and reads them in one call beside the named problems. Each item ends on a named problem, on a problem proposed for it, or nowhere.
- **Metric:** **[Check answers against labels](SPECS.md#metric-for-gather-context-for-problems):** Whether what is proposed as a signal or as a missing problem is real, is kept by the person it concerns, and stays with them.
  - **Formula:** [(labelled-answer-check, 0.5), (outcome-observation, 0.5)]
  - **Measured by:**
    - **[labelled-answer-check](../../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)**
    - **[outcome-observation](../../../self/integrity/measuring_methods/SPECS.md#outcome-observation)**
- Implemented by: [`hubofhubs/intelligence/critical_thinking/problem_context/__init__.py`](__init__.py), [`hubofhubs/intelligence/critical_thinking/problem_context/interface.py`](interface.py), [`hubofhubs/intelligence/critical_thinking/problem_context/signals_first.py`](signals_first.py), [`hubofhubs/intelligence/critical_thinking/problem_context/tests/test_signals_first.py`](tests/test_signals_first.py), [`hubofhubs/intelligence/__init__.py`](../../__init__.py), [`hubofhubs/intelligence/critical_thinking/__init__.py`](../__init__.py), [`hubofhubs/intelligence/critical_thinking/approach_choice/__init__.py`](../approach_choice/__init__.py), [`hubofhubs/intelligence/critical_thinking/approach_choice/design_choice_scale.csv`](../approach_choice/design_choice_scale.csv) and 430 more

### Top implementations of Gather context for problems

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Signals First (`signals_first`) | score 1.00 (20 of 20 cases) | free | selected |
| 2 | Support For What Is Named (`support_what_is_named`) | score 0.86 (16 of 20 cases) | free |  |

How sure: not yet. The lead of `signals_first` over `support_what_is_named` isn't enough to expect the same on other cases, and more would settle it.

**How it is scored:** **[Check answers against labels](SPECS.md#metric-for-gather-context-for-problems)**. Whether what is proposed as a signal or as a missing problem is real, is kept by the person it concerns, and stays with them.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Signals First](SPECS.md#gather-context-for-problemssignals_first)** | `gather-context-for-problems:signals_first` | Leaves out what the person may not see and what they already decided on, takes the ranked items one source at a time up to a limit, and reads them in one call beside the named problems. Each item ends on a named problem, on a problem proposed for it, or nowhere. | [`signals_first.py`](signals_first.py) | selected | none |
| **[Support For What Is Named](SPECS.md#gather-context-for-problemssupport_what_is_named)** | `gather-context-for-problems:support_what_is_named` | Reads the same items in the same way and looks only for support for the problems already named. | [`signals_first.py`](signals_first.py) |  | none |

## Metrics

- **[Check answers against labels](SPECS.md#metric-for-gather-context-for-problems):** Whether what is proposed as a signal or as a missing problem is real, is kept by the person it concerns, and stays with them. (leader `signals_first`, 20 of 20 cases)

## Where to go next

- Up: [hubofhubs](../../../README.md)
- Intent: [Critical Thinking](../README.md)
- Repository: [top README](../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
