# Specifications of learning

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [The World](../SPECS.md#world)

## Solutions

### keep-recommendations-current

<!-- esoi-base: name=42a1d36a approach=c7cc6717 purpose=09d8a4c3 description=c3e414d0 out_of_scope=b538b877 measures_of_success=666c7f13 milestones=b66f7989 knowledge=d36238a3 parameters=7ddfe557 inputs=8f097c3f outputs=0bea279c effects=8dd37eb0 usage_notes=af214bf3 application_question=dd9c67ba problem_ids=923936c8 ideal_ids=3b126d90 metric_ids=dde02959 implementations=ce211e0b interface_name=07537063 selected=27a44ffe authoritative_metric_id=f10323c0 milestones_sentence=6643ffa8 -->

> Chosen now: [Systematic Review](#keep-recommendations-currentsystematic_review) (it is the one selected and it leads the metric, 30 of 30 cases).

**Name:** Keep recommendations current

**Approach:** Take a question and the decision it informs, size the review to that decision, fix the method before searching, search through Web Search and The Science, screen, extract and grade, synthesise, decide for each candidate, state what each item changed, set the revisit date, and return the investigation record of the ESOI knowledge search standard; report what is past its revisit date.

**Purpose:** Keep what the hub recommends current with the outside.

**Description:** Keeps what the hub knows current with the outside by doing every knowledge search as a small systematic review: a research question and the decision it informs, a method fixed and dated before the first query, counted screening, graded items, a synthesis of what is known, contested and unknown, a decision for each candidate, what each item changed, and a date to revisit. The registry refresh is one application of it. It also reports which research areas are older than ninety days and what learning is due. An investigation is one piece of information gathering done to answer a question (a review of sources, a trial, an observation or an interview); an experiment is a research direction (its research question, owners, what is held fixed and when it is reevaluated), inside which investigations are carried out, or an investigation stands on its own. Learning carries out investigations to the ESOI standard: a question, a method fixed before searching, dated queries, counted screening, graded items, a synthesis, a decision per candidate, what was applied and a time to revisit. Every investigation is filed under at least one solution, at whatever level fits, up to the top solution, the one the top intent names as its `overall_solution_id`, when nothing narrower does (the fallback is recorded). Before a new search, Learning looks up earlier investigations of the same question for that solution and the solutions above it: a fresh one is returned as it is, a stale or smaller one is extended. Any solution can read what was already looked into before acting with `investigations_for(solution_id)`.

**Out of scope:** Judging whether a recommendation is still best (the metric of each solution does that), and acting on a finding (the applied part names what changes; the owner of the record changes it).

**Measures of success:** Every investigation record has the parts its size requires; every item is graded by the rule; every candidate has a decision; every finding is applied or marked not applied; research is inside its revisit date.

**Milestones:**
- seat-s-last [metric=metric-learning@tier-4]
  - **Sentence:** Every seat's last_researched is inside the 90-day refresh window (metric-learning).
- investigation-record-review [metric=metric-learning@tier-4]
  - **Sentence:** An investigation record (a review) has every part of its size, counted exclusions with reasons, grades by the rule, unknowns stated, a decision for each candidate and a revisit date (metric-learning, stage offline).
- real-quick-review [metric=metric-learning@tier-4]
  - **Sentence:** A real quick review on the subscription fast tier returns such a record (stage one).

**Knowledge:**
- evolvable-structure/docs/guides/measure-per-circumstance.md *(best guess; the solution's knowledge field of learning, migrated 2026-11-08)* <!-- k-the-learning-1 -->
- A knowledge search done as a small systematic review (question, method fixed beforehand, counted screening, graded items, a decision per candidate, what it changed, a revisit date) can be reproduced and checked, where an unrecorded search cannot. *(best guess; the ESOI library's knowledge search standard (docs/reference/knowledge-search-standard.md), 2026-11-10)* <!-- k-the-learning-2 -->
- When the daily check of new AI tools misses a development that proves relevant, the check itself is investigated to find why, so every later automated investigation improves. *(lesson; person:the author, 2026-11-12 (said once))* <!-- k-learning-5 -->
- Public posts by others about AI work are a source to learn from: each is read for what the hub could leverage. *(lesson; person:the author, 2026-11-26 (said once))* <!-- k-learning-6 -->

**Parameters:**
- decision_weight (how heavy the decision is: a size, or reversible_days, reaches, selects, dependency, outward, new_solution)
- keep_criteria (the criteria for what to keep: include_terms, exclude_terms, since, licence_allow, candidate_hosts)
- refresh_days (how many days before research counts as stale, the registry's default when none is given)
- use_model (whether a model screens the results, no when none is given)
- reuse_investigations (whether earlier investigations are reused, yes when none is given)
- today (today's date)

**Inputs:**
- research_question (a research question)
- decision (the decision it informs)
- known_leads (any links, candidates and queries already known)
- subject (the solution, intent or experiment it concerns)
- iso_date (an ISO date, for what is stale or due)

**Outputs:**
- investigation_record (an investigation record: investigation, items, applied, protocol, queries, screened_out, gaps)
- stale_areas (the areas whose research is stale)
- learning_due (the list of what learning is due)

**Effects:**
- searches (searches through Web Search and The Science)
- model_calls (with use_model, makes at most two fast tier model calls)
- no_writes (writes nothing: investigation_store.store writes the record beside the registry)

**Usage notes:** `hubofhubs.run('keep-recommendations-current', '2026-11-03')` lists the stale areas as of that day. Through the assembled system: `system['keep-recommendations-current'].review(question, decision, weight='quick')` returns the investigation record; `system['keep-recommendations-current'].due_investigations('2026-11-10')` returns what learning is due, most overdue first (kind investigation, experiment or registry-area, each with the request to run); `system['keep-recommendations-current'].standing_schedule(last_run)` is the weekly refresh as a schedule for Proactivity. An investigation is written without editing the CSV files by `ahohs investigation record FILE.json` (or `hubofhubs.api.record_investigation`, which fills the cells left out, refuses a record with gaps and calls `investigation_store.store(record)`) beside the registry (files `investigations.csv` and `investigation_items.csv`; the older `research` names are still read). `python -m hubofhubs.world.learning.research_log research <solution_id>` lists what was researched for a solution.

**Application question:** What do you need to find out, what decision will it inform, and how much rides on it?

**Problem ids:**
- [HP3](../../SPECS.md#hp3) (Picks go out of date)
- [hprob-public-evals-relied-on-singly](../SPECS.md#hprob-public-evals-relied-on-singly) (One public benchmark trusted alone)
- [hprob-one-best-pick-ignores-circumstance](../SPECS.md#hprob-one-best-pick-ignores-circumstance) (Best pick ignores circumstance)
- [hprob-research-is-left-in-the-chat](../SPECS.md#hprob-research-is-left-in-the-chat) (Research that decides a part is left in the chat)

**Ideal ids:**
- [HI3](../../SPECS.md#hi3) (Always current)
- [hideal-common-sense-metrics-with-sourced-stages](../../SPECS.md#hideal-common-sense-metrics-with-sourced-stages) (Common-sense metrics, sourced stages)
- [hideal-best-in-circumstance-with-variants](../../SPECS.md#hideal-best-in-circumstance-with-variants) (Best in each circumstance, with variants)

**Metric ids:**
- [metric-learning](#metric-for-keep-recommendations-current-learning)
- [metric-public-stage-sourced-and-triangulated](#metric-for-keep-recommendations-current-public-stage-sourced-and-triangulated)
- [metric-best-in-circumstance-with-variants](#metric-for-keep-recommendations-current-best-in-circumstance-with-variants)
- [metric-research-recorded-and-reused](#metric-for-keep-recommendations-current-research-recorded-and-reused)

**Implementations:**
- [registry_research](#keep-recommendations-currentregistry_research) (Stale Areas and One Search)
- [systematic_review](#keep-recommendations-currentsystematic_review) (Systematic Review)
- [recorded_research](#keep-recommendations-currentrecorded_research) (Recorded and Reused Research)

**Interface name:** Staying

**Selected:** [systematic_review](#keep-recommendations-currentsystematic_review) (Systematic Review)

**Authoritative metric id:** [metric-learning](#metric-for-keep-recommendations-current-learning)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Tags:** text` to fill one): Tags.

## Implementations

### keep-recommendations-current:registry_research

<!-- esoi-base: name=9d72bcb7 description=a20ec1f4 advantages=7ca30c52 disadvantages=49471532 artifacts=179c855a solution_id=6ab31132 uses_solution_ids=6eaba9ed -->

**Name:** Stale Areas and One Search

**Description:** Lists the areas whose last research is older than the ninety day bar, and, asked for a review, runs one search through The Science and lists the hits as they came: no protocol, no screening, no counts, no grades, no decisions.

**Advantages:** A plain list that a weekly job can act on; the cheapest review there is.

**Disadvantages:** Its review lacks every part of the standard, so the metric scores it as the bar to beat.

**Artifacts:**
- [hubofhubs/world/learning/registry_research.py](registry_research.py)

**Solution id:** [keep-recommendations-current](#keep-recommendations-current) (Keep recommendations current)

**Uses solution ids:**
- [report-research-freshness](research_freshness_reader/SPECS.md#report-research-freshness) (Report research freshness)
- [bring-in-public-science](../SPECS.md#bring-in-public-science) (Bring in public science)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

### keep-recommendations-current:systematic_review

<!-- esoi-base: name=309d2a42 description=e86293ef advantages=7efc6b2d disadvantages=756165d6 artifacts=41e21fe5 solution_id=6ab31132 uses_solution_ids=f876b261 -->

**Name:** Systematic Review

**Description:** Does a knowledge search as a small systematic review sized to the decision, searches through Web Search and The Science, and returns the investigation record: protocol, queries with dates, counted screening, graded items, synthesis, decisions, the applied part and a revisit date. Reports what learning is due.

**Advantages:** Reproducible and checkable: every part of the record is a rule; an optional fast tier model drops irrelevant results and writes the synthesis, and its failure changes nothing.

**Disadvantages:** Rules judge relevance by terms and dates, so a result that bears on the question without matching a term is missed unless the model reader is used; pages are opened only at standard and full size.

**Artifacts:**
- [hubofhubs/world/learning/systematic_review.py](systematic_review.py)

**Solution id:** [keep-recommendations-current](#keep-recommendations-current) (Keep recommendations current)

**Uses solution ids:**
- [send-model-calls-through-one-path](../SPECS.md#send-model-calls-through-one-path) (Send model calls through one path)
- [report-research-freshness](research_freshness_reader/SPECS.md#report-research-freshness) (Report research freshness)
- [bring-in-public-science](../SPECS.md#bring-in-public-science) (Bring in public science)
- [search-the-web](../tools/web_search/SPECS.md#search-the-web) (Search the web)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

### keep-recommendations-current:recorded_research

<!-- esoi-base: name=8ccfd070 description=9ae902c5 advantages=6c4595d0 disadvantages=13810d40 artifacts=02dd3168 solution_id=6ab31132 uses_solution_ids=f876b261 -->

**Name:** Recorded and Reused Research

**Description:** Does the systematic review behind a memory in the structure: before searching it finds the earlier investigations linked to the solutions the request serves (and the ones above them), reuses a fresh one with its date and limits cited, or searches only the gap of a stale or smaller one and updates the same investigation in place; after searching it records the investigation through a store the consumer supplies, adds each kept finding as a knowledge item of the solution it informs (once, never over a person's text, held as proposed where the location holds it for a person) and puts one scope-fenced context item per investigation. A question that informs no decision is a quick fact: not looked up, not recorded.

**Advantages:** Research is found again by the specs it bears on, so a second related question costs no search and every investigation sits in the structure as knowledge, not only in a log; a failing store or sink never fails the answer.

**Disadvantages:** One extra fast tier call to judge whether an earlier investigation answers a differently worded question; the judgement is only as good as the earlier investigation's summary, and a consumer must supply the three ports for the memory to live in its own database.

**Artifacts:**
- [hubofhubs/world/learning/recorded_research.py](recorded_research.py)

**Solution id:** [keep-recommendations-current](#keep-recommendations-current) (Keep recommendations current)

**Uses solution ids:**
- [send-model-calls-through-one-path](../SPECS.md#send-model-calls-through-one-path) (Send model calls through one path)
- [report-research-freshness](research_freshness_reader/SPECS.md#report-research-freshness) (Report research freshness)
- [bring-in-public-science](../SPECS.md#bring-in-public-science) (Bring in public science)
- [search-the-web](../tools/web_search/SPECS.md#search-the-web) (Search the web)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

## Metrics

### Metric for Keep recommendations current (learning)

<!-- esoi-base: purpose=e24f31e1 limitations=13fd8892 cascading_conditionals=3de98323 formula=f94a21b7 cascading_conditionals_when=0542e0c2 solution_ids=6ab31132 measuring_solution_ids=4a14eb78 ideal_ids=6faded02 command=c5f413a9 parent_metric_ids=9a16955d -->

**Metric id:** metric-learning · **Measures:** [keep-recommendations-current](#keep-recommendations-current)

**Formula:** [(measurement-harness, 0.3333), (scripted-check, 0.3333), (when-metrics-are-run, 0.3333)]

> **Measured by:**
>
> - **measurement-harness** ([measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness))
> - **scripted-check** ([scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check))
> - **when-metrics-are-run** ([when-metrics-are-run](../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run))

**Purpose:** Share of review cases passed over fixed fake search results (record parts, counted exclusions with reasons, grades by the rule, unknowns, a decision per candidate, the applied part, the revisit date), with the freshness of each seat. Cannot see: Scripted fake results show the arm applies the rules, not that its answers are right on the real web; the real stages read one and then three real reviews by hand.

**Limitations:** Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:**
- offline [sample=full | real=no | gate=all-pass | tier=2]
  - **When:** scripted fake search results, no model and no network
- one [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **When:** one real quick review on the subscription fast tier is hand-read
- small [sample=sample:3 | real=yes | gate=competitive | max-age-days=90 | tier=4]
  - **When:** a call budget is set and the spend is approved

**Solution ids:**
- [keep-recommendations-current](#keep-recommendations-current) (Keep recommendations current)

**Measuring solution ids:**
- [measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)
- [when-metrics-are-run](../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)

**Ideal ids:**
- [HI3](../../SPECS.md#hi3) (Always current)

**Command:** esoi run learning_review --impl systematic_review; esoi run learning_review --impl registry_research

**Parent metric ids:**
- [metric-the-world](../../SPECS.md#metric-for-bring-in-the-outside-world)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters.

### Metric for Keep recommendations current (public-stage-sourced-and-triangulated)

<!-- esoi-base: purpose=b43d89d0 limitations=13fd8892 cascading_conditionals=4a64665a formula=a99e33d7 cascading_conditionals_when=79151a53 solution_ids=6ab31132 measuring_solution_ids=b1e1a721 ideal_ids=42bd65ff command=1c8838cd parent_metric_ids=f10323c0 -->

**Metric id:** metric-public-stage-sourced-and-triangulated · **Measures:** [keep-recommendations-current](#keep-recommendations-current)

**Formula:** [(measurement-harness, 0.3333), (public-evidence, 0.3333), (scripted-check, 0.3333)]

> **Measured by:**
>
> - **measurement-harness** ([measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness))
> - **public-evidence** ([public-evidence](../../self/integrity/measuring_methods/SPECS.md#public-evidence))
> - **scripted-check** ([scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check))

**Purpose:** The share of public stages with a named source and a second independent confirming result.

**Limitations:** Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:**
- offline [sample=full | real=no | gate=all-pass | tier=2]
  - **When:** tests/test_public_benchmarks.py passes

**Solution ids:**
- [keep-recommendations-current](#keep-recommendations-current) (Keep recommendations current)

**Measuring solution ids:**
- [measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [public-evidence](../../self/integrity/measuring_methods/SPECS.md#public-evidence)
- [scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)

**Ideal ids:**
- [hideal-common-sense-metrics-with-sourced-stages](../../SPECS.md#hideal-common-sense-metrics-with-sourced-stages) (Common-sense metrics, sourced stages)

**Command:** python3 -m pytest tests/test_public_benchmarks.py

**Parent metric ids:**
- [metric-learning](#metric-for-keep-recommendations-current-learning)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters.

### Metric for Keep recommendations current (best-in-circumstance-with-variants)

<!-- esoi-base: purpose=22935234 limitations=13fd8892 cascading_conditionals=4a64665a formula=99ce181c cascading_conditionals_when=4b9b85be solution_ids=6ab31132 measuring_solution_ids=ef3edf3e ideal_ids=d9b8770d command=7b7f07ed parent_metric_ids=f10323c0 -->

**Metric id:** metric-best-in-circumstance-with-variants · **Measures:** [keep-recommendations-current](#keep-recommendations-current)

**Formula:** [(measurement-harness, 0.5), (scripted-check, 0.5)]

> **Measured by:**
>
> - **measurement-harness** ([measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness))
> - **scripted-check** ([scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check))

**Purpose:** Winners recorded per circumstance, and variants run beside their base on the same cases.

**Limitations:** Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:**
- offline [sample=full | real=no | gate=all-pass | tier=2]
  - **When:** hubofhubs/world/tests/test_tiers.py passes

**Solution ids:**
- [keep-recommendations-current](#keep-recommendations-current) (Keep recommendations current)

**Measuring solution ids:**
- [measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)

**Ideal ids:**
- [hideal-best-in-circumstance-with-variants](../../SPECS.md#hideal-best-in-circumstance-with-variants) (Best in each circumstance, with variants)

**Command:** python3 -m pytest hubofhubs/world/tests/test_tiers.py

**Parent metric ids:**
- [metric-learning](#metric-for-keep-recommendations-current-learning)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters.

### Metric for Keep recommendations current (research-recorded-and-reused)

<!-- esoi-base: purpose=1beef14f limitations=13fd8892 cascading_conditionals=4a64665a formula=e5141aa3 cascading_conditionals_when=517a0f8e solution_ids=6ab31132 measuring_solution_ids=f3971400 ideal_ids=6faded02 command=37c79c16 parent_metric_ids=f10323c0 -->

**Metric id:** metric-research-recorded-and-reused · **Measures:** [keep-recommendations-current](#keep-recommendations-current)

**Formula:** [(measurement-harness, 0.25), (scripted-check, 0.25), (real-use-replay, 0.25), (resource-metering, 0.25)]

> **Measured by:**
>
> - **measurement-harness** ([measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness))
> - **scripted-check** ([scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check))
> - **real-use-replay** ([real-use-replay](../../self/integrity/measuring_methods/SPECS.md#real-use-replay))
> - **resource-metering** ([resource-metering](../../self/integrity/measuring_methods/SPECS.md#resource-metering))

**Purpose:** Share of cases passed, each case weighing the same, read from the stores after the run (investigation files, knowledge files, context items) and the counted searches; the searches made on the reuse cases are reported as the cost saved. Cannot see: Scripted fake search results and a fixed judge reply show the arm records and reuses by its rules, not that a real judge picks the right earlier investigation on real questions; the real stages are a replay on a real consumer's chat.

**Limitations:** Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:**
- offline [sample=full | real=no | gate=all-pass | tier=2]
  - **When:** scripted fake search results and judge over a folder store and a folder knowledge store; no model and no network

**Solution ids:**
- [keep-recommendations-current](#keep-recommendations-current) (Keep recommendations current)

**Measuring solution ids:**
- [measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)
- [real-use-replay](../../self/integrity/measuring_methods/SPECS.md#real-use-replay)
- [resource-metering](../../self/integrity/measuring_methods/SPECS.md#resource-metering)

**Ideal ids:**
- [HI3](../../SPECS.md#hi3) (Always current)

**Command:** esoi run research_recorded --impl systematic_review; esoi run research_recorded --impl recorded_research

**Parent metric ids:**
- [metric-learning](#metric-for-keep-recommendations-current-learning)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters.
