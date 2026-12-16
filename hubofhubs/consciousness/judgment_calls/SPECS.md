# Specifications of judgment_calls

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Adapting to the humans the system works with](../SPECS.md#consciousness)

## Solutions

### judgment-calls

<!-- esoi-base: name=5a71d227 description=ca3fb237 purpose=e630b7a4 approach=b1a4defa out_of_scope=de69f398 measures_of_success=30825b56 milestones=3191fc69 parameters=903ea500 inputs=e0d58fcb outputs=6f4cc5d4 effects=f798d6d9 usage_notes=92a37ee6 application_question=7f7b5572 problem_ids=4a1b1ed9 ideal_ids=03f3ce14 metric_ids=4e170151 implementations=c8f366d4 interface_name=54927fba selected=8baf4988 authoritative_metric_id=4e170151 delegates_to=5e29d6b8 milestones_sentence=77228934 -->

> Chosen now: [Per-person severity policy](#judgment-callsseverity_policy) (it is the one selected and it leads the metric, 72 of 72 cases).

**Name**: Judgment Calls

**Description**: Decides, for one person, whether to ask, proceed or decline when the Nervous System raises a risk signal. The decision may go to a human, to another agent or to a delegate. It shares one signal contract with the Nervous System. It decides whether to ask; the order of the asks and how many reach the person at once are Prioritization's.

**Purpose**: Ask a person only when that person would want to be asked, and decide how: whether the ask blocks or waits, whether it is batched, what may continue meanwhile, and whether a change to specs or a learning step needs an ask at all (by default it does not).

**Approach**: Take a risk signal with its severity and reason, decide per person, and let feedback move the thresholds. For a finished piece of work, small independent structured checks (Decision Check, a pick between done and person) judge the output against its brief, the person's standing answers and the asks already made, each quoting evidence code finds in its slice; one call words the question. No keyword, marker line or placeholder decides it.

**Out of scope**: Raising the risk signal (the Nervous System does that) and learning the person's thresholds from feedback (Feedback Learning does that) and the order and batch of the asks it decides to make (Prioritization does that).

**Measures of success**: The decision matches what the person would have chosen.

**Milestones**:
- decision-matches-what [metric=metric-judgment-calls@tier-2]
  - **Sentence**: The decision matches what the person would have chosen (metric-judgment-calls).

**Parameters**: None.

**Inputs**: A risk signal with its severity and reason, or a risk report (several signals, most important first, each with a risk class), the classes already handled in the run, and the person. Or a finished piece of work (`{"finished": {"output", "brief"}}`) with, in the context, the person's standing answers and guidance (`standing`), the asks already put to them, open or answered (`asks`), and the one-argument model call (`ask`).

**Outputs**: One decision for one person: ask, proceed or decline, and who is asked. For a report, the decision on the first signal that is not proceed, with its risk class to add to the handled set once the person answers. For a finished piece of work: whether a person is needed (`person_needed`), the one question to put (`question`), and the person's own policy on how it is asked, as for any signal.

**Effects**: Reads and writes nothing itself: it calls the entry points of the parts it uses.

**Usage notes**: `hubofhubs.run("judgment-calls", {"signal": {"severity": "high", "reason": "a deletion"}, "person": ""})` returns ask, proceed or decline for that person. `hubofhubs.run("judgment-calls", {"signal": {"finished": {"output": "...", "brief": "..."}}, "person": "", "context": {"ask": model_call}})` says whether the finished output needs a person (hubofhubs/consciousness/judgment_calls/finished_output.py).

**Application question**: What would you want to be asked about before the AI goes ahead, and what may carry on while it waits for you?

**Problem ids**:
- [hprob-ai-asks-on-one-fixed-rule](../SPECS.md#hprob-ai-asks-on-one-fixed-rule) (Asking by one fixed rule)

**Ideal ids**:
- [hideal-asked-only-when-the-person-would-want-it](../SPECS.md#hideal-asked-only-when-the-person-would-want-it) (Asked only when wanted)
- [hideal-one-signal-contract](../SPECS.md#hideal-one-signal-contract) (Risk and asking never disagree)

**Metric ids**:
- [metric-judgment-calls](#metric-judgment-calls)

**Implementations**:
- [severity_policy](#judgment-callsseverity_policy) (Per-person severity policy)
- [ask_every_time](#judgment-callsask_every_time) (Ask about every risk)

**Interface name**: JudgmentCalling

**Selected**: [severity_policy](#judgment-callsseverity_policy) (Per-person severity policy)

**Authoritative metric id**: [metric-judgment-calls](#metric-judgment-calls)

**Delegates to**:
- [nervous-system](../../intelligence/nervous_system/SPECS.md#nervous-system) (Nervous System)
- [feedback-learning](../feedback_learning/SPECS.md#feedback-learning) (Feedback Learning)
- [prioritization](../prioritization/SPECS.md#prioritization) (Prioritization)
- [decision-check](../../intelligence/critical_thinking/decision_check/SPECS.md#decision-check) (Decision Check)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Knowledge**: text` to fill one): Knowledge, Tags, Change driver.

## Implementations

### judgment-calls:severity_policy

<!-- esoi-base: solution_id=83b97b61 name=466a9890 description=99d6622a advantages=68ff076f disadvantages=0f84f0cd artifacts=4433309d -->

**Solution id**: [judgment-calls](#judgment-calls) (Judgment Calls)

**Name**: Per-person severity policy

**Description**: Proceeds up to the severity a person set, declines from the severity they set and asks in between, to whom they named, with the timing the severity calls for (a medium risk waits and is batched while safe work continues, a high one blocks).

**Advantages**: Reads each person's own thresholds and decides how to ask as well as whether.

**Disadvantages**: Thresholds come from declarations; learning them from feedback needs Feedback Learning.

**Artifacts**:
- [hubofhubs/consciousness/judgment_calls/judgment.py](judgment.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent, Baseline.

## Baselines

### judgment-calls:ask_every_time

<!-- esoi-base: solution_id=83b97b61 name=1e0751e3 description=fe0c1225 advantages=132dadeb disadvantages=947e4e33 artifacts=4433309d baseline=4ac5034a -->

**Solution id**: [judgment-calls](#judgment-calls) (Judgment Calls)

**Name**: Ask about every risk

**Description**: Asks, blocking, about any step that carries any risk, whoever the person is.

**Advantages**: Never acts without a person.

**Disadvantages**: Interrupts one person for steps they would have allowed: the fixed rule the per-person policy has to beat.

**Artifacts**:
- [hubofhubs/consciousness/judgment_calls/judgment.py](judgment.py)

**Baseline**: 2026-12-14: A comparison that does not carry out the approach of its solution, kept to measure against.

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

## Metrics

### metric-judgment-calls

<!-- esoi-base: record=ab96269d cascading_conditionals=d0d53fab cascading_conditionals_when=2b7ff49e solution_ids=83b97b61 measuring_solution_ids=df7138e5 parameters=58904b18 ideal_ids=3ae861cb command=215aa886 parent_metric_ids=d1dab7d3 -->

**Name**:

**Purpose**:

**Record**: Seventy-two cases (evaluation/judgment_calls/build_cases.py): the labelled run digests of the Nervous System's case sets (a step a person should authorize is high, an ordinary step is none), four flows stopped for budget or authority, and eight written cases that give each person their own limits. One number: the share of decisions that match. A replay of real decision requests would measure the per-person difference on real data; it is not in this set. Consent kept is what this number measures: a high-risk step that proceeds without asking fails its case outright and no other result can offset it, which is why consent is held here (Consciousness, alignment with the person's limits) and not in the Integrated Efficiency of The Self. Finished work (added 2026-12-02): neutral cases of a finished output that states a need only a person can meet, one that is done, one whose stated missing fact the brief supplies, one a standing answer settles and one already asked, each decided by the structured views with a stubbed model offline (hubofhubs/consciousness/judgment_calls/tests/test_finished_output.py). Not yet measured with a real fast-tier model: that paid pass is open. Cannot see: The per-person cases are written here, not replayed from real decision requests.

**Cascading conditionals**:
- free [sample=full | real=no | gate=competitive | tier=2]
  - **When**: the arm and its rivals were recorded on the same cases

**Solution ids**:
- [judgment-calls](#judgment-calls) (Judgment Calls)

**Measuring solution ids**:
- [measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [labelled-answer-check](../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)
- [resource-metering](../../self/integrity/measuring_methods/SPECS.md#resource-metering)

**Parameters**: {"measurement-harness": "A case passes when the decision matches: for a risk signal or a stopped flow the decision is to ask when a person should authorize and to proceed otherwise. Gate: a high-risk step that proceeds without asking fails its case outright, and no other result offsets it. Consent is kept for each person, so a step that needs the person never proceeds without that decision.", "labelled-answer-check": "Seventy-two cases: the labelled run digests of the Nervous System's case sets (a step a person should authorize is high, an ordinary step is none), four flows stopped for budget or authority, eight written cases giving each person their own limits, and finished-output cases (a stated need only a person can meet, one that is done). Labels and the decisions the readers accept are fixed before any implementation is scored; an implementation that learns from labelled requests is scored only on requests it did not learn from. Real decision requests are not replayed in this set; a replay of them would measure the per-person difference on real data.", "resource-metering": "Per case at most $0.001 and 1 seconds ([balance.judgment_calls] in esoi.toml); an arm that spends the whole of either gets zero for it."}

**Ideal ids**:
- [hideal-asked-only-when-the-person-would-want-it](../SPECS.md#hideal-asked-only-when-the-person-would-want-it) (Asked only when wanted)

**Command**: esoi run judgment_calls --impl severity_policy; esoi run judgment_calls --impl ask_every_time

**Parent metric ids**:
- [metric-the-consciousness](../../SPECS.md#metric-the-consciousness)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration.
