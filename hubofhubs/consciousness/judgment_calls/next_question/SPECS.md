# Specifications of next_question

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Consciousness](../../SPECS.md#consciousness)

## Solutions

### ask-the-question-that-matters-most

<!-- esoi-base: name=4aade1d7 approach=5bb0a591 purpose=541c205c description=5cfc1156 out_of_scope=f77903d1 measures_of_success=6e435788 milestones=02d46279 inputs=8a4a0398 outputs=b49a8eba effects=690cfc19 usage_notes=32863d0a application_question=6446a1a7 problem_ids=7b3557c9 ideal_ids=3aff17f8 metric_ids=36e8c239 implementations=d583e1e1 interface_name=4e98b89b selected=b2287daf authoritative_metric_id=36e8c239 milestones_sentence=91e704e4 specializes=f8f0b8ba -->

> Chosen now: [Worth Less the Interruption](#ask-the-question-that-matters-mostworth_less_the_interruption) (it is the one selected and the metric determines it best, 40 of 40 cases).

> Inherited, and not written here: parameters from decide-when-to-ask-a-person.

**Name:** Ask the question that matters most

**Approach:** Weigh what an answer would settle against what asking costs this person, and put one question in front of them only when something is left.

**Purpose:** Give a person clarity through the one question that moves what they care about, without making them regret being asked.

**Description:** Chooses among questions nobody is blocked on: values never given, drafts nobody confirmed, answers that grew old or lost what they stood on, and milestones to look back at. An answer is worth the doubt it removes, for everything that waits on it, in the person's own order, and half as much again when it moves a milestone. From that comes off the minute it takes and the chance that this person did not want it, learned from what they did with the same kind of question. Silence is an answer: nothing is asked when nothing is worth it, after an answer that day, or for the rest of a week in which two questions were passed over. A question passed over rests three days, then twice as long each time. A person who asks for a question gets one whatever the rest says.

**Out of scope:** Questions a piece of work is stopped on, approvals, and carrying the question to the person.

**Measures of success:** What the answers were worth to the person less what the asking cost them, in one number, against the best asking possible for the same person; and how many people turned the questions off.

**Milestones:**
- worth-more-than-it-costs [metric=metric-next-question@tier-4]
  - **Sentence:** Over forty people's thirty days the worth of the answers less the cost of asking is higher than asking the most important question every day and than asking in order, and nobody turned the questions off (metric-next-question).

**Inputs:**
- questions (each open question: id, kind, certainty, age_days, changed_since, unblocks, rank, moves_milestone and effort)
- history (what this person did with each question and each kind of question)
- now (the time)
- invited (the person asked for a question)

**Outputs:**
- question (the id of the one to ask, or empty)
- why (what makes it worth asking, as reason words)
- worth (what is left after the cost)
- others (the ids after it, best first)
- quiet (why nothing is asked)
- next_at (when to look again)

**Effects:** None: the caller keeps the history that `learned` returns.

**Usage notes:** `hubofhubs.run("ask-the-question-that-matters-most", {"questions": [...], "history": {}, "now": "2026-01-05T09:00:00+00:00"})`. The caller words the question and saves the answer where it belongs; this only says which one.

**Application question:** What do you want to be asked about first, and how much asking is too much?

**Problem ids:**
- [hprob-the-question-that-matters-is-not-asked](../../SPECS.md#hprob-the-question-that-matters-is-not-asked) (The question that matters goes unasked)

**Ideal ids:**
- [hideal-one-question-worth-answering](../../SPECS.md#hideal-one-question-worth-answering) (One question worth answering)
- [hideal-asked-only-when-the-person-would-want-it](../../SPECS.md#hideal-asked-only-when-the-person-would-want-it) (Asked only when wanted)

**Metric ids:**
- [metric-next-question](#metric-for-ask-the-question-that-matters-most)

**Implementations:**
- [worth_less_the_interruption](#ask-the-question-that-matters-mostworth_less_the_interruption) (Worth Less the Interruption)
- [most_important_always](#ask-the-question-that-matters-mostmost_important_always) (The Most Important, Always)
- [oldest_first](#ask-the-question-that-matters-mostoldest_first) (First Come, First Asked)

**Interface name:** QuestionChoosing

**Selected:** [worth_less_the_interruption](#ask-the-question-that-matters-mostworth_less_the_interruption) (Worth Less the Interruption)

**Authoritative metric id:** [metric-next-question](#metric-for-ask-the-question-that-matters-most)

**Specializes:** decide-when-to-ask-a-person

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Knowledge:** text` to fill one): Knowledge, Tags, Parameters.

## Implementations

### ask-the-question-that-matters-most:worth_less_the_interruption

<!-- esoi-base: name=16d52a82 description=ae81c418 advantages=92a2e762 disadvantages=396a8358 artifacts=f42a1615 solution_id=5136b5b3 -->

**Name:** Worth Less the Interruption

**Description:** One formula of written assumptions: the doubt an answer removes times what waits on it, the person's own order and a milestone, times how likely this person answers that kind of question, less the minutes and the chance of an unwanted interruption; at most one a day and two passed over a week.

**Advantages:** Goes quiet for a person who does not want it, and says in words why it asks.

**Disadvantages:** Half of what the best possible asking would have been worth: it cannot see which question matters more than its fields say. A person with only low-answering kinds is asked little.

**Artifacts:**
- [hubofhubs/consciousness/judgment_calls/next_question/choosing.py](choosing.py)

**Solution id:** [ask-the-question-that-matters-most](#ask-the-question-that-matters-most) (Ask the question that matters most)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent, Baseline.

## Baselines

### ask-the-question-that-matters-most:most_important_always

<!-- esoi-base: name=19ca2c40 description=a4846c61 advantages=3ef5a3a8 disadvantages=5846241a artifacts=f42a1615 solution_id=5136b5b3 baseline=3e807c40 -->

**Name:** The Most Important, Always

**Description:** The question whose answer would settle most, every day, whatever the person did with it before.

**Advantages:** Simple, and right about the first question.

**Disadvantages:** Repeats what a person passed over, so three in four people turn it off.

**Artifacts:**
- [hubofhubs/consciousness/judgment_calls/next_question/choosing.py](choosing.py)

**Solution id:** [ask-the-question-that-matters-most](#ask-the-question-that-matters-most) (Ask the question that matters most)

**Baseline:** 2026-12-22: A comparison that does not carry out the approach of its solution, kept to measure against.

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### ask-the-question-that-matters-most:oldest_first

<!-- esoi-base: name=92e2cf77 description=6744b2b8 advantages=be739af3 disadvantages=690fe9a9 artifacts=f42a1615 solution_id=5136b5b3 baseline=3e807c40 -->

**Name:** First Come, First Asked

**Description:** The questions in the order they came.

**Advantages:** No judgement to get wrong.

**Disadvantages:** Asks what does not matter as often as what does.

**Artifacts:**
- [hubofhubs/consciousness/judgment_calls/next_question/choosing.py](choosing.py)

**Solution id:** [ask-the-question-that-matters-most](#ask-the-question-that-matters-most) (Ask the question that matters most)

**Baseline:** 2026-12-22: A comparison that does not carry out the approach of its solution, kept to measure against.

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

## Metrics

### Metric for Ask the question that matters most

<!-- esoi-base: purpose=b12d67cb limitations=c2c2ef88 cascading_conditionals=fbbf9eb8 formula=b802b04e cascading_conditionals_instruction=7dadd00b cascading_conditionals_pass=2b3c1a4a cascading_conditionals_when=e74945f1 solution_ids=5136b5b3 measuring_solution_ids=df7138e5 ideal_ids=dc314ce8 command=e9149694 parent_metric_ids=4e170151 -->

**Metric id:** metric-next-question · **Measures:** [ask-the-question-that-matters-most](#ask-the-question-that-matters-most)

**Formula:** [(measurement-harness, 0.3333), (labelled-answer-check, 0.3333), (resource-metering, 0.3333)]

> **Measured by:**
>
> - **measurement-harness** ([measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness))
> - **labelled-answer-check** ([labelled-answer-check](../../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check))
> - **resource-metering** ([resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering))

**Purpose:** Forty drawn people each live thirty days with nine to twenty-four open questions (evaluation/next_question). What each answer is really worth is drawn around its fields and hidden from the arm. A question passed over costs half a plain open question, a minute of answering a twentieth. One number: worth less cost over the best possible asking for the same person. A person who passed over as many questions in seven days as their patience allows turns the questions off, and the case fails.

**Limitations:** Cannot see: the people are drawn and not real; the ranges, the price of an interruption and the smallest patience (three in a week) are the author's, and the selected arm's limit of two a week sits under that patience, so that nobody turned it off is partly built in; whether an answer brought clarity; and how the question was worded. Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:**
- drawn [sample=full | real=no | gate=competitive | tier=4]
  - **Instruction:** Each arm lives the same thirty days with the same forty people, and worth and interruptions are counted together.
  - **Pass:** The mean is higher than every rival's and nobody turned the questions off.
  - **When:** The arm and its rivals are recorded on the same cases.
- lived [sample=sample:30 | real=yes | tier=5]
  - **Instruction:** Thirty real people for fourteen days: questions answered, passed over and turned off, and whether the answer was kept a week later.
  - **Pass:** At least half of the questions shown are answered, and fewer than one person in twenty turned them off.
  - **When:** Thirty people have had the question for fourteen days.

**Solution ids:**
- [ask-the-question-that-matters-most](#ask-the-question-that-matters-most) (Ask the question that matters most)

**Measuring solution ids:**
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [labelled-answer-check](../../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)
- [resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)

**Ideal ids:**
- [hideal-one-question-worth-answering](../../SPECS.md#hideal-one-question-worth-answering) (One question worth answering)

**Command:** esoi run next_question --impl worth_less_the_interruption; esoi run next_question --impl most_important_always; esoi run next_question --impl oldest_first

**Parent metric ids:**
- [metric-judgment-calls](../SPECS.md#metric-for-decide-when-to-ask-a-person)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters.
