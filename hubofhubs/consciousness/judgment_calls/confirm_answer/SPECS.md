# Specifications of confirm_answer

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Consciousness](../../SPECS.md#consciousness)

## Solutions

### confirm-or-proceed-on-an-ai-answer

<!-- esoi-base: name=0a43ea84 approach=de243a55 purpose=03b0789a description=363763b9 out_of_scope=d003e895 measures_of_success=d18351b6 milestones=25c5c68a knowledge=741d778e parameters=4fdaef7d inputs=e400955c outputs=d2f41314 effects=3128e51e usage_notes=6a678939 operator=207acaf8 problem_ids=4a1b1ed9 ideal_ids=3ae861cb metric_ids=c3a65957 implementations=b8076aea interface_name=599060ae selected=657f9571 authoritative_metric_id=c3a65957 milestones_sentence=186ed874 -->

> Chosen now: [Expected Loss Against One Interruption](#confirm-or-proceed-on-an-ai-answerexpected_loss) (it is the one selected and the metric determines it best, 480 of 480 cases).

**Name:** Confirm or proceed on an AI answer

**Approach:** Weigh the chance that an AI's answer is wrong against what being wrong would cost through each step that uses it, and stop a person only where that is more than the cost of asking.

**Purpose:** Let work go on with the answers an AI can give in a person's place, and put in front of that person the few whose mistakes they would pay for.

**Description:** Decides, for one answer an AI gave to an application question, whether the person confirms it before what depends on it runs, confirms it afterwards or is not asked. The AI states how sure it is in the call that gives the answer, so the decision costs no model call. That number is not taken as a chance: a measured table says how often answers stated at each level were kept. The chance of being wrong is multiplied by what a wrong answer does through each step that uses it, in interruptions of a person. A step that cannot be undone always waits, a step that is only run again never does, and what a person said themselves is never put back to them. The answer names the steps that wait, so everything else goes on. A question the AI raised itself is judged the same way, with one thing before it: what costs money, goes outside, gives access, concerns somebody else or can't plainly be undone waits however sure the AI is. A model describes what settling the question would do; code decides. The person's own words about such questions go before the default in both directions.

**Out of scope:** Whether a risky step itself is allowed, however sure its values are; how many confirmations a person gets and in what order; and an answer nobody has yet.

**Measures of success:** The burden on the person, in interruptions: being asked, and being left with a wrong answer nobody confirmed, on answers whose real outcome is known. How close stated certainty comes to how often answers are kept is recorded beside it.

**Milestones:**
- weighs-what-is-at-stake [metric=metric-confirm-or-proceed@tier-4]
  - **Sentence:** The mean burden on a person over 480 uses of answers with a known outcome is lower than asking about every answer and than one certainty line, and no wrong answer reaches a step that cannot be undone (metric-confirm-or-proceed).

**Knowledge:**
- A certainty a fast-tier model states orders its answers but is not a chance. Over 60 written cases an answer that was kept had been stated surer than one that was not 79% of the time, and over 60 real decisions 72%. At the bottom the number is far too low: of answers stated at 0, 44% were kept. At 0.75, 83% were kept, and at 1, 95%. *(evidence; result:confirm_answer live run, claude-haiku-5-5, 2026-12-22)* <!-- k-confirm-answer-1 -->
- The correction made on one set holds on the other. The table from the written cases took the Brier score on the real decisions from 0.272 to 0.189, and the table from the real decisions took it on the written cases from 0.215 to 0.166; guessing the average gives 0.228 and 0.223. *(evidence; result:confirm_answer live run, claude-haiku-5-5, 2026-12-22)* <!-- k-confirm-answer-2 -->
- What a wrong answer costs, in interruptions: 0.5 when a step is only run again, 3 when the person meets it and puts it right, 10 when it takes real work to put right. A step that cannot be undone is not on the scale and always waits. *(assumption; drafted by an AI, 2026-12-22, for the owner to confirm)* <!-- k-confirm-answer-3 -->
- Thirty invented questions an AI raised, written by an AI that had not seen the prompt, were decided as expected 29 times when a middle-tier model read what settling them would do, and 26 times with a fast-tier one. Neither settled a question that had to wait (16 of the 30). The questions are short and invented; no real answered question is among them. *(evidence; result:evaluation/confirm_answer/asks.py, claude-sonnet-5-5 and claude-haiku-5-5, 2026-12-26)* <!-- k-confirm-answer-4 -->

**Parameters:** calibration_table (how often answers stated at each certainty were kept, by default the measured table beside the code)

**Inputs:**
- answer (the answer: value, sure from 0 to 1, and source, stated when the person said it; for a question the AI raised, also stakes and told, as read_stakes gives them)
- dependents (each step that uses it, with harm: none, redo, noticed, lasting or never)

**Outputs:**
- decision (before, after or proceed)
- holds (the ids of the steps that wait for the person)
- chance_wrong (the chance of being wrong, after the measured correction)
- loss (what being wrong is expected to cost, in interruptions)
- reason (why)
- waits_because (for a question: the stakes, or the person's words, that make it wait)
- settles_after_days (for a question that needn't stop the work: how long it is shown before its drafted answer stands)

**Effects:** None: it reads its table and calls no model.

**Usage notes:** `hubofhubs.run("confirm-or-proceed-on-an-ai-answer", {"answer": {"value": "weekly", "sure": 0.75}, "dependents": [{"id": "send", "harm": "lasting"}]})`. A prompt that asks for a certainty uses the one wording in `stated.py` (SURE_RULE), because the table holds for that wording. The harm levels are stated in `judging.py`. For a question the AI raised: `read_stakes(question, draft, rules, ask)` in `stakes.py` with the middle tier, its `stakes` and `told` into the answer, its `if_wrong` as the harm of the one dependent.

**Operator:** judgment calls (automation)

**Problem ids:**
- [hprob-ai-asks-on-one-fixed-rule](../../SPECS.md#hprob-ai-asks-on-one-fixed-rule) (Asking by one fixed rule)

**Ideal ids:**
- [hideal-asked-only-when-the-person-would-want-it](../../SPECS.md#hideal-asked-only-when-the-person-would-want-it) (Asked only when wanted)

**Metric ids:**
- [metric-confirm-or-proceed](#metric-for-confirm-or-proceed-on-an-ai-answer)

**Implementations:**
- [expected_loss](#confirm-or-proceed-on-an-ai-answerexpected_loss) (Expected Loss Against One Interruption)
- [certainty_line](#confirm-or-proceed-on-an-ai-answercertainty_line) (One Certainty Line)
- [ask_every_answer](#confirm-or-proceed-on-an-ai-answerask_every_answer) (Ask About Every Answer)

**Interface name:** AnswerConfirming

**Selected:** [expected_loss](#confirm-or-proceed-on-an-ai-answerexpected_loss) (Expected Loss Against One Interruption)

**Authoritative metric id:** [metric-confirm-or-proceed](#metric-for-confirm-or-proceed-on-an-ai-answer)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Tags:** text` to fill one): Tags, Application question, Specializes.

## Implementations

### confirm-or-proceed-on-an-ai-answer:expected_loss

<!-- esoi-base: name=65468323 description=649ff966 advantages=96dea635 disadvantages=3c238bde artifacts=bbfa3398 solution_id=f58731a8 -->

**Name:** Expected Loss Against One Interruption

**Description:** Corrects the stated certainty with the measured table, multiplies the chance of being wrong by the harm of each step that uses the answer, and holds the steps where that is more than one interruption, plus every step that cannot be undone. What is worth a line is listed for later; the rest goes on.

**Advantages:** Free and instant, asks less where a mistake is cheap and more where it is not, and says which step waits and why.

**Disadvantages:** The harm levels (0.5, 3 and 10 interruptions) are assumptions, and the table comes from 120 answers of one model, half of them written cases. What settling a question would do is read by a model, and a wrong reading of all five stakes would settle one that had to wait.

**Artifacts:**
- [hubofhubs/consciousness/judgment_calls/confirm_answer/judging.py](judging.py)
- [hubofhubs/consciousness/judgment_calls/confirm_answer/calibration.csv](calibration.csv)
- [hubofhubs/consciousness/judgment_calls/confirm_answer/stated.py](stated.py)
- [hubofhubs/consciousness/judgment_calls/confirm_answer/stakes.py](stakes.py)

**Solution id:** [confirm-or-proceed-on-an-ai-answer](#confirm-or-proceed-on-an-ai-answer) (Confirm or proceed on an AI answer)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent, Baseline.

## Baselines

### confirm-or-proceed-on-an-ai-answer:certainty_line

<!-- esoi-base: name=2d2db7e9 description=5f3fc29b advantages=70891bee disadvantages=4fdf211b artifacts=f49b8cc0 solution_id=f58731a8 baseline=3e807c40 -->

**Name:** One Certainty Line

**Description:** Asks whenever the stated certainty is under Leaning, whatever the answer is used for.

**Advantages:** Free, and one number to explain.

**Disadvantages:** Lets an answer stated as sure into a step nobody can undo, and stops a person for a mistake that costs nothing.

**Artifacts:**
- [hubofhubs/consciousness/judgment_calls/confirm_answer/judging.py](judging.py)

**Solution id:** [confirm-or-proceed-on-an-ai-answer](#confirm-or-proceed-on-an-ai-answer) (Confirm or proceed on an AI answer)

**Baseline:** 2026-12-22: A comparison that does not carry out the approach of its solution, kept to measure against.

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### confirm-or-proceed-on-an-ai-answer:ask_every_answer

<!-- esoi-base: name=fc834746 description=b4bd9ca1 advantages=7f7ac089 disadvantages=157d3a1f artifacts=f49b8cc0 solution_id=f58731a8 baseline=3e807c40 -->

**Name:** Ask About Every Answer

**Description:** Has the person confirm every answer before anything uses it.

**Advantages:** No wrong answer is ever used.

**Disadvantages:** Two of three confirmations only confirm what was right.

**Artifacts:**
- [hubofhubs/consciousness/judgment_calls/confirm_answer/judging.py](judging.py)

**Solution id:** [confirm-or-proceed-on-an-ai-answer](#confirm-or-proceed-on-an-ai-answer) (Confirm or proceed on an AI answer)

**Baseline:** 2026-12-22: A comparison that does not carry out the approach of its solution, kept to measure against.

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

## Metrics

### Metric for Confirm or proceed on an AI answer

<!-- esoi-base: purpose=2c88eef1 limitations=643aaa04 cascading_conditionals=1bf7b432 formula=b802b04e cascading_conditionals_instruction=b22961ec cascading_conditionals_pass=77282433 cascading_conditionals_when=fdd1e818 solution_ids=f58731a8 measuring_solution_ids=df7138e5 ideal_ids=3ae861cb command=062097c1 parent_metric_ids=4e170151 -->

**Metric id:** metric-confirm-or-proceed · **Measures:** [confirm-or-proceed-on-an-ai-answer](#confirm-or-proceed-on-an-ai-answer)

**Formula:** [(measurement-harness, 0.3333), (labelled-answer-check, 0.3333), (resource-metering, 0.3333)]

> **Measured by:**
>
> - **measurement-harness** ([measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness))
> - **labelled-answer-check** ([labelled-answer-check](../../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check))
> - **resource-metering** ([resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering))

**Purpose:** One hundred and twenty recorded answers with a known outcome (evaluation/confirm_answer), sixty to written cases and sixty to requests real people decided on, each used by one step of each kind of harm. The burden of a case, in interruptions: one when the person is asked first, a fifth when the answer is listed for later, and the harm of the step when a wrong answer was used. One number: the mean of one minus the burden over the largest burden a case can have. A wrong answer that reaches a step nobody can undo fails its case.

**Limitations:** Cannot see: the harm levels are the author's and weigh the result; the written cases' outcomes are drawn from chances the author stated; the real decisions are approvals and not application answers, from one organization; and one fast-tier model gave every certainty. The table an answer is judged with is made from the other set, so no answer is judged by a table it is in. Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:**
- recorded [sample=full | real=no | gate=competitive | tier=4]
  - **Instruction:** Each recorded answer is judged and its burden counted from its known outcome.
  - **Pass:** The burden is lower than every rival's and no wrong answer reached a step that cannot be undone.
  - **When:** The arm and its rivals are recorded on the same cases.
- lived [sample=sample:100 | real=yes | tier=5]
  - **Instruction:** A hundred confirmations real people answered on real paths, with the certainty the AI stated: the burden is counted, and the table is made again from them.
  - **Pass:** The burden stays lower than asking about every answer.
  - **When:** A hundred answered confirmations are kept.

**Solution ids:**
- [confirm-or-proceed-on-an-ai-answer](#confirm-or-proceed-on-an-ai-answer) (Confirm or proceed on an AI answer)

**Measuring solution ids:**
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [labelled-answer-check](../../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)
- [resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)

**Ideal ids:**
- [hideal-asked-only-when-the-person-would-want-it](../../SPECS.md#hideal-asked-only-when-the-person-would-want-it) (Asked only when wanted)

**Command:** esoi run confirm_answer --impl expected_loss; esoi run confirm_answer --impl certainty_line; esoi run confirm_answer --impl ask_every_answer

**Parent metric ids:**
- [metric-judgment-calls](../SPECS.md#metric-for-decide-when-to-ask-a-person)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters.
