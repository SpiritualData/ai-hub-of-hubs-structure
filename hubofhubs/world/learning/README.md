# Keep recommendations current

**Purpose:** Keep what the hub recommends current with the outside.

Breadcrumb: [Top](../../../esoi/README.md) > [The World](../README.md) > Keep recommendations current

Part of [The World](../README.md)

## [Keep recommendations current](README.md) ([`keep-recommendations-current`](SPECS.md#keep-recommendations-current))

**Approach:** Take a question and the decision it informs, size the review to that decision, fix the method before searching, search through Web Search and The Science, screen, extract and grade, synthesise, decide for each candidate, state what each item changed, set the revisit date, and return the investigation record of the ESOI knowledge search standard; report what is past its revisit date.

**Application question:** How much rides on your decision, and how old may the research be?

**Out of scope:** Judging whether a recommendation is still best (the metric of each solution does that), and acting on a finding (the applied part names what changes; the owner of the record changes it).

- **Problems:**
  - **[Picks go out of date](../../SPECS.md#hp3):** A part that was best a few months ago can be overtaken by a newer one, and without a fresh comparison the team using it often does not notice.
  - **[One public benchmark trusted alone](../SPECS.md#hprob-public-evals-relied-on-singly):** One public benchmark is trusted alone to rank parts, although it may measure a different task, be saturated or leaked into training data, and its source is rarely checked.
  - **[Best pick ignores circumstance](../SPECS.md#hprob-one-best-pick-ignores-circumstance):** A part is ranked best overall, but which part is best depends on the circumstance (a cost limit, a speed limit, a language, the size of the input), so the single winner can be wrong for many users.
  - **[Research that decides a part is left in the chat](../SPECS.md#hprob-research-is-left-in-the-chat):** A choice between parts rests on a web lookup whose queries, sources, exclusions and reasons stay in a conversation or a commit message, so the next person cannot see what was read, what was left out or when to redo it.
- **Ideals:**
  - **[Always current](../../SPECS.md#hi3):** What the hub recommends reflects the best parts available now.
  - **[Common-sense metrics, sourced stages](../../SPECS.md#hideal-common-sense-metrics-with-sourced-stages):** Every metric is a plain check anyone would accept, and its stages come from public evaluations whose sources are named and compared with each other.
  - **[Best in each circumstance, with variants](../../SPECS.md#hideal-best-in-circumstance-with-variants):** Each user gets the part that is best under their own limits, such as cost, speed, language or input size.
- **Uses:** [Report research freshness](research_freshness_reader/README.md), [Bring in public science](../SPECS.md#bring-in-public-science), [Send model calls through one path](../SPECS.md#send-model-calls-through-one-path), [Search the web](../tools/web_search/README.md)
- **Used by:** [Verify system integrity](../../self/integrity/README.md), [Bring in the outside world](../../README.md)
- **Entry call:** `hubofhubs.run("keep-recommendations-current", '2026-11-03')`
- **Selected implementation:** **[Systematic Review](SPECS.md#keep-recommendations-currentsystematic_review):** Does a knowledge search as a small systematic review sized to the decision, searches through Web Search and The Science, and returns the investigation record: protocol, queries with dates, counted screening, graded items, synthesis, decisions, the applied part and a revisit date. Reports what learning is due.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-keep-recommendations-current-learning):** Share of review cases passed over fixed fake search results (record parts, counted exclusions with reasons, grades by the rule, unknowns, a decision per candidate, the applied part, the revisit date), with the freshness of each seat. Cannot see: Scripted fake results show the arm applies the rules, not that its answers are right on the real web; the real stages read one and then three real reviews by hand.
  - **Formula:** [(measurement-harness, 0.3333), (scripted-check, 0.3333), (when-metrics-are-run, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[when-metrics-are-run](../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)**
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-keep-recommendations-current-public-stage-sourced-and-triangulated):** The share of public stages with a named source and a second independent confirming result.
  - **Formula:** [(measurement-harness, 0.3333), (public-evidence, 0.3333), (scripted-check, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[public-evidence](../../self/integrity/measuring_methods/SPECS.md#public-evidence)**
    - **[scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-keep-recommendations-current-best-in-circumstance-with-variants):** Winners recorded per circumstance, and variants run beside their base on the same cases.
  - **Formula:** [(measurement-harness, 0.5), (scripted-check, 0.5)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-keep-recommendations-current-research-recorded-and-reused):** Share of cases passed, each case weighing the same, read from the stores after the run (investigation files, knowledge files, context items) and the counted searches; the searches made on the reuse cases are reported as the cost saved. Cannot see: Scripted fake search results and a fixed judge reply show the arm records and reuses by its rules, not that a real judge picks the right earlier investigation on real questions; the real stages are a replay on a real consumer's chat.
  - **Formula:** [(measurement-harness, 0.25), (scripted-check, 0.25), (real-use-replay, 0.25), (resource-metering, 0.25)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[real-use-replay](../../self/integrity/measuring_methods/SPECS.md#real-use-replay)**
    - **[resource-metering](../../self/integrity/measuring_methods/SPECS.md#resource-metering)**
- Implemented by: [`hubofhubs/world/learning/__init__.py`](__init__.py), [`hubofhubs/world/learning/interface.py`](interface.py), [`hubofhubs/world/learning/investigation_record.py`](investigation_record.py), [`hubofhubs/world/learning/investigation_store.py`](investigation_store.py), [`hubofhubs/world/learning/recorded_research.py`](recorded_research.py), [`hubofhubs/world/learning/registry_research.py`](registry_research.py), [`hubofhubs/world/learning/research_freshness_reader/__init__.py`](research_freshness_reader/__init__.py), [`hubofhubs/world/learning/research_freshness_reader/interface.py`](research_freshness_reader/interface.py) and 289 more

### Top implementations of Keep recommendations current

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Systematic Review (`systematic_review`) | 100% (30 of 30 cases) | free | selected |
| 2 | Stale Areas and One Search (`registry_research`) | 3% (1 of 30 cases) | free |  |

How sure: the lead of `systematic_review` is large enough to expect it on other cases like these.

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-keep-recommendations-current-learning)**. Share of review cases passed over fixed fake search results (record parts, counted exclusions with reasons, grades by the rule, unknowns, a decision per candidate, the applied part, the revisit date), with the freshness of each seat.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## One level below

- **[Report research freshness](research_freshness_reader/README.md)** (solution with implementations): Read the registry's recorded dates and report how old each area's research is.

## Diagram

Each arrow points to a solution that uses the outputs of the one it comes from, and its label names those outputs.

```mermaid
flowchart LR
    accTitle: How the solutions of world connect
    accDescr: 2 solutions and 1 arrow. Each arrow runs from a solution to one that uses what it gives. The list below the diagram says the same in words.
    s0["Keep recommendations current<br/>(keep-recommendations-current)"]
    s1["Report research freshness<br/>(report-research-freshness)"]
    s1 -->|"days_since, freshness_reading"| s0
```

The same in words:

- Report research freshness gives days since, freshness reading to Keep recommendations current

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Stale Areas and One Search](SPECS.md#keep-recommendations-currentregistry_research)** | `keep-recommendations-current:registry_research` | Lists the areas whose last research is older than the ninety day bar, and, asked for a review, runs one search through The Science and lists the hits as they came: no protocol, no screening, no counts, no grades, no decisions. | [`registry_research.py`](registry_research.py) |  | [Report research freshness](research_freshness_reader/README.md), [Bring in public science](../SPECS.md#bring-in-public-science) |
| **[Systematic Review](SPECS.md#keep-recommendations-currentsystematic_review)** | `keep-recommendations-current:systematic_review` | Does a knowledge search as a small systematic review sized to the decision, searches through Web Search and The Science, and returns the investigation record: protocol, queries with dates, counted screening, graded items, synthesis, decisions, the applied part and a revisit date. Reports what learning is due. | [`systematic_review.py`](systematic_review.py) | selected | [Send model calls through one path](../SPECS.md#send-model-calls-through-one-path), [Report research freshness](research_freshness_reader/README.md), [Bring in public science](../SPECS.md#bring-in-public-science), [Search the web](../tools/web_search/README.md) |
| **[Recorded and Reused Research](SPECS.md#keep-recommendations-currentrecorded_research)** | `keep-recommendations-current:recorded_research` | Does the systematic review behind a memory in the structure: before searching it finds the earlier investigations linked to the solutions the request serves (and the ones above them), reuses a fresh one with its date and limits cited, or searches only the gap of a stale or smaller one and updates the same investigation in place; after searching it records the investigation through a store the consumer supplies, adds each kept finding as a knowledge item of the solution it informs (once, never over a person's text, held as proposed where the location holds it for a person) and puts one scope-fenced context item per investigation. A question that informs no decision is a quick fact: not looked up, not recorded. | [`recorded_research.py`](recorded_research.py) |  | [Send model calls through one path](../SPECS.md#send-model-calls-through-one-path), [Report research freshness](research_freshness_reader/README.md), [Bring in public science](../SPECS.md#bring-in-public-science), [Search the web](../tools/web_search/README.md) |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-keep-recommendations-current-learning):** Share of review cases passed over fixed fake search results (record parts, counted exclusions with reasons, grades by the rule, unknowns, a decision per candidate, the applied part, the revisit date), with the freshness of each seat. Cannot see: Scripted fake results show the arm applies the rules, not that its answers are right on the real web; the real stages read one and then three real reviews by hand. (leader `systematic_review`, 30 of 30 cases)
- **[Measure implementations on real cases](SPECS.md#metric-for-keep-recommendations-current-public-stage-sourced-and-triangulated):** The share of public stages with a named source and a second independent confirming result.
- **[Measure implementations on real cases](SPECS.md#metric-for-keep-recommendations-current-best-in-circumstance-with-variants):** Winners recorded per circumstance, and variants run beside their base on the same cases.
- **[Measure implementations on real cases](SPECS.md#metric-for-keep-recommendations-current-research-recorded-and-reused):** Share of cases passed, each case weighing the same, read from the stores after the run (investigation files, knowledge files, context items) and the counted searches; the searches made on the reuse cases are reported as the cost saved. Cannot see: Scripted fake search results and a fixed judge reply show the arm records and reuses by its rules, not that a real judge picks the right earlier investigation on real questions; the real stages are a replay on a real consumer's chat. (leader `recorded_research`, 33 of 33 cases)

## Where to go next

- Up: [hubofhubs](../../README.md)
- Intent: [The World](../README.md)
- Repository: [top README](../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
