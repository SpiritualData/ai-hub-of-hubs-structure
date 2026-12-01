# Context Retriever

**Purpose:** Pick, from a corpus of files, cards or memory, the pieces of text a task needs within a token budget.

Breadcrumb: [Top](../../../../esoi/README.md) > [How the AI processes information](../../README.md) > [Finding and preparing information for the Mind](../README.md) > Context Retriever

Part of [Finding and preparing information for the Mind](../README.md)

## Context Retriever (`context-retriever`)

- Out of scope: Formatting the picked text (the renderer where the picks are used does that) and offering what is not asked for (Intuition does that).
- Delegates to: intuition
- Entry call: `hubofhubs.run("context-retriever", ...)`
- Selected implementation: Silent BM25 with a cap of units per file (`bm25_body_silent_capped`)
- Metric: Balanced score of retrieval on file, topic, orientation, no-context, memory, public-repository and grouping requests, with the index size and the cost of reading sources
- Implemented by: [`hubofhubs/intelligence/__init__.py`](../../__init__.py), [`hubofhubs/intelligence/critical_thinking/__init__.py`](../../critical_thinking/__init__.py), [`hubofhubs/intelligence/critical_thinking/decision_check/__init__.py`](../../critical_thinking/decision_check/__init__.py), [`hubofhubs/intelligence/critical_thinking/decision_check/agreement.py`](../../critical_thinking/decision_check/agreement.py), [`hubofhubs/intelligence/critical_thinking/decision_check/checks.py`](../../critical_thinking/decision_check/checks.py), [`hubofhubs/intelligence/critical_thinking/decision_check/interface.py`](../../critical_thinking/decision_check/interface.py), [`hubofhubs/intelligence/critical_thinking/decision_check/mistakes.py`](../../critical_thinking/decision_check/mistakes.py), [`hubofhubs/intelligence/critical_thinking/decision_check/remainder.py`](../../critical_thinking/decision_check/remainder.py) and 287 more

### Top implementations of Context Retriever

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Fallback outline search with a per-unit floor (`bm25_capped_outline_floor`) | score 0.71 (231 of 395 cases) | free |  |
| 2 | Capped search that fills the room left with outlines (`bm25_capped_outline_fallback`) | score 0.70 (229 of 395 cases) | free |  |
| 3 | Capped search that outlines only files not yet shown (`bm25_capped_outline_newfile`) | score 0.70 (229 of 395 cases) | free |  |
| 10 | Silent BM25 with a cap of units per file (`bm25_body_silent_capped`) | score 0.70 (225 of 395 cases) | free | selected |

The one in use is chosen at the deciding stage of the cascade (see the leaderboard), which can differ from the latest run ranked here.

30 more compared; the full list is in the results log.

**How it is scored:** Balanced score of retrieval on file, topic, orientation, no-context, memory, public-repository and grouping requests, with the index size and the cost of reading sources. An arm is judged by one number: whether what a request needs is among the units shown within a fixed token budget, in the right order, without noise tokens (an outdated fact counts as noise), nothing is shown when nothing is needed, and the arm does not read the sources at request time, at an index size, price and time a consumer would pay.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| BM25 over chunk text | `context-retriever:bm25_body` | Okapi BM25 over each chunk's text alone: the plain keyword search every other arm is compared with. | [`hubofhubs/intelligence/subconscious/context_retriever/lexical.py`](lexical.py) |  |
| BM25F over path, title and body | `context-retriever:bm25_fielded` | BM25 over three fields of each chunk (the file path and a generated descriptor, the chunk's names and docstring, its text) weighted 2, 3 and 1. | [`hubofhubs/intelligence/subconscious/context_retriever/lexical.py`](lexical.py) |  |
| BM25F over whole files | `context-retriever:bm25_whole_files` | The same fielded index with a whole file as the unit, so a file costs all its tokens. | [`hubofhubs/intelligence/subconscious/context_retriever/lexical.py`](lexical.py) |  |
| Latent semantic index | `context-retriever:lsi` | TF-IDF over chunks projected to 128 dimensions by a truncated SVD, cosine in that space. | [`hubofhubs/intelligence/subconscious/context_retriever/dense.py`](dense.py) |  |
| Dense bge-small vectors | `context-retriever:dense_bge_small` | Cosine over local bge-small vectors of each chunk's first 900 characters, cached on disk by text. | [`hubofhubs/intelligence/subconscious/context_retriever/dense.py`](dense.py) |  |
| BM25F and dense by rank fusion | `context-retriever:hybrid_rrf` | The fielded keyword ranking and the dense ranking fused by reciprocal rank (k = 60). | [`hubofhubs/intelligence/subconscious/context_retriever/fusion.py`](fusion.py) |  |
| Local feature reranker | `context-retriever:feature_rerank` | The top 100 of the hybrid plus the neighbours of its best hits, reranked by a fixed linear mix of eleven features (fused rank, BM25, cosine, term cover, name and path matches, import and co-change neighbours, recency, length). | [`hubofhubs/intelligence/subconscious/context_retriever/fusion.py`](fusion.py) |  |
| Feature reranker without priors | `context-retriever:feature_rerank_no_priors` | The same reranker with the link, co-change and recency features off. | [`hubofhubs/intelligence/subconscious/context_retriever/fusion.py`](fusion.py) |  |
| Learned reranker | `context-retriever:learned_rerank` | Logistic regression over the same features, trained on the corpus's own history (past commit subjects as queries, the files they changed as relevant), split in time from the test cases. | [`hubofhubs/intelligence/subconscious/context_retriever/learned.py`](learned.py) |  |
| Hybrid that can say nothing | `context-retriever:abstaining_hybrid` | The plain hybrid returning an empty list when its confidence (best cosine and term cover) is under a floor set on validation requests. | [`hubofhubs/intelligence/subconscious/context_retriever/abstain.py`](abstain.py) |  |
| Learned reranker that can say nothing | `context-retriever:abstaining_learned` | The learned reranker behind the same confidence floor. | [`hubofhubs/intelligence/subconscious/context_retriever/abstain.py`](abstain.py) |  |
| Model reranker | `context-retriever:llm_rerank` | A model names the needed ones among the top 30 of the learned reranker (path and 240 characters each). Paid: one call per request; recorded and replayed through a cassette, not run in this repository. | [`hubofhubs/intelligence/subconscious/context_retriever/abstain.py`](abstain.py) |  |
| Hybrid that prefers newer items | `context-retriever:abstaining_recency` | The abstaining hybrid with a recency factor: an item loses up to a fifth of its score by its age relative to the request (half-life 180 days). Reads the item timestamps and the request time; items without them rank as before. | [`hubofhubs/intelligence/subconscious/context_retriever/aware.py`](aware.py) |  |
| Hybrid with soft affinity to the request's focus | `context-retriever:abstaining_affinity` | The abstaining hybrid with soft affinity (hubofhubs.intelligence.subconscious.context_retriever.context_cards.affinity_tags): an item at home in the request's focus times 1.3, an item from elsewhere times 0.8, never hidden. | [`hubofhubs/intelligence/subconscious/context_retriever/aware.py`](aware.py) |  |
| Hybrid with recency, affinity and supersession | `context-retriever:abstaining_aware` | Recency and soft affinity together, and of two near-identical items from different times the older one is halved (a fact updated since). | [`hubofhubs/intelligence/subconscious/context_retriever/aware.py`](aware.py) |  |
| Hybrid behind a hard focus fence | `context-retriever:abstaining_fenced` | The hard-fence comparison: items outside the request's focus are removed from the candidates, as a scope fence would. | [`hubofhubs/intelligence/subconscious/context_retriever/aware.py`](aware.py) |  |
| Scan of the live sources | `context-retriever:live_scan` | The diagnostic bound for source access: no index, every request reads every source and ranks whole files by how often the request's terms occur. | [`hubofhubs/intelligence/subconscious/context_retriever/aware.py`](aware.py) |  |
| Whole-item BM25F with the request's focus first | `context-retriever:focus_first` | BM25F over whole items with the request's focus ranked first (soft affinity, ranking only), the scope fence kept, an item flagged as the focus's overview always offered, and the newest items of the focus added when the request touches it; an item from another home appears only when it matches about as well as the best item. Measured through Focus Context. | [`hubofhubs/intelligence/subconscious/context_retriever/focus_first.py`](focus_first.py) |  |
| Body BM25 and dense by convex combination | `context-retriever:hybrid_convex` | The body keyword scores and the dense scores each scaled to 0..1, then mixed 0.7 and 0.3 (weight fixed before scoring). | [`hubofhubs/intelligence/subconscious/context_retriever/fusion.py`](fusion.py) |  |
| BM25 over chunk text that can say nothing | `context-retriever:bm25_body_silent` | The plain keyword search with a silence floor learned per corpus from its own past changes: a request whose best score a generic request would also reach gets an empty list. | [`hubofhubs/intelligence/subconscious/context_retriever/silent.py`](silent.py) |  |
| Silent BM25 with a cap of units per file | `context-retriever:bm25_body_silent_capped` | The silent keyword search showing at most a few units of one file, the cap learned per corpus on the same past changes as the floor, so the budget a long file would fill goes to the next files. | [`hubofhubs/intelligence/subconscious/context_retriever/capped.py`](capped.py) | selected |
| Capped silent BM25 over contextual units | `context-retriever:bm25_contextual_capped` | The capped silent keyword search with each unit indexed together with its file path and its own names and docstring, so a passage that never repeats where it sits can still be found by those words. | [`hubofhubs/intelligence/subconscious/context_retriever/contextual.py`](contextual.py) |  |
| Capped silent BM25 that stops at a share of the best score | `context-retriever:bm25_body_silent_trimmed` | The capped silent keyword search showing only units that score at least a learned share of the request's best score, the share learned per corpus on the same past changes as the floor and the cap, so tokens are cut only where the history shows the needed files are kept. | [`hubofhubs/intelligence/subconscious/context_retriever/trimmed.py`](trimmed.py) |  |
| Capped silent BM25 shown without blank and comment lines | `context-retriever:bm25_body_silent_compact` | The selected capped silent keyword search with the same ranking, floor and cap, whose shown units drop blank lines and, in Python, comment-only lines, so the same token budget carries more of what was found. | [`hubofhubs/intelligence/subconscious/context_retriever/compact.py`](compact.py) |  |
| Capped silent BM25 trimmed at a learned score share and shown compacted | `context-retriever:bm25_compact_trimmed` | The capped silent keyword search showing only units that reach a learned share of the best score, each shown without blank lines and, in Python, comment-only lines; the share is learned under that compacted display. | [`hubofhubs/intelligence/subconscious/context_retriever/compact_trimmed.py`](compact_trimmed.py) |  |
| Capped silent BM25 shown compacted and dedented | `context-retriever:bm25_compact_dedent` | The compact capped silent keyword search with the same ranking, floor and cap, whose shown units also drop the indentation all their lines share, so a method is shown from its own margin and the same token budget carries more of what was found. | [`hubofhubs/intelligence/subconscious/context_retriever/compact_dedent.py`](compact_dedent.py) |  |
| Capped silent BM25 trimmed at a learned score share and shown dedented | `context-retriever:bm25_dedent_trimmed` | The capped silent keyword search showing only units that reach a learned share of the best score, each shown without blank lines, Python comment-only lines and the indentation all its lines share; the share is learned under that display. | [`hubofhubs/intelligence/subconscious/context_retriever/dedent_trimmed.py`](dedent_trimmed.py) |  |
| Compact dedented capped silent BM25 with an outline tail | `context-retriever:bm25_outline_tail` | The compact dedented capped silent keyword search that shows its first four units in full and every later code unit only by its signature lines and the first line of its docstring. | [`hubofhubs/intelligence/subconscious/context_retriever/outline_tail.py`](outline_tail.py) |  |
| Capped silent BM25 with files ordered by summed evidence | `context-retriever:bm25_file_evidence` | The selected capped silent search with files ordered by the sum of their kept units' scores instead of their best unit, so a file the request touches in several places comes first. | [`hubofhubs/intelligence/subconscious/context_retriever/file_evidence.py`](file_evidence.py) |  |
| Capped silent BM25 that shows the unit covering most request words | `context-retriever:bm25_unit_coverage` | The selected capped silent search with the same floor, cap and file order, whose kept units of a file are the ones holding the most distinct request words, so the part of a file the whole request is about is shown rather than one strong name match. | [`hubofhubs/intelligence/subconscious/context_retriever/unit_coverage.py`](unit_coverage.py) |  |
| Capped silent BM25 with an outline tail on its own units | `context-retriever:bm25_capped_outline` | The selected capped silent search with the same units, ranking, floor and cap, whose units past the first four are shown only by their signature lines and the first line of their docstring. | [`hubofhubs/intelligence/subconscious/context_retriever/capped_outline.py`](capped_outline.py) |  |
| Capped outline search that keeps the rarest request word's units in full | `context-retriever:bm25_capped_outline_rare` | The capped outline search with the same units, ranking, floor, cap and outline tail, except that a tail unit holding the request's rarest word (highest inverse document frequency) is shown in full. | [`hubofhubs/intelligence/subconscious/context_retriever/capped_outline_rare.py`](capped_outline_rare.py) |  |
| Capped outline search that keeps each request word's first tail unit in full | `context-retriever:bm25_capped_outline_novel` | The capped outline search with the same units, ranking, floor, cap and outline tail, except that a tail unit holding a request word that no unit shown in full holds yet is shown in full. | [`hubofhubs/intelligence/subconscious/context_retriever/capped_outline_novel.py`](capped_outline_novel.py) |  |
| Capped search that fills the room left with outlines | `context-retriever:bm25_capped_outline_fallback` | The selected capped silent search with the same units, ranking, floor and cap, then the room the cap leaves filled with the outlines of the code units it passed over, in rank order. | [`hubofhubs/intelligence/subconscious/context_retriever/capped_outline_fallback.py`](capped_outline_fallback.py) |  |
| Capped search that outlines only files not yet shown | `context-retriever:bm25_capped_outline_newfile` | The selected capped silent search with the same units, ranking, floor and cap, then the room the cap leaves filled with the outline of the best passed-over code unit of each file nothing shown names yet, in rank order. | [`hubofhubs/intelligence/subconscious/context_retriever/capped_outline_newfile.py`](capped_outline_newfile.py) |  |
| Fallback outline search with a per-unit floor | `context-retriever:bm25_capped_outline_floor` | The fallback outline search (the selected cap's pick in full, then outlines in the room it leaves) walked only over units that score at least the silence floor the arm learned for the whole request. | [`hubofhubs/intelligence/subconscious/context_retriever/capped_outline_floor.py`](capped_outline_floor.py) |  |

## Metrics

- Balanced score of retrieval on file, topic, orientation, no-context, memory, public-repository and grouping requests, with the index size and the cost of reading sources (`metric-context-retriever`): leader `bm25_capped_outline_floor`, 231 of 395 cases

## Where to go next

- Up: [hubofhubs](../../../README.md)
- Intent: [Finding and preparing information for the Mind](../README.md)
- Repository: [top README](../../../../README.md)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
