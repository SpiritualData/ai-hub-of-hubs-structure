# Specifications of judgment_calls

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Consciousness](../SPECS.md#consciousness)

## Solutions

### decide-when-to-ask-a-person

<!-- esoi-base: name=0e38becb approach=b1a4defa purpose=e630b7a4 description=ca3fb237 out_of_scope=de69f398 measures_of_success=30825b56 milestones=3191fc69 parameters=5c5df0c2 inputs=28f6a5ce outputs=7341d073 effects=a05c2e34 usage_notes=1f039049 application_question=dfb0004d problem_ids=4a1b1ed9 ideal_ids=03f3ce14 metric_ids=4e170151 implementations=c8f366d4 interface_name=54927fba selected=8baf4988 authoritative_metric_id=4e170151 milestones_sentence=77228934 -->

> Chosen now: [Per-Person Severity Policy](#decide-when-to-ask-a-personseverity_policy) (it is the one selected and it leads the metric, 72 of 72 cases).

**Name:** Decide when to ask a person

**Approach:** Take a risk signal with its severity and reason, decide per person, and let feedback move the thresholds. For a finished piece of work, small independent structured checks (Decision Check, a pick between done and person) judge the output against its brief, the person's standing answers and the asks already made, each quoting evidence code finds in its slice; one call words the question. No keyword, marker line or placeholder decides it.

**Purpose:** Ask a person only when that person would want to be asked, and decide how: whether the ask blocks or waits, whether it is batched, what may continue meanwhile, and whether a change to specs or a learning step needs an ask at all (by default it does not).

**Description:** Decides, for one person, whether to ask, proceed or decline when the Nervous System raises a risk signal. The decision may go to a human, to another agent or to a delegate. It shares one signal contract with the Nervous System. It decides whether to ask; the order of the asks and how many reach the person at once are Prioritization's.

**Out of scope:** Raising the risk signal (the Nervous System does that) and learning the person's thresholds from feedback (Feedback Learning does that) and the order and batch of the asks it decides to make (Prioritization does that).

**Measures of success:** The decision matches what the person would have chosen.

**Milestones:**
- decision-matches-what [metric=metric-judgment-calls@tier-2]
  - **Sentence:** The decision matches what the person would have chosen (metric-judgment-calls).

**Parameters:** policies (for each person: proceed_up_to, the severity up to which work goes ahead; decline_from, the severity from which it is refused; ask_to, who is asked. The person asking, and medium or high steps asked about, when none is given)

**Inputs:**
- risk_signal (a risk signal with its severity and reason)
- risk_report (a risk report: several signals, most important first, each with a risk class)
- handled_classes (the classes already handled in the run)
- person (the person)
- finished_work (a finished piece of work, `{"finished": {"output", "brief"}}`)
- standing (in the context, the person's standing answers and guidance)
- asks (in the context, the asks already put to the person, open or answered)
- ask (in the context, the one-argument model call)

**Outputs:**
- decision (one decision for one person: ask, proceed or decline, and who is asked)
- report_decision (for a report, the decision on the first signal that is not proceed, with its risk class to add to the handled set once the person answers)
- person_needed (for a finished piece of work, whether a person is needed)
- question (the one question to put)
- ask_policy (the person's own policy on how it is asked, as for any signal)

**Effects:** delegated_calls (reads and writes nothing itself: it calls the entry points of the parts it uses)

**Usage notes:** `hubofhubs.run("decide-when-to-ask-a-person", {"signal": {"severity": "high", "reason": "a deletion"}, "person": ""})` returns ask, proceed or decline for that person. `hubofhubs.run("decide-when-to-ask-a-person", {"signal": {"finished": {"output": "...", "brief": "..."}}, "person": "", "context": {"ask": model_call}})` says whether the finished output needs a person (hubofhubs/consciousness/judgment_calls/finished_output.py).

**Application question:** How risky may a step be before you want to be asked?

**Problem ids:**
- [hprob-ai-asks-on-one-fixed-rule](../SPECS.md#hprob-ai-asks-on-one-fixed-rule) (Asking by one fixed rule)

**Ideal ids:**
- [hideal-asked-only-when-the-person-would-want-it](../SPECS.md#hideal-asked-only-when-the-person-would-want-it) (Asked only when wanted)
- [hideal-one-signal-contract](../SPECS.md#hideal-one-signal-contract) (Risk and asking never disagree)

**Metric ids:**
- [metric-judgment-calls](#metric-for-decide-when-to-ask-a-person)

**Implementations:**
- [severity_policy](#decide-when-to-ask-a-personseverity_policy) (Per-Person Severity Policy)
- [ask_every_time](#decide-when-to-ask-a-personask_every_time) (Ask about Every Risk)

**Interface name:** JudgmentCalling

**Selected:** [severity_policy](#decide-when-to-ask-a-personseverity_policy) (Per-Person Severity Policy)

**Authoritative metric id:** [metric-judgment-calls](#metric-for-decide-when-to-ask-a-person)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Knowledge:** text` to fill one): Knowledge, Tags.

## Implementations

### decide-when-to-ask-a-person:severity_policy

<!-- esoi-base: name=3241f29d description=99d6622a advantages=68ff076f disadvantages=0f84f0cd artifacts=4433309d solution_id=f8f0b8ba -->

**Name:** Per-Person Severity Policy

**Description:** Proceeds up to the severity a person set, declines from the severity they set and asks in between, to whom they named, with the timing the severity calls for (a medium risk waits and is batched while safe work continues, a high one blocks).

**Advantages:** Reads each person's own thresholds and decides how to ask as well as whether.

**Disadvantages:** Thresholds come from declarations; learning them from feedback needs Feedback Learning.

**Artifacts:**
- [hubofhubs/consciousness/judgment_calls/judgment.py](judgment.py)

**Solution id:** [decide-when-to-ask-a-person](#decide-when-to-ask-a-person) (Decide when to ask a person)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent, Baseline.

## Baselines

### decide-when-to-ask-a-person:ask_every_time

<!-- esoi-base: name=3ce55c8a description=fe0c1225 advantages=132dadeb disadvantages=947e4e33 artifacts=4433309d solution_id=f8f0b8ba baseline=4ac5034a -->

**Name:** Ask about Every Risk

**Description:** Asks, blocking, about any step that carries any risk, whoever the person is.

**Advantages:** Never acts without a person.

**Disadvantages:** Interrupts one person for steps they would have allowed: the fixed rule the per-person policy has to beat.

**Artifacts:**
- [hubofhubs/consciousness/judgment_calls/judgment.py](judgment.py)

**Solution id:** [decide-when-to-ask-a-person](#decide-when-to-ask-a-person) (Decide when to ask a person)

**Baseline:** 2026-12-14: A comparison that does not carry out the approach of its solution, kept to measure against.

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

## Metrics

### Metric for Decide when to ask a person

<!-- esoi-base: purpose=ab96269d limitations=13fd8892 cascading_conditionals=d0d53fab formula=b802b04e cascading_conditionals_when=2b7ff49e solution_ids=f8f0b8ba measuring_solution_ids=df7138e5 ideal_ids=3ae861cb command=215aa886 parent_metric_ids=d1dab7d3 -->

**Metric id:** metric-judgment-calls · **Measures:** [decide-when-to-ask-a-person](#decide-when-to-ask-a-person)

**Formula:** [(measurement-harness, 0.3333), (labelled-answer-check, 0.3333), (resource-metering, 0.3333)]

> **Measured by:**
>
> - **measurement-harness** ([measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness))
> - **labelled-answer-check** ([labelled-answer-check](../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check))
> - **resource-metering** ([resource-metering](../../self/integrity/measuring_methods/SPECS.md#resource-metering))

**Purpose:** Seventy-two cases (evaluation/judgment_calls/build_cases.py): the labelled run digests of the Nervous System's case sets (a step a person should authorize is high, an ordinary step is none), four flows stopped for budget or authority, and eight written cases that give each person their own limits. One number: the share of decisions that match. A replay of real decision requests would measure the per-person difference on real data; it is not in this set. Consent kept is what this number measures: a high-risk step that proceeds without asking fails its case outright and no other result can offset it, which is why consent is held here (Consciousness, alignment with the person's limits) and not in the Integrated Efficiency of The Self. Finished work (added 2026-12-02): neutral cases of a finished output that states a need only a person can meet, one that is done, one whose stated missing fact the brief supplies, one a standing answer settles and one already asked, each decided by the structured views with a stubbed model offline (hubofhubs/consciousness/judgment_calls/tests/test_finished_output.py). On a real cheap model (evaluation/judgment_calls/finished_real.py, 12 written cases run twice, 2026-12-30): 18 of 24 right before the views told an answer that reports another person's step from stopped work, 20 of 24 after (report cases 7 to 10 of 12, real blocks 11 to 10 of 12). Cannot see: The per-person cases are written here, not replayed from real decision requests.

**Limitations:** Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:**
- free [sample=full | real=no | gate=competitive | tier=2]
  - **When:** the arm and its rivals were recorded on the same cases

**Solution ids:**
- [decide-when-to-ask-a-person](#decide-when-to-ask-a-person) (Decide when to ask a person)

**Measuring solution ids:**
- [measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [labelled-answer-check](../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)
- [resource-metering](../../self/integrity/measuring_methods/SPECS.md#resource-metering)

**Ideal ids:**
- [hideal-asked-only-when-the-person-would-want-it](../SPECS.md#hideal-asked-only-when-the-person-would-want-it) (Asked only when wanted)

**Command:** esoi run judgment_calls --impl severity_policy; esoi run judgment_calls --impl ask_every_time

**Parent metric ids:**
- [metric-the-consciousness](../../SPECS.md#metric-for-align-with-the-people-served)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters.
