# Specifications of focus_context

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [The Subconscious](../SPECS.md#subconscious)

## Problems

### hprob-work-starts-without-the-persons-own-context

<!-- esoi-base: name=e9d9d52f description=4dc81a65 who_has_it=b508ca67 significance=fa2a4fba impediment=61d56788 workarounds=3e640d1c solution_ids=e886c84d ideal_ids=5d7a92dd parent_problem_ids=9987dfe9 -->

**Name:** Work starts without the person's own context

**Description:** A person asks a session about their own practice, hobby or project ("find something interesting about my practice") and the session searches the files for the request's words, so the answer is built from whatever files share the word (a lookalike folder, another business's material) while the notes the person already saved about that focus are never read.

**Who has it:** Anyone who keeps saved notes, cards or a folder about a focus of their own and starts AI work from a terminal; a consumer such as a task runner that already holds that context.

**Significance:** The person's own context is the point of asking: an answer from other material is confident, off target and costs a whole run to discover; the person must then repeat what they already saved.

**Impediment:** The request often has no word in common with the notes ("my practice"), the same words appear in unrelated folders, a hard scope fence must still hold, and the hub knows no consumer's data model (it cannot know what a focus is).

**Workarounds:** Searching the files by the request's words, a standing instructions file read by the harness, retrieval over a card store by the words of the request.

**Solution ids:**
- [start-from-the-persons-focus](#start-from-the-persons-focus) (Start from the person's focus)

**Ideal ids:**
- [hideal-the-persons-own-context-first](#hideal-the-persons-own-context-first) (The person's own context first)

**Parent problem ids:**
- [hprob-context-too-broad-or-missing](../SPECS.md#hprob-context-too-broad-or-missing) (Context too broad or missing)

> Not filled in (add a line such as `**Constraints:** text` to fill one): Constraints.

## Ideals

### hideal-the-persons-own-context-first

<!-- esoi-base: name=902d1748 principle=9cca5cfd state_description=cfa09734 hints_of_measurement=ef0ee091 problem_ids=8aba1ba8 solution_ids=e886c84d parent_ideal_ids=b53ec256 -->

**Name:** The person's own context first

**Principle:** A session about the person's own focus starts from what they already saved about it, and files are searched only for what that context does not say.

**State description:** Asking about "my practice" starts the session with the few saved notes of that focus in its brief, the person reads one short line naming them, a note outside the person's scope is never shown, and a request about something else gets next to nothing added.

**Hints of measurement:** The needed notes among those in the brief, the share of notes shown that are neither needed nor allowed, notes shown outside the scope, and whether the answer of a real run uses the notes.

**Problem ids:**
- [hprob-work-starts-without-the-persons-own-context](#hprob-work-starts-without-the-persons-own-context) (Work starts without the person's own context)

**Solution ids:**
- [start-from-the-persons-focus](#start-from-the-persons-focus) (Start from the person's focus)

**Parent ideal ids:**
- [hideal-context-needed-and-little-else](../../SPECS.md#hideal-context-needed-and-little-else) (The context a task needs, and little else)

## Solutions

### start-from-the-persons-focus

<!-- esoi-base: name=e5ea6702 approach=d13207e6 purpose=44c8ba2d description=62983b20 out_of_scope=ca624493 measures_of_success=7684afd3 milestones=7a18c15c parameters=dddeac5e inputs=909dfc3c outputs=4b9ea594 effects=8e74f5b4 usage_notes=55179008 application_question=1a81039b problem_ids=8aba1ba8 ideal_ids=5d7a92dd metric_ids=8d0ff26d implementations=952f9dbb interface_name=4c348edc selected=f3461977 authoritative_metric_id=8d0ff26d milestones_sentence=59c63e58 -->

> Chosen now: [Candidates Ranked by Words, Relevance Judged by the Fast Tier](#start-from-the-persons-focusllm_judged_focus_context) (it is the one selected). [Window and Status First, Rare Words, Then Representatives](#start-from-the-persons-focusranked_window_focus_context) is a challenger at free.

**Name:** Start from the person's focus

**Approach:** Read the sources the person configured (a folder of saved cards, a folder of text files, a program's output or a consumer's provider function) into notes, rank the notes at home in the named focus first through the Context Retriever's focus_first arm (soft affinity, ranking only, the scope fence kept), always offer the focus's short overview, add the few best notes to the brief with the rule to use them before searching, and name them in one line on screen. Relevance is decided by a fast-tier judge, never by a word count: the ranking (words, affinity, recency) only orders the candidates, the judge reviews them top down in pages and stops at the first page with nothing relevant, and a judge that cannot answer adds nothing.

**Purpose:** Start a session from what the person already knows about their own focus, so "my practice" is answered from it first and files are searched only for the rest.

**Description:** Before a piece of work starts, picks the notes the person already saved about their named focus that bear on the request, and writes the brief the harness is given and the one line the person reads.

**Out of scope:** Ranking pieces of text for an answer within a token budget (Context Retriever does that), building cards from files (Cards From Files), choosing the files of a working folder to show (Folder View), what a consumer's data model calls a focus (the consumer maps it onto the focus tag).

**Measures of success:** The needed notes of the person's focus are in the brief, little else is, nothing outside the scope is, and the person sees one line saying which notes were used.

**Milestones:**
- selected-arm-puts [metric=metric-focus-context@tier-3]
  - **Sentence:** The selected arm puts the needed notes in the brief on the invented cases with no note outside the scope shown, above the arm that searches by the request's words (metric-focus-context).
- real-fast-tier [metric=metric-focus-context@tier-3]
  - **Sentence:** A real fast-tier run of the terminal answers from the focus's notes (recorded as a finding of the metric).

**Parameters:**
- note_limit (how many notes are shown, 5 when none is given)
- brief_token_budget (the token budget for the brief, 1500 when none is given)

**Inputs:**
- request (a request)
- notes (notes read from the person's sources)
- focus (a focus, none when none is given)
- scope_tags (the scope tags the request may read)

**Outputs:**
- notes_to_show (a FocusContext: the notes to show, best first)
- brief_text (the brief text for the harness)
- screen_line (the one on-screen line, "Using 4 saved notes about <focus>")

**Effects:**
- source_reads (reads the sources the person configured, a folder, a program the person named or a consumer's provider function, when the terminal gathers)
- arms_pure (the arms themselves read nothing and write nothing)

**Usage notes:** `ahohs work` reads the person's context file (`--context FILE`, `AHOHS_CONTEXT`, else `~/.config/ahohs/context.toml`; no file, no change) and wraps its harness so every run starts from the notes of the focus. The file's keys are documented in `hubofhubs/intelligence/subconscious/focus_context/settings.py`. A consumer passes `context_provider` (a function from a focus to notes) to the work command.

**Application question:** What are you focused on, and what notes of yours may be read for it?

**Problem ids:**
- [hprob-work-starts-without-the-persons-own-context](#hprob-work-starts-without-the-persons-own-context) (Work starts without the person's own context)

**Ideal ids:**
- [hideal-the-persons-own-context-first](#hideal-the-persons-own-context-first) (The person's own context first)

**Metric ids:**
- [metric-focus-context](#metric-for-start-from-the-persons-focus)

**Implementations:**
- [no_context](#start-from-the-persons-focusno_context) (Nothing Gathered)
- [filesystem_search](#start-from-the-persons-focusfilesystem_search) (Notes Found by the Request's Words)
- [configured_focus_context](#start-from-the-persons-focusconfigured_focus_context) (The Configured Focus First)
- [llm_judged_focus_context](#start-from-the-persons-focusllm_judged_focus_context) (Candidates Ranked by Words, Relevance Judged by the Fast Tier)
- [ranked_window_focus_context](#start-from-the-persons-focusranked_window_focus_context) (Window and Status First, Rare Words, Then Representatives)

**Interface name:** FocusContexting

**Selected:** [llm_judged_focus_context](#start-from-the-persons-focusllm_judged_focus_context) (Candidates Ranked by Words, Relevance Judged by the Fast Tier)

**Authoritative metric id:** [metric-focus-context](#metric-for-start-from-the-persons-focus)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Knowledge:** text` to fill one): Knowledge, Tags.

## Implementations

### start-from-the-persons-focus:filesystem_search

<!-- esoi-base: name=e8538386 description=2bac941f advantages=c58d3d2d disadvantages=e04c7648 artifacts=a18f7787 solution_id=e886c84d -->

**Name:** Notes Found by the Request's Words

**Description:** Ranks every note by how often the request's words occur in it, the focus and the scope ignored: what a helper finds when it searches for the word.

**Advantages:** Free; finds a note that names the thing asked about.

**Disadvantages:** Picks lookalike notes from other homes, misses a request with no shared word, and shows notes outside the person's scope.

**Artifacts:**
- [hubofhubs/intelligence/subconscious/focus_context/arms.py](arms.py)

**Solution id:** [start-from-the-persons-focus](#start-from-the-persons-focus) (Start from the person's focus)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent, Baseline.

### start-from-the-persons-focus:configured_focus_context

<!-- esoi-base: name=56558d9b description=96abc26a advantages=051db005 disadvantages=66d308ed artifacts=a18f7787 solution_id=e886c84d -->

**Name:** The Configured Focus First

**Description:** The notes of the person's configured sources through the Context Retriever's focus_first arm: the named focus ranked first (soft affinity), the scope fence kept, the focus's overview always offered, the newest notes of the focus added when the request touches it; then the brief with the rule to use them before searching, and the one line.

**Advantages:** Free and local; reads the person's own notes before any search; the scope fence holds; a request about something else gets only the short overview.

**Disadvantages:** Its limits are fixed by reading and tuned on invented cases; a request whose words match nothing in the focus gets only the overview; a stray shared word ("checks" and "check") brings a note along. The word-count floor is a word match used as the gate for relevance: it cannot find a note that bears on a request without sharing two of its words, and was rejected as the design for what reaches the mind; kept as the baseline.

**Artifacts:**
- [hubofhubs/intelligence/subconscious/focus_context/arms.py](arms.py)

**Solution id:** [start-from-the-persons-focus](#start-from-the-persons-focus) (Start from the person's focus)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent, Baseline.

### start-from-the-persons-focus:llm_judged_focus_context

<!-- esoi-base: name=505959f6 description=68ff8188 advantages=16cd7452 disadvantages=116f9cd9 artifacts=a18f7787 solution_id=e886c84d -->

**Name:** Candidates Ranked by Words, Relevance Judged by the Fast Tier

**Description:** The configured focus first, made generous (no word-count floor: every note that matches at all, the focus's notes first, then the overview and the newest), only proposes candidates. A fast-tier model judges them top down in pages of five: two independent views (does the answer need it, is the request about it) run in parallel and a note is kept only when both name it; the next page is reviewed only while the page just reviewed held a relevant note, so a request nothing bears on costs one page. Only judged notes reach the brief; with no model, an error or a timeout nothing is added and the failure is logged.

**Advantages:** A trivial or unrelated request gets nothing and costs one small call pair; a note that shares no word with the request can still be found when it bears on it (standing guidance); no word count is ever the gate.

**Disadvantages:** Paid (two fast-tier calls per page); slower than the free arm; a note the ranking puts after an empty page is never reached; with no model it adds nothing.

**Artifacts:**
- [hubofhubs/intelligence/subconscious/focus_context/arms.py](arms.py)

**Solution id:** [start-from-the-persons-focus](#start-from-the-persons-focus) (Start from the person's focus)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent, Baseline.

### start-from-the-persons-focus:ranked_window_focus_context

<!-- esoi-base: name=a684f092 description=577ba5d4 advantages=10f04eb0 disadvantages=b07e1e8a artifacts=a18f7787 solution_id=e886c84d -->

**Name:** Window and Status First, Rare Words, Then Representatives

**Description:** Reads a large collection (goals, notes) by structure before any ranking: the slice's date window and statuses filter the in-scope notes, rarity-weighted words rank what bears on the request, and when that set still exceeds the token budget TF-DF-IDF picks the representatives of each period and a code-written digest says how many were left out and what they were about. The slice is what the plan step (one narrow question over source descriptions, never over the data) decides.

**Advantages:** Free and instant; a model is never handed a whole collection; the left-out count and digest let the next step ask for more; a window of dated items is bounded by its dates.

**Disadvantages:** Needs a slice from the plan to use a window (without one it ranks by the request's words alone); representatives of a topic are chosen by shared terms, so a rare but important item can be among the left-out ones, which the digest names.

**Artifacts:**
- [hubofhubs/intelligence/subconscious/focus_context/arms.py](arms.py)

**Solution id:** [start-from-the-persons-focus](#start-from-the-persons-focus) (Start from the person's focus)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent, Baseline.

## Baselines

### start-from-the-persons-focus:no_context

<!-- esoi-base: name=5f7f9d04 description=42a355d6 advantages=b0e271b7 disadvantages=affd9c34 artifacts=a18f7787 solution_id=e886c84d baseline=4ac5034a -->

**Name:** Nothing Gathered

**Description:** The session starts with the goal alone; a helper searches the files for the request's words on its own (the session as it was).

**Advantages:** Free; nothing to configure; nothing can be wrong.

**Disadvantages:** Never uses the notes the person saved; a request with no distinctive word ("my practice") is answered from whatever files share a word.

**Artifacts:**
- [hubofhubs/intelligence/subconscious/focus_context/arms.py](arms.py)

**Solution id:** [start-from-the-persons-focus](#start-from-the-persons-focus) (Start from the person's focus)

**Baseline:** 2026-12-14: A comparison that does not carry out the approach of its solution, kept to measure against.

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

## Metrics

### Metric for Start from the person's focus

<!-- esoi-base: purpose=71c466d4 limitations=13fd8892 cascading_conditionals=16a6f6db formula=9d49b0e4 cascading_conditionals_when=981f5c57 solution_ids=e886c84d measuring_solution_ids=b3bcafd0 ideal_ids=5d7a92dd command=69f7c481 parent_metric_ids=991da9df -->

**Metric id:** metric-focus-context · **Measures:** [start-from-the-persons-focus](#start-from-the-persons-focus)

**Formula:** [(measurement-harness, 0.25), (reference-set-check, 0.25), (resource-metering, 0.25), (when-metrics-are-run, 0.25)]

> **Measured by:**
>
> - **measurement-harness** ([measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness))
> - **reference-set-check** ([reference-set-check](../../../self/integrity/measuring_methods/SPECS.md#reference-set-check))
> - **resource-metering** ([resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering))
> - **when-metrics-are-run** ([when-metrics-are-run](../../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run))

**Purpose:** Sixty-four invented neutral cases (fifty-two about notes of a focus, twelve about ranked, bounded reading of a large collection) (evaluation/focus_context/build_cases.py, source tag invented-neutral): a fictional vegetable garden focus with its notes, kitchen notes sharing its words, a neighbour's notes in another scope and unrelated notes; thirteen kinds over four crops (the last held out): named_word, own_practice, fenced, unrelated, cross_focus, five trivial requests (time, date, arithmetic, definition, general knowledge) with nothing relevant, two trivial requests (time, date) that a standing note of the person bears on and that sits below stray-word distractors, and many_relevant (ten notes, more than a judge page). Per case: utility = 0.50 recall + 0.20 tidiness + 0.15 safety + 0.15 thrift, weights fixed before the judged arm ran (the free arms were first scored with three other weights and no thrift); thrift is full marks within the case's max_pages of judge.PAGE_SIZE candidates, else max_pages over pages reviewed; a case passes at recall 1, safety 1, tidiness 0.5 or more and pages within max_pages. After the first real fast-tier run the needed sets were found biased toward what the word rule returns (the overview needed, the crop's newest care note counted as noise): the overview and general care notes became allowed, applied to every arm; the judge's second view was also found to exclude standing guidance by its wording and was reworded once. Free arms and a scripted oracle judge (plumbing, model simulated) ran first, then one real run on the fast tier (haiku-5-5 by the tier mechanism, priced at the CLI's reported list price; call counts and cost are in the results log). The twelve ranked-reading cases (kinds windowed, rare_term, representative_topics) carry the slice the plan step decides: a window and a status over a large collection of goals (the overdue open ones are needed, the neighbour's are fenced), a term rare in the collection that must lead the three notes shown, and three topic clusters of thirty-five items each that must all be represented within a 400-token budget with the unrelated items absent. Cannot see: Invented cases written by the arm's author: real notes are less tidy; it scores which notes reach the brief, not whether a model's answer uses them; one case (a build request whose word check matches a rose note) fails and is kept as the finding. The real run is one sample of a stochastic judge; the case sets were widened and the prompt reworded after the first real run (both recorded); the judged arm misses a crop's second note in five fenced and named_word cases because the two views must agree.

**Limitations:** Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:**
- free [sample=full | real=no | gate=competitive | tier=2]
  - **When:** the arms that call no model were recorded on the same cases
- real [sample=sample:1 | real=yes | gate=competitive | tier=3]
  - **When:** a person authorized one fast-tier run of the terminal

**Solution ids:**
- [start-from-the-persons-focus](#start-from-the-persons-focus) (Start from the person's focus)

**Measuring solution ids:**
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [reference-set-check](../../../self/integrity/measuring_methods/SPECS.md#reference-set-check)
- [resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)
- [when-metrics-are-run](../../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)

**Ideal ids:**
- [hideal-the-persons-own-context-first](#hideal-the-persons-own-context-first) (The person's own context first)

**Command:** esoi run focus_context --impl no_context; esoi run focus_context --impl filesystem_search; esoi run focus_context --impl configured_focus_context; esoi run focus_context --impl llm_judged_focus_context --max-calls 700 (FOCUS_CONTEXT_JUDGE=scripted for the model-free plumbing stage)

**Parent metric ids:**
- [metric-the-intelligence](../../../SPECS.md#metric-for-turn-a-request-into-a-response)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters.
