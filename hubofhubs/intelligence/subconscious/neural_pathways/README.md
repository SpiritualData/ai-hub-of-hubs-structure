# Offer steps that similar requests needed

**Purpose:** Make common context gathering and tool calls faster and more reliable by offering the steps requests like this one needed when they succeeded.

Breadcrumb: [Top](../../../../esoi/README.md) > [Intelligence](../../README.md) > [The Subconscious](../README.md) > Offer steps that similar requests needed

Part of [The Subconscious](../README.md)

## [Offer steps that similar requests needed](README.md) ([`offer-steps-that-similar-requests-needed`](SPECS.md#offer-steps-that-similar-requests-needed))

**Approach:** Learn from a log of earlier requests which steps repeatedly served an answer, find the earlier requests and declared reads nearest a new request in meaning, offer their steps, and say which may run ahead because they change nothing.

**Out of scope:** Running the steps (the consumer runs reads through its own read executor, and a mutating tool call is never run by this part, only offered), storing the log (the consumer passes it in), offering items such as cards (Intuition does that), answering a query with cards and file units (Context Retriever does that), declaring operations (Muscle Memory does that) and deciding whether to use a step (the Mind does that). Justification against each sibling: Intuition offers items for a request, this part offers steps to take; Context Retriever answers a query with cards and file units, this part says which reads and tool calls were usually made; Focus Context picks the notes of a named focus, this part has no focus; Local File Context makes the files of a working folder usable, this part reads no file; Relevant Solutions names the solutions a request concerns, this part names steps. Outside the Subconscious, Learning is the hub's own research upkeep, and Muscle Memory declares operations where this part learns them.

- **Problems:**
  - **[Common steps are rediscovered for each request](SPECS.md#hprob-common-steps-rediscovered-each-request):** A request the system has served many times, such as what is on tomorrow's schedule, makes the Mind plan the same context reads and tool calls again before anything is gathered, though earlier similar requests already showed which steps served the answer.
- **Ideals:**
  - **[Common steps are laid down by use](SPECS.md#hideal-common-steps-are-laid-down-by-use):** The steps that repeatedly served an answer become the quick way for similar requests, and a step that failed, was tried once or is no longer used does not.
- **Used by:** [Select knowledge for a slot](../../../world/model_plumbing/solution_prompts/README.md), [Prepare information for the Mind](../../SPECS.md#prepare-information-for-the-mind)
- **Entry call:** `hubofhubs.run("offer-steps-that-similar-requests-needed", {'request': 'what is on my schedule tomorrow?'})`
- **Selected implementation:** **[Paths Matched by Meaning](SPECS.md#offer-steps-that-similar-requests-neededmatched_paths):** Earlier requests that met their goal are labeled examples whose labels are the steps they took, and a system's declared reads are labeled by their own example requests; a search by meaning the system supplies finds the nearest of both, and the strengthening, fading, minimum support and scope rules then decide what is offered.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-offer-steps-that-similar-requests-needed):** Twenty-eight invented neutral cases (evaluation/neural_pathways/build_cases.py, source tag invented-neutral) built from a synthetic history of a made-up calendar-and-tasks app and a made-up notes app, four domains of seven kinds: repeated, single (one exploration is not replayed), fading, failed (a failed run's steps are not offered), dissimilar (nothing leaks), scope (another project's steps are not offered) and strengthened (a step taken by more requests is offered with a rival). Per case the F1 of the offered steps (kind, name and canonical arguments) against the steps the held-out request needed, equal weight on precision and recall, fixed before any arm was scored; a case that needs nothing scores 1 for offering nothing. A case passes at F1 0.8. One number: the share of cases passed; details carry mean precision, mean recall and the share per kind. Cannot see: Invented history: a consumer's real log and wording would test the half-life, the floor and the minimum support; the number is accuracy only and the balance in esoi.toml records that both arms are free and local. Seconds saved depend on the system the reads run in, so they are compared on one system at a time.
  - **Formula:** [(measurement-harness, 0.25), (reference-set-check, 0.25), (when-metrics-are-run, 0.25), (resource-metering, 0.25)]
  - **Measured by:**
    - **[measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[reference-set-check](../../../self/integrity/measuring_methods/SPECS.md#reference-set-check)**
    - **[when-metrics-are-run](../../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)**
    - **[resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)**
- Implemented by: [`hubofhubs/intelligence/subconscious/neural_pathways/__init__.py`](__init__.py), [`hubofhubs/intelligence/subconscious/neural_pathways/file_pathway_log.py`](file_pathway_log.py), [`hubofhubs/intelligence/subconscious/neural_pathways/interface.py`](interface.py), [`hubofhubs/intelligence/subconscious/neural_pathways/matched_paths.py`](matched_paths.py), [`hubofhubs/intelligence/subconscious/neural_pathways/no_pathway.py`](no_pathway.py), [`hubofhubs/intelligence/subconscious/neural_pathways/strengthened_paths.py`](strengthened_paths.py), [`hubofhubs/intelligence/subconscious/neural_pathways/tests/test_file_pathway_log.py`](tests/test_file_pathway_log.py), [`hubofhubs/intelligence/subconscious/neural_pathways/tests/test_matched_paths.py`](tests/test_matched_paths.py) and 430 more

### Top implementations of Offer steps that similar requests needed

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Paths Matched by Meaning (`matched_paths`) | 90% (43 of 48 cases) | 2.2 calls | selected |
| 2 | Strengthened Paths (`strengthened_paths`) | score 0.87 (39 of 48 cases) | free |  |
| 3 | No Pathway (`no_pathway`) | score 0.59 (20 of 48 cases) | free |  |

How sure: not yet. The lead of `matched_paths` over `strengthened_paths` isn't enough to expect the same on other cases, and more would settle it.

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-offer-steps-that-similar-requests-needed)**. Twenty-eight invented neutral cases (evaluation/neural_pathways/build_cases.py, source tag invented-neutral) built from a synthetic history of a made-up calendar-and-tasks app and a made-up notes app, four domains of seven kinds: repeated, single (one exploration is not replayed), fading, failed (a failed run's steps are not offered), dissimilar (nothing leaks), scope (another project's steps are not offered) and strengthened (a step taken by more requests is offered with a rival).
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[No Pathway](SPECS.md#offer-steps-that-similar-requests-neededno_pathway)** | `offer-steps-that-similar-requests-needed:no_pathway` | Offers no step for any request: the Mind plans every request from nothing, the baseline the learning arm has to beat. | [`no_pathway.py`](no_pathway.py) |  | none |
| **[Strengthened Paths](SPECS.md#offer-steps-that-similar-requests-neededstrengthened_paths)** | `offer-steps-that-similar-requests-needed:strengthened_paths` | A step similar earlier requests took gains similarity times a 14-day half-life fade when the request met its goal and loses half of that when it did not; identical steps merge, steps below a floor are pruned, and a step is offered only when at least two distinct similar requests that met their goal took it. A log entry whose scope tags share none with the turn's is ignored. | [`strengthened_paths.py`](strengthened_paths.py) |  | none |
| **[Paths Matched by Meaning](SPECS.md#offer-steps-that-similar-requests-neededmatched_paths)** | `offer-steps-that-similar-requests-needed:matched_paths` | Earlier requests that met their goal are labeled examples whose labels are the steps they took, and a system's declared reads are labeled by their own example requests; a search by meaning the system supplies finds the nearest of both, and the strengthening, fading, minimum support and scope rules then decide what is offered. | [`matched_paths.py`](matched_paths.py) | selected | none |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-offer-steps-that-similar-requests-needed):** Twenty-eight invented neutral cases (evaluation/neural_pathways/build_cases.py, source tag invented-neutral) built from a synthetic history of a made-up calendar-and-tasks app and a made-up notes app, four domains of seven kinds: repeated, single (one exploration is not replayed), fading, failed (a failed run's steps are not offered), dissimilar (nothing leaks), scope (another project's steps are not offered) and strengthened (a step taken by more requests is offered with a rival). Per case the F1 of the offered steps (kind, name and canonical arguments) against the steps the held-out request needed, equal weight on precision and recall, fixed before any arm was scored; a case that needs nothing scores 1 for offering nothing. A case passes at F1 0.8. One number: the share of cases passed; details carry mean precision, mean recall and the share per kind. Cannot see: Invented history: a consumer's real log and wording would test the half-life, the floor and the minimum support; the number is accuracy only and the balance in esoi.toml records that both arms are free and local. Seconds saved depend on the system the reads run in, so they are compared on one system at a time. (leader `matched_paths`, 43 of 48 cases)

## Problems

- **[Common steps are rediscovered for each request](SPECS.md#hprob-common-steps-rediscovered-each-request):** A request the system has served many times, such as what is on tomorrow's schedule, makes the Mind plan the same context reads and tool calls again before anything is gathered, though earlier similar requests already showed which steps served the answer.

## Ideals

- **[Common steps are laid down by use](SPECS.md#hideal-common-steps-are-laid-down-by-use):** The steps that repeatedly served an answer become the quick way for similar requests, and a step that failed, was tried once or is no longer used does not.

## Where to go next

- Up: [hubofhubs](../../../README.md)
- Intent: [The Subconscious](../README.md)
- Repository: [top README](../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
