# Specifications of intuition

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Finding and preparing information for the Mind](../SPECS.md#subconscious)

## Solutions

### intuition

<!-- esoi-base: name=680274b2 description=143e0a34 purpose=3c8a1491 approach=f6af2c45 out_of_scope=8ce705e6 measures_of_success=45600a2c milestones=faf672b4 parameters=aed17769 inputs=96efffc8 outputs=b1dbd990 effects=ac2bf7ed usage_notes=e0417045 application_question=bb996992 problem_ids=75677158 ideal_ids=b53ec256 metric_ids=1d7e52e3 implementations=967c1bd9 interface_name=1d7a5a10 selected=4a9b04af authoritative_metric_id=1d7e52e3 delegates_to=4fe70674 milestones_sentence=d7a7ecb3 -->

> Chosen now: [What was taken for similar requests](#intuitionco_taken) (it is the one selected and the metric determines it best, 20 of 20 cases).

**Name**: Intuition

**Description**: What comes to mind for a request without being asked for: cards and facts the Subconscious offers because they are close to the request, which the Mind may take or ignore.

**Purpose**: Let useful information surface unasked.

**Approach**: Offer the closest items to a request, within a budget, and let the Mind take or ignore them.

**Out of scope**: Answering a query (the Context Retriever does that).

**Measures of success**: An offered item is useful often enough that it is kept.

**Milestones**:
- offered-item-useful [metric=metric-intuition@tier-3]
  - **Sentence**: An offered item is useful often enough that it is kept (metric-intuition).

**Parameters**: How many items are offered (5 when none is given).

**Inputs**: A request, a limit and, for the arm that learns, a log of what was taken for earlier requests.

**Outputs**: Items offered to the Mind for a request: id, text, score and why it came to mind.

**Effects**: Reads the items Internal Context holds and the log of takes it is given; it writes nothing.

**Usage notes**: `hubofhubs.run("intuition", {"request": "...", "limit": 5})` returns items with id, text, score and why; the Subconscious calls it before the Mind asks. A consumer passes its own log of takes as `history` (request, taken ids, age_days) to the arm that learns from it. In a person's words it is asked for as: show me anything useful I did not ask about, what else should I know, surface related things when I open something, suggestions that come up on their own.

**Application question**: What are you working on, and how many suggestions do you want unasked?

**Problem ids**:
- [hprob-one-request-answered-from-too-much-or-too-little](../../../SPECS.md#hprob-one-request-answered-from-too-much-or-too-little) (Too much or too little context)
- [hprob-context-too-broad-or-missing](../SPECS.md#hprob-context-too-broad-or-missing) (Context too broad or missing)

**Ideal ids**:
- [hideal-context-needed-and-little-else](../../SPECS.md#hideal-context-needed-and-little-else) (The context a task needs, and little else)

**Metric ids**:
- [metric-intuition](#metric-intuition)

**Implementations**:
- [nearest_cards](#intuitionnearest_cards) (Nearest items by wording)
- [co_taken](#intuitionco_taken) (What was taken for similar requests)

**Interface name**: Intuiting

**Selected**: [co_taken](#intuitionco_taken) (What was taken for similar requests)

**Authoritative metric id**: [metric-intuition](#metric-intuition)

**Delegates to**:
- [internal-context](../../../body/internal_context/SPECS.md#internal-context) (Internal Context)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Knowledge**: text` to fill one): Knowledge, Tags, Change driver.

## Implementations

### intuition:nearest_cards

<!-- esoi-base: solution_id=207dcab2 name=c3120f56 description=d5e67feb advantages=bf047408 disadvantages=e7759081 artifacts=234a8e76 uses_solution_ids=4fe70674 -->

**Solution id**: [intuition](#intuition) (Intuition)

**Name**: Nearest items by wording

**Description**: TF-IDF cosine between the request and every item Internal Context can read; the closest items above a floor, best first, within the limit.

**Advantages**: Free, local, needs no history, nothing to keep between requests.

**Disadvantages**: Surfaces only what shares words with the request; an item that always accompanies a request but shares none of its words never comes to mind.

**Artifacts**:
- [hubofhubs/intelligence/subconscious/intuition/nearest_cards.py](nearest_cards.py)

**Uses solution ids**:
- [internal-context](../../../body/internal_context/SPECS.md#internal-context) (Internal Context)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent.

### intuition:co_taken

<!-- esoi-base: solution_id=207dcab2 name=316a21db description=de17a81e advantages=ff140856 disadvantages=1792d287 artifacts=da018f0e uses_solution_ids=4fe70674 -->

**Solution id**: [intuition](#intuition) (Intuition)

**Name**: What was taken for similar requests

**Description**: Nearest items by wording, plus the items the Mind took for similar earlier requests, each take fading with a 14-day half-life.

**Advantages**: Free; brings back an item that shares no word with the request but was kept for a similar one; an old take fades instead of crowding out.

**Disadvantages**: Needs a log of takes from the consumer; half-life and weights set by reading, not fitted; a model arm (PAID, not built) that guesses what would help is the untried alternative.

**Artifacts**:
- [hubofhubs/intelligence/subconscious/intuition/co_taken.py](co_taken.py)

**Uses solution ids**:
- [internal-context](../../../body/internal_context/SPECS.md#internal-context) (Internal Context)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent.

## Metrics

### metric-intuition

<!-- esoi-base: record=bb283c63 cascading_conditionals=40a0b819 cascading_conditionals_when=b0fc2b15 solution_ids=207dcab2 measuring_solution_ids=0277f39e parameters=e5581f89 ideal_ids=b53ec256 command=d9eb8ba8 parent_metric_ids=991da9df -->

**Name**:

**Purpose**:

**Record**: Twenty invented neutral cases (evaluation/intuition/build_cases.py, source tag invented-neutral), five domains of four kinds: wording (the useful card shares words with the request), companion (it shares none but was taken for a similar earlier request), stale (a recent take is useful and a months-old one is not), none (offer nothing). Per case the F1 of the offered ids against the useful ids, equal weight on precision and recall, fixed before any arm was scored; a none case scores 1 for offering nothing. A case passes at F1 0.5. One number: the share of cases passed; details carry the mean F1 and the share per kind. Cannot see: Invented cases: the hub holds no consumer's record of what a person kept, and a consumer's real takes would test the weights and the half-life; the number is accuracy only (no cost or time term, no balance table), which is honest while both arms are free and local.

**Cascading conditionals**:
- free [sample=full | real=no | gate=competitive | tier=2]
  - **When**: the arms that call no model were recorded on the same cases
- paid [sample=sample:10 | real=yes | gate=competitive | tier=3]
  - **When**: a model arm beat the best free arm on the free stage and a person authorized the run

**Solution ids**:
- [intuition](#intuition) (Intuition)

**Measuring solution ids**:
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [reference-set-check](../../../self/integrity/measuring_methods/SPECS.md#reference-set-check)
- [when-metrics-are-run](../../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)
- [resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)

**Parameters**: {"measurement-harness": "A case passes when the F1 of the offered ids against the useful ids reaches 0.5 (equal weight on precision and recall, fixed before any arm was scored); a none case scores 1 for offering nothing. Twenty invented neutral cases in five domains of four kinds: wording, companion, stale, none. The mean F1 and the share per kind are recorded.", "reference-set-check": "Needed items: the useful card ids; forbidden items: none beyond not offering anything when nothing bears on the request; the cap is what is offered. A none case needs nothing and any card offered fails it.", "when-metrics-are-run": "The spend bound for one run is not set for this metric; paid arms are never run by `esoi run --stale` without `--include-paid`.", "resource-metering": "Per case at most $0.001 and 1 seconds ([balance.intuition] in esoi.toml); an arm that spends the whole of either gets zero for it."}

**Ideal ids**:
- [hideal-context-needed-and-little-else](../../SPECS.md#hideal-context-needed-and-little-else) (The context a task needs, and little else)

**Command**: esoi run intuition --impl nearest_cards; esoi run intuition --impl co_taken

**Parent metric ids**:
- [metric-the-intelligence](../../../SPECS.md#metric-the-intelligence)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration.
