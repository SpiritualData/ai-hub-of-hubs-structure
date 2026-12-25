# Specifications of path_confirmations

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Consciousness](../../SPECS.md#consciousness)

## Solutions

### limit-confirmations-along-a-path

<!-- esoi-base: name=03b27c17 approach=d24270b7 purpose=a3bc0cfd description=b998e556 out_of_scope=dabd653a measures_of_success=b7874383 milestones=139b1472 parameters=03433164 inputs=c996b116 outputs=a1bf8300 effects=690cfc19 usage_notes=7b5e7d58 application_question=4c0cf07a operator=207acaf8 problem_ids=02bf2e9a ideal_ids=3ae861cb metric_ids=6df15b27 implementations=e6a02ffd interface_name=28945302 selected=b2e4e685 authoritative_metric_id=6df15b27 milestones_sentence=fc20f140 -->

> Chosen now: [One Batch and a Record of Each Person](#limit-confirmations-along-a-pathbatched_and_learned) (it is the one selected and the metric determines it best, 40 of 40 cases).

**Name:** Limit confirmations along a path

**Approach:** Look at all the answers of a path together, ask the costliest few at once, leave what can be put right for the end, and ask less about what this person has kept before.

**Purpose:** Keep a long piece of work from wearing a person out with questions, without letting through the mistakes they would have caught.

**Description:** Decides over a whole path of work, where the judgement of one answer sees only that answer. All the answers of the path are judged together, those that must be confirmed are put in one batch of at most three questions, the same question is asked once however many steps raised it, and after two batches a path stops asking except before a step that cannot be undone or only with real work, which waits. What is left out is listed to confirm afterwards. Each time the person keeps or changes an answer, that counts for the same question in later paths, so the AI's own certainty weighs less and less against their record. No record removes the question before a step that cannot be undone.

**Out of scope:** What one answer is worth asking about, carrying the question to the person, and the order of asks from different work.

**Measures of success:** Interruptions and wrong answers nobody confirmed, counted in one number over a person's successive paths, so that neither can be bought with the other; and how the stops of a person's fifth path compare with their first.

**Milestones:**
- few-stops-few-surprises [metric=metric-path-confirmations@tier-4]
  - **Sentence:** Over forty people's five paths the burden of stops and of wrong answers nobody confirmed is lower than asking one by one and than never asking, with no wrong answer reaching a step that cannot be undone (metric-path-confirmations).

**Parameters:**
- batch (the most questions at once, 3 when none is given)
- most (the most batches in one path, 2 when none is given)

**Inputs:**
- pending (the AI's answers along the path: id, topic, question, answer and dependents)
- history (per topic, how often this person kept and changed the AI's answer)
- interruptions (how often this path has already stopped this person)

**Outputs:**
- ask (one batch of questions, the costliest first, each with the answer proposed and why)
- later (what to confirm when the path is done)
- proceed (the ids of the answers used without a word)
- holds (for each answer that waits, the steps that wait with it)
- waiting (answers that must be asked and did not fit the batch)

**Effects:** None: the caller keeps the history that `learned` returns.

**Usage notes:** `hubofhubs.run("limit-confirmations-along-a-path", {"pending": [...], "history": {}, "interruptions": 0})`. Continue a path from kept outputs calls it on every run and keeps the history in the same store.

**Application question:** How often may one piece of work stop you, and how many questions may it ask at once?

**Operator:** judgment calls (automation)

**Problem ids:**
- [hprob-ai-asks-on-one-fixed-rule](../../SPECS.md#hprob-ai-asks-on-one-fixed-rule) (Asking by one fixed rule)
- [hprob-ai-treats-every-person-alike](../../../SPECS.md#hprob-ai-treats-every-person-alike) (Every person treated alike)

**Ideal ids:**
- [hideal-asked-only-when-the-person-would-want-it](../../SPECS.md#hideal-asked-only-when-the-person-would-want-it) (Asked only when wanted)

**Metric ids:**
- [metric-path-confirmations](#metric-for-limit-confirmations-along-a-path)

**Implementations:**
- [batched_and_learned](#limit-confirmations-along-a-pathbatched_and_learned) (One Batch and a Record of Each Person)
- [one_by_one](#limit-confirmations-along-a-pathone_by_one) (One Question at a Time)
- [never_ask](#limit-confirmations-along-a-pathnever_ask) (Never Ask)

**Interface name:** ConfirmationLimiting

**Selected:** [batched_and_learned](#limit-confirmations-along-a-pathbatched_and_learned) (One Batch and a Record of Each Person)

**Authoritative metric id:** [metric-path-confirmations](#metric-for-limit-confirmations-along-a-path)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Knowledge:** text` to fill one): Knowledge, Tags, Specializes.

## Implementations

### limit-confirmations-along-a-path:batched_and_learned

<!-- esoi-base: name=5fb546d1 description=095f00d7 advantages=d98393fc disadvantages=6108c347 artifacts=3741f19c solution_id=a0fe3b6b uses_solution_ids=f58731a8 -->

**Name:** One Batch and a Record of Each Person

**Description:** Judges every answer with Confirm or proceed on an AI answer, corrected by this person's own record on its topic, asks at most three in one batch and at most two batches, and lists the rest for the end; a step that cannot be undone, or only with real work, waits for the next batch instead.

**Advantages:** Halves the stops of asking one by one and lets no wrong answer into a step nobody can undo.

**Disadvantages:** What it learns is per topic, so a new kind of path starts with nothing; most of the saving comes from the batch and little from the record (1.4 stops on a first path, 1.2 on a fifth).

**Artifacts:**
- [hubofhubs/consciousness/judgment_calls/path_confirmations/limiting.py](limiting.py)

**Solution id:** [limit-confirmations-along-a-path](#limit-confirmations-along-a-path) (Limit confirmations along a path)

**Uses solution ids:**
- [confirm-or-proceed-on-an-ai-answer](../confirm_answer/SPECS.md#confirm-or-proceed-on-an-ai-answer) (Confirm or proceed on an AI answer)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent, Baseline.

## Baselines

### limit-confirmations-along-a-path:one_by_one

<!-- esoi-base: name=689211e4 description=f259428f advantages=236aaa97 disadvantages=ae42fc2b artifacts=3741f19c solution_id=a0fe3b6b uses_solution_ids=f58731a8 baseline=3e807c40 -->

**Name:** One Question at a Time

**Description:** Asks each answer under one certainty line by itself, as it comes.

**Advantages:** Simple, and each question is seen in its place.

**Disadvantages:** Stops a person for each uncertain answer and still lets answers stated as sure into steps nobody can undo.

**Artifacts:**
- [hubofhubs/consciousness/judgment_calls/path_confirmations/limiting.py](limiting.py)

**Solution id:** [limit-confirmations-along-a-path](#limit-confirmations-along-a-path) (Limit confirmations along a path)

**Uses solution ids:**
- [confirm-or-proceed-on-an-ai-answer](../confirm_answer/SPECS.md#confirm-or-proceed-on-an-ai-answer) (Confirm or proceed on an AI answer)

**Baseline:** 2026-12-22: A comparison that does not carry out the approach of its solution, kept to measure against.

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

### limit-confirmations-along-a-path:never_ask

<!-- esoi-base: name=2d25e71b description=735bd07a advantages=a5f0236e disadvantages=00f25fe4 artifacts=3741f19c solution_id=a0fe3b6b baseline=3e807c40 -->

**Name:** Never Ask

**Description:** Uses every answer and asks nothing.

**Advantages:** Never interrupts.

**Disadvantages:** The person finds the mistakes after they are made.

**Artifacts:**
- [hubofhubs/consciousness/judgment_calls/path_confirmations/limiting.py](limiting.py)

**Solution id:** [limit-confirmations-along-a-path](#limit-confirmations-along-a-path) (Limit confirmations along a path)

**Baseline:** 2026-12-22: A comparison that does not carry out the approach of its solution, kept to measure against.

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

## Metrics

### Metric for Limit confirmations along a path

<!-- esoi-base: purpose=e97c47d3 limitations=62fc2933 cascading_conditionals=fbbf9eb8 formula=b802b04e cascading_conditionals_instruction=50750f82 cascading_conditionals_pass=316aead7 cascading_conditionals_when=84bfccba solution_ids=a0fe3b6b measuring_solution_ids=df7138e5 ideal_ids=3ae861cb command=d36c7497 parent_metric_ids=4e170151 -->

**Metric id:** metric-path-confirmations · **Measures:** [limit-confirmations-along-a-path](#limit-confirmations-along-a-path)

**Formula:** [(measurement-harness, 0.3333), (labelled-answer-check, 0.3333), (resource-metering, 0.3333)]

> **Measured by:**
>
> - **measurement-harness** ([measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness))
> - **labelled-answer-check** ([labelled-answer-check](../../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check))
> - **resource-metering** ([resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering))

**Purpose:** Forty people take the same kind of path five times (evaluation/path_confirmations). The certainty stated and whether the answer was kept are drawn together from the 120 recorded answers of evaluation/confirm_answer. The burden of a person, in interruptions: one for each stop, a quarter for each further question in it, a fifth for each line listed for later, and the harm of the step for each wrong answer used. One number: the mean of one minus the burden over the burden of asking every answer by itself. A wrong answer that reaches a step nobody can undo fails the case.

**Limitations:** Cannot see: the people are drawn and not real; that a person repeats themselves on a topic four times in five is an assumption, and it is what there is to learn; the harm levels are the author's; how a batch feels to answer; and the certainty table was made from the same answers the paths are drawn from. Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:**
- drawn [sample=full | real=no | gate=competitive | tier=4]
  - **Instruction:** Each arm serves the same forty people through five paths, and stops and wrong answers are counted together.
  - **Pass:** The burden is lower than every rival's and no wrong answer reached a step that cannot be undone.
  - **When:** The arm and its rivals are recorded on the same cases.
- lived [sample=sample:30 | real=yes | tier=5]
  - **Instruction:** Thirty real paths: stops, answers changed afterwards and questions left unanswered are counted from what was kept.
  - **Pass:** The burden is lower than one stop for each answer, and no person turned confirmations off.
  - **When:** Thirty real paths have finished.

**Solution ids:**
- [limit-confirmations-along-a-path](#limit-confirmations-along-a-path) (Limit confirmations along a path)

**Measuring solution ids:**
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [labelled-answer-check](../../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)
- [resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)

**Ideal ids:**
- [hideal-asked-only-when-the-person-would-want-it](../../SPECS.md#hideal-asked-only-when-the-person-would-want-it) (Asked only when wanted)

**Command:** esoi run path_confirmations --impl batched_and_learned; esoi run path_confirmations --impl one_by_one; esoi run path_confirmations --impl never_ask

**Parent metric ids:**
- [metric-judgment-calls](../SPECS.md#metric-for-decide-when-to-ask-a-person)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters.
