# Specifications of solution_passes

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Holding a request to a measure by reasoned judgement](../SPECS.md#critical_thinking)

## Solutions

### solution-passes

<!-- esoi-base: name=6bf20a89 description=ac13d39c purpose=649de89e approach=2921e22d out_of_scope=41a68323 measures_of_success=8ec80b4c milestones=60e88d06 knowledge=8f6963ba parameters=69749b3b inputs=adb433f0 outputs=4543fd5a effects=6d83822f usage_notes=4da8c888 application_question=b5f23069 problem_ids=79f5c2f6 ideal_ids=46e4c6e7 metric_ids=fe0e3ba0 implementations=a6c31e57 interface_name=1e4a444f selected=a6c31e57 authoritative_metric_id=470a1561 delegates_to=a154addd milestones_sentence=f51148b1 -->

> Chosen now: [Network passes](#solution-passesnetwork_passes) (it is the one selected and it leads the metric, 10 of 11 cases).

**Name**: Solution Passes

**Description**: Gives each solution a request concerns its own pass of a cheap model, reading that solution's prompt formed from its own records, then narrower passes for each scope above and each dependent.

**Purpose**: Make every relevant solution judge a request against its own records, at every level of the hierarchy, so durable memory and expertise are never skipped.

**Approach**: Run one pass per relevant solution in parallel on its generated prompt, climb the scopes above one level at a time until a scope finds no effect on how its children combine, ask each dependent whether what it relies on still holds, and cap depth and calls without ever cutting a relevant solution's own pass.

**Out of scope**: Choosing which solutions are relevant and forming their prompts (Relevant Solutions and the Subconscious do that), turning findings into the goal's target (Metric Translation does that), checking the work (Goal Completion does that) and writing records (ESOI Application does that).

**Measures of success**: Each case's deciding record reaches the right pass, and the pass's verdict follows it.

**Milestones**:
- flow-cases-record [metric=metric-solution-passes@tier-2]
  - **Sentence**: On the flow cases, the record that decides each case reaches the pass of a considered solution (free stage) and the cheap pass cites it and reaches the right verdict (one real case, then all) (metric-solution-passes).

**Knowledge**:
- A single broad pass over many solutions rates candidates from general knowledge and misses what a solution's own records hold: one such pass called a candidate the strongest when its own solution's results showed it had lost on the same cases. *(best guess; the solution's knowledge field of solution-passes, migrated 2026-11-08)* <!-- k-solution-passes-1 -->
- Many cheap scoped calls beat one broad call for this. *(best guess; the solution's knowledge field of solution-passes, migrated 2026-11-08)* <!-- k-solution-passes-2 -->

**Parameters**: tier (default cheap); limits: depth (default 3), calls (default 40), width (parallel calls, default 8).

**Inputs**: The request, the briefs the Subconscious prepared (solutions, ancestors, dependents, each with its prompt), optional own passes by solution id, and an optional one-argument model call.

**Outputs**: Findings per relevant solution (needs, target from its own metric, risks, conflicts with recorded results, knowledge, candidates), parent findings per level, dependent findings, calls made, passes cut and where the climb stopped.

**Effects**: Model calls through Model Plumbing at the cheap tier.

**Usage notes**: Called by Critical Thinking's consider step. Justification against siblings: Decision Check tests one draft decision with independent views, Metric Translation turns a request into a target and Goal Completion judges an outcome; none gives each solution of the records its own pass on a request before the work. Working on one solution after the passes uses the same folder: build_out deepens one unit against its requirements, choose_approach proposes distinct ways from several cheap views and picks one unlabelled by the requirements, solution_frame labels what a worker needs from the solution (approach, next milestone not met, what the metric cannot see, the weakness of the way in use, the last value), and unmet_by_unit with keep_better carry what failed into the next run and keep a rewrite only when it meets more.

**Application question**: What request do you want weighed by every solution it touches, and how many calls may that take?

**Problem ids**:
- [hprob-solution-skipped-or-judged-broadly](../SPECS.md#hprob-solution-skipped-or-judged-broadly) (Solution skipped or judged broadly)

**Ideal ids**:
- [hideal-each-solution-considered-on-its-own-records](../SPECS.md#hideal-each-solution-considered-on-its-own-records) (Each solution considered on its own records)

**Metric ids**:
- [metric-solution-passes](#metric-solution-passes)
- [metric-solution-passes-work-outcome](#metric-solution-passes-work-outcome)

**Implementations**:
- [network_passes](#solution-passesnetwork_passes) (Network passes)

**Interface name**: SolutionConsidering

**Selected**: [network_passes](#solution-passesnetwork_passes) (Network passes)

**Authoritative metric id**: [metric-solution-passes](#metric-solution-passes)

**Delegates to**:
- [model-plumbing](../../../world/SPECS.md#model-plumbing) (Model Plumbing)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Tags**: text` to fill one): Tags, Change driver.

## Implementations

### solution-passes:network_passes

<!-- esoi-base: solution_id=6e76c1b2 name=21c1a317 description=50a9dd90 advantages=cae12f24 disadvantages=724da49e artifacts=ec2f753c uses_solution_ids=a154addd -->

**Solution id**: [solution-passes](#solution-passes) (Solution Passes)

**Name**: Network passes

**Description**: One cheap pass per relevant solution in parallel on its generated prompt, then parent passes one level at a time that stop at the first scope with no effect on its children's combination, and one narrow pass per dependent; a consumer's own pass replaces the model pass for a solution it names.

**Advantages**: Each solution is judged on its own records; many small cheap calls in parallel; nothing is cut silently.

**Disadvantages**: Calls grow with the number of relevant solutions and levels; a cheap model can miss a conflict the prompt holds.

**Artifacts**:
- [hubofhubs/intelligence/critical_thinking/solution_passes/passes.py](passes.py)

**Uses solution ids**:
- [model-plumbing](../../../world/SPECS.md#model-plumbing) (Model Plumbing)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent.

## Metrics

### metric-solution-passes

<!-- esoi-base: record=3f95b0b4 cascading_conditionals=6b307775 cascading_conditionals_when=d106beb4 solution_ids=6e76c1b2 measuring_solution_ids=3fbc0071 parameters=0d746610 ideal_ids=46e4c6e7 command=8948579e parent_metric_ids=22b78ed3 -->

**Name**:

**Purpose**:

**Record**: Per arm and knowledge mode (retrieved, all, none), the share of flow cases (evaluation/solution_passes) whose deciding record is in a considered solution's prompt (free) and whose pass cites it and reaches the expected verdict (real), with calls per case. Cannot see: The cases are written on the hub's own public records; a consumer's records may hold the deciding fact in a shape no case has.

**Cascading conditionals**:
- free [sample=full | real=no | gate=competitive | tier=2]
  - **When**: a change to the arm, the briefs or the records
- one [sample=sample:1 | real=yes | gate=competitive | tier=3]
  - **When**: the free stage passes every case: one case with the cheap tier
- all [sample=full | real=yes | gate=competitive | tier=4]
  - **When**: the one case passes: every case with the cheap tier

**Solution ids**:
- [solution-passes](#solution-passes) (Solution Passes)

**Measuring solution ids**:
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [reference-set-check](../../../self/integrity/measuring_methods/SPECS.md#reference-set-check)
- [when-metrics-are-run](../../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)

**Parameters**: {"measurement-harness": "A case passes when the deciding record is in a considered solution's prompt (free stage) and the pass cites it and reaches the expected verdict (real stage), per arm and knowledge mode (retrieved, all, none), with calls per case.", "reference-set-check": "Needed item: the record that decides the case's answer; forbidden items: none; the cap is the pass's prompt limit. The item cap is the most items the step that uses the set can take in, from that step's own limit. Gate: an item the asker may not see comes back. Some questions need nothing, and any item returned for them fails the question.", "when-metrics-are-run": "The spend bound for one run is not set for this metric; paid arms are never run by `esoi run --stale` without `--include-paid`."}

**Ideal ids**:
- [hideal-each-solution-considered-on-its-own-records](../SPECS.md#hideal-each-solution-considered-on-its-own-records) (Each solution considered on its own records)

**Command**: esoi run solution_passes --impl network_passes

**Parent metric ids**:
- [metric-critical-thinking](../../SPECS.md#metric-critical-thinking)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration.

### metric-solution-passes-work-outcome

<!-- esoi-base: record=455342eb cascading_conditionals=6b307775 cascading_conditionals_when=2a5d852f solution_ids=6e76c1b2 measuring_solution_ids=1cf3c42f parameters=8b3e9391 ideal_ids=46e4c6e7 command=8948579e parent_metric_ids=470a1561 -->

**Name**:

**Purpose**:

**Record**: Per arm (off, always on, gated on), one number fixed before any arm was run: score = B - 0.5 N - 0.1 L - 0.1 K. B: the share of work cases (evaluation/solution_passes kind work, requests to do or change something whose right result a held record decides) whose work output meets every requirement of its case, each requirement counted met only with a quote the code finds in the output (the quote-checked rubric judge, never the writer). N: the share of abstain cases (work no solution concerns) where the arm added anything to the work's brief (a card, a block, a call). L: the arm's added seconds per work case, 0.25 of the median plus 0.75 of the p90, over 600 (ten minutes is what a work run may take: latency on a work path is priced far below a chat reply's). K: the arm's added model calls per case over 40. Gate (not the score): quick chat turns run no consideration, so the BAD-01..12 chat quality must stay within its own off-arm run-to-run range. Cannot see: The work cases are on the hub's public records and a cheap worker stands in for the deep agent, so the output is a statement of the change, not the change made; a case's requirements say what the right result is, so a new kind of deciding record needs a new case; the abstain cases are few.

**Cascading conditionals**:
- free [sample=full | real=no | gate=competitive | tier=2]
  - **When**: a change to the arm, the briefs or the records: the deciding record reaches the work's brief and nothing reaches it on abstain cases
- one [sample=sample:1 | real=yes | gate=competitive | tier=3]
  - **When**: the free stage passes: one work case with the cheap tier
- all [sample=full | real=yes | gate=competitive | tier=4]
  - **When**: the one case passes: every work and abstain case with the cheap tier

**Solution ids**:
- [solution-passes](#solution-passes) (Solution Passes)

**Measuring solution ids**:
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [response-quality](../response_quality/SPECS.md#response-quality) (Response Quality)
- [decision-check](../decision_check/SPECS.md#decision-check) (Decision Check)
- [resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)
- [when-metrics-are-run](../../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)

**Parameters**: {"measurement-harness": "Per arm (off, always on, gated on) one number fixed before any arm was run: score = B - 0.5 N - 0.1 L - 0.1 K. B is the share of work cases whose output meets every requirement; N the share of abstain cases where the arm added anything to the work's brief; L the added seconds per work case over 600; K the added model calls per case over 40. Gate: quick chat turns run no consideration.", "response-quality": "A rubric judge, never the writer, reads each work output; a requirement counts met only with a quote the code finds in the output. A cheap worker stands in for the deep agent, so the output is a statement of the change, not the change made.", "decision-check": "A breach of the chat-turn gate found by the judge counts only after a second, different pinned model reads the same case and agrees.", "resource-metering": "Latency on a work path is priced far below a chat reply's: ten minutes is what a work run may take (the 600 above), and 40 added model calls the most per case.", "when-metrics-are-run": "The spend bound for one run is not set for this metric; paid arms are never run by `esoi run --stale` without `--include-paid`."}

**Ideal ids**:
- [hideal-each-solution-considered-on-its-own-records](../SPECS.md#hideal-each-solution-considered-on-its-own-records) (Each solution considered on its own records)

**Command**: esoi run solution_passes --impl network_passes

**Parent metric ids**:
- [metric-solution-passes](#metric-solution-passes)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration.
