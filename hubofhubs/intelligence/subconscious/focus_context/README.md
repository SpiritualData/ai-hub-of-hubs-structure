# Start from the person's focus

**Purpose:** Start a session from what the person already knows about their own focus, so "my practice" is answered from it first and files are searched only for the rest.

Breadcrumb: [Top](../../../../esoi/README.md) > [Intelligence](../../README.md) > [The Subconscious](../README.md) > Start from the person's focus

Part of [The Subconscious](../README.md)

## [Start from the person's focus](README.md) ([`start-from-the-persons-focus`](SPECS.md#start-from-the-persons-focus))

**Approach:** Read the sources the person configured (a folder of saved cards, a folder of text files, a program's output or a consumer's provider function) into notes, rank the notes at home in the named focus first through the Context Retriever's focus_first arm (soft affinity, ranking only, the scope fence kept), always offer the focus's short overview, add the few best notes to the brief with the rule to use them before searching, and name them in one line on screen. Relevance is decided by a fast-tier judge, never by a word count: the ranking (words, affinity, recency) only orders the candidates, the judge reviews them top down in pages and stops at the first page with nothing relevant, and a judge that cannot answer adds nothing.

**Application question:** What are you focused on, and what notes of yours may be read for it?

**Out of scope:** Ranking pieces of text for an answer within a token budget (Context Retriever does that), building cards from files (Cards From Files), choosing the files of a working folder to show (Folder View), what a consumer's data model calls a focus (the consumer maps it onto the focus tag).

- **Problems:**
  - **[Work starts without the person's own context](SPECS.md#hprob-work-starts-without-the-persons-own-context):** A person asks a session about their own practice, hobby or project ("find something interesting about my practice") and the session searches the files for the request's words, so the answer is built from whatever files share the word (a lookalike folder, another business's material) while the notes the person already saved about that focus are never read.
- **Ideals:**
  - **[The person's own context first](SPECS.md#hideal-the-persons-own-context-first):** A session about the person's own focus starts from what they already saved about it, and files are searched only for what that context does not say.
- **Used by:** [Prepare information for the Mind](../../SPECS.md#prepare-information-for-the-mind)
- **Entry call:** `hubofhubs.run("start-from-the-persons-focus", ...)`
- **Selected implementation:** **[Candidates Ranked by Words, Relevance Judged by the Fast Tier](SPECS.md#start-from-the-persons-focusllm_judged_focus_context):** The configured focus first, made generous (no word-count floor: every note that matches at all, the focus's notes first, then the overview and the newest), only proposes candidates. A fast-tier model judges them top down in pages of five: two independent views (does the answer need it, is the request about it) run in parallel and a note is kept only when both name it; the next page is reviewed only while the page just reviewed held a relevant note, so a request nothing bears on costs one page. Only judged notes reach the brief; with no model, an error or a timeout nothing is added and the failure is logged.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-start-from-the-persons-focus):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.25), (reference-set-check, 0.25), (resource-metering, 0.25), (when-metrics-are-run, 0.25)]
  - **Measured by:**
    - **[measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[reference-set-check](../../../self/integrity/measuring_methods/SPECS.md#reference-set-check)**
    - **[resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)**
    - **[when-metrics-are-run](../../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)**
- Implemented by: [`hubofhubs/intelligence/__init__.py`](../../__init__.py), [`hubofhubs/intelligence/critical_thinking/__init__.py`](../../critical_thinking/__init__.py), [`hubofhubs/intelligence/critical_thinking/approach_choice/__init__.py`](../../critical_thinking/approach_choice/__init__.py), [`hubofhubs/intelligence/critical_thinking/approach_choice/design_choice_scale.csv`](../../critical_thinking/approach_choice/design_choice_scale.csv), [`hubofhubs/intelligence/critical_thinking/approach_choice/forecast_choice.py`](../../critical_thinking/approach_choice/forecast_choice.py), [`hubofhubs/intelligence/critical_thinking/approach_choice/interface.py`](../../critical_thinking/approach_choice/interface.py), [`hubofhubs/intelligence/critical_thinking/approach_choice/tests/test_forecast_choice.py`](../../critical_thinking/approach_choice/tests/test_forecast_choice.py), [`hubofhubs/intelligence/critical_thinking/context_sufficiency/__init__.py`](../../critical_thinking/context_sufficiency/__init__.py) and 378 more

### Top implementations of Start from the person's focus

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Candidates Ranked by Words, Relevance Judged by the Fast Tier (`llm_judged_focus_context`) | 92% (48 of 52 cases) | $0.0009 | selected |
| 2 | Window and Status First, Rare Words, Then Representatives (`ranked_window_focus_context`) | 86% (55 of 64 cases) | free |  |
| 3 | The Configured Focus First (`configured_focus_context`) | 80% (51 of 64 cases) | free |  |

2 more compared; the full list is in the results log.

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-start-from-the-persons-focus)**. Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Nothing Gathered](SPECS.md#start-from-the-persons-focusno_context)** | `start-from-the-persons-focus:no_context` | The session starts with the goal alone; a helper searches the files for the request's words on its own (the session as it was). | [`arms.py`](arms.py) |  | none |
| **[Notes Found by the Request's Words](SPECS.md#start-from-the-persons-focusfilesystem_search)** | `start-from-the-persons-focus:filesystem_search` | Ranks every note by how often the request's words occur in it, the focus and the scope ignored: what a helper finds when it searches for the word. | [`arms.py`](arms.py) |  | none |
| **[The Configured Focus First](SPECS.md#start-from-the-persons-focusconfigured_focus_context)** | `start-from-the-persons-focus:configured_focus_context` | The notes of the person's configured sources through the Context Retriever's focus_first arm: the named focus ranked first (soft affinity), the scope fence kept, the focus's overview always offered, the newest notes of the focus added when the request touches it; then the brief with the rule to use them before searching, and the one line. | [`arms.py`](arms.py) |  | none |
| **[Candidates Ranked by Words, Relevance Judged by the Fast Tier](SPECS.md#start-from-the-persons-focusllm_judged_focus_context)** | `start-from-the-persons-focus:llm_judged_focus_context` | The configured focus first, made generous (no word-count floor: every note that matches at all, the focus's notes first, then the overview and the newest), only proposes candidates. A fast-tier model judges them top down in pages of five: two independent views (does the answer need it, is the request about it) run in parallel and a note is kept only when both name it; the next page is reviewed only while the page just reviewed held a relevant note, so a request nothing bears on costs one page. Only judged notes reach the brief; with no model, an error or a timeout nothing is added and the failure is logged. | [`arms.py`](arms.py) | selected | none |
| **[Window and Status First, Rare Words, Then Representatives](SPECS.md#start-from-the-persons-focusranked_window_focus_context)** | `start-from-the-persons-focus:ranked_window_focus_context` | Reads a large collection (goals, notes) by structure before any ranking: the slice's date window and statuses filter the in-scope notes, rarity-weighted words rank what bears on the request, and when that set still exceeds the token budget TF-DF-IDF picks the representatives of each period and a code-written digest says how many were left out and what they were about. The slice is what the plan step (one narrow question over source descriptions, never over the data) decides. | [`arms.py`](arms.py) |  | none |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-start-from-the-persons-focus):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use. (leader `llm_judged_focus_context`, 48 of 52 cases)

## Problems

- **[Work starts without the person's own context](SPECS.md#hprob-work-starts-without-the-persons-own-context):** A person asks a session about their own practice, hobby or project ("find something interesting about my practice") and the session searches the files for the request's words, so the answer is built from whatever files share the word (a lookalike folder, another business's material) while the notes the person already saved about that focus are never read.

## Ideals

- **[The person's own context first](SPECS.md#hideal-the-persons-own-context-first):** A session about the person's own focus starts from what they already saved about it, and files are searched only for what that context does not say.

## Where to go next

- Up: [hubofhubs](../../../README.md)
- Intent: [The Subconscious](../README.md)
- Repository: [top README](../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
