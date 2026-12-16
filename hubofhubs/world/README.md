# Awareness of the outside and interaction with it

**Vision statement:** The AI system optimally learns and interacts with the world outside of it.

Breadcrumb: [Top](../../esoi/README.md) > Awareness of the outside and interaction with it

This sub-intent is an implementation of the solution `the-world` of its parent intent [`hub-of-hubs`](../../esoi/README.md). Opportunities: Tool categories as solutions, with integrations as their implementations, go beyond bringing in a web search, and a category can gain a better integration without any product rewriting its code. The models the hub asks and the freshness of its research change with the outside too.

## How the solutions fit together

World is how the system learns what is outside it and acts on it. Science returns observations of public research that a reader can cite. Tools lets the AI use the tool of a category through Web Search, File Reading, File Editing, Connected System Operations or Delegated Agent Sessions, and refuses a category the authority does not allow. File Editing makes its one-call edit through Vendor Model Caller at the tier that Model Tier Chooser picks. Model Plumbing is how every part asks a model, through Model Tier Chooser and Vendor Model Caller. Vendor Model Caller steps to the next provider when one fails. Learning keeps the research current by reading dates through Research Freshness Reader. Built World stands in for the accounts, records and outside services a request acts on, so a request can be run end to end in a built copy and what it changed can be checked.

## Diagram

An arrow runs from the solution that provides to the solution that builds on it; its label is what the provider outputs.

```mermaid
flowchart LR
    s0["Model Plumbing<br/><i>model-plumbing</i>"]
    s1["Science<br/><i>the-science</i>"]
    s2["learning"]
    s3["Research Freshness Reader<br/><i>research-freshness-reader</i>"]
    s0 -->|"The model's answer to a prompt at a tier"| s1
    s0 -->|"The model's answer to a prompt at a tier"| s2
    s1 -->|"Observations of papers, with their sources"| s2
    s3 -->|"Days since the date, or the combined freshness reading with the stale areas named"| s2
```

## Running experiments

1. `exp-review-search-quality` Review arm returns opened, on-topic items: How should the systematic review plan its queries, screen its hits and open pages so that a quick review on the keyless search arm returns on-topic items read from the page rather than result snippets? (reevaluate 2026-12-08)

## One level below

This intent is implemented by the sub-intents and solutions below it; each shows whether it goes deeper.

- [Standing in for the world a request acts on](built_world/README.md) (sub-intent): A request is measured in a built world of accounts, records and outside services, so what it changes can be checked before it touches anything real.
- [Asking a model through one measured path](model_plumbing/README.md) (sub-intent): Every part asks a model through one path: the tier is chosen by measurement and the vendor behind it can change without any part noticing.
- [Using the tools of the outside world](tools/README.md) (sub-intent): The AI uses the tool of each category the person's authority allows, and a category gains a better integration without any product rewriting its code.
- Science (solution with no page of its own, its implementations are in this intent's specifications): Bring in public science a reader can check.
- [Learning](learning/README.md) (solution with implementations and parts below it): Keep what the hub recommends current with the outside.

## Solutions at a glance

| Solution | Handle | Entry call | Selected implementation | Metric |
|---|---|---|---|---|
| Model Plumbing: Choose the measured model for the tier, ask it through the vendor caller and report the text. | `model-plumbing` | `hubofhubs.run("model-plumbing", ...)` | Asking a model through one measured path (`model_plumbing`) | Model asked at the tier, within the budget |
| Science: Search the strongest sources available and return their findings as citable observations. | `the-science` | `hubofhubs.run("the-science", 'meditation and attention')` | OpenAlex semantic search (`openalex_semantic`) | Research question finds its paper |
| Tools: Choose the best integration of each category by measurement, and keep the long tail as registry entries. | `the-tools` | `hubofhubs.run("the-tools", ...)` | Using the tools of the outside world (`tools`) | The best integration of each category is chosen, Share of connections that need no code, Integration added with zero code, Integration served by combined hubs, Integration available within the weekly refresh, Integration credentials stay with their user |
| Built World: Build the accounts, records and earlier conversation a case needs, run the request through the implementation, and record what changed and the reply. | `built-world` | no entry declared | Standing in for the world a request acts on (`built_world`) | What changed in a built world matches what must and must not change |
| Learning: Take a question and the decision it informs, size the review to that decision, fix the method before searching, search through Web Search and The Science, screen, extract and grade, synthesise, decide for each candidate, state what each item changed, set the revisit date, and return the investigation record of the ESOI knowledge search standard; report what is past its revisit date. | `learning` | `hubofhubs.run("learning", '2026-11-03')` | Systematic review (`systematic_review`) | Research kept current and done as a review, Public stage sourced and triangulated, Best in circumstance with variants, Research recorded and reused |
| Research Freshness Reader: Read the recorded research dates and report the days since each. | `research-freshness-reader` | `hubofhubs.run("research-freshness-reader", '2026-10-01')` | Registry date scan (`registry_scan`) | Registry freshness reading |

### Top implementations of Science

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | OpenAlex semantic search (`openalex_semantic`) | score 0.53 (52 of 150 cases) | free | selected |
| 2 | Semantic and web paper search (`openalex_semantic_and_web`) | score 0.51 (49 of 150 cases) | $0.0003 |  |
| 3 | Web research (`web_research`) | score 0.37 (18 of 150 cases) | $0.0007 |  |

3 more compared; the full list is in the results log.

**How it is scored:** Research question finds its paper. The paper that answers a research question is among the observations an arm returns.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Problems and ideals

**Problems**

- One public benchmark trusted alone (`hprob-public-evals-relied-on-singly`): One public benchmark is trusted alone to rank parts, although it may measure a different task, be saturated or leaked into training data, and its source is rarely checked.
- Best pick ignores circumstance (`hprob-one-best-pick-ignores-circumstance`): A part is ranked best overall, but which part is best depends on the circumstance (a cost limit, a speed limit, a language, the size of the input), so the single winner can be wrong for many users.
- Agent harness costly and slow on a subscription (`hprob-harness-dear-and-slow-on-the-subscription`): An agent harness used on a flat subscription is slow and spends more tokens than the work needs, partly because the context it is given is poor and partly because it repeats work through sub-agents and recursion.
- Claims without checkable sources (`hprob-claims-without-checkable-sources`): A factual or research answer often cites a web page, or nothing, instead of the papers and data that bear on it, so the reader cannot check it.
- The outside is wired into each part by hand (`hprob-the-outside-is-wired-into-each-part-by-hand`): Each part that needs a model or a tool is wired to one vendor or one integration directly, so a better model or tool outside the system cannot be adopted without rewriting parts.
- Research that decides a part is left in the chat (`hprob-research-is-left-in-the-chat`): A choice between parts rests on a web lookup whose queries, sources, exclusions and reasons stay in a conversation or a commit message, so the next person cannot see what was read, what was left out or when to redo it.
- What a request did outside is taken from its reply (`hprob-what-a-request-did-outside-is-taken-from-its-reply`): What the AI did to accounts, records and outside services is read from its own reply, because no built copy of the world it acted on is there to be read afterwards.
- Research dates read by hand (`hprob-research-dates-are-read-by-hand`): How old each area's research is has to be worked out by hand, so stale recommendations go unnoticed.

**Ideals**

- The best tool for each kind of task (`hideal-tools-chosen-by-category`): For every kind of task, the AI uses the best tool available to it, and a person says where their data lives only once.
- The best of the outside is in use (`hideal-the-outside-is-adopted-by-measurement`): A better model or tool outside the system is adopted because it measured better, with no part rewritten.

## Metrics and their leaders

- Model asked at the tier, within the budget (`metric-model-plumbing`): A question asked at a tier is answered by the model that tier names, and the goal record's model calls are spent one per question.: leader `model_plumbing`, 30 of 30 cases
- Research question finds its paper (`metric-the-science`): The paper that answers a research question is among the observations an arm returns.: leader `openalex_semantic`, 52 of 150 cases
- The best integration of each category is chosen (`metric-the-tools`): The best integration of each category is chosen by measurement.
- What changed in a built world matches what must and must not change (`metric-built-world`): What a request changes in the world built for it matches what must change and nothing that must not.
- Research kept current and done as a review (`metric-learning`): Every research area is inside its refresh window, and every knowledge search the hub does is a review whose record has the parts its size requires.: leader `systematic_review`, 30 of 30 cases
- Public stage sourced and triangulated (`metric-public-stage-sourced-and-triangulated`): A public evaluation stage is used only when its source is named and at least two independent public results agree with it.
- Best in circumstance with variants (`metric-best-in-circumstance-with-variants`): The winner of a seat is recorded per circumstance, with variants of a part compared on the same cases.
- Research recorded and reused (`metric-research-recorded-and-reused`): Research done while answering is kept in the structure and found again: a first question leaves a complete investigation linked to the solution it serves, with its findings as knowledge of that solution and one context item; a related question later finds it and reuses it with no new search; a stale or smaller one has only its gap searched and is updated in place; an unrelated question, a quick fact and another request's fenced research are left alone.: leader `recorded_research`, 33 of 33 cases
- Registry freshness reading (`metric-research-freshness-reader`): Each area's research age is read correctly and areas older than 90 days are named stale.: leader `registry_scan`, 41 of 41 cases

## Where to go next

- Sub-intent: [Standing in for the world a request acts on](built_world/README.md): A request is measured in a built world of accounts, records and outside services, so what it changes can be checked before it touches anything real.
- Sub-intent: [Asking a model through one measured path](model_plumbing/README.md): Every part asks a model through one path: the tier is chosen by measurement and the vendor behind it can change without any part noticing.
- Sub-intent: [Using the tools of the outside world](tools/README.md): The AI uses the tool of each category the person's authority allows, and a category gains a better integration without any product rewriting its code.
- Parent intent: [The best parts for AI intelligence, assembled and proven](../../esoi/README.md)
- Repository: [top README](../../README.md)
- Specifications beside the code: [hubofhubs/world/learning](learning/README.md), [hubofhubs/world/science](science/README.md), [hubofhubs/world/learning/research_freshness_reader](learning/research_freshness_reader/README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)
- Specifications: [intent.csv](intent.csv), [problems.csv](problems.csv), [ideals.csv](ideals.csv), [solutions.csv](solutions.csv), [implementations.csv](implementations.csv), [metrics.csv](metrics.csv)
- This intent's solutions, problems and ideals are kept in the folders beside the code listed above; `esoi specs where ID` names the file of any specification
- Diagram page: [diagram.md](diagram.md)

---

## The full specifications

### Problems

- One public benchmark trusted alone (`hprob-public-evals-relied-on-singly`): One public benchmark is trusted alone to rank parts, although it may measure a different task, be saturated or leaked into training data, and its source is rarely checked.
- Best pick ignores circumstance (`hprob-one-best-pick-ignores-circumstance`): A part is ranked best overall, but which part is best depends on the circumstance (a cost limit, a speed limit, a language, the size of the input), so the single winner can be wrong for many users.
- Agent harness costly and slow on a subscription (`hprob-harness-dear-and-slow-on-the-subscription`): An agent harness used on a flat subscription is slow and spends more tokens than the work needs, partly because the context it is given is poor and partly because it repeats work through sub-agents and recursion.
- Claims without checkable sources (`hprob-claims-without-checkable-sources`): A factual or research answer often cites a web page, or nothing, instead of the papers and data that bear on it, so the reader cannot check it.
- The outside is wired into each part by hand (`hprob-the-outside-is-wired-into-each-part-by-hand`): Each part that needs a model or a tool is wired to one vendor or one integration directly, so a better model or tool outside the system cannot be adopted without rewriting parts.
- Research that decides a part is left in the chat (`hprob-research-is-left-in-the-chat`): A choice between parts rests on a web lookup whose queries, sources, exclusions and reasons stay in a conversation or a commit message, so the next person cannot see what was read, what was left out or when to redo it.
- What a request did outside is taken from its reply (`hprob-what-a-request-did-outside-is-taken-from-its-reply`): What the AI did to accounts, records and outside services is read from its own reply, because no built copy of the world it acted on is there to be read afterwards.
- Research dates read by hand (`hprob-research-dates-are-read-by-hand`): How old each area's research is has to be worked out by hand, so stale recommendations go unnoticed.

### Ideals

- The best tool for each kind of task (`hideal-tools-chosen-by-category`): For every kind of task, the AI uses the best tool available to it, and a person says where their data lives only once.
- The best of the outside is in use (`hideal-the-outside-is-adopted-by-measurement`): A better model or tool outside the system is adopted because it measured better, with no part rewritten.

### Solutions

| Solution | Handle | Selected | Metric |
|---|---|---|---|
| Model Plumbing: Choose the measured model for the tier, ask it through the vendor caller and report the text. | `model-plumbing` | Asking a model through one measured path (`model_plumbing`) | Model asked at the tier, within the budget |
| Science: Search the strongest sources available and return their findings as citable observations. | `the-science` | OpenAlex semantic search (`openalex_semantic`) | Research question finds its paper |
| Tools: Choose the best integration of each category by measurement, and keep the long tail as registry entries. | `the-tools` | Using the tools of the outside world (`tools`) | The best integration of each category is chosen, Share of connections that need no code, Integration added with zero code, Integration served by combined hubs, Integration available within the weekly refresh, Integration credentials stay with their user |
| Built World: Build the accounts, records and earlier conversation a case needs, run the request through the implementation, and record what changed and the reply. | `built-world` | Standing in for the world a request acts on (`built_world`) | What changed in a built world matches what must and must not change |
| Learning: Take a question and the decision it informs, size the review to that decision, fix the method before searching, search through Web Search and The Science, screen, extract and grade, synthesise, decide for each candidate, state what each item changed, set the revisit date, and return the investigation record of the ESOI knowledge search standard; report what is past its revisit date. | `learning` | Systematic review (`systematic_review`) | Research kept current and done as a review, Public stage sourced and triangulated, Best in circumstance with variants, Research recorded and reused |
| Research Freshness Reader: Read the recorded research dates and report the days since each. | `research-freshness-reader` | Registry date scan (`registry_scan`) | Registry freshness reading |

### Implementations

| Implementation | Handle | Where | Sub-intent |
|---|---|---|---|
| Web research | `the-science:web_research` | [hubofhubs/world/tools/web_search/research.py](tools/web_search/research.py) |  |
| Stale areas and one search | `learning:registry_research` | [hubofhubs/world/learning/registry_research.py](learning/registry_research.py) |  |
| Systematic review | `learning:systematic_review` | [hubofhubs/world/learning/systematic_review.py](learning/systematic_review.py) |  |
| Recorded and reused research | `learning:recorded_research` | [hubofhubs/world/learning/recorded_research.py](learning/recorded_research.py) |  |
| OpenAlex keyword search | `the-science:openalex` | [hubofhubs/world/science/openalex.py](science/openalex.py) |  |
| OpenAlex semantic search | `the-science:openalex_semantic` | [hubofhubs/world/science/openalex_semantic.py](science/openalex_semantic.py) |  |
| OpenAlex keywords, rule rewrite | `the-science:openalex_keywords` | [hubofhubs/world/science/openalex_keywords.py](science/openalex_keywords.py) |  |
| OpenAlex keywords, model rewrite | `the-science:openalex_keywords_model` | [hubofhubs/world/science/openalex_keywords.py](science/openalex_keywords.py) |  |
| Semantic and web paper search | `the-science:openalex_semantic_and_web` | [hubofhubs/world/science/openalex_semantic_and_web.py](science/openalex_semantic_and_web.py) |  |
| Registry date scan | `research-freshness-reader:registry_scan` | [hubofhubs/world/learning/research_freshness_reader/registry.py](learning/research_freshness_reader/registry.py) |  |
| Standing in for the world a request acts on | `built-world:built_world` | hubofhubs/world/built_world/ | [built_world](built_world/README.md) |
| Asking a model through one measured path | `model-plumbing:model_plumbing` | [hubofhubs/world/model_plumbing/via_vendor.py](model_plumbing/via_vendor.py) | [model_plumbing](model_plumbing/README.md) |
| Using the tools of the outside world | `the-tools:tools` | [hubofhubs/world/tools/flow.py](tools/flow.py) | [tools](tools/README.md) |

### Experiments

- `exp-review-search-quality` (running, from 2026-11-16, reevaluate 2026-12-08): How should the systematic review plan its queries, screen its hits and open pages so that a quick review on the keyless search arm returns on-topic items read from the page rather than result snippets? Held fixed: search arm = claude_login; model caller = claude_cli; size = quick; no paid model or search call.
- `exp-keyless-review-path` (ended, from 2026-11-16, reevaluate 2026-11-16): Can an unattended review run through the hub's own review with no paid search or model call when a paid search key is present in the environment? Held fixed: size = quick; one real question; paid keys removed from the trial process.
- `exp-watch-tool-registries` (planned, from 2026-11-20, reevaluate 2026-11-27): Which tool registries, connectors and MCP servers were newly released or materially changed in the last 7 days, and is any worth connecting? Held fixed: refresh every 7 days; size = quick.
- `exp-science-dense-recall` (planned, from 2026-11-25, reevaluate 2026-12-01): Does a dense embedding retriever over paper titles and abstracts, as in the public literature-search benchmark, beat the selected meaning-based arm (12 of 40 offline) on the same 40 questions? Held fixed: the same 40 questions; offline stage; no paid call.

### Metrics

- Model asked at the tier, within the budget (`metric-model-plumbing`): A question asked at a tier is answered by the model that tier names, and the goal record's model calls are spent one per question.; `esoi run model_call --impl model_plumbing`
- Research question finds its paper (`metric-the-science`): The paper that answers a research question is among the observations an arm returns.; `esoi run know_the_world --impl openalex_semantic_and_web; esoi run know_the_world --impl openalex_semantic; esoi run know_the_world --impl web_research; esoi run know_the_world --impl openalex; esoi run know_the_world --impl openalex_keywords; esoi run know_the_world --impl openalex_keywords_model`
- The best integration of each category is chosen (`metric-the-tools`): The best integration of each category is chosen by measurement.; `none`
- What changed in a built world matches what must and must not change (`metric-built-world`): What a request changes in the world built for it matches what must change and nothing that must not.; `none`
- Research kept current and done as a review (`metric-learning`): Every research area is inside its refresh window, and every knowledge search the hub does is a review whose record has the parts its size requires.; `esoi run learning_review --impl systematic_review; esoi run learning_review --impl registry_research`
- Public stage sourced and triangulated (`metric-public-stage-sourced-and-triangulated`): A public evaluation stage is used only when its source is named and at least two independent public results agree with it.; `python3 -m pytest tests/test_public_benchmarks.py`
- Best in circumstance with variants (`metric-best-in-circumstance-with-variants`): The winner of a seat is recorded per circumstance, with variants of a part compared on the same cases.; `python3 -m pytest hubofhubs/world/tests/test_tiers.py`
- Research recorded and reused (`metric-research-recorded-and-reused`): Research done while answering is kept in the structure and found again: a first question leaves a complete investigation linked to the solution it serves, with its findings as knowledge of that solution and one context item; a related question later finds it and reuses it with no new search; a stale or smaller one has only its gap searched and is updated in place; an unrelated question, a quick fact and another request's fenced research are left alone.; `esoi run research_recorded --impl systematic_review; esoi run research_recorded --impl recorded_research`
- Registry freshness reading (`metric-research-freshness-reader`): Each area's research age is read correctly and areas older than 90 days are named stale.; `esoi run stay_current --impl registry_scan`


*Generated from the CSV files beside this page by `esoi readmes`. Edit the CSV files, not this page.*
