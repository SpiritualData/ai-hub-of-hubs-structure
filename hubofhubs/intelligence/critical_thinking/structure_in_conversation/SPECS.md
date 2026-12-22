# Specifications of structure_in_conversation

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Critical Thinking](../SPECS.md#critical_thinking)

## Solutions

### ground-conversations-in-structure

<!-- esoi-base: name=37f3f36c approach=7d10dea7 purpose=db9acd71 description=c100852f out_of_scope=012de72d measures_of_success=364658a8 milestones=9c2ad6b6 parameters=903ea500 inputs=12936f61 outputs=eb1152ae effects=3f566718 usage_notes=6fe51eb9 application_question=213fbe0b problem_ids=f9ad9988 ideal_ids=ae8b2816 metric_ids=c6bb7088 implementations=2206cf27 interface_name=2b749fef selected=5dc593a4 authoritative_metric_id=c6bb7088 milestones_sentence=bdf048c8 -->

> Chosen now: [Structure Move](#ground-conversations-in-structurestructure_move) (it is the one selected and it leads the metric, 36 of 36 cases).

**Name:** Ground conversations in structure

**Approach:** Take the move the turn calls for and the records held, show each part from the records first and from the caller's draft for what is missing, never state a metric value the records do not hold, and offer at most one batch of ensure-one additions for the missing pieces.

**Purpose:** Give a person grounded clarity in a conversation by building the reply on the structure of their intent, and stay out of the way when a turn needs none.

**Description:** Decides, by code from the move a turn calls for and the records the system holds, what structure a reply to a person carries: the problem it serves, what good looks like, the alternatives to compare, the one metric that shows which works and the next milestone, built on what is already held and proposing only what is missing, with at most one offer to keep it.

**Out of scope:** Classifying the turn into a move (the planner does that), writing the reply (the Response Writer does that), applying an accepted offer (ESOI Application does that) and finding which solutions a request concerns (Relevant Solutions does that).

**Measures of success:** A reply makes the structure move its turn calls for and no other, reuses what is held and offers at most one way to keep what is missing.

**Milestones:**
- turns-labelled-move [metric=metric-structure-in-conversation@tier-2]
  - **Sentence:** Turns labelled with the move they call for get that move's structure from the records first, a plain turn gets none, no duplicate is added, a value is only ever one the records hold and at most one offer is made (metric-structure-in-conversation).

**Parameters:** None.

**Inputs:**
- move (the move: none, frame, compare, review or focus)
- records (the records held as {table: {id: row}})
- relevant_solution_ids (the relevant solution ids)
- draft_pieces (the caller's draft of the missing pieces: solution_name, alternatives, metric, milestone, and the problem and ideal a new solution is there for)
- declined_offers (the offers declined before)
- own_solutions (the solutions held as the person's own)

**Outputs:**
- move (the move)
- structure_block (the structure block: problem, ideal, solution, alternatives, metric with its value, milestone; each marked existing or proposed)
- offer (at most one offer: a key, the pieces it keeps and the ordered ensure-one edits)

**Effects:** decides_only (none: it only decides; an accepted offer is applied by ESOI Application)

**Usage notes:** Construct an arm and call `decide(turn)`. A reply is written from the block, and the same block is what a screen shows. Existing records are never edited: a held solution gets no milestone, and a declined offer key is not made again. A new solution is offered with its problem and ideal only when the records hold none of that kind; an addition that hangs on a record of the same batch names it by `solution_key`, `problem_key` or `ideal_key`, and the caller fills in the id once that record exists. The words a reply uses are in `terms.py`; the advisory judged checks of a reply are in `advisory.py` and are not part of the metric.

**Application question:** What are you trying to get clear on, and what solutions of your own should the reply build on?

**Problem ids:**
- [hprob-reply-ignores-the-structure-held](../SPECS.md#hprob-reply-ignores-the-structure-held) (Reply ignores the structure held)

**Ideal ids:**
- [hideal-a-reply-builds-on-the-structure-held](../SPECS.md#hideal-a-reply-builds-on-the-structure-held) (A reply builds on the structure held)

**Metric ids:**
- [metric-structure-in-conversation](#metric-for-ground-conversations-in-structure)

**Implementations:**
- [none](#ground-conversations-in-structurenone) (No Structure)
- [structure_move](#ground-conversations-in-structurestructure_move) (Structure Move)

**Interface name:** StructureInConversation

**Selected:** [structure_move](#ground-conversations-in-structurestructure_move) (Structure Move)

**Authoritative metric id:** [metric-structure-in-conversation](#metric-for-ground-conversations-in-structure)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Knowledge:** text` to fill one): Knowledge, Tags.

## Implementations

### ground-conversations-in-structure:none

<!-- esoi-base: name=a44a01e5 description=b9d54af6 advantages=d7726803 disadvantages=f0a437e5 artifacts=997e9229 solution_id=b37f4c60 -->

**Name:** No Structure

**Description:** Makes no structure move whatever the turn: no block, no offer. The reply is the general answer alone.

**Advantages:** Never adds length or an unwanted offer, and never gets a plain turn wrong.

**Disadvantages:** Gives no grounded clarity: it ignores the problem, the alternatives, the metric and the milestone the system holds, and offers to keep nothing.

**Artifacts:**
- [hubofhubs/intelligence/critical_thinking/structure_in_conversation/moves.py](moves.py)

**Solution id:** [ground-conversations-in-structure](#ground-conversations-in-structure) (Ground conversations in structure)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### ground-conversations-in-structure:structure_move

<!-- esoi-base: name=8d4b5f0a description=6bc03035 advantages=e1f2aba6 disadvantages=c2ffe8a0 artifacts=997e9229 solution_id=b37f4c60 -->

**Name:** Structure Move

**Description:** Builds the block the move calls for from the records first and the caller's draft for what is missing, and at most one offer that keeps the missing pieces as ensure-one additions; a plain move leaves the reply plain.

**Advantages:** Reuses a held solution, alternative and metric instead of adding a duplicate, shows a metric value only when the records hold it, and never edits a record: a held solution gets no milestone and a declined offer is not made again.

**Disadvantages:** Matches an alternative already held by its name alone, so a differently worded duplicate is still offered; the move itself comes from the caller's classification.

**Artifacts:**
- [hubofhubs/intelligence/critical_thinking/structure_in_conversation/moves.py](moves.py)

**Solution id:** [ground-conversations-in-structure](#ground-conversations-in-structure) (Ground conversations in structure)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

## Metrics

### Metric for Ground conversations in structure

<!-- esoi-base: purpose=cb4389c1 limitations=13fd8892 cascading_conditionals=d0d53fab formula=debea65d cascading_conditionals_when=ad1bda31 solution_ids=b37f4c60 measuring_solution_ids=01e87353 ideal_ids=ae8b2816 command=65ab2c3a parent_metric_ids=22b78ed3 -->

**Metric id:** metric-structure-in-conversation · **Measures:** [ground-conversations-in-structure](#ground-conversations-in-structure)

**Formula:** [(measurement-harness, 0.2), (labelled-answer-check, 0.2), (judge-response-quality, 0.2), (real-use-replay, 0.2), (resource-metering, 0.2)]

> **Measured by:**
>
> - **measurement-harness** ([measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness))
> - **labelled-answer-check** ([labelled-answer-check](../../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check))
> - **Judge response quality** ([judge-response-quality](../response_quality/SPECS.md#judge-response-quality)): Judge a piece of work against the criteria that apply to it.
> - **real-use-replay** ([real-use-replay](../../../self/integrity/measuring_methods/SPECS.md#real-use-replay))
> - **resource-metering** ([resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering))

**Purpose:** Thirty-nine written cases (evaluation/structure_in_conversation/build_cases.py) over neutral records, scored on the structured fields a turn emits and never on prose: six plain turns, four frames over bare records, three over held structure, two with nothing missing, three comparisons, five reviews, three focus turns, two declined offers, two held solutions, three on the problem and ideal a new solution is there for (offered when none is held, never beside held ones, never for a held solution) and six over a quest that holds several solutions (the matched one keeps its own problem, ideal, metric with its value and milestone and gets no second metric; when none fits a new solution is proposed). One number: the share of cases whose move, parts, held or proposed state of each part, alternatives held and new, metric value shown, offer pieces and number of edits all equal what is expected. Weights are fixed before any arm is scored: every case counts once, and the share by kind shows where an arm is weak. Two advisory judged checks (the six terms used consistently, and the reply standing on its own for a newcomer) are built beside the arm and kept apart from this number. Cannot see: The cases are written, and the move is given to the arm as the planner would emit it, so the number does not measure whether the move was classified right; that is measured on real turns by a replay. A name match decides that an alternative is already held. The judged checks share a model's bias and no real newcomer has read the replies.

**Limitations:** Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:**
- free [sample=full | real=no | gate=competitive | tier=2]
  - **When:** the arm and its rival were recorded on the same cases

**Solution ids:**
- [ground-conversations-in-structure](#ground-conversations-in-structure) (Ground conversations in structure)

**Measuring solution ids:**
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [labelled-answer-check](../../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)
- [judge-response-quality](../response_quality/SPECS.md#judge-response-quality) (Judge response quality)
- [real-use-replay](../../../self/integrity/measuring_methods/SPECS.md#real-use-replay)
- [resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)

**Ideal ids:**
- [hideal-a-reply-builds-on-the-structure-held](../SPECS.md#hideal-a-reply-builds-on-the-structure-held) (A reply builds on the structure held)

**Command:** esoi run structure_in_conversation --impl none; esoi run structure_in_conversation --impl structure_move

**Parent metric ids:**
- [metric-critical-thinking](../../SPECS.md#metric-for-think-critically-about-a-request)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters.
