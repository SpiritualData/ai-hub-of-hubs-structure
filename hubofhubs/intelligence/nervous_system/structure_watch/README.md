# Watch the structure

**Purpose:** Say where the structure needs attention before more work is built on it, with few tokens and without being asked.

Breadcrumb: [Top](../../../../esoi/README.md) > [Intelligence](../../README.md) > [Signal risks before risky steps](../README.md) > Watch the structure

Part of [Signal risks before risky steps](../README.md)

## [Watch the structure](README.md) ([`watch-the-structure`](SPECS.md#watch-the-structure))

**Approach:** Build a capped digest of the changes, recent runs, planned work and the findings of the records' own rules, make one best-tier call only when the digest is new, keep at most three items, leave out what was raised before and is not worse, and route each item through Judgment Calls.

**Application question:** How many troubles do you want raised at once?

**Out of scope:** Watching a run's steps for irreversible or person-owned acts (the Nervous System's consent gate does that), deciding when it runs (Proactivity does that), ordering what it raises (Prioritization does that), and editing records other than as a recorded, undoable change of structure nobody reviewed (ESOI Application does that).

- **Problems:**
  - **[Work is built on structure that needs attention](SPECS.md#hprob-structure-built-on-before-it-is-attended-to):** New work piles onto a structure that has an experiment past its reevaluation, a solution with several implementations and no metric, a duplicate, a missed reuse or a milestone past its date, and nobody looks at the structure itself until the cost shows.
- **Ideals:**
  - **[Structure attended to before more is built on it](SPECS.md#hideal-structure-is-attended-to-before-more-is-built-on-it):** Look at the structure proactively, with few tokens, and say where it needs attention before the next work is built on it; leave it alone when it is fine.
- **Used by:** [Turn a request into a response](../../../README.md)
- **Entry call:** `hubofhubs.run("watch-the-structure", ...)`
- **Selected implementation:** **[Best Tier Call](SPECS.md#watch-the-structurebest_tier_call):** One call on the best tier over the code-built digest, none when the digest is unchanged, the run is at its ceiling or the watch is off; a reply that is not the JSON asked for falls back to the code's findings. Items are routed through Judgment Calls.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-watch-the-structure):** Eighteen scripted cases (evaluation/structure_watch/build_cases.py) with a fixed model reply and no network: five planted problems (an experiment past its reevaluation with work piling on what it holds fixed, three implementations and no metric, a duplicate added by recent work, a milestone past its date that planned work depends on, an investigation past refresh that planned work relies on), three clean structures, no call for an unchanged digest, a repeat and a worse repeat, the caps on a large structure and an over-long reply, both routes of an item (applied and recorded for AI-made unreviewed structure; a proposal for a person's, a running experiment's or an irreversible one), a run at its ceiling and the setting off. One number: the share of cases whose last step shows exactly what is expected. Cannot see: Written by one author with a fixed reply, so it measures the plumbing, the rules and the routing and not whether a real best-tier reply is wise; the real call is a single later case.
  - **Formula:** [(measurement-harness, 0.25), (scripted-check, 0.25), (when-metrics-are-run, 0.25), (resource-metering, 0.25)]
  - **Measured by:**
    - **[measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[when-metrics-are-run](../../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)**
    - **[resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)**
- Implemented by: [`hubofhubs/intelligence/nervous_system/structure_watch/__init__.py`](__init__.py), [`hubofhubs/intelligence/nervous_system/structure_watch/digest.py`](digest.py), [`hubofhubs/intelligence/nervous_system/structure_watch/interface.py`](interface.py), [`hubofhubs/intelligence/nervous_system/structure_watch/session.py`](session.py), [`hubofhubs/intelligence/nervous_system/structure_watch/tests/test_structure_watch.py`](tests/test_structure_watch.py), [`hubofhubs/intelligence/nervous_system/structure_watch/watch.py`](watch.py), [`hubofhubs/intelligence/__init__.py`](../../__init__.py), [`hubofhubs/intelligence/critical_thinking/__init__.py`](../../critical_thinking/__init__.py) and 430 more

### Top implementations of Watch the structure

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Best Tier Call (`best_tier_call`) | score 1.00 (18 of 18 cases) | free | selected |
| 2 | Findings Only (`findings_only`) | score 0.81 (13 of 18 cases) | free |  |

How sure: not yet. The lead of `best_tier_call` over `findings_only` isn't enough to expect the same on other cases, and more would settle it.

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-watch-the-structure)**. Eighteen scripted cases (evaluation/structure_watch/build_cases.py) with a fixed model reply and no network: five planted problems (an experiment past its reevaluation with work piling on what it holds fixed, three implementations and no metric, a duplicate added by recent work, a milestone past its date that planned work depends on, an investigation past refresh that planned work relies on), three clean structures, no call for an unchanged digest, a repeat and a worse repeat, the caps on a large structure and an over-long reply, both routes of an item (applied and recorded for AI-made unreviewed structure; a proposal for a person's, a running experiment's or an irreversible one), a run at its ceiling and the setting off.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Best Tier Call](SPECS.md#watch-the-structurebest_tier_call)** | `watch-the-structure:best_tier_call` | One call on the best tier over the code-built digest, none when the digest is unchanged, the run is at its ceiling or the watch is off; a reply that is not the JSON asked for falls back to the code's findings. Items are routed through Judgment Calls. | [`watch.py`](watch.py) | selected | none |
| **[Findings Only](SPECS.md#watch-the-structurefindings_only)** | `watch-the-structure:findings_only` | Raises the findings the code computed from the records (at most three, most severe first) with no model call. | [`watch.py`](watch.py) |  | none |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-watch-the-structure):** Eighteen scripted cases (evaluation/structure_watch/build_cases.py) with a fixed model reply and no network: five planted problems (an experiment past its reevaluation with work piling on what it holds fixed, three implementations and no metric, a duplicate added by recent work, a milestone past its date that planned work depends on, an investigation past refresh that planned work relies on), three clean structures, no call for an unchanged digest, a repeat and a worse repeat, the caps on a large structure and an over-long reply, both routes of an item (applied and recorded for AI-made unreviewed structure; a proposal for a person's, a running experiment's or an irreversible one), a run at its ceiling and the setting off. One number: the share of cases whose last step shows exactly what is expected. Cannot see: Written by one author with a fixed reply, so it measures the plumbing, the rules and the routing and not whether a real best-tier reply is wise; the real call is a single later case. (leader `best_tier_call`, 18 of 18 cases)

## Problems

- **[Work is built on structure that needs attention](SPECS.md#hprob-structure-built-on-before-it-is-attended-to):** New work piles onto a structure that has an experiment past its reevaluation, a solution with several implementations and no metric, a duplicate, a missed reuse or a milestone past its date, and nobody looks at the structure itself until the cost shows.

## Ideals

- **[Structure attended to before more is built on it](SPECS.md#hideal-structure-is-attended-to-before-more-is-built-on-it):** Look at the structure proactively, with few tokens, and say where it needs attention before the next work is built on it; leave it alone when it is fine.

## Where to go next

- Up: [hubofhubs/intelligence/nervous_system](../README.md)
- Intent: [Intelligence](../../README.md)
- Repository: [top README](../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
