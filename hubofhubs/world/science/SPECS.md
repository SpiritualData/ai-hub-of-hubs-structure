# Specifications of science

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [The World](../SPECS.md#world)

## Implementations

### bring-in-public-science:openalex

<!-- esoi-base: name=81144b4c description=20191627 advantages=db03e055 disadvantages=65b56dfe artifacts=43eeb9b4 solution_id=70777f15 -->

**Name:** OpenAlex Keyword Search

**Description:** Searches scholarly works in OpenAlex by keyword and looks up a DOI.

**Advantages:** Open, citable scholarly data; no model cost.

**Disadvantages:** A keyword query given a whole sentence finds little.

**Artifacts:**
- [hubofhubs/world/science/openalex.py](openalex.py)

**Solution id:** [bring-in-public-science](../SPECS.md#bring-in-public-science) (Bring in public science)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### bring-in-public-science:openalex_semantic

<!-- esoi-base: name=1766c291 description=07888191 advantages=6189875a disadvantages=415ef6c1 artifacts=b69920fe solution_id=70777f15 -->

**Name:** OpenAlex Semantic Search

**Description:** Matches the question to titles and abstracts by meaning, using OpenAlex's own embeddings.

**Advantages:** Suits full-sentence questions; we embed nothing.

**Disadvantages:** Rate limited to one request a second; no run is recorded yet.

**Artifacts:**
- [hubofhubs/world/science/openalex_semantic.py](openalex_semantic.py)

**Solution id:** [bring-in-public-science](../SPECS.md#bring-in-public-science) (Bring in public science)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### bring-in-public-science:openalex_keywords

<!-- esoi-base: name=f3ee4469 description=d3f40dd4 advantages=2693b790 disadvantages=d01ec64b artifacts=269f15b1 solution_id=70777f15 -->

**Name:** OpenAlex Keywords, Rule Rewrite

**Description:** Cuts the question to a short keyword query by rule, then runs the keyword search.

**Advantages:** No model cost.

**Disadvantages:** A fixed rule cannot pick the topic words as well as a model might; no run is recorded yet.

**Artifacts:**
- [hubofhubs/world/science/openalex_keywords.py](openalex_keywords.py)

**Solution id:** [bring-in-public-science](../SPECS.md#bring-in-public-science) (Bring in public science)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### bring-in-public-science:openalex_keywords_model

<!-- esoi-base: name=d661ebc0 description=80c9b364 advantages=2622ed9c disadvantages=c1f0c5da artifacts=269f15b1 solution_id=70777f15 uses_solution_ids=b6c95c58 -->

**Name:** OpenAlex Keywords, Model Rewrite

**Description:** Has a cheap model write the keyword query through the model-call seat, then runs the keyword search.

**Advantages:** Picks topic words by meaning.

**Disadvantages:** Costs a model call per question; no run is recorded yet.

**Artifacts:**
- [hubofhubs/world/science/openalex_keywords.py](openalex_keywords.py)

**Solution id:** [bring-in-public-science](../SPECS.md#bring-in-public-science) (Bring in public science)

**Uses solution ids:**
- [send-model-calls-through-one-path](../SPECS.md#send-model-calls-through-one-path) (Send model calls through one path)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

### bring-in-public-science:openalex_semantic_and_web

<!-- esoi-base: name=47c6bc9d description=0e929006 advantages=6be3f79b disadvantages=fbb81199 artifacts=299a83a3 solution_id=70777f15 uses_solution_ids=a95d326d -->

**Name:** Semantic and Web Paper Search

**Description:** Finds papers by meaning through OpenAlex and adds a web search for what the index lacks.

**Advantages:** Reaches both the scholarly index and the open web for one question.

**Disadvantages:** Two services to reach, and each adds its own delay and limits.

**Artifacts:**
- [hubofhubs/world/science/openalex_semantic_and_web.py](openalex_semantic_and_web.py)

**Solution id:** [bring-in-public-science](../SPECS.md#bring-in-public-science) (Bring in public science)

**Uses solution ids:**
- [search-the-web](../tools/web_search/SPECS.md#search-the-web) (Search the web)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

### bring-in-public-science:openalex_dense

<!-- esoi-base: name=773204d2 description=a975ab3d advantages=63fcac0a disadvantages=23e871b8 artifacts=64981bed solution_id=70777f15 -->

**Name:** OpenAlex Semantic, Local Reorder

**Description:** Takes OpenAlex's 25 closest works by meaning and reorders them with a small embedding model run locally.

**Advantages:** No hosted model call; one search like the semantic arm.

**Disadvantages:** Bounded by what the candidate set holds; needs the embedding model on disk and some CPU time.

**Artifacts:**
- [hubofhubs/world/science/openalex_dense.py](openalex_dense.py)

**Solution id:** [bring-in-public-science](../SPECS.md#bring-in-public-science) (Bring in public science)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.
