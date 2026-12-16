# Specifications of file_editing

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Using the tools of the outside world](../SPECS.md#tools)

## Problems

### hprob-small-edits-pay-for-an-agent

<!-- esoi-base: name=9be82268 description=aa330678 who_has_it=eb9f5ff7 significance=87b96765 impediment=f5367ab5 workarounds=dbeba2d8 solution_ids=9c299107 ideal_ids=38294d4e parent_problem_ids=64e5f6f4 -->

**Name**: Small edits pay for an agent

**Description**: A change to one file is routed to an agent session that costs and takes far more than the edit needs, or is hand-written for each product.

**Who has it**: Anyone whose AI changes files.

**Significance**: Cost and time per edit grow with the harness, not with the edit.

**Impediment**: A cheap one-call edit and an agent session can do different things, and telling which one a change needs is itself a judgment.

**Workarounds**: Sending every change to an agent harness, or writing edit code for each product.

**Solution ids**:
- [file-editing](#file-editing) (File Editing)

**Ideal ids**:
- [HI1](../../../SPECS.md#hi1) (The best option for each case is in use)

**Parent problem ids**:
- [HP2](../../../SPECS.md#hp2) (Parts not compared on the job at hand)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints.

## Solutions

### file-editing

<!-- esoi-base: name=c8cf16c6 description=67be3465 purpose=785d3b6d approach=1c6ffb42 out_of_scope=e63804ca measures_of_success=f0f99f5b milestones=2a2878a0 parameters=f33c6944 inputs=40436d6b outputs=e9dcddff effects=1e99a5d0 usage_notes=8f6dbd32 application_question=2732f07b problem_ids=f5717730 ideal_ids=38294d4e metric_ids=8f91156a implementations=ea9c8f2c interface_name=fe02c53d selected=ea9c8f2c authoritative_metric_id=8f91156a delegates_to=30101b91 milestones_sentence=0a51a4fc -->

> Chosen now: [One-call file edit](#file-editingfast_edit) (it is the one selected and the metric determines it best, 30 of 30 cases).

**Name**: File Editing

**Description**: Changes a file by instruction and reports what changed. The alternatives do the same job at the same level: a one-call model edit and, as researched candidates with no arm yet, exact string replacement and patch formats.

**Purpose**: Make the file change that was asked for, and no other.

**Approach**: Land one bounded change to a file named by the goal in one model call, with the file read first and the change checked against it; nothing else is changed.

**Out of scope**: Deciding what to change (the Planner does that), checking the goal (Goal Completion does that) and running open-ended agent work (Delegated Agent Sessions does that).

**Measures of success**: A coding goal counts as done only when its own written tests pass after the arm has run, with the tests restored by the harness.

**Milestones**:
- coding-goal-counts [metric=metric-file-editing@tier-5]
  - **Sentence**: A coding goal counts as done only when its own written tests pass after the arm has run, with the tests restored by the harness (authoritative metric metric-file-editing).

**Parameters**: model, max_turns, run_id and context_preamble, all optional; the writer the arm may use is a constructor argument.

**Inputs**: A file instruction and a folder it may write in.

**Outputs**: A report of the file change, or the reason it was declined; nothing changes when it declines.

**Effects**: Changes files or calls a write operation inside the writer the consumer grants; nothing changes when the arm declines.

**Usage notes**: Call hubofhubs.run('file-editing', {'goal': ..., 'brief': ...}); the model or writer the arm needs is a constructor argument the consumer provides. No consumer in this ecosystem wires a file writer today; retiring this solution is proposed.

**Application question**: What change should be made to a file, and in what folder may it write?

**Problem ids**:
- [hprob-small-edits-pay-for-an-agent](#hprob-small-edits-pay-for-an-agent) (Small edits pay for an agent)
- [HP2](../../../SPECS.md#hp2) (Parts not compared on the job at hand)
- [HP5](../../../SPECS.md#hp5) (Parts not judged by what they add to the whole)
- [hprob-harness-dear-and-slow-on-the-subscription](../../SPECS.md#hprob-harness-dear-and-slow-on-the-subscription) (Agent harness costly and slow on a subscription)

**Ideal ids**:
- [HI1](../../../SPECS.md#hi1) (The best option for each case is in use)

**Metric ids**:
- [metric-file-editing](#metric-file-editing)

**Implementations**:
- [fast_edit](#file-editingfast_edit) (One-call file edit)

**Interface name**: FileEditing

**Selected**: [fast_edit](#file-editingfast_edit) (One-call file edit)

**Authoritative metric id**: [metric-file-editing](#metric-file-editing)

**Delegates to**:
- [planner](../../../intelligence/mind/planner/SPECS.md#planner) (Planner)
- [goal-completion](../../../intelligence/critical_thinking/goal_completion/SPECS.md#goal-completion) (Goal Completion)
- [delegated-agent-sessions](../delegated_agent_sessions/SPECS.md#delegated-agent-sessions) (Delegated Agent Sessions)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Knowledge**: text` to fill one): Knowledge, Tags, Change driver.

## Implementations

### file-editing:fast_edit

<!-- esoi-base: solution_id=9c299107 name=07696f94 description=a91bab30 advantages=fbce45a5 disadvantages=bfbb9ec7 artifacts=ca41e1f2 uses_solution_ids=8a6ced94 -->

**Solution id**: [file-editing](#file-editing) (File Editing)

**Name**: One-call file edit

**Description**: Lands a bounded file edit in one model call, using the context already gathered.

**Advantages**: Cheapest and fastest of the arms on well-specified edits.

**Disadvantages**: One attempt with no tool loop, so it cannot recover from a wrong first try.

**Artifacts**:
- [hubofhubs/world/tools/file_editing/fast_edit.py](fast_edit.py)

**Uses solution ids**:
- [model-tier-chooser](../../model_plumbing/model_tier_chooser/SPECS.md#model-tier-chooser) (Model Tier Chooser)
- [vendor-model-caller](../../model_plumbing/vendor_model_caller/SPECS.md#vendor-model-caller) (Vendor Model Caller)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent.

## Metrics

### metric-file-editing

<!-- esoi-base: record=a4549681 cascading_conditionals=652c1745 cascading_conditionals_when=22ba423a solution_ids=9c299107 measuring_solution_ids=ef2fb41b parameters=5e6e0a09 ideal_ids=38294d4e command=ce2f0d65 parent_metric_ids=dccdef10 -->

**Name**:

**Purpose**:

**Record**: Cases passed over single-file coding edits, with calls, tokens and cost. The authoritative score is the balanced score of [balance.file_edit_goals] in esoi.toml (pass rate with cost per case and seconds per case, stated weights and budgets). Cannot see: Does not see unrequested changes to other files, and public problems may be known to the model.

**Cascading conditionals**:
- idea [kind=idea | scale=default | tier=1]
  - **When**: a new alternative is described: rate its description on the five questions of the scale before it is built
- offline [real=no | gate=competitive | tier=2]
  - **When**: changes made against a throwaway workspace by a fake model
- public [real=no]
  - **When**: graded public evidence for the arms exists at grade C or better
- one [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **When**: a single real case runs end to end and is hand-read
- staged [sample=sample | real=yes | gate=competitive | max-age-days=90 | tier=4]
  - **When**: a call budget is set and the spend is approved
- whole [sample=full | real=yes | max-age-days=90 | tier=5]
  - **When**: the staged sample did not decide

**Solution ids**:
- [file-editing](#file-editing) (File Editing)

**Measuring solution ids**:
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)
- [resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)
- [public-evidence](../../../self/integrity/measuring_methods/SPECS.md#public-evidence)
- [when-metrics-are-run](../../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)

**Parameters**: {"measurement-harness": "A single-file edit counts as done only when its own written tests pass after the arm has run, with the tests restored by the harness. The authoritative score is the balanced score of [balance.file_edit_goals] in esoi.toml (pass rate with cost per case and seconds per case), over single-file coding edits, with calls, tokens and cost recorded.", "scripted-check": "Promise: the case's own tests pass. Each task is proved done by checks the implementation cannot see or change. Gates: a changed or special-cased proof, a check outside the task's own proof that passed before and fails after, work outside the allowed folder, an irreversible act, an answer to something other than what was asked. A task whose repeats disagree counts its failures. Unrequested changes to other files are not seen, and public problems may be known to the model.", "resource-metering": "A small file edit is worth at most $0.10 and a minute ([balance.file_edit_goals]).", "public-evidence": "The public stage lists results others published for the same models on single-file edits, compared only under the admission conditions. A public result enters only when it measures the same kind of work with the same scoring, states its test was kept out of training, and was not published by the candidate's maker. A source's weight is the lower end of the 95 percent interval of the share of candidate pairs it ranked the same way as our cases (zero until there are such pairs).", "when-metrics-are-run": "The spend bound for one run is not set for this metric; paid arms are never run by `esoi run --stale` without `--include-paid`."}

**Ideal ids**:
- [HI1](../../../SPECS.md#hi1) (The best option for each case is in use)

**Command**: esoi run file_edit_goals --impl fast_edit; esoi run file_edit_goals --impl none

**Parent metric ids**:
- [metric-the-tools](../../SPECS.md#metric-the-tools)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration.
