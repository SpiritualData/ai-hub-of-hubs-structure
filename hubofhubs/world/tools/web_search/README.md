# Search the web

**Purpose:** Run one web search and return its hits with their sources.

Breadcrumb: [Top](../../../../esoi/README.md) > [The World](../../README.md) > [The Tools](../README.md) > Search the web

Part of [The Tools](../README.md)

## [Search the web](README.md) ([`search-the-web`](SPECS.md#search-the-web))

**Approach:** Send the query to the chosen service and return hits with a title, a link and a snippet.

**Application question:** What search service do you use?

**Out of scope:** Public research papers (Science does that) and reading a person's own data (Internal Context declares where it is and File Reading reads it).

- **Problems:**
  - **[Parts not compared on the job at hand](../../../SPECS.md#hp2):** Lists of hubs say what exists, not which works best for a given job or how well parts work together. Public benchmarks rank some parts, but rarely on the cases a team actually has, and rarely together.
  - **[Wired to one hub](../../../SPECS.md#hp4):** When a system is wired to one hub, that hub's outage, price change or shutdown can stop the system or raise its cost, and switching usually means changing code.
  - **[Every product wires its own tools](../SPECS.md#hprob-each-product-wires-its-own-tools):** Each product wires its own integrations and finds a person's data its own way, so a new kind of integration means new code and a person's data locations are asked for again by every product.
- **Ideals:**
  - **[Swappable parts](../../../SPECS.md#hi4):** When a better part appears or a part fails, the system keeps working with the better or the working one, and no caller changes.
- **Uses:** [Choose a model for each tier](../../model_plumbing/model_tier_chooser/README.md)
- **Used by:** [Bring in public science](../../SPECS.md#bring-in-public-science), [Keep recommendations current](../../learning/README.md), [Use the best tool of each category](../../SPECS.md#use-the-best-tool-of-each-category)
- **Entry call:** `hubofhubs.run("search-the-web", 'latest Rust version')`
- **Selected implementation:** **[Claude Code Login Search](SPECS.md#search-the-webclaude_login):** Searches the web through the Claude Code login: one headless claude call allowed only the CLI's own web search tool, which returns titles, links, snippets and dates as JSON.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-search-the-web):** Cases passed over SimpleQA questions against their named source pages. A second case set, lookup_answer (an opening slice of those questions answered end to end: the answer must contain the gold answer and cite a gold source; balance fixed in [balance.lookup_answer]), measures the arms that read pages and answer. Cannot see: A right site can still be the wrong page, and answers on sources the dataset does not list are missed.
  - **Formula:** [(measurement-harness, 0.25), (reference-set-check, 0.25), (resource-metering, 0.25), (when-metrics-are-run, 0.25)]
  - **Measured by:**
    - **[measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[reference-set-check](../../../self/integrity/measuring_methods/SPECS.md#reference-set-check)**
    - **[resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)**
    - **[when-metrics-are-run](../../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)**
- Implemented by: [`hubofhubs/world/tools/web_search/__init__.py`](__init__.py), [`hubofhubs/world/tools/web_search/apis.py`](apis.py), [`hubofhubs/world/tools/web_search/backends.py`](backends.py), [`hubofhubs/world/tools/web_search/cache.py`](cache.py), [`hubofhubs/world/tools/web_search/claude_login.py`](claude_login.py), [`hubofhubs/world/tools/web_search/fetch.py`](fetch.py), [`hubofhubs/world/tools/web_search/gemini.py`](gemini.py), [`hubofhubs/world/tools/web_search/google_link_reader.py`](google_link_reader.py) and 293 more

### Top implementations of Search the web

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Claude Code Login Search (`claude_login`) | 88% (35 of 40 cases) | 1.1 calls | selected |
| 2 | SearXNG Metasearch (`searxng`) | 85% (34 of 40 cases) | 1.2 calls |  |
| 3 | Gemini Grounding (`gemini`) | 80% (32 of 40 cases) | $0.00005625 |  |

How sure: not yet. The lead of `claude_login` over `gemini`, `searxng` isn't enough to expect the same on other cases, and more would settle it.

1 more compared; the full list is in the results log.

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-search-the-web)**. Cases passed over SimpleQA questions against their named source pages.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Brave Search API](SPECS.md#search-the-webbrave)** | `search-the-web:brave` | Searches the Brave Search API through the generic JSON-API backend; the entry is data. | [`backends.py`](backends.py) |  | none |
| **[Claude Code Login Search](SPECS.md#search-the-webclaude_login)** | `search-the-web:claude_login` | Searches the web through the Claude Code login: one headless claude call allowed only the CLI's own web search tool, which returns titles, links, snippets and dates as JSON. | [`claude_login.py`](claude_login.py) | selected | none |
| **[Gemini Grounding](SPECS.md#search-the-webgemini)** | `search-the-web:gemini` | Searches through Gemini's Google Search grounding tool and resolves the redirect links to the real pages. | [`gemini.py`](gemini.py) |  | none |
| **[Provider-Native Search](SPECS.md#search-the-webprovider)** | `search-the-web:provider` | Wraps any model provider object that exposes web_search(query, model, max_results). | [`backends.py`](backends.py) |  | none |
| **[SearXNG Metasearch](SPECS.md#search-the-websearxng)** | `search-the-web:searxng` | Searches a self-hosted SearXNG instance by base url. | [`backends.py`](backends.py) |  | none |
| **[Serper Google Search](SPECS.md#search-the-webserper)** | `search-the-web:serper` | Searches the Serper API through the generic JSON-API backend; the entry is data. | [`backends.py`](backends.py) |  | none |
| **[Tavily Search API](SPECS.md#search-the-webtavily)** | `search-the-web:tavily` | Searches the Tavily API through the generic JSON-API backend; the entry is data. | [`backends.py`](backends.py) |  | none |
| **[Crawl4AI Page Reading (not built)](SPECS.md#search-the-webcrawl4ai)** | `search-the-web:crawl4ai` | Would read the top hits with Crawl4AI (Apache-2.0, 89k stars), a browser-driven crawler that returns clean markdown, instead of the plain page fetch and extractor. | no code yet |  | none |
| **[GPT Researcher and STORM Research Agents (not built)](SPECS.md#search-the-webgpt_researcher)** | `search-the-web:gpt_researcher` | Would hand the question to an open-source research agent (GPT Researcher, Apache-2.0; STORM, MIT) that plans queries, reads many pages and writes a cited report. | no code yet |  | none |
| **[Firecrawl Scrape and Search (not built)](SPECS.md#search-the-webfirecrawl)** | `search-the-web:firecrawl` | Would search and scrape through a self-hosted Firecrawl (AGPL-3.0 core) or its hosted service. | no code yet |  | none |
| **[Claude Code Login Web Tools, Answer with Sources](SPECS.md#search-the-webclaude_web)** | `search-the-web:claude_web` | One headless Claude Code call allowed only WebSearch and WebFetch, asked to answer a factual question and list the pages it relied on (the answer in direct_answer, the pages as hits); no key, on the Claude login. | [`claude_web.py`](../../../../evaluation/lookup_answer/impls/claude_web.py) |  | [Choose a model for each tier](../../model_plumbing/model_tier_chooser/README.md) |
| **[SearXNG, Page Fetch, Trafilatura, Answer](SPECS.md#search-the-websearxng_trafilatura)** | `search-the-web:searxng_trafilatura` | Searches a self-hosted SearXNG, reads the top three pages with the hub's page fetcher, takes the main text with trafilatura (Apache-2.0), keeps the passages that bear on the question and has one model call answer with the pages it relied on. | [`pipeline.py`](../../../../evaluation/lookup_answer/pipeline.py) |  | [Choose a model for each tier](../../model_plumbing/model_tier_chooser/README.md) |
| **[SearXNG, Page Fetch, Built-in Extractor, Answer](SPECS.md#search-the-websearxng_builtin)** | `search-the-web:searxng_builtin` | The same pipeline as SearXNG, Page Fetch, Trafilatura, Answer with the hub's standard-library extractor, which the hub falls back to when trafilatura is not installed. | [`pipeline.py`](../../../../evaluation/lookup_answer/pipeline.py) |  | [Choose a model for each tier](../../model_plumbing/model_tier_chooser/README.md) |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-search-the-web):** Cases passed over SimpleQA questions against their named source pages. A second case set, lookup_answer (an opening slice of those questions answered end to end: the answer must contain the gold answer and cite a gold source; balance fixed in [balance.lookup_answer]), measures the arms that read pages and answer. Cannot see: A right site can still be the wrong page, and answers on sources the dataset does not list are missed. (leader `claude_login`, 35 of 40 cases)

## Where to go next

- Up: [hubofhubs](../../../README.md)
- Intent: [The Tools](../README.md)
- Repository: [top README](../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
