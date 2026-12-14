# Focus Context

**Purpose:** Start a session from what the person already knows about their own focus, so "my practice" is answered from it first and files are searched only for the rest.

Breadcrumb: [Top](../../../../esoi/README.md) > [How the AI processes information](../../README.md) > [Finding and preparing information for the Mind](../README.md) > Focus Context

Part of [Finding and preparing information for the Mind](../README.md)

## Focus Context (`focus-context`)

- Out of scope: Ranking pieces of text for an answer within a token budget (Context Retriever does that), building cards from files (Cards From Files), choosing the files of a working folder to show (Folder View), what a consumer's data model calls a focus (the consumer maps it onto the focus tag).
- Delegates to: context-retriever
- Entry call: `hubofhubs.run("focus-context", ...)`
- Selected implementation: Candidates ranked by words, relevance judged by the fast tier (`llm_judged_focus_context`)
- Metric: The person's own notes reach the brief, little else, nothing outside the scope
- Implemented by: [`hubofhubs/intelligence/__init__.py`](../../__init__.py), [`hubofhubs/intelligence/critical_thinking/__init__.py`](../../critical_thinking/__init__.py), [`hubofhubs/intelligence/critical_thinking/decision_check/__init__.py`](../../critical_thinking/decision_check/__init__.py), [`hubofhubs/intelligence/critical_thinking/decision_check/agreement.py`](../../critical_thinking/decision_check/agreement.py), [`hubofhubs/intelligence/critical_thinking/decision_check/checks.py`](../../critical_thinking/decision_check/checks.py), [`hubofhubs/intelligence/critical_thinking/decision_check/interface.py`](../../critical_thinking/decision_check/interface.py), [`hubofhubs/intelligence/critical_thinking/decision_check/mistakes.py`](../../critical_thinking/decision_check/mistakes.py), [`hubofhubs/intelligence/critical_thinking/decision_check/remainder.py`](../../critical_thinking/decision_check/remainder.py) and 320 more

### Top implementations of Focus Context

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Candidates ranked by words, relevance judged by the fast tier (`llm_judged_focus_context`) | 92% (48 of 52 cases) | $0.0009 | selected |
| 2 | Window and status first, rare words, then representatives (`ranked_window_focus_context`) | 86% (55 of 64 cases) | free |  |
| 3 | The configured focus first (`configured_focus_context`) | 80% (51 of 64 cases) | free |  |

2 more compared; the full list is in the results log.

**How it is scored:** The person's own notes reach the brief, little else, nothing outside the scope. The notes a request needs from the person's saved notes about their focus are in the brief, with few others, and no note outside the person's scope is shown; a request about something else gets next to nothing.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Nothing gathered | `focus-context:no_context` | The session starts with the goal alone; a helper searches the files for the request's words on its own (the session as it was). | [`arms.py`](arms.py) |  |
| Notes found by the request's words | `focus-context:filesystem_search` | Ranks every note by how often the request's words occur in it, the focus and the scope ignored: what a helper finds when it searches for the word. | [`arms.py`](arms.py) |  |
| The configured focus first | `focus-context:configured_focus_context` | The notes of the person's configured sources through the Context Retriever's focus_first arm: the named focus ranked first (soft affinity), the scope fence kept, the focus's overview always offered, the newest notes of the focus added when the request touches it; then the brief with the rule to use them before searching, and the one line. | [`arms.py`](arms.py) |  |
| Candidates ranked by words, relevance judged by the fast tier | `focus-context:llm_judged_focus_context` | The configured focus first, made generous (no word-count floor: every note that matches at all, the focus's notes first, then the overview and the newest), only proposes candidates. A fast-tier model judges them top down in pages of five: two independent views (does the answer need it, is the request about it) run in parallel and a note is kept only when both name it; the next page is reviewed only while the page just reviewed held a relevant note, so a request nothing bears on costs one page. Only judged notes reach the brief; with no model, an error or a timeout nothing is added and the failure is logged. | [`arms.py`](arms.py) | selected |
| Window and status first, rare words, then representatives | `focus-context:ranked_window_focus_context` | Reads a large collection (goals, notes) by structure before any ranking: the slice's date window and statuses filter the in-scope notes, rarity-weighted words rank what bears on the request, and when that set still exceeds the token budget TF-DF-IDF picks the representatives of each period and a code-written digest says how many were left out and what they were about. The slice is what the plan step (one narrow question over source descriptions, never over the data) decides. | [`arms.py`](arms.py) |  |

## Metrics

- The person's own notes reach the brief, little else, nothing outside the scope (`metric-focus-context`): The notes a request needs from the person's saved notes about their focus are in the brief, with few others, and no note outside the person's scope is shown; a request about something else gets next to nothing. What the judge is shown is scored too: a request is justified a number of pages of candidates (one for a request nothing bears on, two for one standing note, three for the focus, four for ten relevant notes), reviewing more costs score and a standing note the review stops short of is missed recall. (leader `llm_judged_focus_context`, 48 of 52 cases)

## Problems

- Work starts without the person's own context (`hprob-work-starts-without-the-persons-own-context`): A person asks a session about their own practice, hobby or project ("find something interesting about my practice") and the session searches the files for the request's words, so the answer is built from whatever files share the word (a lookalike folder, another business's material) while the notes the person already saved about that focus are never read.

## Ideals

- The person's own context first (`hideal-the-persons-own-context-first`): A session about the person's own focus starts from what they already saved about it, and files are searched only for what that context does not say.

## Where to go next

- Up: [hubofhubs](../../../README.md)
- Intent: [Finding and preparing information for the Mind](../README.md)
- Repository: [top README](../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
