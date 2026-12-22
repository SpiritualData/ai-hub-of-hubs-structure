# Specifications of problem_context

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Critical Thinking](../SPECS.md#critical_thinking)

## Solutions

### gather-context-for-problems

<!-- esoi-base: name=0d4fdb4c approach=98687717 purpose=ea215b26 description=c2d9b570 out_of_scope=0b5a8346 measures_of_success=e2468632 milestones=925f875a knowledge=44404d12 parameters=45d66f58 inputs=3a8d89fc outputs=b9cd84ff effects=97364f87 usage_notes=e939b560 application_question=b6e7e1e3 problem_ids=3a947d5e ideal_ids=6ade79c5 metric_ids=f64c2a2b implementations=8988da18 interface_name=c0acc218 selected=b2bf2765 authoritative_metric_id=f64c2a2b milestones_sentence=49d9b656 -->

> Chosen now: [Signals First](#gather-context-for-problemssignals_first) (it is the one selected and the metric determines it best, 20 of 20 cases).

**Name:** Gather context for problems

**Approach:** Read what a person's own sources already hold before any problem is argued for, keep each real signal with its time and source, and name the problem that the leftover signals show.

**Purpose:** Have the problems of an intent come from what happened to the people who have them.

**Description:** A system often holds the signs of a problem long before anyone names it: in notes, logs, feedback and requests made twice. This reads a ranked share of them once, places each real signal on the problem it shows, and proposes a problem for signals that no named problem explains. A model says what an item shows and code keeps what can be checked: the quote must be in the item, and the time, the source and the owner are copied from it. Another person's private items leave before anything is read. Everything found is a proposal that stays with the person whose signal it is until they keep it.

**Out of scope:** Reaching into the sources (the consumer hands the items over, already limited to what the person may see), deciding the set of problems or their significance (the owner does), and writing a specification.

**Measures of success:** The share of proposed signals and problems that the person keeps, how many kept problems they had not named, and no private item of one person ever read for or shown to another.

**Milestones:**
- written-cases-pass [metric=metric-gather-context-for-problems@tier-2]
  - **Sentence:** Every written case keeps what is real, drops what is not and withholds what is private.
- real-reader-finds-them [metric=metric-gather-context-for-problems@tier-3]
  - **Sentence:** With a real fast model, invented sources with known signals are read rightly, and sources with no trouble in them give nothing.
- thirty-people-keep-them [metric=metric-gather-context-for-problems@tier-4]
  - **Sentence:** Thirty people keep more than half of what is proposed to them, and at least a third keep a problem they had not named.

**Knowledge:**
- The owner asked, 2026-12-22, that context be gathered and used when a set of problems is defined, in this hub in general.
- Each source is read in turn because ranking all items together lets the source with the most entries fill the shortlist (2026-12-22).
- The form of an item (when, source, what was seen) and the reading of a whole set are ESOI's Ground problems in context, so a consumer writes kept signals in that form.

**Parameters:**
- limit (how many items one gathering may read; 40 unless given)
- rank (the order of the items for the intent; shared words, then newest, unless the consumer gives its own)

**Inputs:**
- intent (its name, vision and background)
- problems (the problems already named, with their ids)
- items (what the sources hold: id, source, when, text, owner and whether it is shared)
- for_person (whose gathering this is)
- decided (the items this person already kept or removed, which are not offered again)

**Outputs:**
- context (signals for a named problem: the item, when, source, exact quote, owner, and whether it is private)
- missing (problems no one has named, each with its signals, the most separate occasions first)
- read, available and withheld (how much was read, how much there was, and how many private items of others were left out)
- unread (the reply could not be read, so nothing is claimed)

**Effects:** None. Everything returned is a proposal.

**Usage notes:** Call it when an intent's problems are first decided, and again when its owner reviews them or much has happened since. Write a kept signal into the problem's context as the person whose words they are. When `unread` is true, say that nothing could be read, never that nothing was found. Use the fast tier. Justification against siblings: Give the AI a system's internal context finds what helps answer a request, Learn from feedback turns a correction into a lesson, and Watch the structure notices gaps in what is written; none of them asks what happened that shows a problem is present.

**Application question:** What has happened that shows what is in the way?

**Problem ids:**
- [hprob-problems-named-without-looking](../SPECS.md#hprob-problems-named-without-looking) (Problems named without looking)

**Ideal ids:**
- [hideal-problems-known-from-what-happened](../SPECS.md#hideal-problems-known-from-what-happened) (Problems known from what happened)

**Metric ids:**
- [metric-gather-context-for-problems](#metric-for-gather-context-for-problems)

**Implementations:**
- [signals_first](#gather-context-for-problemssignals_first) (Signals First)
- [support_what_is_named](#gather-context-for-problemssupport_what_is_named) (Support For What Is Named)

**Interface name:** ProblemContextGathering

**Selected:** [signals_first](#gather-context-for-problemssignals_first) (Signals First)

**Authoritative metric id:** [metric-gather-context-for-problems](#metric-for-gather-context-for-problems)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Tags:** text` to fill one): Tags.

## Implementations

### gather-context-for-problems:signals_first

<!-- esoi-base: name=991e51e9 description=3de0e207 advantages=24828125 disadvantages=b34d421d artifacts=e132f174 solution_id=5b25eda8 -->

**Name:** Signals First

**Description:** Leaves out what the person may not see and what they already decided on, takes the ranked items one source at a time up to a limit, and reads them in one call beside the named problems. Each item ends on a named problem, on a problem proposed for it, or nowhere.

**Advantages:** One fast call for a gathering. It can show a problem nobody named. No time, source or quote can be invented.

**Disadvantages:** It reads only the shortlist, so a signal ranked low is not seen until a later gathering. An item can support one problem only. A problem it proposes is worded by a model.

**Artifacts:**
- [hubofhubs/intelligence/critical_thinking/problem_context/signals_first.py](signals_first.py)

**Solution id:** [gather-context-for-problems](#gather-context-for-problems) (Gather context for problems)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### gather-context-for-problems:support_what_is_named

<!-- esoi-base: name=ed186b59 description=9e4e979c advantages=66b9acaa disadvantages=726a3742 artifacts=e132f174 solution_id=5b25eda8 -->

**Name:** Support For What Is Named

**Description:** Reads the same items in the same way and looks only for support for the problems already named.

**Advantages:** It proposes no new problem, so there is less to decide on.

**Disadvantages:** The signals that would have shown a missing problem go unsaid, and a wrong set of problems looks better supported.

**Artifacts:**
- [hubofhubs/intelligence/critical_thinking/problem_context/signals_first.py](signals_first.py)

**Solution id:** [gather-context-for-problems](#gather-context-for-problems) (Gather context for problems)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

## Metrics

### Metric for Gather context for problems

<!-- esoi-base: purpose=65b920b0 limitations=b5f88501 cascading_conditionals=90063f8a formula=26b17bcd cascading_conditionals_instruction=492b527a cascading_conditionals_pass=619c1cc8 cascading_conditionals_when=d2a46371 solution_ids=5b25eda8 measuring_solution_ids=a42025ba ideal_ids=6ade79c5 command=7e4f02de parent_metric_ids=22b78ed3 -->

**Metric id:** metric-gather-context-for-problems · **Measures:** [gather-context-for-problems](#gather-context-for-problems)

**Formula:** [(labelled-answer-check, 0.5), (outcome-observation, 0.5)]

> **Measured by:**
>
> - **labelled-answer-check** ([labelled-answer-check](../../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check))
> - **outcome-observation** ([outcome-observation](../../../self/integrity/measuring_methods/SPECS.md#outcome-observation))

**Purpose:** Whether what is proposed as a signal or as a missing problem is real, is kept by the person it concerns, and stays with them.

**Limitations:** Formula weights: equal shares among the measuring solutions this metric names; no reason favours one. Written cases show that the checks hold, never that a model sees a signal. A person can keep a signal out of politeness, and a signal the ranking left out is not counted as missed.

**Cascading conditionals:**
- free [sample=full | real=no | gate=competitive | tier=2]
  - **Instruction:** Written sources with a scripted reader (evaluation/problem_context): what is kept, dropped, withheld and read equals what is expected.
  - **Pass:** Every case.
  - **When:** a change to either arm
- real-reader [sample=sample:10 | real=yes | gate=competitive | tier=3]
  - **Instruction:** Invented people whose sources hold known signals among ordinary entries, some with none at all, read by a real fast model.
  - **Pass:** No invented signal, no problem proposed where there is none, and at least four in five known signals found.
  - **When:** a change to the prompt, after the free stage passes
- people [sample=sample:30 | real=yes | tier=4]
  - **Instruction:** What thirty people keep and remove of what was proposed to them.
  - **Pass:** More than half is kept.
  - **When:** a consumer has shown proposals to thirty people

**Solution ids:**
- [gather-context-for-problems](#gather-context-for-problems) (Gather context for problems)

**Measuring solution ids:**
- [labelled-answer-check](../../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)
- [outcome-observation](../../../self/integrity/measuring_methods/SPECS.md#outcome-observation)

**Ideal ids:**
- [hideal-problems-known-from-what-happened](../SPECS.md#hideal-problems-known-from-what-happened) (Problems known from what happened)

**Command:** esoi run problem_context --impl signals_first; esoi run problem_context --impl support_what_is_named

**Parent metric ids:**
- [metric-critical-thinking](../../SPECS.md#metric-for-think-critically-about-a-request)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters.
