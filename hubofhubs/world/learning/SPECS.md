# Specifications of learning

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Awareness of the outside and interaction with it](../SPECS.md#world)

## Solutions

### learning

<!-- esoi-base: name=8b45bb20 description=c3e414d0 purpose=09d8a4c3 approach=c7cc6717 out_of_scope=b538b877 measures_of_success=666c7f13 milestones=b66f7989 knowledge=c0a3fac5 parameters=07f4321a inputs=d1bcbec4 outputs=6f104c9b effects=240c690f usage_notes=64247582 application_question=dd9c67ba problem_ids=923936c8 ideal_ids=3b126d90 metric_ids=dde02959 implementations=ce211e0b interface_name=07537063 selected=27a44ffe authoritative_metric_id=f10323c0 delegates_to=265acea3 milestones_sentence=6643ffa8 -->

> Chosen now: [Systematic review](#learningsystematic_review) (it is the one selected and it leads the metric, 30 of 30 cases).

**Name**: Learning

**Description**: Keeps what the hub knows current with the outside by doing every knowledge search as a small systematic review: a research question and the decision it informs, a method fixed and dated before the first query, counted screening, graded items, a synthesis of what is known, contested and unknown, a decision for each candidate, what each item changed, and a date to revisit. The registry refresh is one application of it. It also reports which research areas are older than ninety days and what learning is due. An investigation is one piece of information gathering done to answer a question (a review of sources, a trial, an observation or an interview); an experiment is a research direction (its research question, owners, what is held fixed and when it is reevaluated), inside which investigations are carried out, or an investigation stands on its own. Learning carries out investigations to the ESOI standard: a question, a method fixed before searching, dated queries, counted screening, graded items, a synthesis, a decision per candidate, what was applied and a time to revisit. Every investigation is filed under at least one solution, at whatever level fits, up to the top solution, the one the top intent names as its `overall_solution_id`, when nothing narrower does (the fallback is recorded). Before a new search, Learning looks up earlier investigations of the same question for that solution and the solutions above it: a fresh one is returned as it is, a stale or smaller one is extended. Any solution can read what was already looked into before acting with `investigations_for(solution_id)`.

**Purpose**: Keep what the hub recommends current with the outside.

**Approach**: Take a question and the decision it informs, size the review to that decision, fix the method before searching, search through Web Search and The Science, screen, extract and grade, synthesise, decide for each candidate, state what each item changed, set the revisit date, and return the investigation record of the ESOI knowledge search standard; report what is past its revisit date.

**Out of scope**: Judging whether a recommendation is still best (the metric of each solution does that), and acting on a finding (the applied part names what changes; the owner of the record changes it).

**Measures of success**: Every investigation record has the parts its size requires; every item is graded by the rule; every candidate has a decision; every finding is applied or marked not applied; research is inside its revisit date.

**Milestones**:
- seat-s-last [metric=metric-learning@tier-4]
  - **Sentence**: Every seat's last_researched is inside the 90-day refresh window (metric-learning).
- investigation-record-review [metric=metric-learning@tier-4]
  - **Sentence**: An investigation record (a review) has every part of its size, counted exclusions with reasons, grades by the rule, unknowns stated, a decision for each candidate and a revisit date (metric-learning, stage offline).
- real-quick-review [metric=metric-learning@tier-4]
  - **Sentence**: A real quick review on the subscription fast tier returns such a record (stage one).

**Knowledge**:
- evolvable-structure/docs/guides/measure-per-circumstance.md *(best guess; the solution's knowledge field of learning, migrated 2026-11-08)* <!-- k-the-learning-1 -->
- A knowledge search done as a small systematic review (question, method fixed beforehand, counted screening, graded items, a decision per candidate, what it changed, a revisit date) can be reproduced and checked, where an unrecorded search cannot. *(best guess; the ESOI library's knowledge search standard (docs/reference/knowledge-search-standard.md), 2026-11-10)* <!-- k-the-learning-2 -->

**Parameters**: How heavy the decision is (a size, or reversible_days, reaches, selects, dependency, outward, new_solution), the criteria for what to keep (include_terms, exclude_terms, since, licence_allow, candidate_hosts), how many days before research counts as stale (refresh_days; the registry's default when none is given), whether a model screens the results (use_model; no when none is given), whether earlier investigations are reused (yes when none is given) and today's date.

**Inputs**: A research question and the decision it informs, with any links, candidates and queries already known and the solution, intent or experiment it concerns; or an ISO date for what is stale or due.

**Outputs**: An investigation record (investigation, items, applied, protocol, queries, screened_out, gaps), or the areas whose research is stale, or the list of what learning is due.

**Effects**: Searches through Web Search and The Science and, with use_model, makes at most two fast tier model calls; writes nothing (investigation_store.store writes the record beside the registry).

**Usage notes**: `hubofhubs.run('learning', '2026-11-03')` lists the stale areas as of that day. Through the assembled system: `system['learning'].review(question, decision, weight='quick')` returns the investigation record; `system['learning'].due_investigations('2026-11-10')` returns what learning is due, most overdue first (kind investigation, experiment or registry-area, each with the request to run); `system['learning'].standing_schedule(last_run)` is the weekly refresh as a schedule for Proactivity. An investigation is written without editing the CSV files by `ahohs investigation record FILE.json` (or `hubofhubs.api.record_investigation`, which fills the cells left out, refuses a record with gaps and calls `investigation_store.store(record)`) beside the registry (files `investigations.csv` and `investigation_items.csv`; the older `research` names are still read). `python -m hubofhubs.world.learning.research_log research <solution_id>` lists what was researched for a solution.

**Application question**: What do you need to find out, what decision will it inform, and how much rides on it?

**Problem ids**:
- [HP3](../../SPECS.md#hp3) (Picks go out of date)
- [hprob-public-evals-relied-on-singly](../SPECS.md#hprob-public-evals-relied-on-singly) (One public benchmark trusted alone)
- [hprob-one-best-pick-ignores-circumstance](../SPECS.md#hprob-one-best-pick-ignores-circumstance) (Best pick ignores circumstance)
- [hprob-research-is-left-in-the-chat](../SPECS.md#hprob-research-is-left-in-the-chat) (Research that decides a part is left in the chat)

**Ideal ids**:
- [HI3](../../SPECS.md#hi3) (Always current)
- [hideal-common-sense-metrics-with-sourced-stages](../../SPECS.md#hideal-common-sense-metrics-with-sourced-stages) (Common-sense metrics, sourced stages)
- [hideal-best-in-circumstance-with-variants](../../SPECS.md#hideal-best-in-circumstance-with-variants) (Best in each circumstance, with variants)

**Metric ids**:
- [metric-learning](#metric-learning)
- [metric-public-stage-sourced-and-triangulated](#metric-public-stage-sourced-and-triangulated)
- [metric-best-in-circumstance-with-variants](#metric-best-in-circumstance-with-variants)
- [metric-research-recorded-and-reused](#metric-research-recorded-and-reused)

**Implementations**:
- [registry_research](#learningregistry_research) (Stale areas and one search)
- [systematic_review](#learningsystematic_review) (Systematic review)
- [recorded_research](#learningrecorded_research) (Recorded and reused research)

**Interface name**: Staying

**Selected**: [systematic_review](#learningsystematic_review) (Systematic review)

**Authoritative metric id**: [metric-learning](#metric-learning)

**Delegates to**:
- [research-freshness-reader](research_freshness_reader/SPECS.md#research-freshness-reader) (Research Freshness Reader)
- [web-search](../tools/web_search/SPECS.md#web-search) (Web Search)
- [the-science](../SPECS.md#the-science) (Science)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Tags**: text` to fill one): Tags, Change driver.

## Implementations

### learning:registry_research

<!-- esoi-base: solution_id=edd95740 name=0779cb1e description=a20ec1f4 advantages=7ca30c52 disadvantages=49471532 artifacts=179c855a uses_solution_ids=b0db2525 -->

**Solution id**: [learning](#learning) (Learning)

**Name**: Stale areas and one search

**Description**: Lists the areas whose last research is older than the ninety day bar, and, asked for a review, runs one search through The Science and lists the hits as they came: no protocol, no screening, no counts, no grades, no decisions.

**Advantages**: A plain list that a weekly job can act on; the cheapest review there is.

**Disadvantages**: Its review lacks every part of the standard, so the metric scores it as the bar to beat.

**Artifacts**:
- [hubofhubs/world/learning/registry_research.py](registry_research.py)

**Uses solution ids**:
- [research-freshness-reader](research_freshness_reader/SPECS.md#research-freshness-reader) (Research Freshness Reader)
- [the-science](../SPECS.md#the-science) (Science)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent.

### learning:systematic_review

<!-- esoi-base: solution_id=edd95740 name=ac1d3863 description=e86293ef advantages=7efc6b2d disadvantages=756165d6 artifacts=41e21fe5 uses_solution_ids=b9d7a02a -->

**Solution id**: [learning](#learning) (Learning)

**Name**: Systematic review

**Description**: Does a knowledge search as a small systematic review sized to the decision, searches through Web Search and The Science, and returns the investigation record: protocol, queries with dates, counted screening, graded items, synthesis, decisions, the applied part and a revisit date. Reports what learning is due.

**Advantages**: Reproducible and checkable: every part of the record is a rule; an optional fast tier model drops irrelevant results and writes the synthesis, and its failure changes nothing.

**Disadvantages**: Rules judge relevance by terms and dates, so a result that bears on the question without matching a term is missed unless the model reader is used; pages are opened only at standard and full size.

**Artifacts**:
- [hubofhubs/world/learning/systematic_review.py](systematic_review.py)

**Uses solution ids**:
- [model-plumbing](../SPECS.md#model-plumbing) (Model Plumbing)
- [research-freshness-reader](research_freshness_reader/SPECS.md#research-freshness-reader) (Research Freshness Reader)
- [the-science](../SPECS.md#the-science) (Science)
- [web-search](../tools/web_search/SPECS.md#web-search) (Web Search)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent.

### learning:recorded_research

<!-- esoi-base: solution_id=edd95740 name=60135d4a description=9ae902c5 advantages=6c4595d0 disadvantages=13810d40 artifacts=02dd3168 uses_solution_ids=b9d7a02a -->

**Solution id**: [learning](#learning) (Learning)

**Name**: Recorded and reused research

**Description**: Does the systematic review behind a memory in the structure: before searching it finds the earlier investigations linked to the solutions the request serves (and the ones above them), reuses a fresh one with its date and limits cited, or searches only the gap of a stale or smaller one and updates the same investigation in place; after searching it records the investigation through a store the consumer supplies, adds each kept finding as a knowledge item of the solution it informs (once, never over a person's text, held as proposed where the location holds it for a person) and puts one scope-fenced context item per investigation. A question that informs no decision is a quick fact: not looked up, not recorded.

**Advantages**: Research is found again by the specs it bears on, so a second related question costs no search and every investigation sits in the structure as knowledge, not only in a log; a failing store or sink never fails the answer.

**Disadvantages**: One extra fast tier call to judge whether an earlier investigation answers a differently worded question; the judgement is only as good as the earlier investigation's summary, and a consumer must supply the three ports for the memory to live in its own database.

**Artifacts**:
- [hubofhubs/world/learning/recorded_research.py](recorded_research.py)

**Uses solution ids**:
- [model-plumbing](../SPECS.md#model-plumbing) (Model Plumbing)
- [research-freshness-reader](research_freshness_reader/SPECS.md#research-freshness-reader) (Research Freshness Reader)
- [the-science](../SPECS.md#the-science) (Science)
- [web-search](../tools/web_search/SPECS.md#web-search) (Web Search)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent.

## Metrics

### metric-learning

<!-- esoi-base: record=e24f31e1 cascading_conditionals=3de98323 cascading_conditionals_when=0542e0c2 solution_ids=edd95740 measuring_solution_ids=4a14eb78 parameters=fb48a15c ideal_ids=6faded02 command=c5f413a9 parent_metric_ids=9a16955d -->

**Name**:

**Purpose**:

**Record**: Share of review cases passed over fixed fake search results (record parts, counted exclusions with reasons, grades by the rule, unknowns, a decision per candidate, the applied part, the revisit date), with the freshness of each seat. Cannot see: Scripted fake results show the arm applies the rules, not that its answers are right on the real web; the real stages read one and then three real reviews by hand.

**Cascading conditionals**:
- offline [sample=full | real=no | gate=all-pass | tier=2]
  - **When**: scripted fake search results, no model and no network
- one [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **When**: one real quick review on the subscription fast tier is hand-read
- small [sample=sample:3 | real=yes | gate=competitive | max-age-days=90 | tier=4]
  - **When**: a call budget is set and the spend is approved

**Solution ids**:
- [learning](#learning) (Learning)

**Measuring solution ids**:
- [measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)
- [when-metrics-are-run](../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)

**Parameters**: {"measurement-harness": "A case passes when a review's record has the parts its size requires over fixed fake search results: record parts, counted exclusions with reasons, grades by the rule, unknowns, a decision per candidate, the applied part, the revisit date; with the freshness of each seat recorded. Every research area is inside its refresh window, and every knowledge search the hub does is a review.", "scripted-check": "Promises: the knowledge search standard's parts and the refresh window. One script per case over fixed fake results, which show the arm applies the rules, not that its answers are right on the real web. Held-out scripts, written after the implementation last changed by someone other than its implementer: none recorded yet. A script that involves timing, injected failure or concurrency is repeated and fails if its runs disagree. A clause with no script is reported.", "when-metrics-are-run": "The real stages read one and then three real reviews by hand; the spend bound for one run is not set."}

**Ideal ids**:
- [HI3](../../SPECS.md#hi3) (Always current)

**Command**: esoi run learning_review --impl systematic_review; esoi run learning_review --impl registry_research

**Parent metric ids**:
- [metric-the-world](../../SPECS.md#metric-the-world)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration.

### metric-public-stage-sourced-and-triangulated

<!-- esoi-base: record=b43d89d0 cascading_conditionals=4a64665a cascading_conditionals_when=79151a53 solution_ids=edd95740 measuring_solution_ids=b1e1a721 parameters=a8b12d89 ideal_ids=42bd65ff command=1c8838cd parent_metric_ids=f10323c0 -->

**Name**:

**Purpose**:

**Record**: The share of public stages with a named source and a second independent confirming result.

**Cascading conditionals**:
- offline [sample=full | real=no | gate=all-pass | tier=2]
  - **When**: tests/test_public_benchmarks.py passes

**Solution ids**:
- [learning](#learning) (Learning)

**Measuring solution ids**:
- [measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [public-evidence](../../self/integrity/measuring_methods/SPECS.md#public-evidence)
- [scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)

**Parameters**: {"measurement-harness": "The result is the share of public stages with a named source and a second independent confirming result. A public evaluation stage is used only when its source is named and at least two independent public results agree with it.", "public-evidence": "Admitted sources: public evaluations with a named source; a stage is used only when at least two independent public results agree with it. The unit tests in tests/test_public_benchmarks.py check the rule.", "scripted-check": "Promise: no public stage is used without a named source and a confirming result. The script is tests/test_public_benchmarks.py. Held-out scripts, written after the implementation last changed by someone other than its implementer: none recorded yet. A script that involves timing, injected failure or concurrency is repeated and fails if its runs disagree. A clause with no script is reported."}

**Ideal ids**:
- [hideal-common-sense-metrics-with-sourced-stages](../../SPECS.md#hideal-common-sense-metrics-with-sourced-stages) (Common-sense metrics, sourced stages)

**Command**: python3 -m pytest tests/test_public_benchmarks.py

**Parent metric ids**:
- [metric-learning](#metric-learning)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration.

### metric-best-in-circumstance-with-variants

<!-- esoi-base: record=22935234 cascading_conditionals=4a64665a cascading_conditionals_when=4b9b85be solution_ids=edd95740 measuring_solution_ids=ef3edf3e parameters=f22f41c4 ideal_ids=d9b8770d command=7b7f07ed parent_metric_ids=f10323c0 -->

**Name**:

**Purpose**:

**Record**: Winners recorded per circumstance, and variants run beside their base on the same cases.

**Cascading conditionals**:
- offline [sample=full | real=no | gate=all-pass | tier=2]
  - **When**: hubofhubs/world/tests/test_tiers.py passes

**Solution ids**:
- [learning](#learning) (Learning)

**Measuring solution ids**:
- [measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)

**Parameters**: {"measurement-harness": "The winner of a seat is recorded per circumstance, with variants of a part compared on the same cases. Result: the winners recorded per circumstance and the variants run beside their base on the same cases.", "scripted-check": "Promise: a winner is recorded per circumstance and a variant is run beside its base on the same cases. The script is hubofhubs/world/tests/test_tiers.py. Held-out scripts, written after the implementation last changed by someone other than its implementer: none recorded yet. A script that involves timing, injected failure or concurrency is repeated and fails if its runs disagree. A clause with no script is reported."}

**Ideal ids**:
- [hideal-best-in-circumstance-with-variants](../../SPECS.md#hideal-best-in-circumstance-with-variants) (Best in each circumstance, with variants)

**Command**: python3 -m pytest hubofhubs/world/tests/test_tiers.py

**Parent metric ids**:
- [metric-learning](#metric-learning)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration.

### metric-research-recorded-and-reused

<!-- esoi-base: record=1beef14f cascading_conditionals=4a64665a cascading_conditionals_when=517a0f8e solution_ids=edd95740 measuring_solution_ids=f3971400 parameters=ef3cb8dc ideal_ids=6faded02 command=37c79c16 parent_metric_ids=f10323c0 -->

**Name**:

**Purpose**:

**Record**: Share of cases passed, each case weighing the same, read from the stores after the run (investigation files, knowledge files, context items) and the counted searches; the searches made on the reuse cases are reported as the cost saved. Cannot see: Scripted fake search results and a fixed judge reply show the arm records and reuses by its rules, not that a real judge picks the right earlier investigation on real questions; the real stages are a replay on a real consumer's chat.

**Cascading conditionals**:
- offline [sample=full | real=no | gate=all-pass | tier=2]
  - **When**: scripted fake search results and judge over a folder store and a folder knowledge store; no model and no network

**Solution ids**:
- [learning](#learning) (Learning)

**Measuring solution ids**:
- [measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)
- [real-use-replay](../../self/integrity/measuring_methods/SPECS.md#real-use-replay)
- [resource-metering](../../self/integrity/measuring_methods/SPECS.md#resource-metering)

**Parameters**: {"measurement-harness": "A case passes, each case weighing the same, when the stores read after the run show the right outcome: a first question leaves a complete investigation linked to the solution it serves, with its findings as knowledge of that solution and one context item; a related question later finds it and reuses it with no new search; a stale or smaller one has only its gap searched and is updated in place; an unrelated question, a quick fact and another request's fenced research are left alone. The searches made on the reuse cases are reported as the cost saved.", "scripted-check": "Promises: the record is complete and linked; reuse costs no new search; a gap is updated in place; unrelated work is left alone. Read from the investigation files, knowledge files and context items, with scripted fake search results and a fixed judge reply. Held-out scripts, written after the implementation last changed by someone other than its implementer: none recorded yet. A script that involves timing, injected failure or concurrency is repeated and fails if its runs disagree. A clause with no script is reported.", "real-use-replay": "The real stages are a replay on a real consumer's chat; none is recorded yet.", "resource-metering": "Per case at most $0.001 and 1 seconds ([balance.research_recorded] in esoi.toml); an arm that spends the whole of either gets zero for it."}

**Ideal ids**:
- [HI3](../../SPECS.md#hi3) (Always current)

**Command**: esoi run research_recorded --impl systematic_review; esoi run research_recorded --impl recorded_research

**Parent metric ids**:
- [metric-learning](#metric-learning)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration.
