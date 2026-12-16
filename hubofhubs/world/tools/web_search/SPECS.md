# Specifications of web_search

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Using the tools of the outside world](../SPECS.md#tools)

## Solutions

### web-search

<!-- esoi-base: name=d04fc7d7 description=d561a153 purpose=1eb0cb5f approach=86f61304 out_of_scope=3e9c4f12 measures_of_success=c5fb4162 milestones=21a3b8e4 tags=3c462384 parameters=6f40282f inputs=eb478c32 outputs=91f4e496 effects=6ae308bb usage_notes=8153a9ac application_question=77449024 problem_ids=d2aaf303 ideal_ids=f52f1be1 metric_ids=6273ac28 implementations=a9cbbe29 interface_name=81143226 selected=5d724362 authoritative_metric_id=6273ac28 delegates_to=ba4f5e73 milestones_sentence=6dd71765 -->

> Chosen now: [Gemini grounding](#web-searchgemini) (it is the one selected and the metric determines it best, 32 of 40 cases).

**Name**: Web Search

**Description**: One narrow call: a query in, a response of hits out. The hub ships thin adapters over open-source and hosted search services, and a consumer may provide its own.

**Purpose**: Run one web search and return its hits with their sources.

**Approach**: Send the query to the chosen service and return hits with a title, a link and a snippet.

**Out of scope**: Public research papers (Science does that) and reading a person's own data (Internal Context declares where it is and File Reading reads it).

**Measures of success**: Result rows with a title, a link and a snippet for a query.

**Milestones**:
- offline-stage-metric [metric=metric-web-search@tier-2]
  - **Sentence**: The offline stage of metric-web-search has a counting result for at least two arms on the same cases.
- live-stage-metric [metric=metric-web-search@tier-4]
  - **Sentence**: The live stage of metric-web-search has a counting result for at least two arms on the same cases.
- selected-arm-cascade [metric=metric-web-search@tier-5]
  - **Sentence**: The selected arm is the one the cascade of metric-web-search chooses (rule S33).

**Tags**: external

**Parameters**: How many hits are returned (5 when none is given), the service address or API key of the chosen arm, a timeout and an optional daily limit.

**Inputs**: A query, a result limit and an optional instruction for a model-backed arm.

**Outputs**: A response of hits (title, link, snippet, date, passages and their kind), an optional direct answer and the queries issued; raises SearchBackendError on failure.

**Effects**: One network request per search to the chosen service, counted against the daily limit when one is set.

**Usage notes**: The hub ships arms (searxng, serper, brave, tavily, gemini, provider) and a selector over them (hubofhubs.world.tools.web_search.backends.select_search_backend). None is selected by default: no metric run exists yet, so a consumer names an arm in its selections or provides its own object.

**Application question**: What do you want to find on the web, and how many results do you want?

**Problem ids**:
- [HP2](../../../SPECS.md#hp2) (Parts not compared on the job at hand)
- [HP4](../../../SPECS.md#hp4) (Wired to one hub)
- [hprob-each-product-wires-its-own-tools](../SPECS.md#hprob-each-product-wires-its-own-tools) (Every product wires its own tools)

**Ideal ids**:
- [HI4](../../../SPECS.md#hi4) (Swappable parts)

**Metric ids**:
- [metric-web-search](#metric-web-search)

**Implementations**:
- [brave](#web-searchbrave) (Brave Search API)
- [claude_login](#web-searchclaude_login) (Claude Code login search)
- [gemini](#web-searchgemini) (Gemini grounding)
- [provider](#web-searchprovider) (Provider-native search)
- [searxng](#web-searchsearxng) (SearXNG metasearch)
- [serper](#web-searchserper) (Serper Google search)
- [tavily](#web-searchtavily) (Tavily search API)

**Interface name**: SearchBackend

**Selected**: [gemini](#web-searchgemini) (Gemini grounding)

**Authoritative metric id**: [metric-web-search](#metric-web-search)

**Delegates to**:
- [the-science](../../SPECS.md#the-science) (Science)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Knowledge**: text` to fill one): Knowledge, Change driver.

## Implementations

### web-search:brave

<!-- esoi-base: solution_id=c3242295 name=dd08fad6 description=3ca3df00 advantages=caa253f8 disadvantages=8caafcdb artifacts=e271935f -->

**Solution id**: [web-search](#web-search) (Web Search)

**Name**: Brave Search API

**Description**: Searches the Brave Search API through the generic JSON-API backend; the entry is data.

**Advantages**: Independent index; adding it is one data entry.

**Disadvantages**: Needs a key; no run is recorded yet.

**Artifacts**:
- [hubofhubs/world/tools/web_search/backends.py](backends.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### web-search:claude_login

<!-- esoi-base: solution_id=c3242295 name=d260a09c description=4c662372 advantages=2f83d3ca disadvantages=836b8da6 artifacts=a5b05105 -->

**Solution id**: [web-search](#web-search) (Web Search)

**Name**: Claude Code login search

**Description**: Searches the web through the Claude Code login: one headless claude call allowed only the CLI's own web search tool, which returns titles, links, snippets and dates as JSON.

**Advantages**: Needs no search key, only the login the deployment already holds; the CLI's own search tool, with no search service to sign up for.

**Disadvantages**: One agent process per search, so slower than a search API; the results are the model's transcription of the tool's results, so a link can be mistranscribed; subject to the login's usage limits; declared paid because every call is a model call; named in the settings, never chosen automatically.

**Artifacts**:
- [hubofhubs/world/tools/web_search/claude_login.py](claude_login.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### web-search:gemini

<!-- esoi-base: solution_id=c3242295 name=4944eba9 description=d3ee7c28 advantages=bf869401 disadvantages=e952e324 artifacts=907fb25a -->

**Solution id**: [web-search](#web-search) (Web Search)

**Name**: Gemini grounding

**Description**: Searches through Gemini's Google Search grounding tool and resolves the redirect links to the real pages.

**Advantages**: Needs only a Gemini key; free up to a daily limit of grounded prompts.

**Disadvantages**: Ties the search to one vendor's model and quota.

**Artifacts**:
- [hubofhubs/world/tools/web_search/gemini.py](gemini.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### web-search:provider

<!-- esoi-base: solution_id=c3242295 name=ab023885 description=a463f17d advantages=6a8e74b5 disadvantages=115e17f3 artifacts=e271935f -->

**Solution id**: [web-search](#web-search) (Web Search)

**Name**: Provider-native search

**Description**: Wraps any model provider object that exposes web_search(query, model, max_results).

**Advantages**: Reuses a provider the consumer already has.

**Disadvantages**: Quality and shape depend on the provider; a link may arrive unresolved.

**Artifacts**:
- [hubofhubs/world/tools/web_search/backends.py](backends.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### web-search:searxng

<!-- esoi-base: solution_id=c3242295 name=e51839e4 description=9d4c7e3e advantages=1635f0cf disadvantages=5d9d7fe6 artifacts=e271935f -->

**Solution id**: [web-search](#web-search) (Web Search)

**Name**: SearXNG metasearch

**Description**: Searches a self-hosted SearXNG instance by base url.

**Advantages**: Open source and self-hosted, no per-query fee.

**Disadvantages**: Needs an instance to run and keep; no run is recorded yet.

**Artifacts**:
- [hubofhubs/world/tools/web_search/backends.py](backends.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### web-search:serper

<!-- esoi-base: solution_id=c3242295 name=bafaa469 description=d5f0e6a1 advantages=368d6a63 disadvantages=8caafcdb artifacts=e271935f -->

**Solution id**: [web-search](#web-search) (Web Search)

**Name**: Serper Google search

**Description**: Searches the Serper API through the generic JSON-API backend; the entry is data.

**Advantages**: One data entry to add.

**Disadvantages**: Needs a key; no run is recorded yet.

**Artifacts**:
- [hubofhubs/world/tools/web_search/backends.py](backends.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### web-search:tavily

<!-- esoi-base: solution_id=c3242295 name=28f2a4de description=531e7171 advantages=c69adbe8 disadvantages=8caafcdb artifacts=e271935f -->

**Solution id**: [web-search](#web-search) (Web Search)

**Name**: Tavily search API

**Description**: Searches the Tavily API through the generic JSON-API backend; the entry is data.

**Advantages**: Built for agent use; one data entry to add.

**Disadvantages**: Needs a key; no run is recorded yet.

**Artifacts**:
- [hubofhubs/world/tools/web_search/backends.py](backends.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

## Metrics

### metric-web-search

<!-- esoi-base: record=b86aa681 cascading_conditionals=b3a71d4b cascading_conditionals_when=0ae5813e solution_ids=c3242295 measuring_solution_ids=b3bcafd0 parameters=0a3df7f2 ideal_ids=f52f1be1 command=3bb7ea36 parent_metric_ids=e8d06384 -->

**Name**:

**Purpose**:

**Record**: Cases passed over SimpleQA questions against their named source pages. Cannot see: A right site can still be the wrong page, and answers on sources the dataset does not list are missed.

**Cascading conditionals**:
- idea [kind=idea | scale=default | tier=1]
  - **When**: a new alternative is described: rate its description on the five questions of the scale before it is built
- offline [sample=full | real=no | gate=all-pass | tier=2]
  - **When**: recorded responses go through each backend adapter
- one [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **When**: a single real case runs end to end and is hand-read
- live [sample=sample | gate=competitive | max-age-days=90 | tier=4]
  - **When**: network access is allowed and the provider's terms permit the queries
- whole [sample=full | real=yes | max-age-days=90 | tier=5]
  - **When**: the live sample did not decide

**Solution ids**:
- [web-search](#web-search) (Web Search)

**Measuring solution ids**:
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [reference-set-check](../../../self/integrity/measuring_methods/SPECS.md#reference-set-check)
- [resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)
- [when-metrics-are-run](../../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)

**Parameters**: {"measurement-harness": "A case passes when a top-five search hit comes from a page or site that holds the answer to a factual question, over SimpleQA questions against their named source pages. A right site can still be the wrong page, and answers on sources the dataset does not list are missed.", "reference-set-check": "Needed item: the named source page or site of the question; forbidden items: none; the cap is the top five hits. The item cap is the most items the step that uses the set can take in, from that step's own limit. Gate: an item the asker may not see comes back. Some questions need nothing, and any item returned for them fails the question.", "resource-metering": "Per case at most $0.001 and 10 seconds ([balance.search_backend]).", "when-metrics-are-run": "The spend bound for one run is not set for this metric; paid arms are never run by `esoi run --stale` without `--include-paid`. The live stage runs real searches."}

**Ideal ids**:
- [HI4](../../../SPECS.md#hi4) (Swappable parts)

**Command**: esoi run search_backend --impl gemini; esoi run search_backend --impl provider; esoi run search_backend --impl searxng; esoi run search_backend --impl brave; esoi run search_backend --impl serper; esoi run search_backend --impl tavily

**Parent metric ids**:
- [metric-the-world](../../../SPECS.md#metric-the-world)
- [metric-the-science](../../SPECS.md#metric-the-science)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration.
