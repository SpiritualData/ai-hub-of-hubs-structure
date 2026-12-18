# Search the web

**Purpose:** Run one web search and return its hits with their sources.

Breadcrumb: [Top](../../../../esoi/README.md) > [Awareness of the Outside and Interaction with It](../../README.md) > [Using the Tools of the Outside World](../README.md) > Search the web

Part of [Using the Tools of the Outside World](../README.md)

## [Search the web](README.md) (`web-search`)

**Approach:** Send the query to the chosen service and return hits with a title, a link and a snippet.

**Application question:** What do you want to find on the web, and how many results do you want?

**Out of scope:** Public research papers (Science does that) and reading a person's own data (Internal Context declares where it is and File Reading reads it).

- **Problems:**
  - **[Parts not compared on the job at hand](../../../SPECS.md#hp2):** Lists of hubs say what exists, not which works best for a given job or how well parts work together. Public benchmarks rank some parts, but rarely on the cases a team actually has, and rarely together.
  - **[Wired to one hub](../../../SPECS.md#hp4):** When a system is wired to one hub, that hub's outage, price change or shutdown can stop the system or raise its cost, and switching usually means changing code.
  - **[Every product wires its own tools](../SPECS.md#hprob-each-product-wires-its-own-tools):** Each product wires its own integrations and finds a person's data its own way, so a new kind of integration means new code and a person's data locations are asked for again by every product.
- **Ideals:**
  - **[Swappable parts](../../../SPECS.md#hi4):** When a better part appears or a part fails, the system keeps working with the better or the working one, and no caller changes.
- **Used by:** [Bring in public science](../../SPECS.md#the-science), [Keep recommendations current](../../learning/README.md), [Use the best tool of each category](../../SPECS.md#the-tools)
- **Entry call:** `hubofhubs.run("web-search", 'latest Rust version')`
- **Selected implementation:** **[Gemini Grounding](SPECS.md#web-searchgemini):** Searches through Gemini's Google Search grounding tool and resolves the redirect links to the real pages.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-search-the-web):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.25), (reference-set-check, 0.25), (resource-metering, 0.25), (when-metrics-are-run, 0.25)]
  - **Measured by:**
    - **[measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[reference-set-check](../../../self/integrity/measuring_methods/SPECS.md#reference-set-check)**
    - **[resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)**
    - **[when-metrics-are-run](../../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)**
- Implemented by: [`hubofhubs/world/__init__.py`](../../__init__.py), [`hubofhubs/world/flow.py`](../../flow.py), [`hubofhubs/world/interface.py`](../../interface.py), [`hubofhubs/world/learning/__init__.py`](../../learning/__init__.py), [`hubofhubs/world/learning/interface.py`](../../learning/interface.py), [`hubofhubs/world/learning/investigation_record.py`](../../learning/investigation_record.py), [`hubofhubs/world/learning/investigation_store.py`](../../learning/investigation_store.py), [`hubofhubs/world/learning/recorded_research.py`](../../learning/recorded_research.py) and 215 more

### Top implementations of Search the web

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Gemini Grounding (`gemini`) | 80% (32 of 40 cases) | $0.0001 | selected |
| 2 | Provider-Native Search (`provider`) | 30% (12 of 40 cases) | $0.0001 |  |

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-search-the-web)**. Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Brave Search API](SPECS.md#web-searchbrave)** | `web-search:brave` | Searches the Brave Search API through the generic JSON-API backend; the entry is data. | [`backends.py`](backends.py) |  | none |
| **[Claude Code Login Search](SPECS.md#web-searchclaude_login)** | `web-search:claude_login` | Searches the web through the Claude Code login: one headless claude call allowed only the CLI's own web search tool, which returns titles, links, snippets and dates as JSON. | [`claude_login.py`](claude_login.py) |  | none |
| **[Gemini Grounding](SPECS.md#web-searchgemini)** | `web-search:gemini` | Searches through Gemini's Google Search grounding tool and resolves the redirect links to the real pages. | [`gemini.py`](gemini.py) | selected | none |
| **[Provider-Native Search](SPECS.md#web-searchprovider)** | `web-search:provider` | Wraps any model provider object that exposes web_search(query, model, max_results). | [`backends.py`](backends.py) |  | none |
| **[SearXNG Metasearch](SPECS.md#web-searchsearxng)** | `web-search:searxng` | Searches a self-hosted SearXNG instance by base url. | [`backends.py`](backends.py) |  | none |
| **[Serper Google Search](SPECS.md#web-searchserper)** | `web-search:serper` | Searches the Serper API through the generic JSON-API backend; the entry is data. | [`backends.py`](backends.py) |  | none |
| **[Tavily Search API](SPECS.md#web-searchtavily)** | `web-search:tavily` | Searches the Tavily API through the generic JSON-API backend; the entry is data. | [`backends.py`](backends.py) |  | none |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-search-the-web):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use. (leader `gemini`, 32 of 40 cases)

## Where to go next

- Up: [hubofhubs](../../../README.md)
- Intent: [Using the Tools of the Outside World](../README.md)
- Repository: [top README](../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
