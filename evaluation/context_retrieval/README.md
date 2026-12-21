# context_retrieval

Which retrieval arm shows a task the context it needs and little else? One component, one number: the arms of the `retrieve-context-within-a-token-budget` seat
(`hubofhubs/retrieval`) are compared on the same corpus, the same token budget and the same requests, and every arm competes (no arm is
excluded by a mark; the weakest ones are diagnostic bounds that show what a method adds).

- **Corpus (the main world)**: every `.py` file of the consumer runner and the hub at the pinned commits of `cards_from_files/datasets/qar_pin.json` (892 files,
  read with `git archive`, the same pin the card builders are measured on). Arms cut it into about 13,000 units at natural boundaries
  (a header, each top-level function or class, a long class by method); `bm25_whole_files` keeps whole files.
- **Case sources** (`mix.py`, never separate stages or leaderboards): `file` (63 file-finding tasks), `topic` (150 commit subjects that name
  no file or identifier, newer than every commit of the history an arm may learn from; the files a commit changed are the needed set),
  `orientation` (the file tasks asked for a neighbourhood: a file of the target's folder in the first three), `none` (32 scored requests in
  `datasets/no_context.json` that need nothing from the corpus), and three kinds added in November 2026 whose shares were committed before any
  arm was scored on them (commit `38d2117`): `memory`, `topic_open` and `grouping`. The shares are 63 : 126 : 32 : 32 : 47 : 63 : 32 (395 cases).
  - `memory` (47): questions about a user's timestamped, multi-session chat history, a sample of **LongMemEval** (Wu et al., ICLR 2025; MIT licence,
    so the sample is committed in `datasets/memory/` with `LICENSE-LongMemEval.txt`; `pin.json` names the upstream revision and the sha256 of the
    277 MB file it was drawn from and the sha256 of the sample). Ten knowledge-update, ten temporal-reasoning, nine multi-session, eleven single-session
    questions and seven whose answer was never said (abstention); each history is its evidence sessions plus ten other sessions. Every chat turn is
    an item. The evidence turns are needed; the rest of a needed session is helpful; in a knowledge-update question the evidence turns of the older
    session are the superseded fact and count as irrelevant, so an arm that prefers the newer fact gains and one that returns both pays noise; an
    abstention question needs nothing and is scored like `none`. `memory.py` builds the sample (`python3 evaluation/context_retrieval/memory.py FILE`).
  - `topic_open` (63) and `grouping` (32): the same kind of topic request over three public Python repositories (httpx, httpcore, starlette; BSD-3-Clause)
    read with `git archive` at the commits of `datasets/open_code/pin.json` into the cache folder, never vendored (the pin holds each licence file's
    sha256 and the sha256 of the sorted file list). The 95 newest topic commits of the three are the cases and every older commit is the history an arm
    may learn from (321 commits), so the split in time is global. The request's *focus* is the repository the commit belongs to in `topic_open`; in
    `grouping` it is the sibling repository (httpcore for httpx, httpx for httpcore and starlette), so the needed files are at home elsewhere than the
    focus: a hard fence over the focus cannot answer them and a soft preference can. `open_code.py` builds the cases.
- **Item metadata and the request** (all optional, `hubofhubs.intelligence.subconscious.context_retriever.units.ITEM_META`): an item may carry `kind` (message, note, file, commit,
  record_field), `author_role` (requester, other_person, assistant, system), `timestamp`, `affinity_tags` (its home groupings, `repo:httpx`) and
  `scope_tags`; a request may carry its `timestamp`, its focus (`affinity_tags`) and the `scope_tags` it may read. An arm that ignores them ranks
  exactly as before (a test checks it). They are filled from the benchmark's timestamps and roles for memory, and for code from the history (the date of
  the last commit of the history that changed a file, never a later one; its repository as home). `abstaining_recency`, `abstaining_affinity`,
  `abstaining_aware` and `abstaining_fenced` (the hard fence, for comparison) read them; all are free, and their constants were written before scoring.
- **Cost and risk of reading the sources** (`mix.SOURCE_*`, `mix.MAX_*`, fixed in commit `cfedeb1` before scoring): every arm owns a `SourceMeter`
  (`base.py`) that counts, per request, source calls, records and bytes read. An arm that answers from the index it built beforehand reads nothing and
  pays nothing; one that scans the sources per request pays per call (0.0005 USD, a tenth of the half-cent request budget), per record (0.00001) and per
  megabyte (0.0005), added to the case's cost, so the balanced weights do not change. `live_scan` (no index, every request reads every file) is the
  diagnostic bound that shows the charge. Risk is inside the one number: a request that makes more than `mix.MAX_SOURCE_CALLS` source calls, reads more than `mix.MAX_SCAN_SHARE` of a corpus or reads outside its scope gives up that case.
- **Bootstrapping is not an arm's job.** Building and refreshing the store from the sources belongs to the card-builder solution and its metric
  (`evaluation/cards_from_files`, which reports a build's source opens, files and megabytes, reads per item ingested, and for a free builder the reads of a
  refresh over the unchanged corpus against the full build, `refresh_share`). What stays with an arm is the index derived for that one method (its
  postings, vectors), charged here as the store-size term and the build seconds, which land on the first case of each world.
- **Graded labels**: a file is needed (the target, or a file the commit changed), helpful (it imports or is imported by a needed file) or
  irrelevant. On the cases that carry a commit (since 2026-11-30) a needed file counts toward recall only when a shown unit holds a line
  the commit added to it (`passages.py`); a file with no such line left in the corpus keeps its file label. Rescored on it (free): the selected cap 225 of 395
  (balanced 0.697, was 237 and 0.718), compact units 225, compact plus dedent 226, dedent plus trim 225, the outline tail 226 (was 268) at 4,232 shown
  tokens per passing case against the cap's 6,441, and the silent search 221. The table below holds the file-label numbers. A request is answered with units best first within 4,000 tokens.
- **Utility of a case** (`mix.UTILITY`, fixed before any arm was scored): 0.60 recall of the needed files among the units returned, 0.25 graded
  nDCG@10 (gain 2 needed, 1 helpful) and 0.15 times one minus the share of tokens shown that belong to irrelevant files. A request that needs no
  context scores one for returning nothing and loses the share of the budget it filled. An arm that returns nothing for a request that needs
  context scores zero.
- **Store size**: an index (postings, vectors) larger than the corpus gives up that share of every case: `(index bytes / corpus bytes / 8) ** 2`.
- **One number**: the library counts a case when it is right, so a case counts when its utility after the store penalty is above its fixed place
  in [0, 1) (a hash of its id); the expected count is the mean utility. The balanced score then weighs accuracy 0.70, cost 0.15 (budget half a
  cent a request) and time 0.15 (budget two seconds a request) by `[balance.context_retrieval]` in `esoi.toml`. The details give each kind's
  mean utility, recall, nDCG, noise, units, index size and the build seconds (charged to the first case).
- **Learning is split in time**: the learned reranker trains on `cochange_history.json` (480 commits older than every test case); the abstention
  floor is set by `calibrate.py` on the newest 100 of those commits and on `datasets/no_context_validation.json`, and no scored case is read there.
  A consumer trains the same arm on its private labels by passing them as `history`; nothing private is read here.
- **Before a silence floor arm is built**: `floor_ceiling.py` reads, free and with no model call, the most any floor on the best score could
  gain per world (needs-nothing requests silenced less answerable ones) beside what the arm's learned floor gains. A ceiling of 0 means no floor
  arm is worth building there.
- **Before a token arm is built**: `token_ledger.py` splits, free and with no model call, the shown tokens of passing cases by form (full unit or
  outline) and file label (needed, helpful, irrelevant) per kind. The irrelevant full share is the most a token cut can save with passes unchanged;
  a form with a small share is not a lever worth building.
- **Free and cached**: no arm calls a model, but the dense arms embed the units once with the local `bge-small` model (cached by text in the
  system temporary folder; a cold build of about 13,000 chunks is a few minutes, a cached run seconds). The model reranker `llm_rerank` is paid,
  needs `--cassette DIR` to record and replay, and has not been run.
- **Run** (the dense and learned arms need `numpy`, `scikit-learn` and `fastembed`; set `CARDS_FROM_FILES_CACHE` and `TMPDIR` to a writable folder; `OPEN_CODE_<NAME>_REPO` may point at checkouts of the three repositories, else they are cloned into the cache): `PYTHONPATH=.:evaluation:../evolvable-structure/implementations/python ESOI_OFFLINE=1 python3 -m esoi run context_retrieval --impl hybrid_rrf --keep-going`
  (add `--record` to log it).
- **Measured on the 395-case mix** (2026-11-04, free arms; mean utility per kind; the 253-case numbers before the three kinds are in the earlier
  rows of `esoi/results.csv`, and the four old kinds score the same as before):

  | arm | balanced | file | topic | orient. | none | topic_open | grouping | memory |
  |---|---|---|---|---|---|---|---|---|
  | bm25_body_silent_capped (30 Nov) | 0.718 | .72 | .49 | .58 | .81 | .41 | .51 | .71 |
  | bm25_body_silent_compact (30 Nov, not selected yet: 239 of 395, 5 cases gained and 3 lost, passage recall 0.428 against 0.417) | 0.722 | .71 | .49 | .57 | .81 | .44 | .52 | .71 |
  | bm25_compact_dedent (30 Nov, not selected: 240 of 395, 3 cases gained and 1 lost against compact, 1.3 percent fewer shown tokens per passing case) | 0.722 | .71 | .50 | .57 | .81 | .45 | .53 | .71 |
  | bm25_dedent_trimmed (30 Nov, not selected: 239 of 395; passage recall 0.433 as dedent with 2.3 percent fewer shown tokens on the 198 commit cases; 5,965 shown tokens per passing case) | 0.722 | .71 | .50 | .57 | .81 | .45 | .52 | .71 |
  | bm25_outline_tail (30 Nov, not selected: 268 of 395 and 38 percent fewer shown tokens on the commit cases, but passage recall 0.331 against 0.423, 9 cases gained and 46 lost: the file-level label credits a file named only by its signatures) | 0.773 | .76 | .64 | .57 | .90 | .55 | .60 | .71 |
  | bm25_body_silent_trimmed (30 Nov, not selected: same 237, 3.0 percent fewer tokens per passing case, one passage case lost) | 0.718 | .72 | .49 | .58 | .81 | .41 | .50 | |
  | bm25_body_silent (25 Nov) | 0.703 | .68 | .47 | .58 | .81 | .37 | .49 | .71 |
  | bm25_body | 0.658 | .69 | .47 | .58 | .04 | .37 | .49 | .71 |
  | bm25_fielded | 0.630 | .75 | .39 | .64 | .03 | .27 | .37 | .71 |
  | hybrid_rrf | 0.596 | .77 | .41 | .65 | .00 | .32 | .38 | .74 |
  | feature_rerank | 0.596 | .79 | .41 | .71 | .00 | .34 | .43 | .76 |
  | abstaining_hybrid (selected before) | 0.591 | .71 | .35 | .62 | .91 | .19 | .25 | .52 |
  | abstaining_affinity | 0.589 | .71 | .35 | .62 | .91 | .19 | .25 | .52 |
  | abstaining_recency | 0.588 | .71 | .35 | .62 | .91 | .18 | .24 | .52 |
  | abstaining_aware | 0.588 | .70 | .34 | .62 | .91 | .19 | .23 | .50 |
  | abstaining_fenced (hard fence) | 0.581 | .71 | .35 | .62 | .91 | .20 | 0.00 | .52 |
  | learned_rerank / abstaining_learned | 0.548 / 0.549 | | | | | | | |
  | dense_bge_small | 0.460 (build seconds on 47 memory worlds) | .71 | .38 | .71 | .00 | .31 | .37 | .75 |
  | live_scan (reads every source per request) | 0.196 (about $0.33 a request) | .17 | .12 | .10 | .27 | .13 | .14 | .63 |

  What it shows: the abstention floor was set on code requests and silences most temporal-reasoning memory questions (0.19 against 0.95 for the
  hybrid), so on the broader mix `abstaining_hybrid` is beaten by `bm25_body`, `bm25_fielded`, `hybrid_rrf` and `feature_rerank` (esoi leaderboard);
  the recency, affinity and supersession arms move knowledge-update memory (0.80 to 0.83 for `abstaining_aware`) and `topic_open` by a few hundredths but
  lose elsewhere, the hard fence scores 0 on `grouping` where the soft arms keep their score, and `live_scan` gives up cases on the source limits.
- **One number, no gates.** The stages of `metric-context-retriever` compare arms on the balanced score alone. Risk (source calls, full scans, reads outside the scope) is a limit inside each case's score, the kinds count by the weights of `mix.MIX`, and the pins are checked by the case loaders.
- **Limits**: one benchmark of chat memory (English, one style, sessions as turns) and four Python repositories with commit-subject wording; the mix is set by value and a sample of real requests should calibrate it; file
  labels stand for relevance, so the right passage inside a needed file is not told from the rest by the score; `passages.py` checks it apart on
  the cases that carry a commit (the lines the commit added are the passage; free, no model call). On 2026-11-30, over 198 cases and 612 judged
  files: `bm25_body_silent` shows the passage for 0.403 of needed files per case (233 files, 41 shown only as another slice),
  `bm25_body_silent_capped` 0.417 (241 files, 70 slice only; 19 cases gained, 10 lost); `bm25_body_silent_compact` 0.428 (246 files, 71 slice only; 8 cases gained, 3 lost against the cap). The cap adds real passages, and also more slices that
  miss them. Leaving the lead file uncapped (30 Nov trial, not kept) fell to 0.405 (233 files, 62 slice only; 4 cases gained, 12 lost against
  the cap): the passages the cap finds come from the breadth it buys, so the cap stays on every file. Contextual units (`bm25_contextual_capped`: each unit indexed with its file path and its own names and docstring, extractive) fell to 0.400 (235 files, 68 slice only; 10 cases gained, 14 lost) and 232 of 395 on the file labels, so it is measured and not selected. The cold embedding time is not in the seconds per request.
