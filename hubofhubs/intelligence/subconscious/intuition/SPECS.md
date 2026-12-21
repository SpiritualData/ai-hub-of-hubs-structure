# Specifications of intuition

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [The Subconscious](../SPECS.md#subconscious)

## Solutions

### surface-useful-information-unasked

<!-- esoi-base: name=9a9db73c approach=f6af2c45 purpose=3c8a1491 description=143e0a34 out_of_scope=8ce705e6 measures_of_success=45600a2c milestones=faf672b4 parameters=3b822fe5 inputs=c5fa66eb outputs=36a3c112 effects=4f25f683 usage_notes=529372a3 application_question=bb996992 problem_ids=75677158 ideal_ids=b53ec256 metric_ids=1d7e52e3 implementations=967c1bd9 interface_name=1d7a5a10 selected=4a9b04af authoritative_metric_id=1d7e52e3 milestones_sentence=d7a7ecb3 -->

> Chosen now: [What Was Taken for Similar Requests](#surface-useful-information-unaskedco_taken) (it is the one selected and the metric determines it best, 20 of 20 cases).

**Name:** Surface useful information unasked

**Approach:** Offer the closest items to a request, within a budget, and let the Mind take or ignore them.

**Purpose:** Let useful information surface unasked.

**Description:** What comes to mind for a request without being asked for: cards and facts the Subconscious offers because they are close to the request, which the Mind may take or ignore.

**Out of scope:** Answering a query (the Context Retriever does that).

**Measures of success:** An offered item is useful often enough that it is kept.

**Milestones:**
- offered-item-useful [metric=metric-intuition@tier-3]
  - **Sentence:** An offered item is useful often enough that it is kept (metric-intuition).

**Parameters:** offer_limit (how many items are offered, 5 when none is given)

**Inputs:**
- request (a request)
- limit (a limit)
- take_log (for the arm that learns, a log of what was taken for earlier requests)

**Outputs:** offered_items (items offered to the Mind for a request: id, text, score and why it came to mind)

**Effects:** read_only (reads the items Internal Context holds and the log of takes it is given; it writes nothing)

**Usage notes:** `hubofhubs.run("surface-useful-information-unasked", {"request": "...", "limit": 5})` returns items with id, text, score and why; the Subconscious calls it before the Mind asks. A consumer passes its own log of takes as `history` (request, taken ids, age_days) to the arm that learns from it. In a person's words it is asked for as: show me anything useful I did not ask about, what else should I know, surface related things when I open something, suggestions that come up on their own.

**Application question:** What are you working on, and how many suggestions do you want unasked?

**Problem ids:**
- [hprob-one-request-answered-from-too-much-or-too-little](../../../SPECS.md#hprob-one-request-answered-from-too-much-or-too-little) (Too much or too little context)
- [hprob-context-too-broad-or-missing](../SPECS.md#hprob-context-too-broad-or-missing) (Context too broad or missing)

**Ideal ids:**
- [hideal-context-needed-and-little-else](../../SPECS.md#hideal-context-needed-and-little-else) (The context a task needs, and little else)

**Metric ids:**
- [metric-intuition](#metric-for-surface-useful-information-unasked)

**Implementations:**
- [nearest_cards](#surface-useful-information-unaskednearest_cards) (Nearest Items by Wording)
- [co_taken](#surface-useful-information-unaskedco_taken) (What Was Taken for Similar Requests)

**Interface name:** Intuiting

**Selected:** [co_taken](#surface-useful-information-unaskedco_taken) (What Was Taken for Similar Requests)

**Authoritative metric id:** [metric-intuition](#metric-for-surface-useful-information-unasked)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Knowledge:** text` to fill one): Knowledge, Tags.

## Implementations

### surface-useful-information-unasked:nearest_cards

<!-- esoi-base: name=415a62dc description=d5e67feb advantages=bf047408 disadvantages=e7759081 artifacts=234a8e76 solution_id=9a33735c uses_solution_ids=425e28cb -->

**Name:** Nearest Items by Wording

**Description:** TF-IDF cosine between the request and every item Internal Context can read; the closest items above a floor, best first, within the limit.

**Advantages:** Free, local, needs no history, nothing to keep between requests.

**Disadvantages:** Surfaces only what shares words with the request; an item that always accompanies a request but shares none of its words never comes to mind.

**Artifacts:**
- [hubofhubs/intelligence/subconscious/intuition/nearest_cards.py](nearest_cards.py)

**Solution id:** [surface-useful-information-unasked](#surface-useful-information-unasked) (Surface useful information unasked)

**Uses solution ids:**
- [give-the-ai-a-systems-internal-context](../../../body/internal_context/SPECS.md#give-the-ai-a-systems-internal-context) (Give the AI a system's internal context)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

### surface-useful-information-unasked:co_taken

<!-- esoi-base: name=52ee7186 description=de17a81e advantages=ff140856 disadvantages=1792d287 artifacts=da018f0e solution_id=9a33735c uses_solution_ids=425e28cb -->

**Name:** What Was Taken for Similar Requests

**Description:** Nearest items by wording, plus the items the Mind took for similar earlier requests, each take fading with a 14-day half-life.

**Advantages:** Free; brings back an item that shares no word with the request but was kept for a similar one; an old take fades instead of crowding out.

**Disadvantages:** Needs a log of takes from the consumer; half-life and weights set by reading, not fitted; a model arm (PAID, not built) that guesses what would help is the untried alternative.

**Artifacts:**
- [hubofhubs/intelligence/subconscious/intuition/co_taken.py](co_taken.py)

**Solution id:** [surface-useful-information-unasked](#surface-useful-information-unasked) (Surface useful information unasked)

**Uses solution ids:**
- [give-the-ai-a-systems-internal-context](../../../body/internal_context/SPECS.md#give-the-ai-a-systems-internal-context) (Give the AI a system's internal context)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

## Metrics

### Metric for Surface useful information unasked

<!-- esoi-base: purpose=bb283c63 limitations=13fd8892 cascading_conditionals=40a0b819 formula=69fd59f8 cascading_conditionals_when=b0fc2b15 solution_ids=9a33735c measuring_solution_ids=0277f39e ideal_ids=b53ec256 command=d9eb8ba8 parent_metric_ids=991da9df -->

**Metric id:** metric-intuition · **Measures:** [surface-useful-information-unasked](#surface-useful-information-unasked)

**Formula:** [(measurement-harness, 0.25), (reference-set-check, 0.25), (when-metrics-are-run, 0.25), (resource-metering, 0.25)]

> **Measured by:**
>
> - **measurement-harness** ([measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness))
> - **reference-set-check** ([reference-set-check](../../../self/integrity/measuring_methods/SPECS.md#reference-set-check))
> - **when-metrics-are-run** ([when-metrics-are-run](../../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run))
> - **resource-metering** ([resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering))

**Purpose:** Twenty invented neutral cases (evaluation/intuition/build_cases.py, source tag invented-neutral), five domains of four kinds: wording (the useful card shares words with the request), companion (it shares none but was taken for a similar earlier request), stale (a recent take is useful and a months-old one is not), none (offer nothing). Per case the F1 of the offered ids against the useful ids, equal weight on precision and recall, fixed before any arm was scored; a none case scores 1 for offering nothing. A case passes at F1 0.5. One number: the share of cases passed; details carry the mean F1 and the share per kind. Cannot see: Invented cases: the hub holds no consumer's record of what a person kept, and a consumer's real takes would test the weights and the half-life; the number is accuracy only (no cost or time term, no balance table), which is honest while both arms are free and local.

**Limitations:** Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:**
- free [sample=full | real=no | gate=competitive | tier=2]
  - **When:** the arms that call no model were recorded on the same cases
- paid [sample=sample:10 | real=yes | gate=competitive | tier=3]
  - **When:** a model arm beat the best free arm on the free stage and a person authorized the run

**Solution ids:**
- [surface-useful-information-unasked](#surface-useful-information-unasked) (Surface useful information unasked)

**Measuring solution ids:**
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [reference-set-check](../../../self/integrity/measuring_methods/SPECS.md#reference-set-check)
- [when-metrics-are-run](../../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)
- [resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)

**Ideal ids:**
- [hideal-context-needed-and-little-else](../../SPECS.md#hideal-context-needed-and-little-else) (The context a task needs, and little else)

**Command:** esoi run intuition --impl nearest_cards; esoi run intuition --impl co_taken

**Parent metric ids:**
- [metric-the-intelligence](../../../SPECS.md#metric-for-turn-a-request-into-a-response)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters.
