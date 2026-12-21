# Specifications of web_search

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [The Tools](../SPECS.md#tools)

## Solutions

### search-the-web

<!-- esoi-base: name=0d3d9dd6 approach=86f61304 purpose=1eb0cb5f description=d561a153 out_of_scope=3e9c4f12 measures_of_success=c5fb4162 milestones=21a3b8e4 tags=3c462384 parameters=8bdb7a88 inputs=cb966194 outputs=3cbe550f effects=494e6c54 usage_notes=8153a9ac application_question=77449024 problem_ids=d2aaf303 ideal_ids=f52f1be1 metric_ids=6273ac28 implementations=d718eae2 interface_name=81143226 selected=c143089a authoritative_metric_id=6273ac28 milestones_sentence=6dd71765 -->

> Chosen now: [Claude Code Login Search](#search-the-webclaude_login) (it is the one selected and the metric determines it best, 35 of 40 cases).

**Name:** Search the web

**Approach:** Send the query to the chosen service and return hits with a title, a link and a snippet.

**Purpose:** Run one web search and return its hits with their sources.

**Description:** One narrow call: a query in, a response of hits out. The hub ships thin adapters over open-source and hosted search services, and a consumer may provide its own.

**Out of scope:** Public research papers (Science does that) and reading a person's own data (Internal Context declares where it is and File Reading reads it).

**Measures of success:** Result rows with a title, a link and a snippet for a query.

**Milestones:**
- offline-stage-metric [metric=metric-web-search@tier-2]
  - **Sentence:** The offline stage of metric-web-search has a counting result for at least two arms on the same cases.
- live-stage-metric [metric=metric-web-search@tier-4]
  - **Sentence:** The live stage of metric-web-search has a counting result for at least two arms on the same cases.
- selected-arm-cascade [metric=metric-web-search@tier-5]
  - **Sentence:** The selected arm is the one the cascade of metric-web-search chooses (rule S33).

**Tags:** external

**Parameters:**
- hit_limit (how many hits are returned, 5 when none is given)
- service_address_or_key (the service address or API key of the chosen arm)
- timeout (a timeout)
- daily_limit (an optional daily limit)

**Inputs:**
- query (a query)
- hit_limit (a result limit)
- model_instruction (an optional instruction for a model-backed arm)

**Outputs:**
- hits (a response of hits: title, link, snippet, date, passages and their kind)
- direct_answer (an optional direct answer)
- queries_issued (the queries issued)
- search_backend_error (SearchBackendError raised on failure)

**Effects:** search_request (one network request per search to the chosen service, counted against the daily limit when one is set)

**Usage notes:** The hub ships arms (searxng, serper, brave, tavily, gemini, provider) and a selector over them (hubofhubs.world.tools.web_search.backends.select_search_backend). None is selected by default: no metric run exists yet, so a consumer names an arm in its selections or provides its own object.

**Application question:** What do you want to find on the web, and how many results do you want?

**Problem ids:**
- [HP2](../../../SPECS.md#hp2) (Parts not compared on the job at hand)
- [HP4](../../../SPECS.md#hp4) (Wired to one hub)
- [hprob-each-product-wires-its-own-tools](../SPECS.md#hprob-each-product-wires-its-own-tools) (Every product wires its own tools)

**Ideal ids:**
- [HI4](../../../SPECS.md#hi4) (Swappable parts)

**Metric ids:**
- [metric-web-search](#metric-for-search-the-web)

**Implementations:**
- [brave](#search-the-webbrave) (Brave Search API)
- [claude_login](#search-the-webclaude_login) (Claude Code Login Search)
- [gemini](#search-the-webgemini) (Gemini Grounding)
- [provider](#search-the-webprovider) (Provider-Native Search)
- [searxng](#search-the-websearxng) (SearXNG Metasearch)
- [serper](#search-the-webserper) (Serper Google Search)
- [tavily](#search-the-webtavily) (Tavily Search API)
- [claude_web](#search-the-webclaude_web) (Claude Code Login Web Tools, Answer with Sources)
- [searxng_trafilatura](#search-the-websearxng_trafilatura) (SearXNG, Page Fetch, Trafilatura, Answer)
- [searxng_builtin](#search-the-websearxng_builtin) (SearXNG, Page Fetch, Built-in Extractor, Answer)
- [crawl4ai](#search-the-webcrawl4ai) (Crawl4AI Page Reading (not built))
- [gpt_researcher](#search-the-webgpt_researcher) (GPT Researcher and STORM Research Agents (not built))
- [firecrawl](#search-the-webfirecrawl) (Firecrawl Scrape and Search (not built))

**Interface name:** SearchBackend

**Selected:** [claude_login](#search-the-webclaude_login) (Claude Code Login Search)

**Authoritative metric id:** [metric-web-search](#metric-for-search-the-web)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Knowledge:** text` to fill one): Knowledge.

## Implementations

### search-the-web:brave

<!-- esoi-base: name=dd08fad6 description=3ca3df00 advantages=caa253f8 disadvantages=8caafcdb artifacts=e271935f solution_id=a95d326d -->

**Name:** Brave Search API

**Description:** Searches the Brave Search API through the generic JSON-API backend; the entry is data.

**Advantages:** Independent index; adding it is one data entry.

**Disadvantages:** Needs a key; no run is recorded yet.

**Artifacts:**
- [hubofhubs/world/tools/web_search/backends.py](backends.py)

**Solution id:** [search-the-web](#search-the-web) (Search the web)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### search-the-web:claude_login

<!-- esoi-base: name=97963f00 description=4c662372 advantages=2f83d3ca disadvantages=596ea5d5 artifacts=a5b05105 solution_id=a95d326d -->

**Name:** Claude Code Login Search

**Description:** Searches the web through the Claude Code login: one headless claude call allowed only the CLI's own web search tool, which returns titles, links, snippets and dates as JSON.

**Advantages:** Needs no search key, only the login the deployment already holds; the CLI's own search tool, with no search service to sign up for.

**Disadvantages:** One agent process per search, so slower than a search API; the results are the model's transcription of the tool's results, so a link can be mistranscribed; subject to the login's usage limits; declared paid because every call is a model call; named in the settings, never chosen automatically. Selected 2026-12-21 on the top-five source check (two full runs ahead of the Gemini arm's best run of 2026-10-31; the Gemini arm could not be re-run without a key, so the tool's same-code pairing was waived by the owner's decision that the metric decides). It is also the default when a deployment configures no service and has the claude program on its path.

**Artifacts:**
- [hubofhubs/world/tools/web_search/claude_login.py](claude_login.py)

**Solution id:** [search-the-web](#search-the-web) (Search the web)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### search-the-web:gemini

<!-- esoi-base: name=e610120f description=d3ee7c28 advantages=bf869401 disadvantages=e952e324 artifacts=907fb25a solution_id=a95d326d -->

**Name:** Gemini Grounding

**Description:** Searches through Gemini's Google Search grounding tool and resolves the redirect links to the real pages.

**Advantages:** Needs only a Gemini key; free up to a daily limit of grounded prompts.

**Disadvantages:** Ties the search to one vendor's model and quota.

**Artifacts:**
- [hubofhubs/world/tools/web_search/gemini.py](gemini.py)

**Solution id:** [search-the-web](#search-the-web) (Search the web)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### search-the-web:provider

<!-- esoi-base: name=7c76b5c0 description=a463f17d advantages=6a8e74b5 disadvantages=115e17f3 artifacts=e271935f solution_id=a95d326d -->

**Name:** Provider-Native Search

**Description:** Wraps any model provider object that exposes web_search(query, model, max_results).

**Advantages:** Reuses a provider the consumer already has.

**Disadvantages:** Quality and shape depend on the provider; a link may arrive unresolved.

**Artifacts:**
- [hubofhubs/world/tools/web_search/backends.py](backends.py)

**Solution id:** [search-the-web](#search-the-web) (Search the web)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### search-the-web:searxng

<!-- esoi-base: name=f40bc02c description=9d4c7e3e advantages=1635f0cf disadvantages=804cad98 artifacts=e271935f solution_id=a95d326d -->

**Name:** SearXNG Metasearch

**Description:** Searches a self-hosted SearXNG instance by base url.

**Advantages:** Open source and self-hosted, no per-query fee.

**Disadvantages:** Needs an instance to run and keep; its engines throttle bursts (a full question set returned almost nothing from the default engines until bing, brave, google, yahoo, mojeek and startpage were enabled); on the top-five source check (2026-12-21) it landed in the Gemini arm's range with no key.

**Artifacts:**
- [hubofhubs/world/tools/web_search/backends.py](backends.py)

**Solution id:** [search-the-web](#search-the-web) (Search the web)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### search-the-web:serper

<!-- esoi-base: name=b79d99e2 description=d5f0e6a1 advantages=368d6a63 disadvantages=8caafcdb artifacts=e271935f solution_id=a95d326d -->

**Name:** Serper Google Search

**Description:** Searches the Serper API through the generic JSON-API backend; the entry is data.

**Advantages:** One data entry to add.

**Disadvantages:** Needs a key; no run is recorded yet.

**Artifacts:**
- [hubofhubs/world/tools/web_search/backends.py](backends.py)

**Solution id:** [search-the-web](#search-the-web) (Search the web)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### search-the-web:tavily

<!-- esoi-base: name=ad8fae0b description=531e7171 advantages=c69adbe8 disadvantages=8caafcdb artifacts=e271935f solution_id=a95d326d -->

**Name:** Tavily Search API

**Description:** Searches the Tavily API through the generic JSON-API backend; the entry is data.

**Advantages:** Built for agent use; one data entry to add.

**Disadvantages:** Needs a key; no run is recorded yet.

**Artifacts:**
- [hubofhubs/world/tools/web_search/backends.py](backends.py)

**Solution id:** [search-the-web](#search-the-web) (Search the web)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### search-the-web:crawl4ai

<!-- esoi-base: name=3d44fa90 description=87b73df5 advantages=d270df8e disadvantages=9b3f7c82 solution_id=a95d326d -->

**Name:** Crawl4AI Page Reading (not built)

**Description:** Would read the top hits with Crawl4AI (Apache-2.0, 89k stars), a browser-driven crawler that returns clean markdown, instead of the plain page fetch and extractor.

**Advantages:** Renders pages that need JavaScript, which the plain fetch cannot read.

**Disadvantages:** Not built: it needs a browser install per machine and reads pages, not a search; no published accuracy number; the plain fetch with trafilatura is the arm measured. Recorded 2026-12-21 (inv-2026-12-21-open-source-web-lookup-tools).

**Solution id:** [search-the-web](#search-the-web) (Search the web)

> Not filled in (add a line such as `**Artifacts:** text` to fill one): Artifacts, Uses solution ids, Sub intent.

### search-the-web:gpt_researcher

<!-- esoi-base: name=c3a6b6ab description=d86fc5e2 advantages=20a68bd0 disadvantages=f4113214 solution_id=a95d326d -->

**Name:** GPT Researcher and STORM Research Agents (not built)

**Description:** Would hand the question to an open-source research agent (GPT Researcher, Apache-2.0; STORM, MIT) that plans queries, reads many pages and writes a cited report.

**Advantages:** Published research-report agents with citations.

**Disadvantages:** Not built: both need a paid LLM key and a search key by default, which the hub's rule (a subscription login only) does not allow, and their model layer is not the hub's; Claude Code's own search and fetch session (claude_web) already is a research agent on the login. Recorded 2026-12-21.

**Solution id:** [search-the-web](#search-the-web) (Search the web)

> Not filled in (add a line such as `**Artifacts:** text` to fill one): Artifacts, Uses solution ids, Sub intent.

### search-the-web:firecrawl

<!-- esoi-base: name=c25e3764 description=63867cc9 advantages=5f47273e disadvantages=8428da85 solution_id=a95d326d -->

**Name:** Firecrawl Scrape and Search (not built)

**Description:** Would search and scrape through a self-hosted Firecrawl (AGPL-3.0 core) or its hosted service.

**Advantages:** One call from query to clean markdown with crawling.

**Disadvantages:** Not built: hosted use needs an account and credits (1,000 a month free at the time read), self-hosting is a multi-service AGPL stack for what SearXNG and the page fetch already do. Recorded 2026-12-21.

**Solution id:** [search-the-web](#search-the-web) (Search the web)

> Not filled in (add a line such as `**Artifacts:** text` to fill one): Artifacts, Uses solution ids, Sub intent.

### search-the-web:claude_web

<!-- esoi-base: name=0919eb6c description=3d2175f9 advantages=6856e8dd disadvantages=fb84e495 artifacts=c5e5a20b solution_id=a95d326d uses_solution_ids=258a2881 -->

**Name:** Claude Code Login Web Tools, Answer with Sources

**Description:** One headless Claude Code call allowed only WebSearch and WebFetch, asked to answer a factual question and list the pages it relied on (the answer in direct_answer, the pages as hits); no key, on the Claude login.

**Advantages:** Reads the pages itself and answers in one process; the highest accuracy of the answer arms on the questions of lookup_answer (2026-12-21, fast tier).

**Disadvantages:** Dearest and slowest of the answer arms by far (millions of input tokens, mostly cache reads, for the question set; the figures are in the results log); counted against the login's usage limit; the pages it cites are the model's report. Evaluation arm, not yet hub code beyond the search arm claude_login.

**Artifacts:**
- [evaluation/lookup_answer/impls/claude_web.py](../../../../evaluation/lookup_answer/impls/claude_web.py)

**Solution id:** [search-the-web](#search-the-web) (Search the web)

**Uses solution ids:**
- [choose-a-model-for-each-tier](../../model_plumbing/model_tier_chooser/SPECS.md#choose-a-model-for-each-tier) (Choose a model for each tier)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

### search-the-web:searxng_trafilatura

<!-- esoi-base: name=935204f3 description=bffb9cd2 advantages=74bfff86 disadvantages=452accad artifacts=f8cfab82 solution_id=a95d326d uses_solution_ids=258a2881 -->

**Name:** SearXNG, Page Fetch, Trafilatura, Answer

**Description:** Searches a self-hosted SearXNG, reads the top three pages with the hub's page fetcher, takes the main text with trafilatura (Apache-2.0), keeps the passages that bear on the question and has one model call answer with the pages it relied on.

**Advantages:** Open source from end to end (SearXNG is AGPL-3.0 run as a service, trafilatura Apache-2.0), no key, under a tenth of a cent per question; the best balanced score of the three answer arms on lookup_answer (2026-12-21, cost and time weighed) and the extractor leads the published extraction benchmarks (ScrapingHub article extraction benchmark).

**Disadvantages:** Answers fewer questions than the Claude web session (seven fewer of sixty); needs a SearXNG instance whose upstream engines throttle a burst of queries. Not a seat arm: it composes a search, the hub's page fetch and one answer call, so it informs which extractor to install (trafilatura, the hub's optional `pages` extra) rather than replacing the search arm.

**Artifacts:**
- [evaluation/lookup_answer/pipeline.py](../../../../evaluation/lookup_answer/pipeline.py)
- [evaluation/lookup_answer/impls/searxng_trafilatura.py](../../../../evaluation/lookup_answer/impls/searxng_trafilatura.py)
- [hubofhubs/world/tools/web_search/page_extract.py](page_extract.py)

**Solution id:** [search-the-web](#search-the-web) (Search the web)

**Uses solution ids:**
- [choose-a-model-for-each-tier](../../model_plumbing/model_tier_chooser/SPECS.md#choose-a-model-for-each-tier) (Choose a model for each tier)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

### search-the-web:searxng_builtin

<!-- esoi-base: name=ecaea3e7 description=3439f567 advantages=9ba26b29 disadvantages=1879ea10 artifacts=968c4c5a solution_id=a95d326d uses_solution_ids=258a2881 -->

**Name:** SearXNG, Page Fetch, Built-in Extractor, Answer

**Description:** The same pipeline as SearXNG, Page Fetch, Trafilatura, Answer with the hub's standard-library extractor, which the hub falls back to when trafilatura is not installed.

**Advantages:** Needs no library beyond httpx; a fraction of a cent and a few seconds per question.

**Disadvantages:** Four cases behind the trafilatura extractor and seven behind the Claude web session on the questions of lookup_answer (2026-12-21); the hub falls back to it when trafilatura is not installed.

**Artifacts:**
- [evaluation/lookup_answer/pipeline.py](../../../../evaluation/lookup_answer/pipeline.py)
- [evaluation/lookup_answer/impls/searxng_builtin.py](../../../../evaluation/lookup_answer/impls/searxng_builtin.py)
- [hubofhubs/world/tools/web_search/page_extract.py](page_extract.py)

**Solution id:** [search-the-web](#search-the-web) (Search the web)

**Uses solution ids:**
- [choose-a-model-for-each-tier](../../model_plumbing/model_tier_chooser/SPECS.md#choose-a-model-for-each-tier) (Choose a model for each tier)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

## Metrics

### Metric for Search the web

<!-- esoi-base: purpose=3901efcd limitations=13fd8892 cascading_conditionals=b3a71d4b formula=9d49b0e4 cascading_conditionals_when=0ae5813e solution_ids=a95d326d measuring_solution_ids=b3bcafd0 ideal_ids=f52f1be1 command=3044eaeb parent_metric_ids=e8d06384 -->

**Metric id:** metric-web-search · **Measures:** [search-the-web](#search-the-web)

**Formula:** [(measurement-harness, 0.25), (reference-set-check, 0.25), (resource-metering, 0.25), (when-metrics-are-run, 0.25)]

> **Measured by:**
>
> - **measurement-harness** ([measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness))
> - **reference-set-check** ([reference-set-check](../../../self/integrity/measuring_methods/SPECS.md#reference-set-check))
> - **resource-metering** ([resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering))
> - **when-metrics-are-run** ([when-metrics-are-run](../../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run))

**Purpose:** Cases passed over SimpleQA questions against their named source pages. A second case set, lookup_answer (the first 20 of those questions answered end to end: the answer must contain the gold answer and cite a gold source; balance fixed in [balance.lookup_answer]), measures the arms that read pages and answer. Cannot see: A right site can still be the wrong page, and answers on sources the dataset does not list are missed.

**Limitations:** Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:**
- idea [kind=idea | scale=default | tier=1]
  - **When:** a new alternative is described: rate its description on the five questions of the scale before it is built
- offline [sample=full | real=no | gate=all-pass | tier=2]
  - **When:** recorded responses go through each backend adapter
- one [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **When:** a single real case runs end to end and is hand-read
- live [sample=sample | gate=competitive | max-age-days=90 | tier=4]
  - **When:** network access is allowed and the provider's terms permit the queries
- whole [sample=full | real=yes | max-age-days=90 | tier=5]
  - **When:** the live sample did not decide

**Solution ids:**
- [search-the-web](#search-the-web) (Search the web)

**Measuring solution ids:**
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [reference-set-check](../../../self/integrity/measuring_methods/SPECS.md#reference-set-check)
- [resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)
- [when-metrics-are-run](../../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)

**Ideal ids:**
- [HI4](../../../SPECS.md#hi4) (Swappable parts)

**Command:** esoi run search_backend --impl gemini; esoi run search_backend --impl provider; esoi run search_backend --impl searxng; esoi run search_backend --impl brave; esoi run search_backend --impl serper; esoi run search_backend --impl tavily; esoi run lookup_answer --impl claude_web; esoi run lookup_answer --impl searxng_trafilatura; esoi run lookup_answer --impl searxng_builtin; esoi run search_backend --impl searxng; esoi run search_backend --impl claude_login

**Parent metric ids:**
- [metric-the-world](../../../SPECS.md#metric-for-bring-in-the-outside-world)
- [metric-the-science](../../SPECS.md#metric-for-bring-in-public-science)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters.
