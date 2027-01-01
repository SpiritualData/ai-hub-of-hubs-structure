# Prioritize what competes for attention

**Purpose:** Put what competes for a person's attention in the order that serves what they said matters: their work, the asks to them and their goals.

Breadcrumb: [Top](../../../esoi/README.md) > [Consciousness](../README.md) > Prioritize what competes for attention

Part of [Consciousness](../README.md)

## [Prioritize what competes for attention](README.md) ([`prioritize-what-competes-for-attention`](SPECS.md#prioritize-what-competes-for-attention))

**Approach:** Read the items' own fields and what the person stated or implied, and order by the rules they state and the fields carry. Three subjects share one rule set with the subject's own signals added. Work (what is due unasked): the person's rank, deadline, who is waiting, what blocks it and the time since a nudge. Asks (what is waiting for the person): what each unblocks first, then deadline, the effort to answer and when the person was last asked, with a batch limit so only that many are put in front of them at once and the held remainder says why it waits. Goals (what the person cares about) are solution milestones as the ESOI specification defines them, each a priority of one solution of an intent with a target time, dependencies on other milestones and, when the person gave one, a metric value (a milestone with none is ordered by the same fields): a met milestone or one whose end condition passed is held back, what the person said about a milestone's solution or intent counts for it, and the order follows the person's own rank, what reaching the milestone unblocks and the earlier target time. Proactivity asks it to order due work, Judgment Calls to order and batch the asks it decided to make, and Objectives which goals matter most.

**Application question:** How many decisions do you want in front of you at once?

**Out of scope:** Whether an ask is made at all (Judgment Calls decides that), holding the goals and their progress (Objectives does that), carrying the person's preferences (Representatives do that), turning a request into a metric (Metric Translation does that), long-term nudges (Guidance does that), deciding what is due (Proactivity does that) and whether work may be done unasked (Judgment Calls does that).

- **Problems:**
  - **[Priorities implied, not stated](SPECS.md#hprob-priorities-are-implied-not-stated):** People often imply their priorities instead of stating them, so an AI weighs everything the same or guesses.
  - **[Unasked work starts in the order it became due](SPECS.md#hprob-unasked-work-starts-in-due-order):** The work the AI is about to start unasked is started in the order it became due, so a daily chore can run before the report the person is waiting for.
  - **[Asks reach a person in arrival order](SPECS.md#hprob-asks-arrive-in-arrival-order):** The questions, decisions and approvals an AI puts to a person reach them in the order they arrived, whatever each one unblocks, so the answer that would free five waiting tasks sits behind a question nothing waits on, and a person with many open asks is shown all of them at once.
  - **[A person's milestones are a flat list](SPECS.md#hprob-goals-are-a-flat-list):** The milestones of the solutions of a person's intents (what each solution is to reach next, with its target time and what it depends on) are held as a flat list, so the AI cannot tell which matters most to the person: a milestone others depend on, one with a near target time and one the person said they care most about look alike, and the AI orders its own work and its questions without knowing.
- **Ideals:**
  - **[Effort follows what the person cares about](SPECS.md#hideal-implied-priorities-reach-esoi):** The system's effort follows what the person cares about most, including what they only imply.
  - **[A person's attention goes to what frees the most work](SPECS.md#hideal-scarce-attention-goes-to-what-unblocks-most):** A person's attention is scarce, so the AI puts first in front of them the question whose answer frees the most work, and no more at once than they welcome.
  - **[The AI knows which goals matter most](SPECS.md#hideal-the-ai-knows-which-goals-matter-most):** The AI knows which of a person's goals matters most to them, and why, from what they stated, how they reacted, deadlines and what depends on what.
- **Used by:** [Align with the people served](../../README.md), [Turn a request into a response](../../README.md), [Keep working toward what matters beyond the request](../../intelligence/SPECS.md#keep-working-toward-what-matters-beyond-the-request)
- **Entry call:** `hubofhubs.run("prioritize-what-competes-for-attention", ...)`
- **Selected implementation:** **[Stated and Carried Fields](SPECS.md#prioritize-what-competes-for-attentionstated_fields):** Orders the candidates by what the person stated and the fields the data carries: what the person pinned first and deferred last, what their feedback implies, the kind in the order the person gave, a blocked item after the unblocked, the person's own rank (ranked first, unranked after), the earlier deadline, the older ask, the more people waiting and the longer since a nudge. Each place has a reason in words and a weighted milestone.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-prioritize-what-competes-for-attention):** Invented, neutral cases that each exercise one generic rule (the person's own rank, nearest deadline, oldest ask, people waiting, time since a nudge, blocked items, and what the person stated: kind order, explicit order, deferral, feedback, not-before, only some kinds); two more families, each source-tagged as an invented rule: asks (what answering unblocks, deadline, effort, time since the person was last asked, the person's order first, a batch limit) and goals, which are solution milestones (what a milestone unblocks, target time, met or ended held back, no metric value ordered the same, what the person said about a solution or intent); a consumer's own ordering rules are scored by the consumer's own arm over cases built on this metric; one number: the share of cases whose whole order equals the reviewed order, balanced with cost and time by [balance.prioritization], weights and budgets fixed before any arm was scored. Mean pairwise agreement is in the details. First stage (free, before building more): the arm as it was before the asks and milestone signals failed about half of the new cases, and an arm that orders only by what an item unblocks failed most of the new cases and every earlier one, so no separate unblock-only arm was built and the field-reading arm was extended. Cannot see: Few cases, all invented to exercise one rule each, so a rule that only a real system's data shows is not measured here; weights derived from implied priorities are not yet compared with what a person confirms. The asks and milestone cases were written after the arm that reads their fields, so a pass shows the rules hold, not that the rules are the right ones for a person; they are checked against what a person confirms only when a consumer's cases are added.
  - **Formula:** [(measurement-harness, 0.3333), (labelled-answer-check, 0.3333), (resource-metering, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[labelled-answer-check](../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)**
    - **[resource-metering](../../self/integrity/measuring_methods/SPECS.md#resource-metering)**
- Implemented by: [`hubofhubs/consciousness/prioritization/__init__.py`](__init__.py), [`hubofhubs/consciousness/prioritization/interface.py`](interface.py), [`hubofhubs/consciousness/prioritization/ordering.py`](ordering.py), [`hubofhubs/consciousness/prioritization/signals.py`](signals.py), [`hubofhubs/consciousness/prioritization/tests/test_prioritization.py`](tests/test_prioritization.py), [`hubofhubs/consciousness/prioritization/types.py`](types.py), [`docs/reference/work-trace-event.schema.json`](../../../docs/reference/work-trace-event.schema.json), [`hubofhubs/consciousness/__init__.py`](../__init__.py) and 262 more

### Top implementations of Prioritize what competes for attention

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Stated and Carried Fields (`stated_fields`) | score 1.00 (34 of 34 cases) | free | selected |
| 2 | As Given (`as_given`) | score 0.32 (1 of 34 cases) | free |  |

How sure: the lead of `stated_fields` is large enough to expect it on other cases like these.

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-prioritize-what-competes-for-attention)**. Invented, neutral cases that each exercise one generic rule (the person's own rank, nearest deadline, oldest ask, people waiting, time since a nudge, blocked items, and what the person stated: kind order, explicit order, deferral, feedback, not-before, only some kinds); two more families, each source-tagged as an invented rule: asks (what answering unblocks, deadline, effort, time since the person was last asked, the person's order first, a batch limit) and goals, which are solution milestones (what a milestone unblocks, target time, met or ended held back, no metric value ordered the same, what the person said about a solution or intent); a consumer's own ordering rules are scored by the consumer's own arm over cases built on this metric; one number: the share of cases whose whole order equals the reviewed order, balanced with cost and time by [balance.prioritization], weights and budgets fixed before any arm was scored.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Stated and Carried Fields](SPECS.md#prioritize-what-competes-for-attentionstated_fields)** | `prioritize-what-competes-for-attention:stated_fields` | Orders the candidates by what the person stated and the fields the data carries: what the person pinned first and deferred last, what their feedback implies, the kind in the order the person gave, a blocked item after the unblocked, the person's own rank (ranked first, unranked after), the earlier deadline, the older ask, the more people waiting and the longer since a nudge. Each place has a reason in words and a weighted milestone. | [`ordering.py`](ordering.py) | selected | none |
| **[As Given](SPECS.md#prioritize-what-competes-for-attentionas_given)** | `prioritize-what-competes-for-attention:as_given` | Keeps the order the candidates arrive in and reads nothing from them. | [`ordering.py`](ordering.py) |  | none |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-prioritize-what-competes-for-attention):** Invented, neutral cases that each exercise one generic rule (the person's own rank, nearest deadline, oldest ask, people waiting, time since a nudge, blocked items, and what the person stated: kind order, explicit order, deferral, feedback, not-before, only some kinds); two more families, each source-tagged as an invented rule: asks (what answering unblocks, deadline, effort, time since the person was last asked, the person's order first, a batch limit) and goals, which are solution milestones (what a milestone unblocks, target time, met or ended held back, no metric value ordered the same, what the person said about a solution or intent); a consumer's own ordering rules are scored by the consumer's own arm over cases built on this metric; one number: the share of cases whose whole order equals the reviewed order, balanced with cost and time by [balance.prioritization], weights and budgets fixed before any arm was scored. Mean pairwise agreement is in the details. First stage (free, before building more): the arm as it was before the asks and milestone signals failed about half of the new cases, and an arm that orders only by what an item unblocks failed most of the new cases and every earlier one, so no separate unblock-only arm was built and the field-reading arm was extended. Cannot see: Few cases, all invented to exercise one rule each, so a rule that only a real system's data shows is not measured here; weights derived from implied priorities are not yet compared with what a person confirms. The asks and milestone cases were written after the arm that reads their fields, so a pass shows the rules hold, not that the rules are the right ones for a person; they are checked against what a person confirms only when a consumer's cases are added. (leader `stated_fields`, 34 of 34 cases)

## Problems

- **[Priorities implied, not stated](SPECS.md#hprob-priorities-are-implied-not-stated):** People often imply their priorities instead of stating them, so an AI weighs everything the same or guesses.
- **[Asks reach a person in arrival order](SPECS.md#hprob-asks-arrive-in-arrival-order):** The questions, decisions and approvals an AI puts to a person reach them in the order they arrived, whatever each one unblocks, so the answer that would free five waiting tasks sits behind a question nothing waits on, and a person with many open asks is shown all of them at once.
- **[A person's milestones are a flat list](SPECS.md#hprob-goals-are-a-flat-list):** The milestones of the solutions of a person's intents (what each solution is to reach next, with its target time and what it depends on) are held as a flat list, so the AI cannot tell which matters most to the person: a milestone others depend on, one with a near target time and one the person said they care most about look alike, and the AI orders its own work and its questions without knowing.
- **[Unasked work starts in the order it became due](SPECS.md#hprob-unasked-work-starts-in-due-order):** The work the AI is about to start unasked is started in the order it became due, so a daily chore can run before the report the person is waiting for.

## Ideals

- **[Effort follows what the person cares about](SPECS.md#hideal-implied-priorities-reach-esoi):** The system's effort follows what the person cares about most, including what they only imply.
- **[A person's attention goes to what frees the most work](SPECS.md#hideal-scarce-attention-goes-to-what-unblocks-most):** A person's attention is scarce, so the AI puts first in front of them the question whose answer frees the most work, and no more at once than they welcome.
- **[The AI knows which goals matter most](SPECS.md#hideal-the-ai-knows-which-goals-matter-most):** The AI knows which of a person's goals matters most to them, and why, from what they stated, how they reacted, deadlines and what depends on what.

## Where to go next

- Up: [hubofhubs](../../README.md)
- Intent: [Consciousness](../README.md)
- Repository: [top README](../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
