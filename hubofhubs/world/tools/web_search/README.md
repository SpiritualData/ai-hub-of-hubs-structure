# Web Search

**Purpose:** Run one web search and return its hits with their sources.

Breadcrumb: [Top](../../../../esoi/README.md) > [Awareness of the outside and interaction with it](../../README.md) > [Using the tools of the outside world](../README.md) > Web Search

Part of [Using the tools of the outside world](../README.md)

## Web Search (`web-search`)

- Out of scope: Public research papers (Science does that) and reading a person's own data (Internal Context declares where it is and File Reading reads it).
- Delegates to: the-science
- Entry call: `hubofhubs.run("web-search", 'latest Rust version')`
- Selected implementation: Gemini grounding (`gemini`)
- Metric: Search finds the source
- Implemented by: [`hubofhubs/world/__init__.py`](../../__init__.py), [`hubofhubs/world/flow.py`](../../flow.py), [`hubofhubs/world/interface.py`](../../interface.py), [`hubofhubs/world/learning/__init__.py`](../../learning/__init__.py), [`hubofhubs/world/learning/interface.py`](../../learning/interface.py), [`hubofhubs/world/learning/investigation_record.py`](../../learning/investigation_record.py), [`hubofhubs/world/learning/investigation_store.py`](../../learning/investigation_store.py), [`hubofhubs/world/learning/recorded_research.py`](../../learning/recorded_research.py) and 215 more

### Top implementations of Web Search

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Gemini grounding (`gemini`) | 80% (32 of 40 cases) | $0.0001 | selected |
| 2 | Provider-native search (`provider`) | 30% (12 of 40 cases) | $0.0001 |  |

**How it is scored:** Search finds the source. A top-five search hit comes from a page or site that holds the answer to a factual question.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Brave Search API | `web-search:brave` | Searches the Brave Search API through the generic JSON-API backend; the entry is data. | [`backends.py`](backends.py) |  |
| Claude Code login search | `web-search:claude_login` | Searches the web through the Claude Code login: one headless claude call allowed only the CLI's own web search tool, which returns titles, links, snippets and dates as JSON. | [`claude_login.py`](claude_login.py) |  |
| Gemini grounding | `web-search:gemini` | Searches through Gemini's Google Search grounding tool and resolves the redirect links to the real pages. | [`gemini.py`](gemini.py) | selected |
| Provider-native search | `web-search:provider` | Wraps any model provider object that exposes web_search(query, model, max_results). | [`backends.py`](backends.py) |  |
| SearXNG metasearch | `web-search:searxng` | Searches a self-hosted SearXNG instance by base url. | [`backends.py`](backends.py) |  |
| Serper Google search | `web-search:serper` | Searches the Serper API through the generic JSON-API backend; the entry is data. | [`backends.py`](backends.py) |  |
| Tavily search API | `web-search:tavily` | Searches the Tavily API through the generic JSON-API backend; the entry is data. | [`backends.py`](backends.py) |  |

## Metrics

- Search finds the source (`metric-web-search`): A top-five search hit comes from a page or site that holds the answer to a factual question. (leader `gemini`, 32 of 40 cases)

## Where to go next

- Up: [hubofhubs](../../../README.md)
- Intent: [Using the tools of the outside world](../README.md)
- Repository: [top README](../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
