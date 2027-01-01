# Specifications of context_retriever

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [The Subconscious](../SPECS.md#subconscious)

## Solutions

### retrieve-context-within-a-token-budget

<!-- esoi-base: name=93b37d82 approach=28705f68 purpose=ebb597ab description=fd5afaf0 out_of_scope=227dc1fa measures_of_success=7f09c9d8 milestones=dfda7746 knowledge=8fcd6141 parameters=40f17073 inputs=17592168 outputs=305d9d70 effects=1849ca22 usage_notes=d8a825ab problem_ids=9987dfe9 ideal_ids=b53ec256 metric_ids=700b532d implementations=6053d07c interface_name=1dc0f16a selected=fd00c43a authoritative_metric_id=700b532d milestones_sentence=3606f4f3 -->

> Chosen now: [Rare Named File Floor Search with a Mean Units per File Cap Where No Cap Can...](#retrieve-context-within-a-token-budgetbm25_capped_outline_floorpathrare_memcap) (it is the one selected and the metric determines it best, 235 of 395 cases).

**Name:** Retrieve context within a token budget

**Approach:** Cut the corpus Internal Context returns into units, rank the units for the request and return the best within a token budget, or nothing when the request needs no context; every arm answers the same call and is scored on one balanced number.

**Purpose:** Pick, from a corpus of files, cards or memory, the pieces of text a task needs within a token budget.

**Description:** Cuts a corpus (files, the text of cards, or the turns of a conversation) into units at natural boundaries and returns, for a request, the units that answer it best first within a token budget, or nothing when the request needs no context. One retrieval for cards, file chunks and memory, measured on one balanced number.

**Out of scope:** Formatting the picked text (the renderer where the picks are used does that) and offering what is not asked for (Intuition does that).

**Measures of success:** The balanced score of metric-context-retriever, which counts the recall of needed files within the budget, graded nDCG, the noise tokens shown, the size of the index, cost and time.

**Milestones:**
- lexical-latent-dense [metric=metric-context-retriever@tier-3]
  - **Sentence:** Lexical, latent, dense, fused, reranked, learned and abstaining arms recorded on one number over file, topic, orientation and no-context requests; a model reranker prepared for a recorded cassette.

**Knowledge:**
- Retrieval papers favour hybrid first stages and rerankers. *(best guess; the solution's knowledge field of retrieve-context-within-a-token-budget, migrated 2026-11-08)* <!-- k-context-retriever-1 -->
- code retrieval gains from structure (names, imports, co-change). *(best guess; the solution's knowledge field of retrieve-context-within-a-token-budget, migrated 2026-11-08)* <!-- k-context-retriever-2 -->
- a consumer's own labelled history is the best training data and stays with the consumer. *(best guess; the solution's knowledge field of retrieve-context-within-a-token-budget, migrated 2026-11-08)* <!-- k-context-retriever-3 -->

**Parameters:**
- token_budget (the budget in tokens, 4000 when none is given)
- arm_settings (each arm's own settings, which are constructor arguments)

**Inputs:**
- request (a request in words)
- corpus (the corpus to retrieve from, a mapping of path to text, the first time)
- change_history (optionally, a history of past changes)

**Outputs:** hits (hits best first: unit id, file, first line, score, tokens and text; an empty list means no context is needed)

**Effects:**
- corpus_read (reads the corpus it is given)
- index_cache (keeps an index and a vector cache in the folder it is given)
- no_network (no network, and no model unless the arm is a model reranker)

**Usage notes:** `hubofhubs.run("retrieve-context-within-a-token-budget", {"query": "where is the retry delay computed?", "files": {"net.py": "def retry_delay(attempt): ..."}})` returns the hits.

**Problem ids:**
- [hprob-context-too-broad-or-missing](../SPECS.md#hprob-context-too-broad-or-missing) (Context too broad or missing)

**Ideal ids:**
- [hideal-context-needed-and-little-else](../../SPECS.md#hideal-context-needed-and-little-else) (The context a task needs, and little else)

**Metric ids:**
- [metric-context-retriever](#metric-for-retrieve-context-within-a-token-budget)

**Implementations:**
- [bm25_body](#retrieve-context-within-a-token-budgetbm25_body) (BM25 over Chunk Text)
- [bm25_fielded](#retrieve-context-within-a-token-budgetbm25_fielded) (BM25F over Path, Title and Body)
- [bm25_whole_files](#retrieve-context-within-a-token-budgetbm25_whole_files) (BM25F over Whole Files)
- [lsi](#retrieve-context-within-a-token-budgetlsi) (Latent Semantic Index)
- [dense_bge_small](#retrieve-context-within-a-token-budgetdense_bge_small) (Dense BGE-Small Vectors)
- [hybrid_rrf](#retrieve-context-within-a-token-budgethybrid_rrf) (BM25F and Dense by Rank Fusion)
- [feature_rerank](#retrieve-context-within-a-token-budgetfeature_rerank) (Local Feature Reranker)
- [feature_rerank_no_priors](#retrieve-context-within-a-token-budgetfeature_rerank_no_priors) (Feature Reranker Without Priors)
- [learned_rerank](#retrieve-context-within-a-token-budgetlearned_rerank) (Learned Reranker)
- [abstaining_hybrid](#retrieve-context-within-a-token-budgetabstaining_hybrid) (Hybrid That Can Say Nothing)
- [abstaining_learned](#retrieve-context-within-a-token-budgetabstaining_learned) (Learned Reranker That Can Say Nothing)
- [llm_rerank](#retrieve-context-within-a-token-budgetllm_rerank) (Model Reranker)
- [abstaining_recency](#retrieve-context-within-a-token-budgetabstaining_recency) (Hybrid That Prefers Newer Items)
- [abstaining_affinity](#retrieve-context-within-a-token-budgetabstaining_affinity) (Hybrid with Soft Affinity to the Request's Focus)
- [abstaining_aware](#retrieve-context-within-a-token-budgetabstaining_aware) (Hybrid with Recency, Affinity and Supersession)
- [abstaining_fenced](#retrieve-context-within-a-token-budgetabstaining_fenced) (Hybrid Behind a Hard Focus Fence)
- [live_scan](#retrieve-context-within-a-token-budgetlive_scan) (Scan of the Live Sources)
- [focus_first](#retrieve-context-within-a-token-budgetfocus_first) (Whole-Item BM25F with the Request's Focus First)
- [hybrid_convex](#retrieve-context-within-a-token-budgethybrid_convex) (Body BM25 and Dense by Convex Combination)
- [bm25_body_silent](#retrieve-context-within-a-token-budgetbm25_body_silent) (BM25 over Chunk Text That Can Say Nothing)
- [bm25_body_silent_capped](#retrieve-context-within-a-token-budgetbm25_body_silent_capped) (Silent BM25 with a Cap of Units per File)
- [bm25_contextual_capped](#retrieve-context-within-a-token-budgetbm25_contextual_capped) (Capped Silent BM25 over Contextual Units)
- [bm25_body_silent_trimmed](#retrieve-context-within-a-token-budgetbm25_body_silent_trimmed) (Capped Silent BM25 That Stops at a Share of the Best Score)
- [bm25_body_silent_compact](#retrieve-context-within-a-token-budgetbm25_body_silent_compact) (Capped Silent BM25 Shown Without Blank and Comment Lines)
- [bm25_compact_trimmed](#retrieve-context-within-a-token-budgetbm25_compact_trimmed) (Capped Silent BM25 Trimmed at a Learned Score Share and Shown Compacted)
- [bm25_compact_dedent](#retrieve-context-within-a-token-budgetbm25_compact_dedent) (Capped Silent BM25 Shown Compacted and Dedented)
- [bm25_dedent_trimmed](#retrieve-context-within-a-token-budgetbm25_dedent_trimmed) (Capped Silent BM25 Trimmed at a Learned Score Share and Shown Dedented)
- [bm25_outline_tail](#retrieve-context-within-a-token-budgetbm25_outline_tail) (Compact Dedented Capped Silent BM25 with an Outline Tail)
- [bm25_file_evidence](#retrieve-context-within-a-token-budgetbm25_file_evidence) (Capped Silent BM25 with Files Ordered by Summed Evidence)
- [bm25_unit_coverage](#retrieve-context-within-a-token-budgetbm25_unit_coverage) (Capped Silent BM25 That Shows the Unit Covering Most Request Words)
- [bm25_capped_outline](#retrieve-context-within-a-token-budgetbm25_capped_outline) (Capped Silent BM25 with an Outline Tail on Its Own Units)
- [bm25_capped_outline_rare](#retrieve-context-within-a-token-budgetbm25_capped_outline_rare) (Capped Outline Search That Keeps the Rarest Request Word's Units in Full)
- [bm25_capped_outline_novel](#retrieve-context-within-a-token-budgetbm25_capped_outline_novel) (Capped Outline Search That Keeps Each Request Word's First Tail Unit in Full)
- [bm25_capped_outline_fallback](#retrieve-context-within-a-token-budgetbm25_capped_outline_fallback) (Capped Search That Fills the Room Left with Outlines)
- [bm25_capped_outline_floor](#retrieve-context-within-a-token-budgetbm25_capped_outline_floor) (Fallback Outline Search with a Per-Unit Floor)
- [bm25_capped_outline_floorfile](#retrieve-context-within-a-token-budgetbm25_capped_outline_floorfile) (Fallback Outline Search with a Per-File Floor)
- [bm25_capped_outline_floorgeneric](#retrieve-context-within-a-token-budgetbm25_capped_outline_floorgeneric) (Floor Outline Search That Stays Silent in a Corpus with No History)
- [bm25_capped_outline_floorself](#retrieve-context-within-a-token-budgetbm25_capped_outline_floorself) (Floor Outline Search That Learns a Silence Floor from the Corpus's Own Files)
- [bm25_capped_outline_floorturn](#retrieve-context-within-a-token-budgetbm25_capped_outline_floorturn) (Floor Outline Search That Learns a Silence Floor from Each File Asking for th...)
- [bm25_capped_outline_floorkind](#retrieve-context-within-a-token-budgetbm25_capped_outline_floorkind) (Fallback Outline Search with a Floor per File Kind)
- [bm25_capped_outline_floorpath](#retrieve-context-within-a-token-budgetbm25_capped_outline_floorpath) (Fallback Outline Search with a Floor and Named Files)
- [bm25_capped_outline_floorpathrare](#retrieve-context-within-a-token-budgetbm25_capped_outline_floorpathrare) (Fallback Outline Search with a Floor and Rare Named Files)
- [bm25_capped_outline_floorpathrare_compact](#retrieve-context-within-a-token-budgetbm25_capped_outline_floorpathrare_compact) (Rare Named File Floor Search Shown Without Blank and Comment Lines)
- [bm25_capped_outline_floorpathrare_stop](#retrieve-context-within-a-token-budgetbm25_capped_outline_floorpathrare_stop) (Rare Named File Floor Search Whose Outline Fill Stops Once the Request Words...)
- [bm25_capped_outline_floorpathrare_gap](#retrieve-context-within-a-token-budgetbm25_capped_outline_floorpathrare_gap) (Rare Named File Floor Search That Stops at the Largest Score Drop Where No Fl...)
- [bm25_capped_outline_floorpathrare_filegap](#retrieve-context-within-a-token-budgetbm25_capped_outline_floorpathrare_filegap) (Rare Named File Floor Search That Keeps the Files Above the Largest Drop Betw...)
- [bm25_capped_outline_floorpathrare_memcap](#retrieve-context-within-a-token-budgetbm25_capped_outline_floorpathrare_memcap) (Rare Named File Floor Search with a Mean Units per File Cap Where No Cap Can...)
- [bm25_capped_outline_floorpathrare_focus](#retrieve-context-within-a-token-budgetbm25_capped_outline_floorpathrare_focus) (Outline Search with Full Units Only Near the Leading File)
- [bm25_capped_outline_newfile](#retrieve-context-within-a-token-budgetbm25_capped_outline_newfile) (Capped Search That Outlines Only Files Not Yet Shown)
- [bm25](#retrieve-context-within-a-token-budgetbm25) (Exact-Content BM25 Arm)
- [vector](#retrieve-context-within-a-token-budgetvector) (Semantic Card Retrieval)
- [bm25_capped_outline_floorpathrare_memcap_late](#retrieve-context-within-a-token-budgetbm25_capped_outline_floorpathrare_memcap_late) (Keyword Candidates Reordered by a Small Late-Interaction Model)

**Interface name:** ContextRetrieval

**Selected:** [bm25_capped_outline_floorpathrare_memcap](#retrieve-context-within-a-token-budgetbm25_capped_outline_floorpathrare_memcap) (Rare Named File Floor Search with a Mean Units per File Cap Where No Cap Can...)

**Authoritative metric id:** [metric-context-retriever](#metric-for-retrieve-context-within-a-token-budget)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Tags:** text` to fill one): Tags, Application question, Specializes.

### write-search-queries-for-a-task

<!-- esoi-base: name=db6141b7 approach=4c7a4d44 purpose=a3000195 description=dcaf4c6f out_of_scope=c2ea4555 measures_of_success=1b72e8ce milestones=580933c5 knowledge=2f0648ca parameters=903ea500 inputs=be191575 outputs=738d1973 effects=903ea500 usage_notes=170bc29b problem_ids=cbf4c59a ideal_ids=5f1256b2 metric_ids=1423f05f implementations=1f4b9c8f interface_name=ee4f2c05 selected=1f4b9c8f authoritative_metric_id=1423f05f milestones_sentence=934ec7d0 -->

> Chosen now: [Formed Prompt](#write-search-queries-for-a-taskformed_prompt) (it is the one selected and the metric determines it best, 30 of 30 cases).

**Name:** Write search queries for a task

**Approach:** Give the model the task as data and the number of queries, and have it fill one input: the queries, each short and different from the others.

**Purpose:** Turn a task into a few short, different search queries, so a search by meaning reaches context the task's own words would miss.

**Description:** A prompt solution that uses the core. The vector assembler searches each query in parallel with the task text; a reply that is not the standard shape gives no queries, and the task text alone is searched.

**Out of scope:** Searching (the vector store does that) and deciding which hits are kept (Choose relevant candidates for a task and the confidence gate do that).

**Measures of success:** The item that holds what the task needs is among the first results of at least one query.

**Milestones:**
- queries-formed-from-the-record [metric=metric-context-prompts@tier-2]
  - **Sentence:** The queries are read from a prompt formed from this record and searched in parallel (metric-context-prompts).

**Knowledge:**
- Vary the angle: besides other words for what the task asks, name the kind of document or section that would hold the answer. *(lesson; result:context_prompts real run@2026-12-21: the formed prompt's queries reworded the task three times and missed the card that held the answer (VEC-012, VEC-001))* [context: slot:queries] <!-- k-search-queries-angle -->
- standard *(evidence, not checked; form_choice.choose_form on standard 1.000 at 217 tokens, compact 1.000 at 185 tokens on 47 cases x 2 runs; chance of a difference this large 1.00)* [context: parameter:form] <!-- k-search-queries-form -->
- No difference between the forms was found (standard 1.000 at 217 tokens, compact 1.000 at 185 tokens on 47 cases x 2 runs; chance of a difference this large 1.00); the standard form is kept because it is the default, not because its context was shown to help. *(lesson; the same measurement (2026-12-21))* [context: parameter:form-why] <!-- k-search-queries-form-why -->

**Parameters:** None.

**Inputs:**
- task (the task to find context for, as data to read)
- count (how many queries to write)
- queries (the queries: a list of short search strings, no numbering)

**Outputs:** hits (the context found by searching each query)

**Effects:** None.

**Usage notes:** `VectorContextAssembler._generate_queries` calls it once per new task text (repeats are served by the selection memo).

**Problem ids:**
- [hprob-context-too-broad-or-missing](../SPECS.md#hprob-context-too-broad-or-missing) (Context too broad or missing)
- [hprob-prompts-written-by-hand](../../../world/model_plumbing/SPECS.md#hprob-prompts-written-by-hand) (Prompts written by hand at each call site)

**Ideal ids:**
- [hideal-every-prompt-is-a-solution](../../../world/model_plumbing/SPECS.md#hideal-every-prompt-is-a-solution) (Every prompt is a solution)
- [hideal-context-needed-and-little-else](../../SPECS.md#hideal-context-needed-and-little-else) (The context a task needs, and little else)

**Metric ids:**
- [metric-context-prompts](#metric-for-write-search-queries-for-a-task) (Context prompts read the same)

**Implementations:**
- [formed_prompt](#write-search-queries-for-a-taskformed_prompt) (Formed Prompt)

**Interface name:** QueryWriting

**Selected:** [formed_prompt](#write-search-queries-for-a-taskformed_prompt) (Formed Prompt)

**Authoritative metric id:** [metric-context-prompts](#metric-for-write-search-queries-for-a-task) (Context prompts read the same)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Tags:** text` to fill one): Tags, Application question, Specializes.

### write-keyword-queries-for-a-task

<!-- esoi-base: name=1c4d6206 approach=0bba5bb5 purpose=0ac305eb description=eeb671c5 out_of_scope=4112900d measures_of_success=14ecdd46 milestones=f87ace9f knowledge=94564733 parameters=903ea500 inputs=bfbce909 outputs=cb35fa2d effects=903ea500 usage_notes=703d1a6e problem_ids=cbf4c59a ideal_ids=5f1256b2 metric_ids=1423f05f implementations=1f4b9c8f interface_name=63b64c9a selected=1f4b9c8f authoritative_metric_id=1423f05f milestones_sentence=f0236034 -->

> Chosen now: [Formed Prompt](#write-keyword-queries-for-a-taskformed_prompt) (it is the one selected and the metric determines it best, 30 of 30 cases).

**Name:** Write keyword queries for a task

**Approach:** Give the model the task as data and the number of queries, and have it fill one input: keyword or phrase queries for a full-text search over source files.

**Purpose:** Turn a task into a few keyword or phrase queries, so a full-text search finds the files that hold the exact words the task needs.

**Description:** A prompt solution that uses the core, beside Write search queries for a task: the same slots, asked for words that occur in files rather than for meaning, so the meaning lessons of that solution (name the kind of document that would hold the answer) do not reach it. The BM25 content store searches each query in parallel.

**Out of scope:** Indexing and searching files (the BM25 content store does that).

**Measures of success:** The file the task needs is among the first results of at least one query.

**Milestones:**
- keyword-queries-formed-from-the-record [metric=metric-context-prompts@tier-2]
  - **Sentence:** The keyword queries are read from a prompt formed from this record and searched in parallel (metric-context-prompts).

**Knowledge:**
- standard *(evidence, not checked; form_choice.choose_form on standard 0.979 at 193 tokens, compact 0.948 at 166 tokens on 48 cases x 2 runs; chance of a difference this large 0.50)* [context: parameter:form] <!-- k-keyword-queries-form -->
- No difference between the forms was found (standard 0.979 at 193 tokens, compact 0.948 at 166 tokens on 48 cases x 2 runs; chance of a difference this large 0.50); the standard form is kept because it is the default, not because its context was shown to help. *(lesson; the same measurement (2026-12-21))* [context: parameter:form-why] <!-- k-keyword-queries-form-why -->

**Parameters:** None.

**Inputs:**
- task (the task to find files for, as data to read)
- count (how many queries to write)
- queries (the queries: a list of short keyword or phrase strings, each different, no numbering)

**Outputs:** hits (the files found by searching each query)

**Effects:** None.

**Usage notes:** `BM25ContentStore._generate_queries` calls it when a model is given.

**Problem ids:**
- [hprob-context-too-broad-or-missing](../SPECS.md#hprob-context-too-broad-or-missing) (Context too broad or missing)
- [hprob-prompts-written-by-hand](../../../world/model_plumbing/SPECS.md#hprob-prompts-written-by-hand) (Prompts written by hand at each call site)

**Ideal ids:**
- [hideal-every-prompt-is-a-solution](../../../world/model_plumbing/SPECS.md#hideal-every-prompt-is-a-solution) (Every prompt is a solution)
- [hideal-context-needed-and-little-else](../../SPECS.md#hideal-context-needed-and-little-else) (The context a task needs, and little else)

**Metric ids:**
- [metric-context-prompts](#metric-for-write-search-queries-for-a-task) (Context prompts read the same)

**Implementations:**
- [formed_prompt](#write-keyword-queries-for-a-taskformed_prompt) (Formed Prompt)

**Interface name:** KeywordQueryWriting

**Selected:** [formed_prompt](#write-keyword-queries-for-a-taskformed_prompt) (Formed Prompt)

**Authoritative metric id:** [metric-context-prompts](#metric-for-write-search-queries-for-a-task) (Context prompts read the same)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Tags:** text` to fill one): Tags, Application question, Specializes.

### choose-relevant-candidates-for-a-task

<!-- esoi-base: name=5d4528dc approach=1665a086 purpose=87325f96 description=7b0304bd out_of_scope=919fd2ab measures_of_success=fc03b8eb milestones=360be80f knowledge=668b1cd3 parameters=903ea500 inputs=fd6f2a87 outputs=9c98b089 effects=903ea500 usage_notes=af67d829 problem_ids=cbf4c59a ideal_ids=5f1256b2 metric_ids=1423f05f implementations=1f4b9c8f interface_name=e2476812 selected=1f4b9c8f authoritative_metric_id=1423f05f milestones_sentence=eea0fedc -->

> Chosen now: [Formed Prompt](#choose-relevant-candidates-for-a-taskformed_prompt) (it is the one selected and the metric determines it best, 30 of 30 cases).

**Name:** Choose relevant candidates for a task

**Approach:** Give the model the task and the numbered candidates as data, and have it fill one input: the numbers of the candidates that are genuinely relevant, or none.

**Purpose:** Keep only the candidate context items that genuinely bear on a task, so irrelevant hits never reach the context view.

**Description:** A prompt solution that uses the core. Numbers outside the candidates are ignored; an empty list keeps none; a reply that is not the standard shape keeps every candidate (best effort, never memoized).

**Out of scope:** Finding the candidates (the searches do that) and the similarity floor (the confidence gate does that).

**Measures of success:** Every candidate the task needs is kept, and few others are.

**Milestones:**
- candidates-chosen-from-the-record [metric=metric-context-prompts@tier-2]
  - **Sentence:** The kept candidates are read from a prompt formed from this record (metric-context-prompts).

**Knowledge:**
- standard *(evidence, not checked; form_choice.choose_form on standard 0.938 at 703 tokens, compact 0.938 at 680 tokens on 16 cases x 2 runs; chance of a difference this large 1.00)* [context: parameter:form] <!-- k-choose-candidates-form -->
- No difference between the forms was found (standard 0.938 at 703 tokens, compact 0.938 at 680 tokens on 16 cases x 2 runs; chance of a difference this large 1.00); the standard form is kept because it is the default, not because its context was shown to help. *(lesson; the same measurement (2026-12-21))* [context: parameter:form-why] <!-- k-choose-candidates-form-why -->

**Parameters:** None.

**Inputs:**
- task (the task the context is for, as data to read)
- candidates (the candidate items, each after its number in square brackets, as data to read)
- relevant (the numbers of the candidates genuinely relevant to the task, as a list of integers; an empty list when none is)

**Outputs:** kept (the candidates whose numbers were named)

**Effects:** None.

**Usage notes:** `VectorContextAssembler._llm_review` calls it once per new task and candidate set (repeats are served by the selection memo).

**Problem ids:**
- [hprob-context-too-broad-or-missing](../SPECS.md#hprob-context-too-broad-or-missing) (Context too broad or missing)
- [hprob-prompts-written-by-hand](../../../world/model_plumbing/SPECS.md#hprob-prompts-written-by-hand) (Prompts written by hand at each call site)

**Ideal ids:**
- [hideal-every-prompt-is-a-solution](../../../world/model_plumbing/SPECS.md#hideal-every-prompt-is-a-solution) (Every prompt is a solution)
- [hideal-context-needed-and-little-else](../../SPECS.md#hideal-context-needed-and-little-else) (The context a task needs, and little else)

**Metric ids:**
- [metric-context-prompts](#metric-for-write-search-queries-for-a-task) (Context prompts read the same)

**Implementations:**
- [formed_prompt](#choose-relevant-candidates-for-a-taskformed_prompt) (Formed Prompt)

**Interface name:** CandidateChoosing

**Selected:** [formed_prompt](#choose-relevant-candidates-for-a-taskformed_prompt) (Formed Prompt)

**Authoritative metric id:** [metric-context-prompts](#metric-for-write-search-queries-for-a-task) (Context prompts read the same)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Tags:** text` to fill one): Tags, Application question, Specializes.

### describe-what-a-task-touches

<!-- esoi-base: name=5236a11b approach=b17b404e purpose=45c49da3 description=b9719097 out_of_scope=9d74303b measures_of_success=fe7f4ecc milestones=5e661c4f knowledge=6d5248b7 parameters=903ea500 inputs=f2533955 outputs=91457a7a effects=903ea500 usage_notes=4e19ef0e problem_ids=cbf4c59a ideal_ids=5f1256b2 metric_ids=1423f05f implementations=1f4b9c8f interface_name=54ef504f selected=1f4b9c8f authoritative_metric_id=1423f05f milestones_sentence=9fe10d65 -->

> Chosen now: [Formed Prompt](#describe-what-a-task-touchesformed_prompt) (it is the one selected and the metric determines it best, 30 of 30 cases).

**Name:** Describe what a task touches

**Approach:** Give the model the task and the region it touched (files and symbols) as data, and have it fill one input: one short sentence.

**Purpose:** Write one short sentence saying what a finished task did and which region it touched, so the association recorded for it is found by meaning later.

**Description:** A prompt solution that uses the core. The sentence is embedded in place of the task and region text; an empty or unreadable reply keeps the structural description.

**Out of scope:** Recording the association (the vector assembler's record does that).

**Measures of success:** One sentence of at most 20 words, with no list, says what the task does and names the region it touches.

**Milestones:**
- description-formed-from-the-record [metric=metric-context-prompts@tier-2]
  - **Sentence:** The association sentence is read from a prompt formed from this record (metric-context-prompts).

**Knowledge:**
- standard *(evidence, not checked; form_choice.choose_form on standard 1.000 at 220 tokens, compact 1.000 at 184 tokens on 8 cases x 2 runs; chance of a difference this large 1.00)* [context: parameter:form] <!-- k-describe-task-form -->
- No difference between the forms was found (standard 1.000 at 220 tokens, compact 1.000 at 184 tokens on 8 cases x 2 runs; chance of a difference this large 1.00); the standard form is kept because it is the default, not because its context was shown to help. *(lesson; the same measurement (2026-12-21))* [context: parameter:form-why] <!-- k-describe-task-form-why -->

**Parameters:** None.

**Inputs:**
- task (the task that was done, as data to read)
- region (the files and symbols the task touched, as data to read)
- description (one short sentence of at most 20 words: what the task does and which region it touches, with no list)

**Outputs:** association (the text embedded for the task)

**Effects:** None.

**Usage notes:** `VectorContextAssembler.record` calls it when a model is given and the outcome names files or symbols.

**Problem ids:**
- [hprob-context-too-broad-or-missing](../SPECS.md#hprob-context-too-broad-or-missing) (Context too broad or missing)
- [hprob-prompts-written-by-hand](../../../world/model_plumbing/SPECS.md#hprob-prompts-written-by-hand) (Prompts written by hand at each call site)

**Ideal ids:**
- [hideal-every-prompt-is-a-solution](../../../world/model_plumbing/SPECS.md#hideal-every-prompt-is-a-solution) (Every prompt is a solution)
- [hideal-context-needed-and-little-else](../../SPECS.md#hideal-context-needed-and-little-else) (The context a task needs, and little else)

**Metric ids:**
- [metric-context-prompts](#metric-for-write-search-queries-for-a-task) (Context prompts read the same)

**Implementations:**
- [formed_prompt](#describe-what-a-task-touchesformed_prompt) (Formed Prompt)

**Interface name:** TaskDescribing

**Selected:** [formed_prompt](#describe-what-a-task-touchesformed_prompt) (Formed Prompt)

**Authoritative metric id:** [metric-context-prompts](#metric-for-write-search-queries-for-a-task) (Context prompts read the same)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Tags:** text` to fill one): Tags, Application question, Specializes.

### find-what-records-say-about-a-need

<!-- esoi-base: name=30df78ce approach=e5184da4 purpose=d05f6967 description=fab78619 out_of_scope=9f42f1ea measures_of_success=a9085b32 milestones=cf287da0 knowledge=5ec52501 parameters=903ea500 inputs=9e7a245d outputs=0019ca17 effects=903ea500 usage_notes=3aec87dd problem_ids=cbf4c59a ideal_ids=5f1256b2 metric_ids=1423f05f implementations=1f4b9c8f interface_name=b585bf9d selected=1f4b9c8f authoritative_metric_id=1423f05f milestones_sentence=73d49fc9 -->

> Chosen now: [Formed Prompt](#find-what-records-say-about-a-needformed_prompt) (it is the one selected and the metric determines it best, 30 of 30 cases).

**Name:** Find what records say about a need

**Approach:** Give the model one need, the background it is asked in and one group of a person's records under their source ids as data, and have it fill the findings that bear on the need, each citing the ids it rests on.

**Purpose:** Read one group of a person's records for one need and report only what bears on it, with the record ids each finding rests on, so a large body reaches a prompt as a few cited lines.

**Description:** A prompt solution that uses the core. Digest by need calls it once per window of one group; code keeps only ids that were in the window, clips each finding and quote, and merges groups in a stable order.

**Out of scope:** Cutting the records into windows, caching digests and merging the findings of groups (Digest by need does that in code).

**Measures of success:** Every record that bears on the need is cited by its id, and no other record is.

**Milestones:**
- findings-formed-from-the-record [metric=metric-context-prompts@tier-2]
  - **Sentence:** The findings are read from a prompt formed from this record and keep only ids shown in the window (metric-context-prompts).

**Knowledge:**
- Use only source ids shown in this group, exactly as written; never invent one, and every finding cites at least one. *(lesson; the hand-written prompt it replaced (wave 4 migration, 2026-12-21))* [context: slot:findings] <!-- k-find-need-ids -->
- Report what the person wrote or did: no advice, no inference about their character, and nothing that is not in the records. *(lesson; the hand-written prompt it replaced (wave 4 migration, 2026-12-21))* [context: slot:findings] <!-- k-find-need-report-only -->
- When you write in English, use American spelling (for example practice, color, organize). *(lesson; the hand-written prompt it replaced (wave 4 migration, 2026-12-21))* [context: slot:findings] <!-- k-find-need-us-spelling -->
- standard *(evidence, not checked; form_choice.choose_form on standard 0.833 at 4713 tokens, compact 0.833 at 4645 tokens on 3 cases x 2 runs; chance of a difference this large 1.00)* [context: parameter:form] <!-- k-find-need-form -->
- No difference between the forms was found (standard 0.833 at 4713 tokens, compact 0.833 at 4645 tokens on 3 cases x 2 runs; chance of a difference this large 1.00); the standard form is kept because it is the default, not because its context was shown to help. *(lesson; the same measurement (2026-12-21))* [context: parameter:form-why] <!-- k-find-need-form-why -->

**Parameters:** None.

**Inputs:**
- need (the question another step is answering for one person, as data to read)
- background (what the need is asked in, as data to read)
- group (the title of the group of records)
- records (the person's own records, each under its source id in square brackets, as data to read)
- most_findings (the most findings to report)
- finding_length (the most characters one finding may have)
- findings (what in the group bears on the need, directly or indirectly (something the person tried, noticed or measured): a list of objects with text (one finding in your own words, at most finding_length characters), source_ids (the source ids it rests on, exactly as written) and quote (a short verbatim quote only when the exact words matter, else empty); records that say the same thing are one finding citing them all; an empty list when nothing bears)
- reason (optional: when nothing bears, one short sentence on why)

**Outputs:** digest (the findings of every group, merged in code)

**Effects:** None.

**Usage notes:** `Digester.read_window` calls it once per window that is not cached.

**Problem ids:**
- [hprob-context-too-broad-or-missing](../SPECS.md#hprob-context-too-broad-or-missing) (Context too broad or missing)
- [hprob-prompts-written-by-hand](../../../world/model_plumbing/SPECS.md#hprob-prompts-written-by-hand) (Prompts written by hand at each call site)

**Ideal ids:**
- [hideal-every-prompt-is-a-solution](../../../world/model_plumbing/SPECS.md#hideal-every-prompt-is-a-solution) (Every prompt is a solution)
- [hideal-context-needed-and-little-else](../../SPECS.md#hideal-context-needed-and-little-else) (The context a task needs, and little else)

**Metric ids:**
- [metric-context-prompts](#metric-for-write-search-queries-for-a-task) (Context prompts read the same)

**Implementations:**
- [formed_prompt](#find-what-records-say-about-a-needformed_prompt) (Formed Prompt)

**Interface name:** NeedFinding

**Selected:** [formed_prompt](#find-what-records-say-about-a-needformed_prompt) (Formed Prompt)

**Authoritative metric id:** [metric-context-prompts](#metric-for-write-search-queries-for-a-task) (Context prompts read the same)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Tags:** text` to fill one): Tags, Application question, Specializes.

## Implementations

### retrieve-context-within-a-token-budget:bm25_body

<!-- esoi-base: name=b8e06b16 description=c9befc81 advantages=cf1fb2b9 disadvantages=98a9af2c artifacts=194d068c solution_id=f8329745 -->

**Name:** BM25 over Chunk Text

**Description:** Okapi BM25 over each chunk's text alone: the plain keyword search every other arm is compared with.

**Advantages:** Free, local, exact names and rare words.

**Disadvantages:** No titles, paths or meaning; one word in a long chunk counts like any other.

**Artifacts:**
- [hubofhubs/intelligence/subconscious/context_retriever/lexical.py](lexical.py)

**Solution id:** [retrieve-context-within-a-token-budget](#retrieve-context-within-a-token-budget) (Retrieve context within a token budget)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### retrieve-context-within-a-token-budget:bm25_fielded

<!-- esoi-base: name=cba42757 description=aaf2d6bc advantages=d7e5148a disadvantages=6ff55f36 artifacts=194d068c solution_id=f8329745 -->

**Name:** BM25F over Path, Title and Body

**Description:** BM25 over three fields of each chunk (the file path and a generated descriptor, the chunk's names and docstring, its text) weighted 2, 3 and 1.

**Advantages:** Free; a match in a name or a path counts more; the descriptor carries identifiers, headings, distinguishing words and linked files.

**Disadvantages:** Weights set by reading, not fitted; no meaning match.

**Artifacts:**
- [hubofhubs/intelligence/subconscious/context_retriever/lexical.py](lexical.py)

**Solution id:** [retrieve-context-within-a-token-budget](#retrieve-context-within-a-token-budget) (Retrieve context within a token budget)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### retrieve-context-within-a-token-budget:bm25_whole_files

<!-- esoi-base: name=52bd6127 description=38653fcb advantages=61e6e778 disadvantages=06603f13 artifacts=194d068c solution_id=f8329745 -->

**Name:** BM25F over Whole Files

**Description:** The same fielded index with a whole file as the unit, so a file costs all its tokens.

**Advantages:** Simplest unit; no cutting.

**Disadvantages:** A long file does not fit the budget and drags unrelated text; the ablation of cutting at natural boundaries.

**Artifacts:**
- [hubofhubs/intelligence/subconscious/context_retriever/lexical.py](lexical.py)

**Solution id:** [retrieve-context-within-a-token-budget](#retrieve-context-within-a-token-budget) (Retrieve context within a token budget)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### retrieve-context-within-a-token-budget:lsi

<!-- esoi-base: name=9855efba description=d3926874 advantages=0361ca42 disadvantages=9d2310ce artifacts=eb8a530a solution_id=f8329745 -->

**Name:** Latent Semantic Index

**Description:** TF-IDF over chunks projected to 128 dimensions by a truncated SVD, cosine in that space.

**Advantages:** Free, no model; joins words that occur together.

**Disadvantages:** Corpus-sized vocabulary; weaker than a trained embedding on short queries.

**Artifacts:**
- [hubofhubs/intelligence/subconscious/context_retriever/dense.py](dense.py)

**Solution id:** [retrieve-context-within-a-token-budget](#retrieve-context-within-a-token-budget) (Retrieve context within a token budget)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### retrieve-context-within-a-token-budget:dense_bge_small

<!-- esoi-base: name=d32ebb01 description=a1298bf3 advantages=36764301 disadvantages=e23f0b69 artifacts=eb8a530a solution_id=f8329745 -->

**Name:** Dense BGE-Small Vectors

**Description:** Cosine over local bge-small vectors of each chunk's first 900 characters, cached on disk by text.

**Advantages:** Finds the topic without the exact word; local, no key.

**Disadvantages:** Needs the model once (about two minutes of embedding per thousand chunks cold); the vectors are larger than the text.

**Artifacts:**
- [hubofhubs/intelligence/subconscious/context_retriever/dense.py](dense.py)

**Solution id:** [retrieve-context-within-a-token-budget](#retrieve-context-within-a-token-budget) (Retrieve context within a token budget)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### retrieve-context-within-a-token-budget:hybrid_rrf

<!-- esoi-base: name=7c29754f description=d6371796 advantages=25c8c51e disadvantages=0d98a8a3 artifacts=5ae9139b solution_id=f8329745 -->

**Name:** BM25F and Dense by Rank Fusion

**Description:** The fielded keyword ranking and the dense ranking fused by reciprocal rank (k = 60).

**Advantages:** Exact names and topics in one list; no score calibration.

**Disadvantages:** Pays for both indexes.

**Artifacts:**
- [hubofhubs/intelligence/subconscious/context_retriever/fusion.py](fusion.py)

**Solution id:** [retrieve-context-within-a-token-budget](#retrieve-context-within-a-token-budget) (Retrieve context within a token budget)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### retrieve-context-within-a-token-budget:feature_rerank

<!-- esoi-base: name=41b113ac description=5f7d348e advantages=dbf68362 disadvantages=f7b82ba2 artifacts=5ae9139b solution_id=f8329745 -->

**Name:** Local Feature Reranker

**Description:** The top 100 of the hybrid plus the neighbours of its best hits, reranked by a fixed linear mix of eleven features (fused rank, BM25, cosine, term cover, name and path matches, import and co-change neighbours, recency, length).

**Advantages:** Reads the import graph and the history; no model; weights written before scoring.

**Disadvantages:** Weights not learned.

**Artifacts:**
- [hubofhubs/intelligence/subconscious/context_retriever/fusion.py](fusion.py)

**Solution id:** [retrieve-context-within-a-token-budget](#retrieve-context-within-a-token-budget) (Retrieve context within a token budget)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### retrieve-context-within-a-token-budget:feature_rerank_no_priors

<!-- esoi-base: name=aa5777e5 description=c07785b3 advantages=2a03fd2b disadvantages=0392b292 artifacts=5ae9139b solution_id=f8329745 -->

**Name:** Feature Reranker Without Priors

**Description:** The same reranker with the link, co-change and recency features off.

**Advantages:** Isolates what non-text priors add.

**Disadvantages:** Throws away structure the corpus has.

**Artifacts:**
- [hubofhubs/intelligence/subconscious/context_retriever/fusion.py](fusion.py)

**Solution id:** [retrieve-context-within-a-token-budget](#retrieve-context-within-a-token-budget) (Retrieve context within a token budget)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### retrieve-context-within-a-token-budget:learned_rerank

<!-- esoi-base: name=ea72cb9c description=b9f1feb4 advantages=23f982eb disadvantages=b9a51329 artifacts=27b90f9a solution_id=f8329745 -->

**Name:** Learned Reranker

**Description:** Logistic regression over the same features, trained on the corpus's own history (past commit subjects as queries, the files they changed as relevant), split in time from the test cases.

**Advantages:** Fits the corpus's own way of asking and of changing together; a consumer trains it on its private labels.

**Disadvantages:** Needs a history; recency is not learned.

**Artifacts:**
- [hubofhubs/intelligence/subconscious/context_retriever/learned.py](learned.py)

**Solution id:** [retrieve-context-within-a-token-budget](#retrieve-context-within-a-token-budget) (Retrieve context within a token budget)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### retrieve-context-within-a-token-budget:abstaining_hybrid

<!-- esoi-base: name=7958ff12 description=fc631405 advantages=45527ddf disadvantages=dfc18d56 artifacts=64ca9284 solution_id=f8329745 -->

**Name:** Hybrid That Can Say Nothing

**Description:** The plain hybrid returning an empty list when its confidence (best cosine and term cover) is under a floor set on validation requests.

**Advantages:** No noise tokens for a request that needs nothing.

**Disadvantages:** A floor can silence a real but oddly worded request.

**Artifacts:**
- [hubofhubs/intelligence/subconscious/context_retriever/abstain.py](abstain.py)

**Solution id:** [retrieve-context-within-a-token-budget](#retrieve-context-within-a-token-budget) (Retrieve context within a token budget)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### retrieve-context-within-a-token-budget:abstaining_learned

<!-- esoi-base: name=4eb04ffb description=bf4d46a6 advantages=50c99cbe disadvantages=9ea7edc8 artifacts=64ca9284 solution_id=f8329745 -->

**Name:** Learned Reranker That Can Say Nothing

**Description:** The learned reranker behind the same confidence floor.

**Advantages:** The ranking and the silence together.

**Disadvantages:** As both.

**Artifacts:**
- [hubofhubs/intelligence/subconscious/context_retriever/abstain.py](abstain.py)

**Solution id:** [retrieve-context-within-a-token-budget](#retrieve-context-within-a-token-budget) (Retrieve context within a token budget)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### retrieve-context-within-a-token-budget:llm_rerank

<!-- esoi-base: name=2f589987 description=ac6910a9 advantages=33e7451e disadvantages=3621a13f artifacts=64ca9284 solution_id=f8329745 uses_solution_ids=204542ee -->

**Name:** Model Reranker

**Description:** A model names the needed ones among the top 30 of the learned reranker (path and 240 characters each). Paid: one call per request; recorded and replayed through a cassette, not run in this repository.

**Advantages:** Reads the request and the candidates together.

**Disadvantages:** Costs money and seconds on every request.

**Artifacts:**
- [hubofhubs/intelligence/subconscious/context_retriever/abstain.py](abstain.py)

**Solution id:** [retrieve-context-within-a-token-budget](#retrieve-context-within-a-token-budget) (Retrieve context within a token budget)

**Uses solution ids:**
- [call-a-vendors-model](../../../world/model_plumbing/vendor_model_caller/SPECS.md#call-a-vendors-model) (Call a vendor's model)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

### retrieve-context-within-a-token-budget:abstaining_recency

<!-- esoi-base: name=7bac130d description=70f41836 advantages=bbfcbb65 disadvantages=5cce7bee artifacts=59187e73 solution_id=f8329745 -->

**Name:** Hybrid That Prefers Newer Items

**Description:** The abstaining hybrid with a recency factor: an item loses up to a fifth of its score by its age relative to the request (half-life 180 days). Reads the item timestamps and the request time; items without them rank as before.

**Advantages:** Newer facts and messages come first.

**Disadvantages:** Older evidence that is still needed gives way to newer, near matches.

**Artifacts:**
- [hubofhubs/intelligence/subconscious/context_retriever/aware.py](aware.py)

**Solution id:** [retrieve-context-within-a-token-budget](#retrieve-context-within-a-token-budget) (Retrieve context within a token budget)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### retrieve-context-within-a-token-budget:abstaining_affinity

<!-- esoi-base: name=bc5b8d94 description=6d3cc45b advantages=48ab2f89 disadvantages=1a011424 artifacts=59187e73 solution_id=f8329745 -->

**Name:** Hybrid with Soft Affinity to the Request's Focus

**Description:** The abstaining hybrid with soft affinity (hubofhubs.intelligence.subconscious.context_retriever.context_cards.affinity_tags): an item at home in the request's focus times 1.3, an item from elsewhere times 0.8, never hidden.

**Advantages:** Prefers the focus yet lets an item from elsewhere answer when it is exactly what the request needs.

**Disadvantages:** Needs the items' home groupings and the request's focus; without them it ranks as before.

**Artifacts:**
- [hubofhubs/intelligence/subconscious/context_retriever/aware.py](aware.py)

**Solution id:** [retrieve-context-within-a-token-budget](#retrieve-context-within-a-token-budget) (Retrieve context within a token budget)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### retrieve-context-within-a-token-budget:abstaining_aware

<!-- esoi-base: name=3fbfc603 description=1ca0cf03 advantages=dac0e2ec disadvantages=120d349f artifacts=59187e73 solution_id=f8329745 -->

**Name:** Hybrid with Recency, Affinity and Supersession

**Description:** Recency and soft affinity together, and of two near-identical items from different times the older one is halved (a fact updated since).

**Advantages:** Uses everything free the metadata offers.

**Disadvantages:** Three small weights written before scoring; a repeated fact that is still needed twice is halved.

**Artifacts:**
- [hubofhubs/intelligence/subconscious/context_retriever/aware.py](aware.py)

**Solution id:** [retrieve-context-within-a-token-budget](#retrieve-context-within-a-token-budget) (Retrieve context within a token budget)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### retrieve-context-within-a-token-budget:abstaining_fenced

<!-- esoi-base: name=376fdd33 description=51b2df1a advantages=8fcba2e8 disadvantages=60787949 artifacts=59187e73 solution_id=f8329745 -->

**Name:** Hybrid Behind a Hard Focus Fence

**Description:** The hard-fence comparison: items outside the request's focus are removed from the candidates, as a scope fence would.

**Advantages:** Nothing from another grouping can appear.

**Disadvantages:** Cannot answer a request whose needed context lives outside its focus.

**Artifacts:**
- [hubofhubs/intelligence/subconscious/context_retriever/aware.py](aware.py)

**Solution id:** [retrieve-context-within-a-token-budget](#retrieve-context-within-a-token-budget) (Retrieve context within a token budget)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### retrieve-context-within-a-token-budget:live_scan

<!-- esoi-base: name=dc7d6372 description=5a6b1bda advantages=eb7a7ef2 disadvantages=42435864 artifacts=59187e73 solution_id=f8329745 -->

**Name:** Scan of the Live Sources

**Description:** The diagnostic bound for source access: no index, every request reads every source and ranks whole files by how often the request's terms occur.

**Advantages:** Always as fresh as the sources; needs no build.

**Disadvantages:** Pays a source call and a record per file on every request: fails the no-full-scan gate by design.

**Artifacts:**
- [hubofhubs/intelligence/subconscious/context_retriever/aware.py](aware.py)

**Solution id:** [retrieve-context-within-a-token-budget](#retrieve-context-within-a-token-budget) (Retrieve context within a token budget)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### retrieve-context-within-a-token-budget:focus_first

<!-- esoi-base: name=cb66c315 description=190b5026 advantages=28eabebc disadvantages=9e8cb631 artifacts=23a00e20 solution_id=f8329745 -->

**Name:** Whole-Item BM25F with the Request's Focus First

**Description:** BM25F over whole items with the request's focus ranked first (soft affinity, ranking only), the scope fence kept, an item flagged as the focus's overview always offered, and the newest items of the focus added when the request touches it; an item from another home appears only when it matches about as well as the best item. Measured through Focus Context.

**Advantages:** Free and local; reads the person's focus; a request with no shared word still starts from the focus overview.

**Disadvantages:** Fixed constants written before any case was scored; a stray shared word brings a home item along.

**Artifacts:**
- [hubofhubs/intelligence/subconscious/context_retriever/focus_first.py](focus_first.py)

**Solution id:** [retrieve-context-within-a-token-budget](#retrieve-context-within-a-token-budget) (Retrieve context within a token budget)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### retrieve-context-within-a-token-budget:hybrid_convex

<!-- esoi-base: name=584f97b5 description=43327d35 advantages=4755a028 disadvantages=c6ab51e5 artifacts=5ae9139b solution_id=f8329745 -->

**Name:** Body BM25 and Dense by Convex Combination

**Description:** The body keyword scores and the dense scores each scaled to 0..1, then mixed 0.7 and 0.3 (weight fixed before scoring).

**Advantages:** Free; keeps how strong a keyword match is which rank fusion discards.

**Disadvantages:** Needs both indexes; one fixed weight not tuned on held-out cases.

**Artifacts:**
- [hubofhubs/intelligence/subconscious/context_retriever/fusion.py](fusion.py)

**Solution id:** [retrieve-context-within-a-token-budget](#retrieve-context-within-a-token-budget) (Retrieve context within a token budget)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### retrieve-context-within-a-token-budget:bm25_body_silent

<!-- esoi-base: name=80dcba96 description=057a1b02 advantages=b8a09e5f disadvantages=f7a5c03e artifacts=f87864d9 solution_id=f8329745 -->

**Name:** BM25 over Chunk Text That Can Say Nothing

**Description:** The plain keyword search with a silence floor learned per corpus from its own past changes: a request whose best score a generic request would also reach gets an empty list.

**Advantages:** Free, local; no noise tokens for a request that needs nothing; a corpus without labelled history ranks exactly as the plain search.

**Disadvantages:** The floor is only as good as the history it learns from and sixteen generic requests; a short real request can be silenced.

**Artifacts:**
- [hubofhubs/intelligence/subconscious/context_retriever/silent.py](silent.py)

**Solution id:** [retrieve-context-within-a-token-budget](#retrieve-context-within-a-token-budget) (Retrieve context within a token budget)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### retrieve-context-within-a-token-budget:bm25_body_silent_capped

<!-- esoi-base: name=c1b29b72 description=8bfa8876 advantages=30e366dd disadvantages=50535c11 artifacts=571d9855 solution_id=f8329745 -->

**Name:** Silent BM25 with a Cap of Units per File

**Description:** The silent keyword search showing at most a few units of one file, the cap learned per corpus on the same past changes as the floor, so the budget a long file would fill goes to the next files.

**Advantages:** Free, local; more distinct files within the same budget; no cap where the history shows no gain.

**Disadvantages:** Labels are per file, so the metric can reward one slice of many files over the right passage of one; the cap learns from the same file-level history.

**Artifacts:**
- [hubofhubs/intelligence/subconscious/context_retriever/capped.py](capped.py)

**Solution id:** [retrieve-context-within-a-token-budget](#retrieve-context-within-a-token-budget) (Retrieve context within a token budget)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### retrieve-context-within-a-token-budget:bm25_contextual_capped

<!-- esoi-base: name=26fc469d description=11ab738a advantages=38dafc78 disadvantages=8d07a635 artifacts=6fb7cf98 solution_id=f8329745 -->

**Name:** Capped Silent BM25 over Contextual Units

**Description:** The capped silent keyword search with each unit indexed together with its file path and its own names and docstring, so a passage that never repeats where it sits can still be found by those words.

**Advantages:** Free, local, extractive (no model writes the context); same budget and cap logic as the selected arm.

**Disadvantages:** Path and title words repeat across every unit of a file, which can lift weak units of a matching file over the right unit of another; judged by file labels and the passage check.

**Artifacts:**
- [hubofhubs/intelligence/subconscious/context_retriever/contextual.py](contextual.py)

**Solution id:** [retrieve-context-within-a-token-budget](#retrieve-context-within-a-token-budget) (Retrieve context within a token budget)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### retrieve-context-within-a-token-budget:bm25_body_silent_trimmed

<!-- esoi-base: name=c4ca3d41 description=ce805db2 advantages=c7433dcb disadvantages=79361513 artifacts=428bdf47 solution_id=f8329745 -->

**Name:** Capped Silent BM25 That Stops at a Share of the Best Score

**Description:** The capped silent keyword search showing only units that score at least a learned share of the request's best score, the share learned per corpus on the same past changes as the floor and the cap, so tokens are cut only where the history shows the needed files are kept.

**Advantages:** Free, local; fewer tokens and less noise per request; no trim where the history shows a loss.

**Disadvantages:** A share learned on past change subjects may not hold for other requests; a weak but needed file just under the bar is lost.

**Artifacts:**
- [hubofhubs/intelligence/subconscious/context_retriever/trimmed.py](trimmed.py)

**Solution id:** [retrieve-context-within-a-token-budget](#retrieve-context-within-a-token-budget) (Retrieve context within a token budget)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### retrieve-context-within-a-token-budget:bm25_body_silent_compact

<!-- esoi-base: name=f89204e5 description=8d2b13c9 advantages=3d6edf14 disadvantages=4713e9f3 artifacts=a5790a06 solution_id=f8329745 -->

**Name:** Capped Silent BM25 Shown Without Blank and Comment Lines

**Description:** The selected capped silent keyword search with the same ranking, floor and cap, whose shown units drop blank lines and, in Python, comment-only lines, so the same token budget carries more of what was found.

**Advantages:** Free, local; ranking unchanged; fewer tokens per unit, so more units fit the budget.

**Disadvantages:** A comment that holds the answer is not shown; the passage check reads whole units, so a passage on a comment line would be counted as shown.

**Artifacts:**
- [hubofhubs/intelligence/subconscious/context_retriever/compact.py](compact.py)

**Solution id:** [retrieve-context-within-a-token-budget](#retrieve-context-within-a-token-budget) (Retrieve context within a token budget)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### retrieve-context-within-a-token-budget:bm25_compact_trimmed

<!-- esoi-base: name=8ba85202 description=63bb4860 advantages=c1ec6499 disadvantages=5f6a1222 artifacts=db72bc53 solution_id=f8329745 -->

**Name:** Capped Silent BM25 Trimmed at a Learned Score Share and Shown Compacted

**Description:** The capped silent keyword search showing only units that reach a learned share of the best score, each shown without blank lines and, in Python, comment-only lines; the share is learned under that compacted display.

**Advantages:** Free, local; cuts tokens outside what a request needs by the trim while compacted units let the budget carry more of what is kept.

**Disadvantages:** A comment that holds the answer is not shown; a trim learned on past changes may cut a unit a new request needs.

**Artifacts:**
- [hubofhubs/intelligence/subconscious/context_retriever/compact_trimmed.py](compact_trimmed.py)

**Solution id:** [retrieve-context-within-a-token-budget](#retrieve-context-within-a-token-budget) (Retrieve context within a token budget)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### retrieve-context-within-a-token-budget:bm25_compact_dedent

<!-- esoi-base: name=0aad883e description=d5a4df7d advantages=e2a13101 disadvantages=27e0bb8d artifacts=95d5c110 solution_id=f8329745 -->

**Name:** Capped Silent BM25 Shown Compacted and Dedented

**Description:** The compact capped silent keyword search with the same ranking, floor and cap, whose shown units also drop the indentation all their lines share, so a method is shown from its own margin and the same token budget carries more of what was found.

**Advantages:** Free, local; ranking unchanged; relative indentation kept, so code reads the same; fewer tokens per unit for methods and nested code.

**Disadvantages:** The reader no longer sees how deep a unit sat in its file (a method looks like a top-level function); a comment that holds the answer is still not shown.

**Artifacts:**
- [hubofhubs/intelligence/subconscious/context_retriever/compact_dedent.py](compact_dedent.py)

**Solution id:** [retrieve-context-within-a-token-budget](#retrieve-context-within-a-token-budget) (Retrieve context within a token budget)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### retrieve-context-within-a-token-budget:bm25_dedent_trimmed

<!-- esoi-base: name=330ff556 description=1c93a2fd advantages=bd5c7942 disadvantages=05f8bfe2 artifacts=f4352a8e solution_id=f8329745 -->

**Name:** Capped Silent BM25 Trimmed at a Learned Score Share and Shown Dedented

**Description:** The capped silent keyword search showing only units that reach a learned share of the best score, each shown without blank lines, Python comment-only lines and the indentation all its lines share; the share is learned under that display.

**Advantages:** Free, local; the trim cuts tokens outside what a request needs and the dedented display makes each kept unit cheaper.

**Disadvantages:** A comment that holds the answer is not shown; a trim learned on past changes may cut a unit a new request needs; a method looks like a top-level function.

**Artifacts:**
- [hubofhubs/intelligence/subconscious/context_retriever/dedent_trimmed.py](dedent_trimmed.py)

**Solution id:** [retrieve-context-within-a-token-budget](#retrieve-context-within-a-token-budget) (Retrieve context within a token budget)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### retrieve-context-within-a-token-budget:bm25_outline_tail

<!-- esoi-base: name=ef854114 description=f6dec082 advantages=66dfada3 disadvantages=0f58cf29 artifacts=21c18d65 solution_id=f8329745 -->

**Name:** Compact Dedented Capped Silent BM25 with an Outline Tail

**Description:** The compact dedented capped silent keyword search that shows its first four units in full and every later code unit only by its signature lines and the first line of its docstring.

**Advantages:** Free, local; the same budget names more files and shows far fewer tokens, a pointer an agent that can open files follows.

**Disadvantages:** A unit past the first four shows no body, so the changed lines of a needed file are often not shown; the file-level metric credits a named file all the same.

**Artifacts:**
- [hubofhubs/intelligence/subconscious/context_retriever/outline_tail.py](outline_tail.py)

**Solution id:** [retrieve-context-within-a-token-budget](#retrieve-context-within-a-token-budget) (Retrieve context within a token budget)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### retrieve-context-within-a-token-budget:bm25_file_evidence

<!-- esoi-base: name=9bcadfc5 description=d333d01d advantages=644b22ec disadvantages=90f5b640 artifacts=b318a341 solution_id=f8329745 -->

**Name:** Capped Silent BM25 with Files Ordered by Summed Evidence

**Description:** The selected capped silent search with files ordered by the sum of their kept units' scores instead of their best unit, so a file the request touches in several places comes first.

**Advantages:** Free, local; no new constant; same units, floor and cap as the selected arm, only the order changes.

**Disadvantages:** Favours long files with many weak matches over a short file with one strong match.

**Artifacts:**
- [hubofhubs/intelligence/subconscious/context_retriever/file_evidence.py](file_evidence.py)

**Solution id:** [retrieve-context-within-a-token-budget](#retrieve-context-within-a-token-budget) (Retrieve context within a token budget)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### retrieve-context-within-a-token-budget:bm25_unit_coverage

<!-- esoi-base: name=be26b33d description=f2d92683 advantages=c70f2324 disadvantages=68f299cd artifacts=da1e31ef solution_id=f8329745 -->

**Name:** Capped Silent BM25 That Shows the Unit Covering Most Request Words

**Description:** The selected capped silent search with the same floor, cap and file order, whose kept units of a file are the ones holding the most distinct request words, so the part of a file the whole request is about is shown rather than one strong name match.

**Advantages:** Free, local; no new constant; acts inside a needed file, where the passage-aware metric shows the cap loses.

**Disadvantages:** A short unit naming every request word once can displace the long unit that holds the change; ranking signal inside a file is coarser than the score.

**Artifacts:**
- [hubofhubs/intelligence/subconscious/context_retriever/unit_coverage.py](unit_coverage.py)

**Solution id:** [retrieve-context-within-a-token-budget](#retrieve-context-within-a-token-budget) (Retrieve context within a token budget)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### retrieve-context-within-a-token-budget:bm25_capped_outline

<!-- esoi-base: name=186b160e description=9dd505a3 advantages=99fac2f6 disadvantages=fd8d30fb artifacts=41179f5f solution_id=f8329745 -->

**Name:** Capped Silent BM25 with an Outline Tail on Its Own Units

**Description:** The selected capped silent search with the same units, ranking, floor and cap, whose units past the first four are shown only by their signature lines and the first line of their docstring.

**Advantages:** Free, local; no new constant; tells whether the token cut alone keeps the passes of the selected cap, at fewer shown tokens a passing case.

**Disadvantages:** A unit past the first four shows no body, so a changed line in a tail unit is not shown and the passage-aware metric does not credit it.

**Artifacts:**
- [hubofhubs/intelligence/subconscious/context_retriever/capped_outline.py](capped_outline.py)

**Solution id:** [retrieve-context-within-a-token-budget](#retrieve-context-within-a-token-budget) (Retrieve context within a token budget)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### retrieve-context-within-a-token-budget:bm25_capped_outline_rare

<!-- esoi-base: name=09603eb5 description=e8223c1a advantages=7a55de19 disadvantages=291843af artifacts=ce35586a solution_id=f8329745 -->

**Name:** Capped Outline Search That Keeps the Rarest Request Word's Units in Full

**Description:** The capped outline search with the same units, ranking, floor, cap and outline tail, except that a tail unit holding the request's rarest word (highest inverse document frequency) is shown in full.

**Advantages:** Free, local; no new constant; aims to recover the changed lines the outline tail hides, which the passage-aware metric credits.

**Disadvantages:** Costs more shown tokens than the outline tail whenever the rarest word sits in a tail unit; one word decides, so a rare but unhelpful word spends budget.

**Artifacts:**
- [hubofhubs/intelligence/subconscious/context_retriever/capped_outline_rare.py](capped_outline_rare.py)

**Solution id:** [retrieve-context-within-a-token-budget](#retrieve-context-within-a-token-budget) (Retrieve context within a token budget)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### retrieve-context-within-a-token-budget:bm25_capped_outline_novel

<!-- esoi-base: name=40e29ee3 description=302a9280 advantages=86211e5b disadvantages=1553251d artifacts=719e92ef solution_id=f8329745 -->

**Name:** Capped Outline Search That Keeps Each Request Word's First Tail Unit in Full

**Description:** The capped outline search with the same units, ranking, floor, cap and outline tail, except that a tail unit holding a request word that no unit shown in full holds yet is shown in full.

**Advantages:** Free, local; no new constant; gives every request word one full view, so a changed line on a word the full units miss stays visible.

**Disadvantages:** Costs more shown tokens than the outline tail on requests with many words; a common request word can unlock a long unit.

**Artifacts:**
- [hubofhubs/intelligence/subconscious/context_retriever/capped_outline_novel.py](capped_outline_novel.py)

**Solution id:** [retrieve-context-within-a-token-budget](#retrieve-context-within-a-token-budget) (Retrieve context within a token budget)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### retrieve-context-within-a-token-budget:bm25_capped_outline_fallback

<!-- esoi-base: name=f4d04c61 description=4b1ede2c advantages=c5def3f8 disadvantages=36f8f6c9 artifacts=9f0d7f2d solution_id=f8329745 -->

**Name:** Capped Search That Fills the Room Left with Outlines

**Description:** The selected capped silent search with the same units, ranking, floor and cap, then the room the cap leaves filled with the outlines of the code units it passed over, in rank order.

**Advantages:** Free, local; no new constant; every unit the cap shows is shown in full, so the changed lines it shows stay visible, and the room it leaves names more files.

**Disadvantages:** Shows more tokens than the cap and the outline arms, since it adds to the cap's own pick; outlines of files the request does not need count as noise.

**Artifacts:**
- [hubofhubs/intelligence/subconscious/context_retriever/capped_outline_fallback.py](capped_outline_fallback.py)

**Solution id:** [retrieve-context-within-a-token-budget](#retrieve-context-within-a-token-budget) (Retrieve context within a token budget)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### retrieve-context-within-a-token-budget:bm25_capped_outline_newfile

<!-- esoi-base: name=450f41b6 description=07dd7007 advantages=88d525b2 disadvantages=f56c6223 artifacts=70303e28 solution_id=f8329745 -->

**Name:** Capped Search That Outlines Only Files Not Yet Shown

**Description:** The selected capped silent search with the same units, ranking, floor and cap, then the room the cap leaves filled with the outline of the best passed-over code unit of each file nothing shown names yet, in rank order.

**Advantages:** Free, local; no new constant; spends the room on naming new files, so it aims at the fallback search's passes at fewer shown tokens and less noise.

**Disadvantages:** A second unit of a file already shown is never outlined, so a needed function that sits beside a shown one in the same file is named only by its file.

**Artifacts:**
- [hubofhubs/intelligence/subconscious/context_retriever/capped_outline_newfile.py](capped_outline_newfile.py)

**Solution id:** [retrieve-context-within-a-token-budget](#retrieve-context-within-a-token-budget) (Retrieve context within a token budget)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### retrieve-context-within-a-token-budget:bm25_capped_outline_floor

<!-- esoi-base: name=3fa11a64 description=15803a4a advantages=9766675b disadvantages=66ba5a0c artifacts=5f85328d solution_id=f8329745 -->

**Name:** Fallback Outline Search with a Per-Unit Floor

**Description:** The fallback outline search (the selected cap's pick in full, then outlines in the room it leaves) walked only over units that score at least the silence floor the arm learned for the whole request.

**Advantages:** Free, local; no new constant: the floor that decides whether to answer also decides which units are worth showing, so weak matches in files no request needs stop filling the budget (81 percent of the fallback's shown tokens sit in such files).

**Disadvantages:** A needed unit that scores under the floor is no longer shown, even when room is left; a corpus with too little history has no floor and gains nothing.

**Artifacts:**
- [hubofhubs/intelligence/subconscious/context_retriever/capped_outline_floor.py](capped_outline_floor.py)

**Solution id:** [retrieve-context-within-a-token-budget](#retrieve-context-within-a-token-budget) (Retrieve context within a token budget)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### retrieve-context-within-a-token-budget:bm25_capped_outline_floorfile

<!-- esoi-base: name=7adc53d0 description=488600c3 advantages=e7df4363 disadvantages=1f4a201b artifacts=672e91f9 solution_id=f8329745 -->

**Name:** Fallback Outline Search with a Per-File Floor

**Description:** The floor outline search walked over the units at or over the learned silence floor plus every unit of a file that holds one: the floor picks files, not single units.

**Advantages:** Free, local; no new constant: keeps the floor arm's cut of weak matches in files no request needs, and gives back the needed passages that sit under the floor beside a strong match in the same file.

**Disadvantages:** Shows more tokens than the floor arm where a strong file has many weak units; a needed file with no unit over the floor is still not shown.

**Artifacts:**
- [hubofhubs/intelligence/subconscious/context_retriever/capped_outline_floorfile.py](capped_outline_floorfile.py)

**Solution id:** [retrieve-context-within-a-token-budget](#retrieve-context-within-a-token-budget) (Retrieve context within a token budget)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### retrieve-context-within-a-token-budget:bm25_capped_outline_floorpath

<!-- esoi-base: name=5589ea0e description=5d906e21 advantages=6ad4772f disadvantages=f7e48573 artifacts=91f97d42 solution_id=f8329745 -->

**Name:** Fallback Outline Search with a Floor and Named Files

**Description:** The floor outline search walked over the units at or over the learned silence floor plus every unit of a file whose path shares a word with the request: the request's own words admit a file the floor would drop.

**Advantages:** Free, local; no new constant: keeps the floor arm's cut of weak matches in files nobody names, and gives back a needed file whose units all score under the floor when the request names it.

**Disadvantages:** A common word in the request (a folder name such as tests) admits every file under that path, so it can show more noise than the floor arm; a needed file the request does not name is still dropped.

**Artifacts:**
- [hubofhubs/intelligence/subconscious/context_retriever/capped_outline_floorpath.py](capped_outline_floorpath.py)

**Solution id:** [retrieve-context-within-a-token-budget](#retrieve-context-within-a-token-budget) (Retrieve context within a token budget)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### retrieve-context-within-a-token-budget:bm25_capped_outline_floorpathrare

<!-- esoi-base: name=8f1fdb3c description=f101e7c2 advantages=0b947628 disadvantages=80bd1086 artifacts=26a84a21 solution_id=f8329745 -->

**Name:** Fallback Outline Search with a Floor and Rare Named Files

**Description:** The floor outline search walked over the units at or over the learned silence floor plus every unit of a file whose path shares a rare word with the request (fewer paths hold the word than the mean path word), so a request naming a specific file still sees it.

**Advantages:** Free, local; no new constant: the rarity cut is the corpus's own mean path-word frequency, so a common folder word no longer readmits every file under it.

**Disadvantages:** A request that names a file only by a common word loses it again, and a needed file the request does not name is still dropped.

**Artifacts:**
- [hubofhubs/intelligence/subconscious/context_retriever/capped_outline_floorpathrare.py](capped_outline_floorpathrare.py)

**Solution id:** [retrieve-context-within-a-token-budget](#retrieve-context-within-a-token-budget) (Retrieve context within a token budget)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### retrieve-context-within-a-token-budget:bm25_capped_outline_floorkind

<!-- esoi-base: name=6c7b75f2 description=44ac4e90 advantages=0917df89 disadvantages=03e8d6da artifacts=63ee2da2 solution_id=f8329745 -->

**Name:** Fallback Outline Search with a Floor per File Kind

**Description:** The rare named file floor outline search with the floor a unit must reach to be shown learned per file kind (its extension), by the silence floor rule applied to that kind alone, so code and notes each get the floor their own past changes justify.

**Advantages:** Free, local; no new constant: each kind floor is learned the way the silence floor is, and a kind with too few past changes keeps the whole request floor.

**Disadvantages:** Kinds are extensions, so two kinds of notes with one extension share a floor; learning a floor per kind costs one more pass over the past changes when the corpus is prepared.

**Artifacts:**
- [hubofhubs/intelligence/subconscious/context_retriever/capped_outline_floorkind.py](capped_outline_floorkind.py)

**Solution id:** [retrieve-context-within-a-token-budget](#retrieve-context-within-a-token-budget) (Retrieve context within a token budget)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### retrieve-context-within-a-token-budget:bm25_capped_outline_floorgeneric

<!-- esoi-base: name=d31a10d8 description=0b38bf4f advantages=387c9b2d disadvantages=962707fc artifacts=3d5f987c solution_id=f8329745 -->

**Name:** Floor Outline Search That Stays Silent in a Corpus with No History

**Description:** The per-kind floor outline search where a corpus with too few labelled past changes gets the floor just over the best score any generic request reaches in it, so a request matched no better than a request that needs nothing gets nothing.

**Advantages:** Free, local; no new constant: the silence rule's generic half without its evidence half; memory corpora, which have no history, finally get a silence floor.

**Disadvantages:** With no history there is no recall evidence, so a real request that scores no better than the best generic request is silenced; a corpus with history is unchanged.

**Artifacts:**
- [hubofhubs/intelligence/subconscious/context_retriever/capped_outline_floorgeneric.py](capped_outline_floorgeneric.py)

**Solution id:** [retrieve-context-within-a-token-budget](#retrieve-context-within-a-token-budget) (Retrieve context within a token budget)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### retrieve-context-within-a-token-budget:bm25_capped_outline_floorself

<!-- esoi-base: name=ea292247 description=6908b967 advantages=483ee6d2 disadvantages=a16f85e6 artifacts=48ded484 solution_id=f8329745 -->

**Name:** Floor Outline Search That Learns a Silence Floor from the Corpus's Own Files

**Description:** The per-kind floor outline search where a corpus with too few labelled past changes learns its floor by the silence rule, with the opening line of each of its files as a request that must show that file and the generic requests as requests that need nothing.

**Advantages:** Free, local; no new constant: the floor never sits above where the corpus's own files are still found, so it should keep answerable requests the generic-only floor lost.

**Disadvantages:** An opening line is easier to match than a real request because it sits in its own file, so the floor can come out too high; a corpus with history is unchanged.

**Artifacts:**
- [hubofhubs/intelligence/subconscious/context_retriever/capped_outline_floorself.py](capped_outline_floorself.py)

**Solution id:** [retrieve-context-within-a-token-budget](#retrieve-context-within-a-token-budget) (Retrieve context within a token budget)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### retrieve-context-within-a-token-budget:bm25_capped_outline_floorturn

<!-- esoi-base: name=b9cb81e4 description=576b6304 advantages=2e27c24a disadvantages=f6bf9882 artifacts=74be70c6 solution_id=f8329745 -->

**Name:** Floor Outline Search That Learns a Silence Floor from Each File Asking for the Next

**Description:** The per-kind floor outline search where a corpus with too few labelled past changes learns its floor by the silence rule, with the opening line of each file as a request whose answer is the next file in its folder (a turn and the reply after it), scored with the asking file left out, and the generic requests as requests that need nothing.

**Advantages:** Free, local; no new constant: a request never finds its own words, so the floor is learned on what a real question to the corpus scores.

**Disadvantages:** Assumes the next file in a folder answers the one before it, true of a conversation and weaker for notes; a corpus with history is unchanged.

**Artifacts:**
- [hubofhubs/intelligence/subconscious/context_retriever/capped_outline_floorturn.py](capped_outline_floorturn.py)

**Solution id:** [retrieve-context-within-a-token-budget](#retrieve-context-within-a-token-budget) (Retrieve context within a token budget)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### retrieve-context-within-a-token-budget:bm25_capped_outline_floorpathrare_compact

<!-- esoi-base: name=94d40a04 description=12e9b410 advantages=cb557337 disadvantages=6f8e6a73 artifacts=5f575df6 solution_id=f8329745 -->

**Name:** Rare Named File Floor Search Shown Without Blank and Comment Lines

**Description:** The rare named file floor outline search with the same ranking, floor, named files, cap and outline fill, whose full units are shown and charged without blank lines and Python comment-only lines, so the same pick costs fewer tokens and the room freed goes to more outlines.

**Advantages:** Free, local; no new constant; ranking and kept set unchanged, so it targets tokens per passing case alone.

**Disadvantages:** A comment line that held the needed words is no longer shown; the outline fill may change when full units shrink.

**Artifacts:**
- [hubofhubs/intelligence/subconscious/context_retriever/capped_outline_floorpathrare_compact.py](capped_outline_floorpathrare_compact.py)

**Solution id:** [retrieve-context-within-a-token-budget](#retrieve-context-within-a-token-budget) (Retrieve context within a token budget)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### retrieve-context-within-a-token-budget:bm25_capped_outline_floorpathrare_stop

<!-- esoi-base: name=19495290 description=f1bbdcac advantages=ec29f79a disadvantages=8610a342 artifacts=9d1bd387 solution_id=f8329745 -->

**Name:** Rare Named File Floor Search Whose Outline Fill Stops Once the Request Words are Shown

**Description:** The rare named file floor outline search with the same ranking, floor, named files, cap and full units, whose outline fill stops as soon as the shown units hold every word of the request, so room the answer never uses is not spent.

**Advantages:** Free, local; no new constant; shows a prefix of the rare arm, so it targets tokens per passing case alone and cannot refill freed room.

**Disadvantages:** A request whose words all appear in the first unit gets no outlines, so a needed file named only by an outline is no longer shown.

**Artifacts:**
- [hubofhubs/intelligence/subconscious/context_retriever/capped_outline_floorpathrare_stop.py](capped_outline_floorpathrare_stop.py)

**Solution id:** [retrieve-context-within-a-token-budget](#retrieve-context-within-a-token-budget) (Retrieve context within a token budget)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### retrieve-context-within-a-token-budget:bm25_capped_outline_floorpathrare_memcap

<!-- esoi-base: name=68681204 description=22a1058c advantages=aed0d4c1 disadvantages=9735d85f artifacts=39cc239b solution_id=f8329745 -->

**Name:** Rare Named File Floor Search with a Mean Units per File Cap Where No Cap Can Be Learned

**Description:** The rare named file floor outline search with the same ranking, floor, named files and outline fill; a corpus with too little labelled history to learn a cap (memory sessions, a new folder) caps each file at its own mean units per file, so one long file no longer fills the whole budget.

**Advantages:** Free, local; no new constant; leaves every corpus with a learned cap unchanged, so it moves only the requests that had no cap.

**Disadvantages:** A memory request whose answer sits in many units of one long session file loses the units past the mean.

**Artifacts:**
- [hubofhubs/intelligence/subconscious/context_retriever/capped_outline_floorpathrare_memcap.py](capped_outline_floorpathrare_memcap.py)

**Solution id:** [retrieve-context-within-a-token-budget](#retrieve-context-within-a-token-budget) (Retrieve context within a token budget)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### retrieve-context-within-a-token-budget:bm25_capped_outline_floorpathrare_gap

<!-- esoi-base: name=0e0c832c description=c0e3af86 advantages=e2ed8c1e disadvantages=037c79ef artifacts=063ba5a0 solution_id=f8329745 -->

**Name:** Rare Named File Floor Search That Stops at the Largest Score Drop Where No Floor Can Be Learned

**Description:** The rare named file floor outline search with the same ranking, floor, cap, named files and outline fill; a corpus with too little labelled history to learn a silence floor (memory sessions, a new folder) is walked only down to the largest fall in score between neighbouring ranked units, so weak matches no longer fill the budget.

**Advantages:** Free, local; no new constant; leaves every corpus with a learned floor unchanged, so it moves only the requests that had no floor.

**Disadvantages:** A memory request whose answer sits below a sharp fall after one strong match loses it; it still never stays silent.

**Artifacts:**
- [hubofhubs/intelligence/subconscious/context_retriever/capped_outline_floorpathrare_gap.py](capped_outline_floorpathrare_gap.py)

**Solution id:** [retrieve-context-within-a-token-budget](#retrieve-context-within-a-token-budget) (Retrieve context within a token budget)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### retrieve-context-within-a-token-budget:bm25_capped_outline_floorpathrare_filegap

<!-- esoi-base: name=37504923 description=dc2d1cd9 advantages=e2ed8c1e disadvantages=f697c0b3 artifacts=ee023646 solution_id=f8329745 -->

**Name:** Rare Named File Floor Search That Keeps the Files Above the Largest Drop Between File Scores Where No Floor Can Be Learned

**Description:** The rare named file floor outline search with the same ranking, floor, cap, named files and outline fill; a corpus with too little labelled history to learn a silence floor (memory sessions, a new folder) ranks each file by its best unit and walks only the files above the largest fall between neighbouring file scores, so a second session the answer needs is kept with the first.

**Advantages:** Free, local; no new constant; leaves every corpus with a learned floor unchanged, so it moves only the requests that had no floor.

**Disadvantages:** A file whose best unit sits below a sharp fall after the leading files is lost; it still never stays silent.

**Artifacts:**
- [hubofhubs/intelligence/subconscious/context_retriever/capped_outline_floorpathrare_filegap.py](capped_outline_floorpathrare_filegap.py)

**Solution id:** [retrieve-context-within-a-token-budget](#retrieve-context-within-a-token-budget) (Retrieve context within a token budget)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### retrieve-context-within-a-token-budget:bm25_capped_outline_floorpathrare_focus

<!-- esoi-base: name=c7b9eba3 description=72fb8728 advantages=3321d3d9 disadvantages=065fef5c artifacts=a015c86c solution_id=f8329745 -->

**Name:** Outline Search with Full Units Only Near the Leading File

**Description:** The rare named file floor outline search whose full units belong to the leading file, the files it imports or is imported by, and the files the request names by a rare path word; every other file the cap would show in full is outlined, so the room goes to naming more files.

**Advantages:** Free, local; no new constant: aims at the 45 percent of shown tokens that sit in full units of files nothing needs.

**Disadvantages:** A needed file that is neither the leading file nor linked to it is shown as an outline only, so a request that needs two unrelated files loses the second one in full.

**Artifacts:**
- [hubofhubs/intelligence/subconscious/context_retriever/capped_outline_floorpathrare_focus.py](capped_outline_floorpathrare_focus.py)

**Solution id:** [retrieve-context-within-a-token-budget](#retrieve-context-within-a-token-budget) (Retrieve context within a token budget)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### retrieve-context-within-a-token-budget:vector

<!-- esoi-base: name=66e6e684 description=6deae4f9 advantages=18cb20dc disadvantages=e7fba381 artifacts=aab25801 solution_id=f8329745 uses_solution_ids=5aae81fe -->

**Name:** Semantic Card Retrieval

**Description:** Searches a vector store with the task text and optionally several model-generated queries in parallel, optionally has a model review the hits, applies a raw-similarity confidence floor so an unrelated query returns nothing, resolves card references fresh, and renders survivors in a stable order by card id so prompt caches stay valid.

**Advantages:** Finds paraphrased and conceptual matches, abstains on unrelated queries, and works with any vector store behind the protocol.

**Disadvantages:** Needs an embedder and index, the agentic variants add model calls and latency, and a card is embedded from its beginning so facts deep inside a long card can be missed. Its call is the assembler one (assemble a task text into a rendered context), not the retrieve call of the units-and-ranking arms; a consumer that wires a ContextAssembler selects it by name.

**Artifacts:**
- [hubofhubs/intelligence/subconscious/context_retriever/assemblers/vector_assembler.py](assemblers/vector_assembler.py)

**Solution id:** [retrieve-context-within-a-token-budget](#retrieve-context-within-a-token-budget) (Retrieve context within a token budget)

**Uses solution ids:**
- [write-search-queries-for-a-task](#write-search-queries-for-a-task) (Write search queries for a task)
- [choose-relevant-candidates-for-a-task](#choose-relevant-candidates-for-a-task) (Choose relevant candidates for a task)
- [describe-what-a-task-touches](#describe-what-a-task-touches) (Describe what a task touches)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

### retrieve-context-within-a-token-budget:bm25

<!-- esoi-base: name=4db204f5 description=03ea40e6 advantages=8a3330ff disadvantages=b35188b0 artifacts=d54dd76c solution_id=f8329745 uses_solution_ids=68879bd6 -->

**Name:** Exact-Content BM25 Arm

**Description:** Indexes the actual text of files in a corpus with BM25, refreshing only files whose hash changed, and optionally has a model generate several keyword queries that are searched in parallel and merged by best score per path.

**Advantages:** Finds rare identifiers and exact phrases that neither card summaries nor embeddings contain, and updates itself cheaply.

**Disadvantages:** Needs an optional dependency and indexes whole file bodies, so memory and build time grow with the corpus. It matches words, not meaning, and is not part of the measured default path. Its call is the assembler one (assemble a task text into a rendered context), not the retrieve call of the units-and-ranking arms; a consumer that wires a ContextAssembler selects it by name.

**Artifacts:**
- [hubofhubs/intelligence/subconscious/context_retriever/assemblers/bm25_store.py](assemblers/bm25_store.py)

**Solution id:** [retrieve-context-within-a-token-budget](#retrieve-context-within-a-token-budget) (Retrieve context within a token budget)

**Uses solution ids:**
- [write-keyword-queries-for-a-task](#write-keyword-queries-for-a-task) (Write keyword queries for a task)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

### write-search-queries-for-a-task:formed_prompt

<!-- esoi-base: name=47590202 description=5ca2de8e advantages=74ed70bb disadvantages=cced3b90 artifacts=aab25801 solution_id=f90a9677 uses_solution_ids=2b58f6fd -->

**Name:** Formed Prompt

**Description:** The prompt is formed from this solution's own row and knowledge by the core, with the data given and the asked slot read in the standard reply.

**Advantages:** The wording lives in the record and its knowledge, not in code; a consumer changes it by a record, never by a template of its own.

**Disadvantages:** A few dozen more tokens than the hand-written prompt for the standard reply, and the reply is JSON rather than plain lines.

**Artifacts:**
- [hubofhubs/intelligence/subconscious/context_retriever/assemblers/vector_assembler.py](assemblers/vector_assembler.py)

**Solution id:** [write-search-queries-for-a-task](#write-search-queries-for-a-task) (Write search queries for a task)

**Uses solution ids:**
- [form-a-prompt-from-its-solution](../../../world/model_plumbing/solution_prompts/SPECS.md#form-a-prompt-from-its-solution) (Form a prompt from its solution)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

### write-keyword-queries-for-a-task:formed_prompt

<!-- esoi-base: name=47590202 description=5ca2de8e advantages=74ed70bb disadvantages=cced3b90 artifacts=d54dd76c solution_id=68879bd6 uses_solution_ids=2b58f6fd -->

**Name:** Formed Prompt

**Description:** The prompt is formed from this solution's own row and knowledge by the core, with the data given and the asked slot read in the standard reply.

**Advantages:** The wording lives in the record and its knowledge, not in code; a consumer changes it by a record, never by a template of its own.

**Disadvantages:** A few dozen more tokens than the hand-written prompt for the standard reply, and the reply is JSON rather than plain lines.

**Artifacts:**
- [hubofhubs/intelligence/subconscious/context_retriever/assemblers/bm25_store.py](assemblers/bm25_store.py)

**Solution id:** [write-keyword-queries-for-a-task](#write-keyword-queries-for-a-task) (Write keyword queries for a task)

**Uses solution ids:**
- [form-a-prompt-from-its-solution](../../../world/model_plumbing/solution_prompts/SPECS.md#form-a-prompt-from-its-solution) (Form a prompt from its solution)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

### choose-relevant-candidates-for-a-task:formed_prompt

<!-- esoi-base: name=47590202 description=5ca2de8e advantages=74ed70bb disadvantages=cced3b90 artifacts=aab25801 solution_id=b92ee8df uses_solution_ids=2b58f6fd -->

**Name:** Formed Prompt

**Description:** The prompt is formed from this solution's own row and knowledge by the core, with the data given and the asked slot read in the standard reply.

**Advantages:** The wording lives in the record and its knowledge, not in code; a consumer changes it by a record, never by a template of its own.

**Disadvantages:** A few dozen more tokens than the hand-written prompt for the standard reply, and the reply is JSON rather than plain lines.

**Artifacts:**
- [hubofhubs/intelligence/subconscious/context_retriever/assemblers/vector_assembler.py](assemblers/vector_assembler.py)

**Solution id:** [choose-relevant-candidates-for-a-task](#choose-relevant-candidates-for-a-task) (Choose relevant candidates for a task)

**Uses solution ids:**
- [form-a-prompt-from-its-solution](../../../world/model_plumbing/solution_prompts/SPECS.md#form-a-prompt-from-its-solution) (Form a prompt from its solution)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

### describe-what-a-task-touches:formed_prompt

<!-- esoi-base: name=47590202 description=5ca2de8e advantages=74ed70bb disadvantages=cced3b90 artifacts=aab25801 solution_id=9441c55c uses_solution_ids=2b58f6fd -->

**Name:** Formed Prompt

**Description:** The prompt is formed from this solution's own row and knowledge by the core, with the data given and the asked slot read in the standard reply.

**Advantages:** The wording lives in the record and its knowledge, not in code; a consumer changes it by a record, never by a template of its own.

**Disadvantages:** A few dozen more tokens than the hand-written prompt for the standard reply, and the reply is JSON rather than plain lines.

**Artifacts:**
- [hubofhubs/intelligence/subconscious/context_retriever/assemblers/vector_assembler.py](assemblers/vector_assembler.py)

**Solution id:** [describe-what-a-task-touches](#describe-what-a-task-touches) (Describe what a task touches)

**Uses solution ids:**
- [form-a-prompt-from-its-solution](../../../world/model_plumbing/solution_prompts/SPECS.md#form-a-prompt-from-its-solution) (Form a prompt from its solution)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

### find-what-records-say-about-a-need:formed_prompt

<!-- esoi-base: name=47590202 description=5ca2de8e advantages=74ed70bb disadvantages=cced3b90 artifacts=9df9cb48 solution_id=2b1bf343 uses_solution_ids=2b58f6fd -->

**Name:** Formed Prompt

**Description:** The prompt is formed from this solution's own row and knowledge by the core, with the data given and the asked slot read in the standard reply.

**Advantages:** The wording lives in the record and its knowledge, not in code; a consumer changes it by a record, never by a template of its own.

**Disadvantages:** A few dozen more tokens than the hand-written prompt for the standard reply, and the reply is JSON rather than plain lines.

**Artifacts:**
- [hubofhubs/intelligence/subconscious/context_retriever/assemblers/digest_by_need.py](assemblers/digest_by_need.py)

**Solution id:** [find-what-records-say-about-a-need](#find-what-records-say-about-a-need) (Find what records say about a need)

**Uses solution ids:**
- [form-a-prompt-from-its-solution](../../../world/model_plumbing/solution_prompts/SPECS.md#form-a-prompt-from-its-solution) (Form a prompt from its solution)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

### retrieve-context-within-a-token-budget:bm25_capped_outline_floorpathrare_memcap_late

<!-- esoi-base: name=5f99b79d description=4811dd7f advantages=929667b9 disadvantages=690ac48a artifacts=ae26bf05 solution_id=f8329745 -->

**Name:** Keyword Candidates Reordered by a Small Late-Interaction Model

**Description:** The selected search with the same units, silence floor, per-file cap and budget fill; its candidates are reordered by answerai-colbert-small-v1 run locally (Apache-2.0, about 130 MB).

**Advantages:** No key and no paid call; a candidate that answers the request can rise over one that only repeats its words.

**Disadvantages:** Needs the model once and adds local time to every request; the model reads only the opening of a candidate and of a request. On a sample of the cases it passed no more than the selected arm and took far longer than the time budget on a CPU.

**Artifacts:**
- [hubofhubs/intelligence/subconscious/context_retriever/capped_outline_floorpathrare_memcap_late.py](capped_outline_floorpathrare_memcap_late.py)

**Solution id:** [retrieve-context-within-a-token-budget](#retrieve-context-within-a-token-budget) (Retrieve context within a token budget)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

## Metrics

### Metric for Retrieve context within a token budget

<!-- esoi-base: purpose=856e1253 limitations=13fd8892 cascading_conditionals=e197152e formula=9d49b0e4 cascading_conditionals_when=496d8de4 solution_ids=f8329745 measuring_solution_ids=b3bcafd0 ideal_ids=b53ec256 command=effb0f0b parent_metric_ids=013f242c -->

**Metric id:** metric-context-retriever · **Measures:** [retrieve-context-within-a-token-budget](#retrieve-context-within-a-token-budget)

**Formula:** [(measurement-harness, 0.25), (reference-set-check, 0.25), (resource-metering, 0.25), (when-metrics-are-run, 0.25)]

> **Measured by:**
>
> - **measurement-harness** ([measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness))
> - **reference-set-check** ([reference-set-check](../../../self/integrity/measuring_methods/SPECS.md#reference-set-check))
> - **resource-metering** ([resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering))
> - **when-metrics-are-run** ([when-metrics-are-run](../../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run))

**Purpose:** Per arm, the balanced score (accuracy, cost and time; [balance.context_retrieval]), one number per arm per stage. The case set mixes seven kinds with the weights of evaluation/context_retrieval/mix.py (63 file, 126 topic, 32 orientation, 32 none, 47 memory, 63 topic_open, 32 grouping): file-finding tasks, topic tasks taken from the git history (the files a commit changed are the needed ones; any learning uses only older commits), orientation, requests that need no context, long-term conversational memory (a pinned sample of LongMemEval, MIT: timestamped sessions, knowledge updates where a newer fact supersedes an older one, temporal and multi-session questions, unanswerable questions), the same topic tasks over three public BSD-3 repositories at pinned commits, and grouping tasks whose focus is a sibling repository so the needed files lie outside the request's focus. Items may carry metadata (kind, author role, timestamp, home groupings) and requests a time and a focus; an arm that ignores them is unchanged. Labels are graded (needed, helpful, irrelevant); a case's utility is 0.60 recall of the needed items within 4000 tokens (on a commit case a needed file counts only when a shown unit holds a line the commit added to it), 0.25 nDCG@10 and 0.15 times one minus the noise share of the tokens shown; an index larger than the corpus gives up that share of every case. Reading the sources while answering is metered (source calls, records, megabytes) and charged to the case's cost at the prices of mix.py; building the store from the sources belongs to metric-cards-from-files, not to an arm. In the details: each kind's mean utility and counted cases, the memory question types, recall, nDCG, noise, units, index size, build seconds, and the source calls, cost, scan share and out-of-scope reads. Cannot see: One chat-memory benchmark (English, one style, turns as items) and four Python repositories with commit-subject wording, not prose folders or a consumer's real requests; the mix is set by value and a sample of real requests should calibrate it; files and turns stand for relevance, so a needed passage inside a needed item is told from the rest of it only on the commit cases (the lines the commit added) and not in file, orientation or memory cases; the library's accuracy is a pass count, so fractional utility enters as a pass when it is above a fixed place per case (its expectation is the mean utility); a cold dense build is minutes and is not in the seconds per request; the source limits are vacuous on data whose items all lie in scope.

**Limitations:** Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:**
- idea [kind=idea | scale=default | tier=1]
  - **When:** a new alternative is described: rate it on the five questions of the scale before it is built
- free [sample=full | real=no | gate=competitive | tier=2]
  - **When:** the pinned datasets load and match the sha256 of their pin files, and the arm and the arms it is compared with were recorded on the same case set
- model [sample=full | real=yes | tier=3]
  - **When:** a model reranker beat the best free arm on the free stage: its calls are recorded to a cassette and replayed, paid only for the first full recording

**Solution ids:**
- [retrieve-context-within-a-token-budget](#retrieve-context-within-a-token-budget) (Retrieve context within a token budget)

**Measuring solution ids:**
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [reference-set-check](../../../self/integrity/measuring_methods/SPECS.md#reference-set-check)
- [resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)
- [when-metrics-are-run](../../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)

**Ideal ids:**
- [hideal-context-needed-and-little-else](../../SPECS.md#hideal-context-needed-and-little-else) (The context a task needs, and little else)

**Command:** esoi run context_retrieval --impl bm25_body; esoi run context_retrieval --impl bm25_fielded; esoi run context_retrieval --impl bm25_whole_files; esoi run context_retrieval --impl lsi; esoi run context_retrieval --impl dense_bge_small; esoi run context_retrieval --impl hybrid_rrf; esoi run context_retrieval --impl feature_rerank; esoi run context_retrieval --impl feature_rerank_no_priors; esoi run context_retrieval --impl learned_rerank; esoi run context_retrieval --impl abstaining_hybrid; esoi run context_retrieval --impl abstaining_learned; esoi run context_retrieval --impl abstaining_recency; esoi run context_retrieval --impl abstaining_affinity; esoi run context_retrieval --impl abstaining_aware; esoi run context_retrieval --impl abstaining_fenced; esoi run context_retrieval --impl live_scan; esoi run context_retrieval --impl llm_rerank

**Parent metric ids:**
- [metric-the-subconscious](../../SPECS.md#metric-for-prepare-information-for-the-mind)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters.

### Metric for Write search queries for a task

<!-- esoi-base: name=9bec8184 purpose=106a7c4e limitations=08886b9d cascading_conditionals=b138bf67 formula=3c10e652 cascading_conditionals_when=ea760f39 solution_ids=37a4f135 measuring_solution_ids=bddbb7f3 ideal_ids=d5456260 command=c2eb7122 parent_metric_ids=700b532d -->

**Metric id:** metric-context-prompts · **Measures:** [write-search-queries-for-a-task](#write-search-queries-for-a-task)

**Formula:** [(scripted-check, 0.5), (measurement-harness, 0.5)]

> **Measured by:**
>
> - **scripted-check** ([scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check))
> - **measurement-harness** ([measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness))

**Name:** Context prompts read the same

**Purpose:** Per arm, the share of written cases (scripted replies, no model call) whose result equals what is expected for each context prompt solution: the prompt carries its data as named fields with the application question first, and the asked slot is read from the standard reply, with an unreadable reply handled as each solution says. The real-case comparison of the hand-written and formed prompts on the same cases through the subscription is stored per solution in the migration accounting.

**Limitations:** Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node. Cannot see: how a real model answers real tasks, beyond the migration's paired real-case run.

**Cascading conditionals:**
- idea [kind=idea | scale=default | tier=1]
  - **When:** a new alternative is described: rate its specification before it is built
- offline [real=no | gate=all-pass | tier=2]
  - **When:** the arm exists: written cases with no model call
- one [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **When:** the offline cases pass: one real prompt runs on the subscription and the replies are read

**Solution ids:**
- [write-search-queries-for-a-task](#write-search-queries-for-a-task) (Write search queries for a task)
- [write-keyword-queries-for-a-task](#write-keyword-queries-for-a-task) (Write keyword queries for a task)
- [choose-relevant-candidates-for-a-task](#choose-relevant-candidates-for-a-task) (Choose relevant candidates for a task)
- [describe-what-a-task-touches](#describe-what-a-task-touches) (Describe what a task touches)
- [find-what-records-say-about-a-need](#find-what-records-say-about-a-need) (Find what records say about a need)

**Measuring solution ids:**
- [scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)

**Ideal ids:**
- [hideal-every-prompt-is-a-solution](../../../world/model_plumbing/SPECS.md#hideal-every-prompt-is-a-solution) (Every prompt is a solution)

**Command:** esoi run context_prompts --impl formed_prompt

**Parent metric ids:**
- [metric-context-retriever](#metric-for-retrieve-context-within-a-token-budget)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Expiration:** text` to fill one): Expiration, Parameters.
