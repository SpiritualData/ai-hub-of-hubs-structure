# Specifications of neural_pathways

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [The Subconscious](../SPECS.md#subconscious)

## Problems

### hprob-common-steps-rediscovered-each-request

<!-- esoi-base: name=0e342401 description=3ef66e30 who_has_it=1763c0ae significance=6e241c94 impediment=0aad45bc workarounds=c3b87861 solution_ids=3ba21ac1 ideal_ids=b4fa8cae parent_problem_ids=64e5f6f4 -->

**Name:** Common steps are rediscovered for each request

**Description:** A request the system has served many times, such as what is on tomorrow's schedule, makes the Mind plan the same context reads and tool calls again before anything is gathered, though earlier similar requests already showed which steps served the answer.

**Who has it:** Assistants that answer recurring kinds of requests over the same systems.

**Significance:** Each planning round costs time and tokens, and a step that was sometimes forgotten or wrongly chosen makes the same request less reliable than it was.

**Impediment:** What earlier requests did and whether it served the goal sits in a log nothing reads back, and one exploratory step looks the same as a habit.

**Workarounds:** Prompt text listing the usual reads, hand-written routing by keyword inside each product.

**Solution ids:**
- [offer-steps-that-similar-requests-needed](#offer-steps-that-similar-requests-needed) (Offer steps that similar requests needed)

**Ideal ids:**
- [hideal-common-steps-are-laid-down-by-use](#hideal-common-steps-are-laid-down-by-use) (Common steps are laid down by use)

**Parent problem ids:**
- [HP2](../../../SPECS.md#hp2) (Parts not compared on the job at hand)

> Not filled in (add a line such as `**Constraints:** text` to fill one): Constraints.

## Ideals

### hideal-common-steps-are-laid-down-by-use

<!-- esoi-base: name=4b8a7cc2 principle=3a6742a2 state_description=00998e89 hints_of_measurement=9b48fbf6 problem_ids=a68e4495 solution_ids=3ba21ac1 parent_ideal_ids=f52f1be1 -->

**Name:** Common steps are laid down by use

**Principle:** The steps that repeatedly served an answer become the quick way for similar requests, and a step that failed, was tried once or is no longer used does not.

**State description:** For a common request the consumer can run the usual reads before planning and show the usual tool calls as a hint, and the paths follow what works now.

**Hints of measurement:** Precision and recall of the offered steps against the steps a held-out request needed, with no step from failed, faded, single, dissimilar or out-of-scope runs.

**Problem ids:**
- [hprob-common-steps-rediscovered-each-request](#hprob-common-steps-rediscovered-each-request) (Common steps are rediscovered for each request)

**Solution ids:**
- [offer-steps-that-similar-requests-needed](#offer-steps-that-similar-requests-needed) (Offer steps that similar requests needed)

**Parent ideal ids:**
- [HI4](../../../SPECS.md#hi4) (Swappable parts)

## Solutions

### offer-steps-that-similar-requests-needed

<!-- esoi-base: name=036a6589 approach=540d1a63 purpose=11942768 description=07884d6c out_of_scope=2beb7ae5 measures_of_success=97f2ac5a milestones=61847ef1 parameters=15c2a276 inputs=6b90bf51 outputs=6e8d9cdc effects=ca639c38 usage_notes=fdd037a0 application_question=100e974f problem_ids=a68e4495 ideal_ids=b4fa8cae metric_ids=fe32fdd7 implementations=561b9380 interface_name=d7707a07 selected=d7ea6f23 authoritative_metric_id=fe32fdd7 milestones_sentence=b730c37e -->

> Chosen now: [Paths Matched by Meaning](#offer-steps-that-similar-requests-neededmatched_paths) (it is the one selected and the metric determines it best, 43 of 48 cases).

**Name:** Offer steps that similar requests needed

**Approach:** Learn from a log of earlier requests which steps repeatedly served an answer, find the earlier requests and declared reads nearest a new request in meaning, offer their steps, and say which may run ahead because they change nothing.

**Purpose:** Make common context gathering and tool calls faster and more reliable by offering the steps requests like this one needed when they succeeded.

**Description:** Before the Mind plans, the information a request needs is already gathered: the reads that earlier requests like it needed, and the reads a system declares for requests like it, found by nearness in meaning and run ahead because they change nothing. A path used often conducts faster, an unused path is pruned, and a new system is fast from its first day.

**Out of scope:** Running the steps (the consumer runs reads through its own read executor, and a mutating tool call is never run by this part, only offered), storing the log (the consumer passes it in), offering items such as cards (Intuition does that), answering a query with cards and file units (Context Retriever does that), declaring operations (Muscle Memory does that) and deciding whether to use a step (the Mind does that). Justification against each sibling: Intuition offers items for a request, this part offers steps to take; Context Retriever answers a query with cards and file units, this part says which reads and tool calls were usually made; Focus Context picks the notes of a named focus, this part has no focus; Local File Context makes the files of a working folder usable, this part reads no file; Relevant Solutions names the solutions a request concerns, this part names steps. Outside the Subconscious, Learning is the hub's own research upkeep, and Muscle Memory declares operations where this part learns them.

**Measures of success:** The offered steps match the steps a held-out request needed (precision and recall), also when it is worded unlike any earlier request or the log is empty; nothing from failed, faded, single, dissimilar or out-of-scope runs is offered; and on a real system, the seconds and planned calls of a request with its reads gathered ahead against the same request without.

**Milestones:**
- steps-offered-steps [metric=metric-neural-pathways@tier-2]
  - **Sentence:** The steps offered are the steps a held-out request needed, with no step from a failed run, a faded path, a single exploration, a dissimilar request or another scope (metric-neural-pathways).
- log-and-read-ahead [metric=metric-neural-pathways@tier-2]
  - **Sentence:** The log of earlier requests and the choice of steps safe to run ahead are held here, proven on scripted logs with a file store.
- gathered-ahead-by-meaning [metric=metric-neural-pathways@tier-3]
  - **Sentence:** A request worded unlike any earlier one is still offered the reads it needs, and a system with an empty log is offered its declared reads, with a real embedder.
- analytical-requests-faster [metric=metric-neural-pathways@tier-3]
  - **Sentence:** On one real system, requests that need several pieces of information are answered in fewer seconds and fewer planned calls with the reads gathered ahead than without, and as rightly.

**Parameters:**
- offer_limit (how many steps are offered, 4 when none is given)
- ahead_limit (how many of them may run ahead, 3 when none is given)

**Inputs:**
- request (a request)
- request_log (the system's log of earlier requests)
- scope_tags (the scope tags of the turn)
- declared_reads (the reads the system declares)
- meaning_search (a search by meaning over both)

**Outputs:** steps (steps best first: kind, read or tool, name, args as recorded, strength, seen, how many similar requests that met their goal took it, and why)

**Effects:** read_only (reads only the log it is given; writes nothing, runs nothing and makes no model call)

**Usage notes:** `hubofhubs.run("offer-steps-that-similar-requests-needed", {"request": "what is on my schedule tomorrow?"})` returns steps; the consumer passes its log as `history` and the turn's tags as `scope_tags`, runs the `read` steps through its own read executor before the Mind plans, and shows the `tool` steps as a hint. The Subconscious calls it as a supporting step that cannot fail the answer.

**Application question:** Where is the record of what earlier requests needed, and what can your system read without changing anything?

**Problem ids:**
- [hprob-common-steps-rediscovered-each-request](#hprob-common-steps-rediscovered-each-request) (Common steps are rediscovered for each request)

**Ideal ids:**
- [hideal-common-steps-are-laid-down-by-use](#hideal-common-steps-are-laid-down-by-use) (Common steps are laid down by use)

**Metric ids:**
- [metric-neural-pathways](#metric-for-offer-steps-that-similar-requests-needed)

**Implementations:**
- [strengthened_paths](#offer-steps-that-similar-requests-neededstrengthened_paths) (Strengthened Paths)
- [no_pathway](#offer-steps-that-similar-requests-neededno_pathway) (No Pathway)
- [matched_paths](#offer-steps-that-similar-requests-neededmatched_paths) (Paths Matched by Meaning)

**Interface name:** Pathing

**Selected:** [matched_paths](#offer-steps-that-similar-requests-neededmatched_paths) (Paths Matched by Meaning)

**Authoritative metric id:** [metric-neural-pathways](#metric-for-offer-steps-that-similar-requests-needed)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Knowledge:** text` to fill one): Knowledge, Tags.

## Implementations

### offer-steps-that-similar-requests-needed:strengthened_paths

<!-- esoi-base: name=d574cb4f description=aeb4f646 advantages=e47ec558 disadvantages=b8046d21 artifacts=d989dbe1 solution_id=3ba21ac1 -->

**Name:** Strengthened Paths

**Description:** A step similar earlier requests took gains similarity times a 14-day half-life fade when the request met its goal and loses half of that when it did not; identical steps merge, steps below a floor are pruned, and a step is offered only when at least two distinct similar requests that met their goal took it. A log entry whose scope tags share none with the turn's is ignored.

**Advantages:** Free and local; a path is laid down by repetition so one exploration is never replayed; failed runs weaken a path and old use fades; a step learned in one scope is never served in another.

**Disadvantages:** Needs the consumer's log; wording similarity can miss a request that means the same with other words; half-life, floor, penalty and minimum support are set by reading, not fitted.

**Artifacts:**
- [hubofhubs/intelligence/subconscious/neural_pathways/strengthened_paths.py](strengthened_paths.py)

**Solution id:** [offer-steps-that-similar-requests-needed](#offer-steps-that-similar-requests-needed) (Offer steps that similar requests needed)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent, Baseline.

### offer-steps-that-similar-requests-needed:matched_paths

<!-- esoi-base: name=7fee6c27 description=327281e7 advantages=65ea374e disadvantages=66577193 artifacts=f27bb4df solution_id=3ba21ac1 -->

**Name:** Paths Matched by Meaning

**Description:** Earlier requests that met their goal are labeled examples whose labels are the steps they took, and a system's declared reads are labeled by their own example requests; a search by meaning the system supplies finds the nearest of both, and the strengthening, fading, minimum support and scope rules then decide what is offered.

**Advantages:** A request worded unlike any earlier one still gets its reads, and a system with an empty log gets its declared reads from the first request.

**Disadvantages:** Needs an embedding of the request on every turn, and a read that is near in meaning yet unneeded costs a wasted call.

**Artifacts:**
- [hubofhubs/intelligence/subconscious/neural_pathways/matched_paths.py](matched_paths.py)

**Solution id:** [offer-steps-that-similar-requests-needed](#offer-steps-that-similar-requests-needed) (Offer steps that similar requests needed)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent, Baseline.

## Baselines

### offer-steps-that-similar-requests-needed:no_pathway

<!-- esoi-base: name=234cf2b2 description=5d3ad332 advantages=b0b660d0 disadvantages=6a5b0f82 artifacts=3e84d855 solution_id=3ba21ac1 baseline=4ac5034a -->

**Name:** No Pathway

**Description:** Offers no step for any request: the Mind plans every request from nothing, the baseline the learning arm has to beat.

**Advantages:** Free, nothing to keep, never offers a wrong step.

**Disadvantages:** Saves no planning round and gives no hint of the usual tool calls.

**Artifacts:**
- [hubofhubs/intelligence/subconscious/neural_pathways/no_pathway.py](no_pathway.py)

**Solution id:** [offer-steps-that-similar-requests-needed](#offer-steps-that-similar-requests-needed) (Offer steps that similar requests needed)

**Baseline:** 2026-12-14: A comparison that does not carry out the approach of its solution, kept to measure against.

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

## Metrics

### Metric for Offer steps that similar requests needed

<!-- esoi-base: purpose=db1ae60c limitations=13fd8892 cascading_conditionals=9a81c824 formula=69fd59f8 cascading_conditionals_when=1ba3dd09 solution_ids=3ba21ac1 measuring_solution_ids=0277f39e ideal_ids=b4fa8cae command=d40134b8 parent_metric_ids=991da9df -->

**Metric id:** metric-neural-pathways · **Measures:** [offer-steps-that-similar-requests-needed](#offer-steps-that-similar-requests-needed)

**Formula:** [(measurement-harness, 0.25), (reference-set-check, 0.25), (when-metrics-are-run, 0.25), (resource-metering, 0.25)]

> **Measured by:**
>
> - **measurement-harness** ([measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness))
> - **reference-set-check** ([reference-set-check](../../../self/integrity/measuring_methods/SPECS.md#reference-set-check))
> - **when-metrics-are-run** ([when-metrics-are-run](../../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run))
> - **resource-metering** ([resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering))

**Purpose:** Twenty-eight invented neutral cases (evaluation/neural_pathways/build_cases.py, source tag invented-neutral) built from a synthetic history of a made-up calendar-and-tasks app and a made-up notes app, four domains of seven kinds: repeated, single (one exploration is not replayed), fading, failed (a failed run's steps are not offered), dissimilar (nothing leaks), scope (another project's steps are not offered) and strengthened (a step taken by more requests is offered with a rival). Per case the F1 of the offered steps (kind, name and canonical arguments) against the steps the held-out request needed, equal weight on precision and recall, fixed before any arm was scored; a case that needs nothing scores 1 for offering nothing. A case passes at F1 0.8. One number: the share of cases passed; details carry mean precision, mean recall and the share per kind. Cannot see: Invented history: a consumer's real log and wording would test the half-life, the floor and the minimum support; the number is accuracy only and the balance in esoi.toml records that both arms are free and local. Seconds saved depend on the system the reads run in, so they are compared on one system at a time.

**Limitations:** Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:**
- free [sample=full | real=no | gate=competitive | tier=2]
  - **When:** the arms that call no model were recorded on the same cases
- embedded [sample=full | real=yes | gate=competitive | tier=3]
  - **When:** the free arms are recorded: the arm that matches by meaning runs once on every case with a real embedder, which costs under one cent
- one [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **When:** the cases pass: requests that need several pieces of information run on one real system with reads gathered ahead and without, and the intent owner reads the seconds, the calls and the answers

**Solution ids:**
- [offer-steps-that-similar-requests-needed](#offer-steps-that-similar-requests-needed) (Offer steps that similar requests needed)

**Measuring solution ids:**
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [reference-set-check](../../../self/integrity/measuring_methods/SPECS.md#reference-set-check)
- [when-metrics-are-run](../../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)
- [resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)

**Ideal ids:**
- [hideal-common-steps-are-laid-down-by-use](#hideal-common-steps-are-laid-down-by-use) (Common steps are laid down by use)

**Command:** esoi run neural_pathways --impl no_pathway; esoi run neural_pathways --impl strengthened_paths

**Parent metric ids:**
- [metric-the-intelligence](../../../SPECS.md#metric-for-turn-a-request-into-a-response)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters.
