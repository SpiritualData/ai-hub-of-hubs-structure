# Specifications of context_retriever

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Finding and preparing information for the Mind](../SPECS.md#subconscious)

## Solutions

### context-retriever

<!-- esoi-base: name=f1396ceb description=fd5afaf0 purpose=ebb597ab approach=28705f68 out_of_scope=227dc1fa measures_of_success=7f09c9d8 milestones=dfda7746 knowledge=2299d394 parameters=b8e220c3 inputs=f2531077 outputs=aa304675 effects=d3049433 usage_notes=0bee7a02 application_question=16cc6058 problem_ids=9987dfe9 ideal_ids=b53ec256 metric_ids=700b532d implementations=b419afd7 interface_name=1dc0f16a selected=09b8bea3 authoritative_metric_id=700b532d delegates_to=207dcab2 milestones_sentence=3606f4f3 -->

> Chosen now: [Silent BM25 with a cap of units per file](#context-retrieverbm25_body_silent_capped) (it is the one selected). [Rare named file floor search with a mean units per file cap where no cap can...](#context-retrieverbm25_capped_outline_floorpathrare_memcap) is a challenger at model.

**Name**: Context Retriever

**Description**: Cuts a corpus (files, the text of cards, or the turns of a conversation) into units at natural boundaries and returns, for a request, the units that answer it best first within a token budget, or nothing when the request needs no context. One retrieval for cards, file chunks and memory, measured on one balanced number.

**Purpose**: Pick, from a corpus of files, cards or memory, the pieces of text a task needs within a token budget.

**Approach**: Cut the corpus Internal Context returns into units, rank the units for the request and return the best within a token budget, or nothing when the request needs no context; every arm answers the same call and is scored on one balanced number.

**Out of scope**: Formatting the picked text (the renderer where the picks are used does that) and offering what is not asked for (Intuition does that).

**Measures of success**: The balanced score of metric-context-retriever, which counts the recall of needed files within the budget, graded nDCG, the noise tokens shown, the size of the index, cost and time.

**Milestones**:
- lexical-latent-dense [metric=metric-context-retriever@tier-3]
  - **Sentence**: Lexical, latent, dense, fused, reranked, learned and abstaining arms recorded on one number over file, topic, orientation and no-context requests; a model reranker prepared for a recorded cassette.

**Knowledge**:
- Retrieval papers favour hybrid first stages and rerankers. *(best guess; the solution's knowledge field of context-retriever, migrated 2026-11-08)* <!-- k-context-retriever-1 -->
- code retrieval gains from structure (names, imports, co-change). *(best guess; the solution's knowledge field of context-retriever, migrated 2026-11-08)* <!-- k-context-retriever-2 -->
- a consumer's own labelled history is the best training data and stays with the consumer. *(best guess; the solution's knowledge field of context-retriever, migrated 2026-11-08)* <!-- k-context-retriever-3 -->

**Parameters**: The budget in tokens (4000 when none is given); each arm's own settings are constructor arguments.

**Inputs**: A request in words, the corpus to retrieve from (a mapping of path to text) the first time, and optionally a history of past changes.

**Outputs**: Hits: unit id, file, first line, score, tokens and text, best first; an empty list means no context is needed.

**Effects**: Reads the corpus it is given and keeps an index and a vector cache in the folder it is given; no network, and no model unless the arm is a model reranker.

**Usage notes**: `hubofhubs.run("context-retriever", {"query": "where is the retry delay computed?", "files": {"net.py": "def retry_delay(attempt): ..."}})` returns the hits.

**Application question**: What are you trying to find, where should it look, and how much text can be read?

**Problem ids**:
- [hprob-context-too-broad-or-missing](../SPECS.md#hprob-context-too-broad-or-missing) (Context too broad or missing)

**Ideal ids**:
- [hideal-context-needed-and-little-else](../../SPECS.md#hideal-context-needed-and-little-else) (The context a task needs, and little else)

**Metric ids**:
- [metric-context-retriever](#metric-context-retriever)

**Implementations**:
- [bm25_body](#context-retrieverbm25_body) (BM25 over chunk text)
- [bm25_fielded](#context-retrieverbm25_fielded) (BM25F over path, title and body)
- [bm25_whole_files](#context-retrieverbm25_whole_files) (BM25F over whole files)
- [lsi](#context-retrieverlsi) (Latent semantic index)
- [dense_bge_small](#context-retrieverdense_bge_small) (Dense bge-small vectors)
- [hybrid_rrf](#context-retrieverhybrid_rrf) (BM25F and dense by rank fusion)
- [feature_rerank](#context-retrieverfeature_rerank) (Local feature reranker)
- [feature_rerank_no_priors](#context-retrieverfeature_rerank_no_priors) (Feature reranker without priors)
- [learned_rerank](#context-retrieverlearned_rerank) (Learned reranker)
- [abstaining_hybrid](#context-retrieverabstaining_hybrid) (Hybrid that can say nothing)
- [abstaining_learned](#context-retrieverabstaining_learned) (Learned reranker that can say nothing)
- [llm_rerank](#context-retrieverllm_rerank) (Model reranker)
- [abstaining_recency](#context-retrieverabstaining_recency) (Hybrid that prefers newer items)
- [abstaining_affinity](#context-retrieverabstaining_affinity) (Hybrid with soft affinity to the request's focus)
- [abstaining_aware](#context-retrieverabstaining_aware) (Hybrid with recency, affinity and supersession)
- [abstaining_fenced](#context-retrieverabstaining_fenced) (Hybrid behind a hard focus fence)
- [live_scan](#context-retrieverlive_scan) (Scan of the live sources)
- [focus_first](#context-retrieverfocus_first) (Whole-item BM25F with the request's focus first)
- [hybrid_convex](#context-retrieverhybrid_convex) (Body BM25 and dense by convex combination)
- [bm25_body_silent](#context-retrieverbm25_body_silent) (BM25 over chunk text that can say nothing)
- [bm25_body_silent_capped](#context-retrieverbm25_body_silent_capped) (Silent BM25 with a cap of units per file)
- [bm25_contextual_capped](#context-retrieverbm25_contextual_capped) (Capped silent BM25 over contextual units)
- [bm25_body_silent_trimmed](#context-retrieverbm25_body_silent_trimmed) (Capped silent BM25 that stops at a share of the best score)
- [bm25_body_silent_compact](#context-retrieverbm25_body_silent_compact) (Capped silent BM25 shown without blank and comment lines)
- [bm25_compact_trimmed](#context-retrieverbm25_compact_trimmed) (Capped silent BM25 trimmed at a learned score share and shown compacted)
- [bm25_compact_dedent](#context-retrieverbm25_compact_dedent) (Capped silent BM25 shown compacted and dedented)
- [bm25_dedent_trimmed](#context-retrieverbm25_dedent_trimmed) (Capped silent BM25 trimmed at a learned score share and shown dedented)
- [bm25_outline_tail](#context-retrieverbm25_outline_tail) (Compact dedented capped silent BM25 with an outline tail)
- [bm25_file_evidence](#context-retrieverbm25_file_evidence) (Capped silent BM25 with files ordered by summed evidence)
- [bm25_unit_coverage](#context-retrieverbm25_unit_coverage) (Capped silent BM25 that shows the unit covering most request words)
- [bm25_capped_outline](#context-retrieverbm25_capped_outline) (Capped silent BM25 with an outline tail on its own units)
- [bm25_capped_outline_rare](#context-retrieverbm25_capped_outline_rare) (Capped outline search that keeps the rarest request word's units in full)
- [bm25_capped_outline_novel](#context-retrieverbm25_capped_outline_novel) (Capped outline search that keeps each request word's first tail unit in full)
- [bm25_capped_outline_fallback](#context-retrieverbm25_capped_outline_fallback) (Capped search that fills the room left with outlines)
- [bm25_capped_outline_floor](#context-retrieverbm25_capped_outline_floor) (Fallback outline search with a per-unit floor)
- [bm25_capped_outline_floorfile](#context-retrieverbm25_capped_outline_floorfile) (Fallback outline search with a per-file floor)
- [bm25_capped_outline_floorgeneric](#context-retrieverbm25_capped_outline_floorgeneric) (Floor outline search that stays silent in a corpus with no history)
- [bm25_capped_outline_floorself](#context-retrieverbm25_capped_outline_floorself) (Floor outline search that learns a silence floor from the corpus's own files)
- [bm25_capped_outline_floorturn](#context-retrieverbm25_capped_outline_floorturn) (Floor outline search that learns a silence floor from each file asking for th...)
- [bm25_capped_outline_floorkind](#context-retrieverbm25_capped_outline_floorkind) (Fallback outline search with a floor per file kind)
- [bm25_capped_outline_floorpath](#context-retrieverbm25_capped_outline_floorpath) (Fallback outline search with a floor and named files)
- [bm25_capped_outline_floorpathrare](#context-retrieverbm25_capped_outline_floorpathrare) (Fallback outline search with a floor and rare named files)
- [bm25_capped_outline_floorpathrare_compact](#context-retrieverbm25_capped_outline_floorpathrare_compact) (Rare named file floor search shown without blank and comment lines)
- [bm25_capped_outline_floorpathrare_stop](#context-retrieverbm25_capped_outline_floorpathrare_stop) (Rare named file floor search whose outline fill stops once the request words...)
- [bm25_capped_outline_floorpathrare_gap](#context-retrieverbm25_capped_outline_floorpathrare_gap) (Rare named file floor search that stops at the largest score drop where no fl...)
- [bm25_capped_outline_floorpathrare_filegap](#context-retrieverbm25_capped_outline_floorpathrare_filegap) (Rare named file floor search that keeps the files above the largest drop betw...)
- [bm25_capped_outline_floorpathrare_memcap](#context-retrieverbm25_capped_outline_floorpathrare_memcap) (Rare named file floor search with a mean units per file cap where no cap can...)
- [bm25_capped_outline_floorpathrare_focus](#context-retrieverbm25_capped_outline_floorpathrare_focus) (Outline search with full units only near the leading file)
- [bm25_capped_outline_newfile](#context-retrieverbm25_capped_outline_newfile) (Capped search that outlines only files not yet shown)

**Interface name**: ContextRetrieval

**Selected**: [bm25_body_silent_capped](#context-retrieverbm25_body_silent_capped) (Silent BM25 with a cap of units per file)

**Authoritative metric id**: [metric-context-retriever](#metric-context-retriever)

**Delegates to**:
- [intuition](../intuition/SPECS.md#intuition) (Intuition)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Tags**: text` to fill one): Tags, Change driver.

## Implementations

### context-retriever:bm25_body

<!-- esoi-base: solution_id=6362c6e4 name=80f08125 description=c9befc81 advantages=cf1fb2b9 disadvantages=98a9af2c artifacts=194d068c -->

**Solution id**: [context-retriever](#context-retriever) (Context Retriever)

**Name**: BM25 over chunk text

**Description**: Okapi BM25 over each chunk's text alone: the plain keyword search every other arm is compared with.

**Advantages**: Free, local, exact names and rare words.

**Disadvantages**: No titles, paths or meaning; one word in a long chunk counts like any other.

**Artifacts**:
- [hubofhubs/intelligence/subconscious/context_retriever/lexical.py](lexical.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### context-retriever:bm25_fielded

<!-- esoi-base: solution_id=6362c6e4 name=dc301ca0 description=aaf2d6bc advantages=d7e5148a disadvantages=6ff55f36 artifacts=194d068c -->

**Solution id**: [context-retriever](#context-retriever) (Context Retriever)

**Name**: BM25F over path, title and body

**Description**: BM25 over three fields of each chunk (the file path and a generated descriptor, the chunk's names and docstring, its text) weighted 2, 3 and 1.

**Advantages**: Free; a match in a name or a path counts more; the descriptor carries identifiers, headings, distinguishing words and linked files.

**Disadvantages**: Weights set by reading, not fitted; no meaning match.

**Artifacts**:
- [hubofhubs/intelligence/subconscious/context_retriever/lexical.py](lexical.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### context-retriever:bm25_whole_files

<!-- esoi-base: solution_id=6362c6e4 name=85f200f5 description=38653fcb advantages=61e6e778 disadvantages=06603f13 artifacts=194d068c -->

**Solution id**: [context-retriever](#context-retriever) (Context Retriever)

**Name**: BM25F over whole files

**Description**: The same fielded index with a whole file as the unit, so a file costs all its tokens.

**Advantages**: Simplest unit; no cutting.

**Disadvantages**: A long file does not fit the budget and drags unrelated text; the ablation of cutting at natural boundaries.

**Artifacts**:
- [hubofhubs/intelligence/subconscious/context_retriever/lexical.py](lexical.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### context-retriever:lsi

<!-- esoi-base: solution_id=6362c6e4 name=f7a2d31c description=d3926874 advantages=0361ca42 disadvantages=9d2310ce artifacts=eb8a530a -->

**Solution id**: [context-retriever](#context-retriever) (Context Retriever)

**Name**: Latent semantic index

**Description**: TF-IDF over chunks projected to 128 dimensions by a truncated SVD, cosine in that space.

**Advantages**: Free, no model; joins words that occur together.

**Disadvantages**: Corpus-sized vocabulary; weaker than a trained embedding on short queries.

**Artifacts**:
- [hubofhubs/intelligence/subconscious/context_retriever/dense.py](dense.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### context-retriever:dense_bge_small

<!-- esoi-base: solution_id=6362c6e4 name=501de9e0 description=a1298bf3 advantages=36764301 disadvantages=e23f0b69 artifacts=eb8a530a -->

**Solution id**: [context-retriever](#context-retriever) (Context Retriever)

**Name**: Dense bge-small vectors

**Description**: Cosine over local bge-small vectors of each chunk's first 900 characters, cached on disk by text.

**Advantages**: Finds the topic without the exact word; local, no key.

**Disadvantages**: Needs the model once (about two minutes of embedding per thousand chunks cold); the vectors are larger than the text.

**Artifacts**:
- [hubofhubs/intelligence/subconscious/context_retriever/dense.py](dense.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### context-retriever:hybrid_rrf

<!-- esoi-base: solution_id=6362c6e4 name=9af61fbe description=d6371796 advantages=25c8c51e disadvantages=0d98a8a3 artifacts=5ae9139b -->

**Solution id**: [context-retriever](#context-retriever) (Context Retriever)

**Name**: BM25F and dense by rank fusion

**Description**: The fielded keyword ranking and the dense ranking fused by reciprocal rank (k = 60).

**Advantages**: Exact names and topics in one list; no score calibration.

**Disadvantages**: Pays for both indexes.

**Artifacts**:
- [hubofhubs/intelligence/subconscious/context_retriever/fusion.py](fusion.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### context-retriever:feature_rerank

<!-- esoi-base: solution_id=6362c6e4 name=140fb0e3 description=5f7d348e advantages=dbf68362 disadvantages=f7b82ba2 artifacts=5ae9139b -->

**Solution id**: [context-retriever](#context-retriever) (Context Retriever)

**Name**: Local feature reranker

**Description**: The top 100 of the hybrid plus the neighbours of its best hits, reranked by a fixed linear mix of eleven features (fused rank, BM25, cosine, term cover, name and path matches, import and co-change neighbours, recency, length).

**Advantages**: Reads the import graph and the history; no model; weights written before scoring.

**Disadvantages**: Weights not learned.

**Artifacts**:
- [hubofhubs/intelligence/subconscious/context_retriever/fusion.py](fusion.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### context-retriever:feature_rerank_no_priors

<!-- esoi-base: solution_id=6362c6e4 name=c758526f description=c07785b3 advantages=2a03fd2b disadvantages=0392b292 artifacts=5ae9139b -->

**Solution id**: [context-retriever](#context-retriever) (Context Retriever)

**Name**: Feature reranker without priors

**Description**: The same reranker with the link, co-change and recency features off.

**Advantages**: Isolates what non-text priors add.

**Disadvantages**: Throws away structure the corpus has.

**Artifacts**:
- [hubofhubs/intelligence/subconscious/context_retriever/fusion.py](fusion.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### context-retriever:learned_rerank

<!-- esoi-base: solution_id=6362c6e4 name=d9f076f0 description=b9f1feb4 advantages=23f982eb disadvantages=b9a51329 artifacts=27b90f9a -->

**Solution id**: [context-retriever](#context-retriever) (Context Retriever)

**Name**: Learned reranker

**Description**: Logistic regression over the same features, trained on the corpus's own history (past commit subjects as queries, the files they changed as relevant), split in time from the test cases.

**Advantages**: Fits the corpus's own way of asking and of changing together; a consumer trains it on its private labels.

**Disadvantages**: Needs a history; recency is not learned.

**Artifacts**:
- [hubofhubs/intelligence/subconscious/context_retriever/learned.py](learned.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### context-retriever:abstaining_hybrid

<!-- esoi-base: solution_id=6362c6e4 name=b922a7bc description=fc631405 advantages=45527ddf disadvantages=dfc18d56 artifacts=64ca9284 -->

**Solution id**: [context-retriever](#context-retriever) (Context Retriever)

**Name**: Hybrid that can say nothing

**Description**: The plain hybrid returning an empty list when its confidence (best cosine and term cover) is under a floor set on validation requests.

**Advantages**: No noise tokens for a request that needs nothing.

**Disadvantages**: A floor can silence a real but oddly worded request.

**Artifacts**:
- [hubofhubs/intelligence/subconscious/context_retriever/abstain.py](abstain.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### context-retriever:abstaining_learned

<!-- esoi-base: solution_id=6362c6e4 name=6bc6e8de description=bf4d46a6 advantages=50c99cbe disadvantages=9ea7edc8 artifacts=64ca9284 -->

**Solution id**: [context-retriever](#context-retriever) (Context Retriever)

**Name**: Learned reranker that can say nothing

**Description**: The learned reranker behind the same confidence floor.

**Advantages**: The ranking and the silence together.

**Disadvantages**: As both.

**Artifacts**:
- [hubofhubs/intelligence/subconscious/context_retriever/abstain.py](abstain.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### context-retriever:llm_rerank

<!-- esoi-base: solution_id=6362c6e4 name=d5b7be4d description=ac6910a9 advantages=33e7451e disadvantages=3621a13f artifacts=64ca9284 uses_solution_ids=9f13165c -->

**Solution id**: [context-retriever](#context-retriever) (Context Retriever)

**Name**: Model reranker

**Description**: A model names the needed ones among the top 30 of the learned reranker (path and 240 characters each). Paid: one call per request; recorded and replayed through a cassette, not run in this repository.

**Advantages**: Reads the request and the candidates together.

**Disadvantages**: Costs money and seconds on every request.

**Artifacts**:
- [hubofhubs/intelligence/subconscious/context_retriever/abstain.py](abstain.py)

**Uses solution ids**:
- [vendor-model-caller](../../../world/model_plumbing/vendor_model_caller/SPECS.md#vendor-model-caller) (Vendor Model Caller)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent.

### context-retriever:abstaining_recency

<!-- esoi-base: solution_id=6362c6e4 name=69fe93fe description=70f41836 advantages=bbfcbb65 disadvantages=5cce7bee artifacts=59187e73 -->

**Solution id**: [context-retriever](#context-retriever) (Context Retriever)

**Name**: Hybrid that prefers newer items

**Description**: The abstaining hybrid with a recency factor: an item loses up to a fifth of its score by its age relative to the request (half-life 180 days). Reads the item timestamps and the request time; items without them rank as before.

**Advantages**: Newer facts and messages come first.

**Disadvantages**: Older evidence that is still needed gives way to newer, near matches.

**Artifacts**:
- [hubofhubs/intelligence/subconscious/context_retriever/aware.py](aware.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### context-retriever:abstaining_affinity

<!-- esoi-base: solution_id=6362c6e4 name=821d91e3 description=6d3cc45b advantages=48ab2f89 disadvantages=1a011424 artifacts=59187e73 -->

**Solution id**: [context-retriever](#context-retriever) (Context Retriever)

**Name**: Hybrid with soft affinity to the request's focus

**Description**: The abstaining hybrid with soft affinity (hubofhubs.intelligence.subconscious.context_retriever.context_cards.affinity_tags): an item at home in the request's focus times 1.3, an item from elsewhere times 0.8, never hidden.

**Advantages**: Prefers the focus yet lets an item from elsewhere answer when it is exactly what the request needs.

**Disadvantages**: Needs the items' home groupings and the request's focus; without them it ranks as before.

**Artifacts**:
- [hubofhubs/intelligence/subconscious/context_retriever/aware.py](aware.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### context-retriever:abstaining_aware

<!-- esoi-base: solution_id=6362c6e4 name=819f72d0 description=1ca0cf03 advantages=dac0e2ec disadvantages=120d349f artifacts=59187e73 -->

**Solution id**: [context-retriever](#context-retriever) (Context Retriever)

**Name**: Hybrid with recency, affinity and supersession

**Description**: Recency and soft affinity together, and of two near-identical items from different times the older one is halved (a fact updated since).

**Advantages**: Uses everything free the metadata offers.

**Disadvantages**: Three small weights written before scoring; a repeated fact that is still needed twice is halved.

**Artifacts**:
- [hubofhubs/intelligence/subconscious/context_retriever/aware.py](aware.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### context-retriever:abstaining_fenced

<!-- esoi-base: solution_id=6362c6e4 name=22c39c03 description=51b2df1a advantages=8fcba2e8 disadvantages=60787949 artifacts=59187e73 -->

**Solution id**: [context-retriever](#context-retriever) (Context Retriever)

**Name**: Hybrid behind a hard focus fence

**Description**: The hard-fence comparison: items outside the request's focus are removed from the candidates, as a scope fence would.

**Advantages**: Nothing from another grouping can appear.

**Disadvantages**: Cannot answer a request whose needed context lives outside its focus.

**Artifacts**:
- [hubofhubs/intelligence/subconscious/context_retriever/aware.py](aware.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### context-retriever:live_scan

<!-- esoi-base: solution_id=6362c6e4 name=37df88e3 description=5a6b1bda advantages=eb7a7ef2 disadvantages=42435864 artifacts=59187e73 -->

**Solution id**: [context-retriever](#context-retriever) (Context Retriever)

**Name**: Scan of the live sources

**Description**: The diagnostic bound for source access: no index, every request reads every source and ranks whole files by how often the request's terms occur.

**Advantages**: Always as fresh as the sources; needs no build.

**Disadvantages**: Pays a source call and a record per file on every request: fails the no-full-scan gate by design.

**Artifacts**:
- [hubofhubs/intelligence/subconscious/context_retriever/aware.py](aware.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### context-retriever:focus_first

<!-- esoi-base: solution_id=6362c6e4 name=94f7ab73 description=190b5026 advantages=28eabebc disadvantages=9e8cb631 artifacts=23a00e20 -->

**Solution id**: [context-retriever](#context-retriever) (Context Retriever)

**Name**: Whole-item BM25F with the request's focus first

**Description**: BM25F over whole items with the request's focus ranked first (soft affinity, ranking only), the scope fence kept, an item flagged as the focus's overview always offered, and the newest items of the focus added when the request touches it; an item from another home appears only when it matches about as well as the best item. Measured through Focus Context.

**Advantages**: Free and local; reads the person's focus; a request with no shared word still starts from the focus overview.

**Disadvantages**: Fixed constants written before any case was scored; a stray shared word brings a home item along.

**Artifacts**:
- [hubofhubs/intelligence/subconscious/context_retriever/focus_first.py](focus_first.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### context-retriever:hybrid_convex

<!-- esoi-base: solution_id=6362c6e4 name=1a2771ce description=43327d35 advantages=4755a028 disadvantages=c6ab51e5 artifacts=5ae9139b -->

**Solution id**: [context-retriever](#context-retriever) (Context Retriever)

**Name**: Body BM25 and dense by convex combination

**Description**: The body keyword scores and the dense scores each scaled to 0..1, then mixed 0.7 and 0.3 (weight fixed before scoring).

**Advantages**: Free; keeps how strong a keyword match is which rank fusion discards.

**Disadvantages**: Needs both indexes; one fixed weight not tuned on held-out cases.

**Artifacts**:
- [hubofhubs/intelligence/subconscious/context_retriever/fusion.py](fusion.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### context-retriever:bm25_body_silent

<!-- esoi-base: solution_id=6362c6e4 name=7cbf450a description=057a1b02 advantages=b8a09e5f disadvantages=f7a5c03e artifacts=f87864d9 -->

**Solution id**: [context-retriever](#context-retriever) (Context Retriever)

**Name**: BM25 over chunk text that can say nothing

**Description**: The plain keyword search with a silence floor learned per corpus from its own past changes: a request whose best score a generic request would also reach gets an empty list.

**Advantages**: Free, local; no noise tokens for a request that needs nothing; a corpus without labelled history ranks exactly as the plain search.

**Disadvantages**: The floor is only as good as the history it learns from and sixteen generic requests; a short real request can be silenced.

**Artifacts**:
- [hubofhubs/intelligence/subconscious/context_retriever/silent.py](silent.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### context-retriever:bm25_body_silent_capped

<!-- esoi-base: solution_id=6362c6e4 name=b43f2cfe description=8bfa8876 advantages=30e366dd disadvantages=50535c11 artifacts=571d9855 -->

**Solution id**: [context-retriever](#context-retriever) (Context Retriever)

**Name**: Silent BM25 with a cap of units per file

**Description**: The silent keyword search showing at most a few units of one file, the cap learned per corpus on the same past changes as the floor, so the budget a long file would fill goes to the next files.

**Advantages**: Free, local; more distinct files within the same budget; no cap where the history shows no gain.

**Disadvantages**: Labels are per file, so the metric can reward one slice of many files over the right passage of one; the cap learns from the same file-level history.

**Artifacts**:
- [hubofhubs/intelligence/subconscious/context_retriever/capped.py](capped.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### context-retriever:bm25_contextual_capped

<!-- esoi-base: solution_id=6362c6e4 name=3d0484d8 description=11ab738a advantages=38dafc78 disadvantages=8d07a635 artifacts=6fb7cf98 -->

**Solution id**: [context-retriever](#context-retriever) (Context Retriever)

**Name**: Capped silent BM25 over contextual units

**Description**: The capped silent keyword search with each unit indexed together with its file path and its own names and docstring, so a passage that never repeats where it sits can still be found by those words.

**Advantages**: Free, local, extractive (no model writes the context); same budget and cap logic as the selected arm.

**Disadvantages**: Path and title words repeat across every unit of a file, which can lift weak units of a matching file over the right unit of another; judged by file labels and the passage check.

**Artifacts**:
- [hubofhubs/intelligence/subconscious/context_retriever/contextual.py](contextual.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### context-retriever:bm25_body_silent_trimmed

<!-- esoi-base: solution_id=6362c6e4 name=df38ceb9 description=ce805db2 advantages=c7433dcb disadvantages=79361513 artifacts=428bdf47 -->

**Solution id**: [context-retriever](#context-retriever) (Context Retriever)

**Name**: Capped silent BM25 that stops at a share of the best score

**Description**: The capped silent keyword search showing only units that score at least a learned share of the request's best score, the share learned per corpus on the same past changes as the floor and the cap, so tokens are cut only where the history shows the needed files are kept.

**Advantages**: Free, local; fewer tokens and less noise per request; no trim where the history shows a loss.

**Disadvantages**: A share learned on past change subjects may not hold for other requests; a weak but needed file just under the bar is lost.

**Artifacts**:
- [hubofhubs/intelligence/subconscious/context_retriever/trimmed.py](trimmed.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### context-retriever:bm25_body_silent_compact

<!-- esoi-base: solution_id=6362c6e4 name=3fc6ee5c description=8d2b13c9 advantages=3d6edf14 disadvantages=4713e9f3 artifacts=a5790a06 -->

**Solution id**: [context-retriever](#context-retriever) (Context Retriever)

**Name**: Capped silent BM25 shown without blank and comment lines

**Description**: The selected capped silent keyword search with the same ranking, floor and cap, whose shown units drop blank lines and, in Python, comment-only lines, so the same token budget carries more of what was found.

**Advantages**: Free, local; ranking unchanged; fewer tokens per unit, so more units fit the budget.

**Disadvantages**: A comment that holds the answer is not shown; the passage check reads whole units, so a passage on a comment line would be counted as shown.

**Artifacts**:
- [hubofhubs/intelligence/subconscious/context_retriever/compact.py](compact.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### context-retriever:bm25_compact_trimmed

<!-- esoi-base: solution_id=6362c6e4 name=2d0f2f84 description=63bb4860 advantages=c1ec6499 disadvantages=5f6a1222 artifacts=db72bc53 -->

**Solution id**: [context-retriever](#context-retriever) (Context Retriever)

**Name**: Capped silent BM25 trimmed at a learned score share and shown compacted

**Description**: The capped silent keyword search showing only units that reach a learned share of the best score, each shown without blank lines and, in Python, comment-only lines; the share is learned under that compacted display.

**Advantages**: Free, local; cuts tokens outside what a request needs by the trim while compacted units let the budget carry more of what is kept.

**Disadvantages**: A comment that holds the answer is not shown; a trim learned on past changes may cut a unit a new request needs.

**Artifacts**:
- [hubofhubs/intelligence/subconscious/context_retriever/compact_trimmed.py](compact_trimmed.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### context-retriever:bm25_compact_dedent

<!-- esoi-base: solution_id=6362c6e4 name=5734d954 description=d5a4df7d advantages=e2a13101 disadvantages=27e0bb8d artifacts=95d5c110 -->

**Solution id**: [context-retriever](#context-retriever) (Context Retriever)

**Name**: Capped silent BM25 shown compacted and dedented

**Description**: The compact capped silent keyword search with the same ranking, floor and cap, whose shown units also drop the indentation all their lines share, so a method is shown from its own margin and the same token budget carries more of what was found.

**Advantages**: Free, local; ranking unchanged; relative indentation kept, so code reads the same; fewer tokens per unit for methods and nested code.

**Disadvantages**: The reader no longer sees how deep a unit sat in its file (a method looks like a top-level function); a comment that holds the answer is still not shown.

**Artifacts**:
- [hubofhubs/intelligence/subconscious/context_retriever/compact_dedent.py](compact_dedent.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### context-retriever:bm25_dedent_trimmed

<!-- esoi-base: solution_id=6362c6e4 name=4683812c description=1c93a2fd advantages=bd5c7942 disadvantages=05f8bfe2 artifacts=f4352a8e -->

**Solution id**: [context-retriever](#context-retriever) (Context Retriever)

**Name**: Capped silent BM25 trimmed at a learned score share and shown dedented

**Description**: The capped silent keyword search showing only units that reach a learned share of the best score, each shown without blank lines, Python comment-only lines and the indentation all its lines share; the share is learned under that display.

**Advantages**: Free, local; the trim cuts tokens outside what a request needs and the dedented display makes each kept unit cheaper.

**Disadvantages**: A comment that holds the answer is not shown; a trim learned on past changes may cut a unit a new request needs; a method looks like a top-level function.

**Artifacts**:
- [hubofhubs/intelligence/subconscious/context_retriever/dedent_trimmed.py](dedent_trimmed.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### context-retriever:bm25_outline_tail

<!-- esoi-base: solution_id=6362c6e4 name=70075b11 description=f6dec082 advantages=66dfada3 disadvantages=0f58cf29 artifacts=21c18d65 -->

**Solution id**: [context-retriever](#context-retriever) (Context Retriever)

**Name**: Compact dedented capped silent BM25 with an outline tail

**Description**: The compact dedented capped silent keyword search that shows its first four units in full and every later code unit only by its signature lines and the first line of its docstring.

**Advantages**: Free, local; the same budget names more files and shows far fewer tokens, a pointer an agent that can open files follows.

**Disadvantages**: A unit past the first four shows no body, so the changed lines of a needed file are often not shown; the file-level metric credits a named file all the same.

**Artifacts**:
- [hubofhubs/intelligence/subconscious/context_retriever/outline_tail.py](outline_tail.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### context-retriever:bm25_file_evidence

<!-- esoi-base: solution_id=6362c6e4 name=59ac7d93 description=d333d01d advantages=644b22ec disadvantages=90f5b640 artifacts=b318a341 -->

**Solution id**: [context-retriever](#context-retriever) (Context Retriever)

**Name**: Capped silent BM25 with files ordered by summed evidence

**Description**: The selected capped silent search with files ordered by the sum of their kept units' scores instead of their best unit, so a file the request touches in several places comes first.

**Advantages**: Free, local; no new constant; same units, floor and cap as the selected arm, only the order changes.

**Disadvantages**: Favours long files with many weak matches over a short file with one strong match.

**Artifacts**:
- [hubofhubs/intelligence/subconscious/context_retriever/file_evidence.py](file_evidence.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### context-retriever:bm25_unit_coverage

<!-- esoi-base: solution_id=6362c6e4 name=f5e66a75 description=f2d92683 advantages=c70f2324 disadvantages=68f299cd artifacts=da1e31ef -->

**Solution id**: [context-retriever](#context-retriever) (Context Retriever)

**Name**: Capped silent BM25 that shows the unit covering most request words

**Description**: The selected capped silent search with the same floor, cap and file order, whose kept units of a file are the ones holding the most distinct request words, so the part of a file the whole request is about is shown rather than one strong name match.

**Advantages**: Free, local; no new constant; acts inside a needed file, where the passage-aware metric shows the cap loses.

**Disadvantages**: A short unit naming every request word once can displace the long unit that holds the change; ranking signal inside a file is coarser than the score.

**Artifacts**:
- [hubofhubs/intelligence/subconscious/context_retriever/unit_coverage.py](unit_coverage.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### context-retriever:bm25_capped_outline

<!-- esoi-base: solution_id=6362c6e4 name=a3bedf54 description=9dd505a3 advantages=99fac2f6 disadvantages=fd8d30fb artifacts=41179f5f -->

**Solution id**: [context-retriever](#context-retriever) (Context Retriever)

**Name**: Capped silent BM25 with an outline tail on its own units

**Description**: The selected capped silent search with the same units, ranking, floor and cap, whose units past the first four are shown only by their signature lines and the first line of their docstring.

**Advantages**: Free, local; no new constant; tells whether the token cut alone keeps the passes of the selected cap, at fewer shown tokens a passing case.

**Disadvantages**: A unit past the first four shows no body, so a changed line in a tail unit is not shown and the passage-aware metric does not credit it.

**Artifacts**:
- [hubofhubs/intelligence/subconscious/context_retriever/capped_outline.py](capped_outline.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### context-retriever:bm25_capped_outline_rare

<!-- esoi-base: solution_id=6362c6e4 name=f57d9f71 description=e8223c1a advantages=7a55de19 disadvantages=291843af artifacts=ce35586a -->

**Solution id**: [context-retriever](#context-retriever) (Context Retriever)

**Name**: Capped outline search that keeps the rarest request word's units in full

**Description**: The capped outline search with the same units, ranking, floor, cap and outline tail, except that a tail unit holding the request's rarest word (highest inverse document frequency) is shown in full.

**Advantages**: Free, local; no new constant; aims to recover the changed lines the outline tail hides, which the passage-aware metric credits.

**Disadvantages**: Costs more shown tokens than the outline tail whenever the rarest word sits in a tail unit; one word decides, so a rare but unhelpful word spends budget.

**Artifacts**:
- [hubofhubs/intelligence/subconscious/context_retriever/capped_outline_rare.py](capped_outline_rare.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### context-retriever:bm25_capped_outline_novel

<!-- esoi-base: solution_id=6362c6e4 name=09d01910 description=302a9280 advantages=86211e5b disadvantages=1553251d artifacts=719e92ef -->

**Solution id**: [context-retriever](#context-retriever) (Context Retriever)

**Name**: Capped outline search that keeps each request word's first tail unit in full

**Description**: The capped outline search with the same units, ranking, floor, cap and outline tail, except that a tail unit holding a request word that no unit shown in full holds yet is shown in full.

**Advantages**: Free, local; no new constant; gives every request word one full view, so a changed line on a word the full units miss stays visible.

**Disadvantages**: Costs more shown tokens than the outline tail on requests with many words; a common request word can unlock a long unit.

**Artifacts**:
- [hubofhubs/intelligence/subconscious/context_retriever/capped_outline_novel.py](capped_outline_novel.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### context-retriever:bm25_capped_outline_fallback

<!-- esoi-base: solution_id=6362c6e4 name=0cfbbd4b description=4b1ede2c advantages=c5def3f8 disadvantages=36f8f6c9 artifacts=9f0d7f2d -->

**Solution id**: [context-retriever](#context-retriever) (Context Retriever)

**Name**: Capped search that fills the room left with outlines

**Description**: The selected capped silent search with the same units, ranking, floor and cap, then the room the cap leaves filled with the outlines of the code units it passed over, in rank order.

**Advantages**: Free, local; no new constant; every unit the cap shows is shown in full, so the changed lines it shows stay visible, and the room it leaves names more files.

**Disadvantages**: Shows more tokens than the cap and the outline arms, since it adds to the cap's own pick; outlines of files the request does not need count as noise.

**Artifacts**:
- [hubofhubs/intelligence/subconscious/context_retriever/capped_outline_fallback.py](capped_outline_fallback.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### context-retriever:bm25_capped_outline_newfile

<!-- esoi-base: solution_id=6362c6e4 name=7633d03b description=07dd7007 advantages=88d525b2 disadvantages=f56c6223 artifacts=70303e28 -->

**Solution id**: [context-retriever](#context-retriever) (Context Retriever)

**Name**: Capped search that outlines only files not yet shown

**Description**: The selected capped silent search with the same units, ranking, floor and cap, then the room the cap leaves filled with the outline of the best passed-over code unit of each file nothing shown names yet, in rank order.

**Advantages**: Free, local; no new constant; spends the room on naming new files, so it aims at the fallback search's passes at fewer shown tokens and less noise.

**Disadvantages**: A second unit of a file already shown is never outlined, so a needed function that sits beside a shown one in the same file is named only by its file.

**Artifacts**:
- [hubofhubs/intelligence/subconscious/context_retriever/capped_outline_newfile.py](capped_outline_newfile.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### context-retriever:bm25_capped_outline_floor

<!-- esoi-base: solution_id=6362c6e4 name=92e9fe52 description=15803a4a advantages=9766675b disadvantages=66ba5a0c artifacts=5f85328d -->

**Solution id**: [context-retriever](#context-retriever) (Context Retriever)

**Name**: Fallback outline search with a per-unit floor

**Description**: The fallback outline search (the selected cap's pick in full, then outlines in the room it leaves) walked only over units that score at least the silence floor the arm learned for the whole request.

**Advantages**: Free, local; no new constant: the floor that decides whether to answer also decides which units are worth showing, so weak matches in files no request needs stop filling the budget (81 percent of the fallback's shown tokens sit in such files).

**Disadvantages**: A needed unit that scores under the floor is no longer shown, even when room is left; a corpus with too little history has no floor and gains nothing.

**Artifacts**:
- [hubofhubs/intelligence/subconscious/context_retriever/capped_outline_floor.py](capped_outline_floor.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### context-retriever:bm25_capped_outline_floorfile

<!-- esoi-base: solution_id=6362c6e4 name=4382e8d8 description=488600c3 advantages=e7df4363 disadvantages=1f4a201b artifacts=672e91f9 -->

**Solution id**: [context-retriever](#context-retriever) (Context Retriever)

**Name**: Fallback outline search with a per-file floor

**Description**: The floor outline search walked over the units at or over the learned silence floor plus every unit of a file that holds one: the floor picks files, not single units.

**Advantages**: Free, local; no new constant: keeps the floor arm's cut of weak matches in files no request needs, and gives back the needed passages that sit under the floor beside a strong match in the same file.

**Disadvantages**: Shows more tokens than the floor arm where a strong file has many weak units; a needed file with no unit over the floor is still not shown.

**Artifacts**:
- [hubofhubs/intelligence/subconscious/context_retriever/capped_outline_floorfile.py](capped_outline_floorfile.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### context-retriever:bm25_capped_outline_floorpath

<!-- esoi-base: solution_id=6362c6e4 name=8b40708b description=5d906e21 advantages=6ad4772f disadvantages=f7e48573 artifacts=91f97d42 -->

**Solution id**: [context-retriever](#context-retriever) (Context Retriever)

**Name**: Fallback outline search with a floor and named files

**Description**: The floor outline search walked over the units at or over the learned silence floor plus every unit of a file whose path shares a word with the request: the request's own words admit a file the floor would drop.

**Advantages**: Free, local; no new constant: keeps the floor arm's cut of weak matches in files nobody names, and gives back a needed file whose units all score under the floor when the request names it.

**Disadvantages**: A common word in the request (a folder name such as tests) admits every file under that path, so it can show more noise than the floor arm; a needed file the request does not name is still dropped.

**Artifacts**:
- [hubofhubs/intelligence/subconscious/context_retriever/capped_outline_floorpath.py](capped_outline_floorpath.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### context-retriever:bm25_capped_outline_floorpathrare

<!-- esoi-base: solution_id=6362c6e4 name=27991f1c description=f101e7c2 advantages=0b947628 disadvantages=80bd1086 artifacts=26a84a21 -->

**Solution id**: [context-retriever](#context-retriever) (Context Retriever)

**Name**: Fallback outline search with a floor and rare named files

**Description**: The floor outline search walked over the units at or over the learned silence floor plus every unit of a file whose path shares a rare word with the request (fewer paths hold the word than the mean path word), so a request naming a specific file still sees it.

**Advantages**: Free, local; no new constant: the rarity cut is the corpus's own mean path-word frequency, so a common folder word no longer readmits every file under it.

**Disadvantages**: A request that names a file only by a common word loses it again, and a needed file the request does not name is still dropped.

**Artifacts**:
- [hubofhubs/intelligence/subconscious/context_retriever/capped_outline_floorpathrare.py](capped_outline_floorpathrare.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### context-retriever:bm25_capped_outline_floorkind

<!-- esoi-base: solution_id=6362c6e4 name=31d1dc5c description=44ac4e90 advantages=0917df89 disadvantages=03e8d6da artifacts=63ee2da2 -->

**Solution id**: [context-retriever](#context-retriever) (Context Retriever)

**Name**: Fallback outline search with a floor per file kind

**Description**: The rare named file floor outline search with the floor a unit must reach to be shown learned per file kind (its extension), by the silence floor rule applied to that kind alone, so code and notes each get the floor their own past changes justify.

**Advantages**: Free, local; no new constant: each kind floor is learned the way the silence floor is, and a kind with too few past changes keeps the whole request floor.

**Disadvantages**: Kinds are extensions, so two kinds of notes with one extension share a floor; learning a floor per kind costs one more pass over the past changes when the corpus is prepared.

**Artifacts**:
- [hubofhubs/intelligence/subconscious/context_retriever/capped_outline_floorkind.py](capped_outline_floorkind.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### context-retriever:bm25_capped_outline_floorgeneric

<!-- esoi-base: solution_id=6362c6e4 name=ba469022 description=0b38bf4f advantages=387c9b2d disadvantages=962707fc artifacts=3d5f987c -->

**Solution id**: [context-retriever](#context-retriever) (Context Retriever)

**Name**: Floor outline search that stays silent in a corpus with no history

**Description**: The per-kind floor outline search where a corpus with too few labelled past changes gets the floor just over the best score any generic request reaches in it, so a request matched no better than a request that needs nothing gets nothing.

**Advantages**: Free, local; no new constant: the silence rule's generic half without its evidence half; memory corpora, which have no history, finally get a silence floor.

**Disadvantages**: With no history there is no recall evidence, so a real request that scores no better than the best generic request is silenced; a corpus with history is unchanged.

**Artifacts**:
- [hubofhubs/intelligence/subconscious/context_retriever/capped_outline_floorgeneric.py](capped_outline_floorgeneric.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### context-retriever:bm25_capped_outline_floorself

<!-- esoi-base: solution_id=6362c6e4 name=0299cb8d description=6908b967 advantages=483ee6d2 disadvantages=a16f85e6 artifacts=48ded484 -->

**Solution id**: [context-retriever](#context-retriever) (Context Retriever)

**Name**: Floor outline search that learns a silence floor from the corpus's own files

**Description**: The per-kind floor outline search where a corpus with too few labelled past changes learns its floor by the silence rule, with the opening line of each of its files as a request that must show that file and the generic requests as requests that need nothing.

**Advantages**: Free, local; no new constant: the floor never sits above where the corpus's own files are still found, so it should keep answerable requests the generic-only floor lost.

**Disadvantages**: An opening line is easier to match than a real request because it sits in its own file, so the floor can come out too high; a corpus with history is unchanged.

**Artifacts**:
- [hubofhubs/intelligence/subconscious/context_retriever/capped_outline_floorself.py](capped_outline_floorself.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### context-retriever:bm25_capped_outline_floorturn

<!-- esoi-base: solution_id=6362c6e4 name=3ab0cb88 description=576b6304 advantages=2e27c24a disadvantages=f6bf9882 artifacts=74be70c6 -->

**Solution id**: [context-retriever](#context-retriever) (Context Retriever)

**Name**: Floor outline search that learns a silence floor from each file asking for the next

**Description**: The per-kind floor outline search where a corpus with too few labelled past changes learns its floor by the silence rule, with the opening line of each file as a request whose answer is the next file in its folder (a turn and the reply after it), scored with the asking file left out, and the generic requests as requests that need nothing.

**Advantages**: Free, local; no new constant: a request never finds its own words, so the floor is learned on what a real question to the corpus scores.

**Disadvantages**: Assumes the next file in a folder answers the one before it, true of a conversation and weaker for notes; a corpus with history is unchanged.

**Artifacts**:
- [hubofhubs/intelligence/subconscious/context_retriever/capped_outline_floorturn.py](capped_outline_floorturn.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### context-retriever:bm25_capped_outline_floorpathrare_compact

<!-- esoi-base: solution_id=6362c6e4 name=10f91c2e description=12e9b410 advantages=cb557337 disadvantages=6f8e6a73 artifacts=5f575df6 -->

**Solution id**: [context-retriever](#context-retriever) (Context Retriever)

**Name**: Rare named file floor search shown without blank and comment lines

**Description**: The rare named file floor outline search with the same ranking, floor, named files, cap and outline fill, whose full units are shown and charged without blank lines and Python comment-only lines, so the same pick costs fewer tokens and the room freed goes to more outlines.

**Advantages**: Free, local; no new constant; ranking and kept set unchanged, so it targets tokens per passing case alone.

**Disadvantages**: A comment line that held the needed words is no longer shown; the outline fill may change when full units shrink.

**Artifacts**:
- [hubofhubs/intelligence/subconscious/context_retriever/capped_outline_floorpathrare_compact.py](capped_outline_floorpathrare_compact.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### context-retriever:bm25_capped_outline_floorpathrare_stop

<!-- esoi-base: solution_id=6362c6e4 name=12675669 description=f1bbdcac advantages=ec29f79a disadvantages=8610a342 artifacts=9d1bd387 -->

**Solution id**: [context-retriever](#context-retriever) (Context Retriever)

**Name**: Rare named file floor search whose outline fill stops once the request words are shown

**Description**: The rare named file floor outline search with the same ranking, floor, named files, cap and full units, whose outline fill stops as soon as the shown units hold every word of the request, so room the answer never uses is not spent.

**Advantages**: Free, local; no new constant; shows a prefix of the rare arm, so it targets tokens per passing case alone and cannot refill freed room.

**Disadvantages**: A request whose words all appear in the first unit gets no outlines, so a needed file named only by an outline is no longer shown.

**Artifacts**:
- [hubofhubs/intelligence/subconscious/context_retriever/capped_outline_floorpathrare_stop.py](capped_outline_floorpathrare_stop.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### context-retriever:bm25_capped_outline_floorpathrare_memcap

<!-- esoi-base: solution_id=6362c6e4 name=1e2f5e59 description=22a1058c advantages=aed0d4c1 disadvantages=9735d85f artifacts=39cc239b -->

**Solution id**: [context-retriever](#context-retriever) (Context Retriever)

**Name**: Rare named file floor search with a mean units per file cap where no cap can be learned

**Description**: The rare named file floor outline search with the same ranking, floor, named files and outline fill; a corpus with too little labelled history to learn a cap (memory sessions, a new folder) caps each file at its own mean units per file, so one long file no longer fills the whole budget.

**Advantages**: Free, local; no new constant; leaves every corpus with a learned cap unchanged, so it moves only the requests that had no cap.

**Disadvantages**: A memory request whose answer sits in many units of one long session file loses the units past the mean.

**Artifacts**:
- [hubofhubs/intelligence/subconscious/context_retriever/capped_outline_floorpathrare_memcap.py](capped_outline_floorpathrare_memcap.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### context-retriever:bm25_capped_outline_floorpathrare_gap

<!-- esoi-base: solution_id=6362c6e4 name=efa1bbbe description=c0e3af86 advantages=e2ed8c1e disadvantages=037c79ef artifacts=063ba5a0 -->

**Solution id**: [context-retriever](#context-retriever) (Context Retriever)

**Name**: Rare named file floor search that stops at the largest score drop where no floor can be learned

**Description**: The rare named file floor outline search with the same ranking, floor, cap, named files and outline fill; a corpus with too little labelled history to learn a silence floor (memory sessions, a new folder) is walked only down to the largest fall in score between neighbouring ranked units, so weak matches no longer fill the budget.

**Advantages**: Free, local; no new constant; leaves every corpus with a learned floor unchanged, so it moves only the requests that had no floor.

**Disadvantages**: A memory request whose answer sits below a sharp fall after one strong match loses it; it still never stays silent.

**Artifacts**:
- [hubofhubs/intelligence/subconscious/context_retriever/capped_outline_floorpathrare_gap.py](capped_outline_floorpathrare_gap.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### context-retriever:bm25_capped_outline_floorpathrare_filegap

<!-- esoi-base: solution_id=6362c6e4 name=fb059ecf description=dc2d1cd9 advantages=e2ed8c1e disadvantages=f697c0b3 artifacts=ee023646 -->

**Solution id**: [context-retriever](#context-retriever) (Context Retriever)

**Name**: Rare named file floor search that keeps the files above the largest drop between file scores where no floor can be learned

**Description**: The rare named file floor outline search with the same ranking, floor, cap, named files and outline fill; a corpus with too little labelled history to learn a silence floor (memory sessions, a new folder) ranks each file by its best unit and walks only the files above the largest fall between neighbouring file scores, so a second session the answer needs is kept with the first.

**Advantages**: Free, local; no new constant; leaves every corpus with a learned floor unchanged, so it moves only the requests that had no floor.

**Disadvantages**: A file whose best unit sits below a sharp fall after the leading files is lost; it still never stays silent.

**Artifacts**:
- [hubofhubs/intelligence/subconscious/context_retriever/capped_outline_floorpathrare_filegap.py](capped_outline_floorpathrare_filegap.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### context-retriever:bm25_capped_outline_floorpathrare_focus

<!-- esoi-base: solution_id=6362c6e4 name=a920bdf4 description=72fb8728 advantages=3321d3d9 disadvantages=065fef5c artifacts=a015c86c -->

**Solution id**: [context-retriever](#context-retriever) (Context Retriever)

**Name**: Outline search with full units only near the leading file

**Description**: The rare named file floor outline search whose full units belong to the leading file, the files it imports or is imported by, and the files the request names by a rare path word; every other file the cap would show in full is outlined, so the room goes to naming more files.

**Advantages**: Free, local; no new constant: aims at the 45 percent of shown tokens that sit in full units of files nothing needs.

**Disadvantages**: A needed file that is neither the leading file nor linked to it is shown as an outline only, so a request that needs two unrelated files loses the second one in full.

**Artifacts**:
- [hubofhubs/intelligence/subconscious/context_retriever/capped_outline_floorpathrare_focus.py](capped_outline_floorpathrare_focus.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

## Metrics

### metric-context-retriever

<!-- esoi-base: record=856e1253 cascading_conditionals=e197152e cascading_conditionals_when=496d8de4 solution_ids=6362c6e4 measuring_solution_ids=b3bcafd0 parameters=dfffcc17 ideal_ids=b53ec256 command=effb0f0b parent_metric_ids=013f242c -->

**Name**:

**Purpose**:

**Record**: Per arm, the balanced score (accuracy, cost and time; [balance.context_retrieval]), one number per arm per stage. The case set mixes seven kinds with the weights of evaluation/context_retrieval/mix.py (63 file, 126 topic, 32 orientation, 32 none, 47 memory, 63 topic_open, 32 grouping): file-finding tasks, topic tasks taken from the git history (the files a commit changed are the needed ones; any learning uses only older commits), orientation, requests that need no context, long-term conversational memory (a pinned sample of LongMemEval, MIT: timestamped sessions, knowledge updates where a newer fact supersedes an older one, temporal and multi-session questions, unanswerable questions), the same topic tasks over three public BSD-3 repositories at pinned commits, and grouping tasks whose focus is a sibling repository so the needed files lie outside the request's focus. Items may carry metadata (kind, author role, timestamp, home groupings) and requests a time and a focus; an arm that ignores them is unchanged. Labels are graded (needed, helpful, irrelevant); a case's utility is 0.60 recall of the needed items within 4000 tokens (on a commit case a needed file counts only when a shown unit holds a line the commit added to it), 0.25 nDCG@10 and 0.15 times one minus the noise share of the tokens shown; an index larger than the corpus gives up that share of every case. Reading the sources while answering is metered (source calls, records, megabytes) and charged to the case's cost at the prices of mix.py; building the store from the sources belongs to metric-cards-from-files, not to an arm. In the details: each kind's mean utility and counted cases, the memory question types, recall, nDCG, noise, units, index size, build seconds, and the source calls, cost, scan share and out-of-scope reads. Cannot see: One chat-memory benchmark (English, one style, turns as items) and four Python repositories with commit-subject wording, not prose folders or a consumer's real requests; the mix is set by value and a sample of real requests should calibrate it; files and turns stand for relevance, so a needed passage inside a needed item is told from the rest of it only on the commit cases (the lines the commit added) and not in file, orientation or memory cases; the library's accuracy is a pass count, so fractional utility enters as a pass when it is above a fixed place per case (its expectation is the mean utility); a cold dense build is minutes and is not in the seconds per request; the source limits are vacuous on data whose items all lie in scope.

**Cascading conditionals**:
- idea [kind=idea | scale=default | tier=1]
  - **When**: a new alternative is described: rate it on the five questions of the scale before it is built
- free [sample=full | real=no | gate=competitive | tier=2]
  - **When**: the pinned datasets load and match the sha256 of their pin files, and the arm and the arms it is compared with were recorded on the same case set
- model [sample=full | real=yes | tier=3]
  - **When**: a model reranker beat the best free arm on the free stage: its calls are recorded to a cassette and replayed, paid only for the first full recording

**Solution ids**:
- [context-retriever](#context-retriever) (Context Retriever)

**Measuring solution ids**:
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [reference-set-check](../../../self/integrity/measuring_methods/SPECS.md#reference-set-check)
- [resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)
- [when-metrics-are-run](../../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)

**Parameters**: {"measurement-harness": "One number per arm per stage, the balanced score of accuracy, cost and time: whether what a request needs is among the units shown within a fixed token budget, in the right order, without noise tokens (an outdated fact counts as noise), nothing shown when nothing is needed, and no reading of the sources at request time. Seven kinds of case in the weights of evaluation/context_retrieval/mix.py (63 file, 126 topic, 32 orientation, 32 none, 47 memory, 63 topic_open, 32 grouping).", "reference-set-check": "Needed items: the units a request needs (file-finding, topic tasks taken from git history where the files a commit changed are the needed ones, long-term conversational memory from a pinned LongMemEval sample with newer facts superseding older, grouping tasks whose focus is a sibling repository); some cases need nothing, and any unit returned for them fails the case. Forbidden: outdated facts and anything outside the request's scope. The item cap is the most items the step that uses the set can take in, from that step's own limit. Gate: an item the asker may not see comes back. Some questions need nothing, and any item returned for them fails the question.", "resource-metering": "Index size, price and time a consumer would pay: per case at most $0.005 and 2 seconds ([balance.context_retrieval]); a cold dense build is minutes and is not in the seconds per request.", "when-metrics-are-run": "The spend bound for one run is not set for this metric; paid arms are never run by `esoi run --stale` without `--include-paid`."}

**Ideal ids**:
- [hideal-context-needed-and-little-else](../../SPECS.md#hideal-context-needed-and-little-else) (The context a task needs, and little else)

**Command**: esoi run context_retrieval --impl bm25_body; esoi run context_retrieval --impl bm25_fielded; esoi run context_retrieval --impl bm25_whole_files; esoi run context_retrieval --impl lsi; esoi run context_retrieval --impl dense_bge_small; esoi run context_retrieval --impl hybrid_rrf; esoi run context_retrieval --impl feature_rerank; esoi run context_retrieval --impl feature_rerank_no_priors; esoi run context_retrieval --impl learned_rerank; esoi run context_retrieval --impl abstaining_hybrid; esoi run context_retrieval --impl abstaining_learned; esoi run context_retrieval --impl abstaining_recency; esoi run context_retrieval --impl abstaining_affinity; esoi run context_retrieval --impl abstaining_aware; esoi run context_retrieval --impl abstaining_fenced; esoi run context_retrieval --impl live_scan; esoi run context_retrieval --impl llm_rerank

**Parent metric ids**:
- [metric-the-subconscious](../../SPECS.md#metric-the-subconscious)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration.
