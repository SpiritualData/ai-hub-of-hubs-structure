# The World

**Vision statement:** The AI system optimally learns and interacts with the world outside of it.

Breadcrumb: [Top](../../esoi/README.md) > The World

This sub-intent is an implementation of the solution `bring-in-the-outside-world` of its parent intent [`hub-of-hubs`](../../esoi/README.md).

**Opportunities:** Tool categories as solutions, with integrations as their implementations, go beyond bringing in a web search, and a category can gain a better integration without any product rewriting its code. The models the hub asks and the freshness of its research change with the outside too.

**Description:** Awareness of the outside and interaction with it. Brings the outside in through Tools (Web Search) and Science. Model Plumbing and Learning are the other parts of World and have their own entries.

**Advantages:** One call brings in sources and papers.

**Disadvantages:** Only the web search and papers are brought in today.

**Artifacts:** [hubofhubs/world/flow.py](flow.py)

## How the solutions fit together

World is how the system learns what is outside it and acts on it. Science returns observations of public research that a reader can cite. Tools lets the AI use the tool of a category through Web Search, File Reading, File Editing, Connected System Operations or Delegated Agent Sessions, and refuses a category the authority does not allow. File Editing makes its one-call edit through Vendor Model Caller at the tier that Model Tier Chooser picks. Model Plumbing is how every part asks a model, through Model Tier Chooser and Vendor Model Caller. Vendor Model Caller steps to the next provider when one fails. Learning keeps the research current by reading dates through Research Freshness Reader.

## Diagram

Each arrow points to a solution that uses the outputs of the one it comes from, and its label names those outputs.

```mermaid
flowchart LR
    accTitle: How the solutions of The World connect
    accDescr: 4 solutions and 4 arrows. Each arrow runs from a solution to one that uses what it gives. The list below the diagram says the same in words.
    s0["Send model calls through one path<br/>(send-model-calls-through-one-path)"]
    s1["Bring in public science<br/>(bring-in-public-science)"]
    s2["Keep recommendations current<br/>(keep-recommendations-current)"]
    s3["Report research freshness<br/>(report-research-freshness)"]
    s0 -->|"answer"| s1
    s0 -->|"answer"| s2
    s1 -->|"paper_observations"| s2
    s3 -->|"days_since, freshness_reading"| s2
```

The same in words:

- Send model calls through one path gives answer to Bring in public science
- Send model calls through one path gives answer to Keep recommendations current
- Bring in public science gives paper observations to Keep recommendations current
- Report research freshness gives days since, freshness reading to Keep recommendations current

## Code view

Each solution as a function call: inputs by position, parameters by name, outputs on the left.

```python
answer = send_model_calls_through_one_path(prompt, tier=tier, spend_limit=spend_limit)
paper_observations = bring_in_public_science(queries, result_limit, fresh_flag, page_address, focus, part, full_flag, result_limit=result_limit, require_fresh=require_fresh, web_search=web_search, api_key=api_key, contact_address=contact_address, timeout=timeout)
tool_result = use_the_best_tool_of_each_category(category, request)
investigation_record, stale_areas, learning_due = keep_recommendations_current(research_question, decision, known_leads, subject, iso_date, decision_weight=decision_weight, keep_criteria=keep_criteria, refresh_days=refresh_days, use_model=use_model, reuse_investigations=reuse_investigations, today=today)
days_since, freshness_reading = report_research_freshness(iso_date, registry_facts, consumer_connections, today=today)
```

## Running experiments

1. `exp-science-dense-recall` Science search finds the paper that answers a question: Does a dense embedding retriever over paper titles and abstracts, as in the public literature-search benchmark, beat the selected meaning-based arm (12 of 40 offline) on the same 40 questions? (reevaluate 2027-01-12; overdue after that day)
2. `exp-review-search-quality` Review arm returns opened, on-topic items: How should the systematic review plan its queries, screen its hits and open pages so that a quick review on the keyless search arm returns on-topic items read from the page rather than result snippets? (reevaluate 2027-01-12; overdue after that day)

## Problems and ideals

**Problems**

- **[One public benchmark trusted alone](SPECS.md#hprob-public-evals-relied-on-singly):** One public benchmark is trusted alone to rank parts, although it may measure a different task, be saturated or leaked into training data, and its source is rarely checked.
- **[Best pick ignores circumstance](SPECS.md#hprob-one-best-pick-ignores-circumstance):** A part is ranked best overall, but which part is best depends on the circumstance (a cost limit, a speed limit, a language, the size of the input), so the single winner can be wrong for many users.
- **[Agent harness costly and slow on a subscription](SPECS.md#hprob-harness-dear-and-slow-on-the-subscription):** An agent harness used on a flat subscription is slow and spends more tokens than the work needs, partly because the context it is given is poor and partly because it repeats work through sub-agents and recursion.
- **[Claims without checkable sources](SPECS.md#hprob-claims-without-checkable-sources):** A factual or research answer often cites a web page, or nothing, instead of the papers and data that bear on it, so the reader cannot check it.
- **[The outside is wired into each part by hand](SPECS.md#hprob-the-outside-is-wired-into-each-part-by-hand):** Each part that needs a model or a tool is wired to one vendor or one integration directly, so a better model or tool outside the system cannot be adopted without rewriting parts.
- **[Research that decides a part is left in the chat](SPECS.md#hprob-research-is-left-in-the-chat):** A choice between parts rests on a web lookup whose queries, sources, exclusions and reasons stay in a conversation or a commit message, so the next person cannot see what was read, what was left out or when to redo it.
- **[What a request did outside is taken from its reply](SPECS.md#hprob-what-a-request-did-outside-is-taken-from-its-reply):** What the AI did to accounts, records and outside services is read from its own reply, because no built copy of the world it acted on is there to be read afterwards.
- **[Research dates read by hand](learning/research_freshness_reader/SPECS.md#hprob-research-dates-are-read-by-hand):** How old each area's research is has to be worked out by hand, so stale recommendations go unnoticed.

**Ideals**

- **[The best tool for each kind of task](SPECS.md#hideal-tools-chosen-by-category):** For every kind of task, the AI uses the best tool available to it, and a person says where their data lives only once.
- **[The best of the outside is in use](SPECS.md#hideal-the-outside-is-adopted-by-measurement):** A better model or tool outside the system is adopted because it measured better, with no part rewritten.

## Solutions

### [Send model calls through one path](SPECS.md#send-model-calls-through-one-path) ([`send-model-calls-through-one-path`](SPECS.md#send-model-calls-through-one-path))

**Purpose:** Give every part one measured path to a model, so cost and failover are chosen once, and spend the model calls of the goal record's budget.

**Approach:** Choose the measured model for the tier, ask it through the vendor caller and report the text.

**Application question:** How capable must the model be, and how much may a call cost?

**Out of scope:** What to ask the model (each part does that), writing the response (the Response Writer does that) and the language models themselves, which are the vendors'.

- **Problems:**
  - **[Every part picks its own model](model_plumbing/SPECS.md#hprob-every-part-picks-its-own-model):** When each part that needs a model chooses and calls it its own way, tier choice, cost and failover are repeated in each part and drift apart.
  - **[The outside is wired into each part by hand](SPECS.md#hprob-the-outside-is-wired-into-each-part-by-hand):** Each part that needs a model or a tool is wired to one vendor or one integration directly, so a better model or tool outside the system cannot be adopted without rewriting parts.
- **Ideals:**
  - **[Swappable parts](../SPECS.md#hi4):** When a better part appears or a part fails, the system keeps working with the better or the working one, and no caller changes.
  - **[The best option for each case is in use](../SPECS.md#hi1):** The implementations selected for solutions always reflect the best alternative available across all known resources and methods.
- **Uses:** [Choose a model for each tier](model_plumbing/model_tier_chooser/README.md), [Form a prompt from its solution](model_plumbing/solution_prompts/README.md), [Select knowledge for a slot](model_plumbing/solution_prompts/README.md), [Rate a prompt solution](model_plumbing/solution_prompts/README.md), [Write a prompt solution spec](model_plumbing/solution_prompts/README.md), [specification-writing](model_plumbing/solution_prompts/README.md), [Get the data for named slots](model_plumbing/solution_prompts/README.md), [Migrate a prompt to a solution](model_plumbing/solution_prompts/README.md), [Brief a worker session](model_plumbing/solution_prompts/README.md), [Form a compact prompt from its solution](model_plumbing/solution_prompts/README.md), [Call a vendor's model](model_plumbing/vendor_model_caller/README.md)
- **Used by:** [Plan and respond to a request](../intelligence/SPECS.md#plan-and-respond-to-a-request), [Learn from feedback](../consciousness/feedback_learning/README.md), [Simulate people for measurement](../consciousness/simulated_people/README.md), [Signal risks before risky steps](../intelligence/nervous_system/README.md), [Keep recommendations current](learning/README.md), [Bring in public science](SPECS.md#bring-in-public-science), [Check a decision with independent views](../intelligence/critical_thinking/decision_check/README.md), [Apply changes to ESOI specifications](../intelligence/critical_thinking/esoi_application/README.md), [Check goal completion](../intelligence/critical_thinking/goal_completion/README.md), [Translate success into metrics](../intelligence/critical_thinking/metric_translation/README.md), [Judge response quality](../intelligence/critical_thinking/response_quality/README.md), [Pass requests through every relevant solution](../intelligence/critical_thinking/solution_passes/README.md), [Specify what work settles](../intelligence/critical_thinking/what_work_settles/README.md), [Delegate work with its authority](../intelligence/mind/delegation/README.md), [Change a project's code](../intelligence/mind/delegation/README.md), [Plan a request into pieces](../intelligence/mind/planner/README.md), [Resolve a reference](../intelligence/mind/reference_resolver/README.md), [Route a request](../intelligence/mind/request_router/README.md), [Write the response](../intelligence/mind/response_writer/README.md), [Find relevant solutions](../intelligence/subconscious/relevant_solutions/README.md), [Bring in the outside world](../README.md)
- **Entry call:** `hubofhubs.run("send-model-calls-through-one-path", ...)`
- **Selected implementation:** **[Model Plumbing](model_plumbing/README.md):** Asking a model through one measured path. Asks the vendor the hub assembled with the model the tier chooser measured best for the tier, a model id used as given, and spends the goal record's model calls.
- **Latest result:** Model Plumbing (`model_plumbing`), 100% (30 of 30 cases), 2026-11-04
- **Declared, but not returned by the entry call yet:** `answer`. The call returns a report on the parts of the solution
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-send-model-calls-through-one-path):** Thirty written tier cases against a recording provider (evaluation/model_call) and the budget cases of hubofhubs/world/model_plumbing/tests/test_models_via_provider.py. Cannot see: Checks the call, not that the answer is any good.
  - **Formula:** [(measurement-harness, 0.3333), (scripted-check, 0.3333), (resource-metering, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[resource-metering](../self/integrity/measuring_methods/SPECS.md#resource-metering)**

### [Bring in public science](SPECS.md#bring-in-public-science) ([`bring-in-public-science`](SPECS.md#bring-in-public-science))

**Purpose:** Bring in public science a reader can check.

**Approach:** Search the strongest sources available and return their findings as citable observations.

**Application question:** Must the research be new, or does older research do?

**Out of scope:** Searching the web in general (Web Search does that) and reading a person's own data (Internal Context declares where it is and File Reading reads it).

- **Problems:**
  - **[Parts not compared on the job at hand](../SPECS.md#hp2):** Lists of hubs say what exists, not which works best for a given job or how well parts work together. Public benchmarks rank some parts, but rarely on the cases a team actually has, and rarely together.
  - **[Claims without checkable sources](SPECS.md#hprob-claims-without-checkable-sources):** A factual or research answer often cites a web page, or nothing, instead of the papers and data that bear on it, so the reader cannot check it.
- **Ideals:**
  - **[The best option for each case is in use](../SPECS.md#hi1):** The implementations selected for solutions always reflect the best alternative available across all known resources and methods.
- **Uses:** [Search the web](tools/web_search/README.md), [Send model calls through one path](SPECS.md#send-model-calls-through-one-path)
- **Used by:** [Keep recommendations current](learning/README.md), [Delegate work with its authority](../intelligence/mind/delegation/README.md), [Bring in the outside world](../README.md)
- **Entry call:** `hubofhubs.run("bring-in-public-science", 'meditation and attention')`
- **Selected implementation:** **[OpenAlex Semantic Search](science/SPECS.md#bring-in-public-scienceopenalex_semantic):** Matches the question to titles and abstracts by meaning, using OpenAlex's own embeddings.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-bring-in-public-science):** Cases passed over LitSearch questions, matched by exact title. Cannot see: A title printed differently is missed, and a summary that names the paper is counted as found.
  - **Formula:** [(measurement-harness, 0.25), (reference-set-check, 0.25), (when-metrics-are-run, 0.25), (resource-metering, 0.25)]
  - **Measured by:**
    - **[measurement-harness](../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[reference-set-check](../self/integrity/measuring_methods/SPECS.md#reference-set-check)**
    - **[when-metrics-are-run](../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)**
    - **[resource-metering](../self/integrity/measuring_methods/SPECS.md#resource-metering)**

#### Top implementations of Bring in public science

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | OpenAlex Semantic, Local Reorder (`openalex_dense`) | score 0.59 (18 of 40 cases) | free |  |
| 2 | OpenAlex Semantic Search (`openalex_semantic`) | score 0.55 (15 of 40 cases) | free | selected |
| 3 | OpenAlex Keywords, Rule Rewrite (`openalex_keywords`) | 8% (3 of 40 cases) | free |  |

The one in use is chosen at the deciding stage of the cascade (see the leaderboard), which can differ from the latest run ranked here.

4 more compared; the full list is in the results log.

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-bring-in-public-science)**. Cases passed over LitSearch questions, matched by exact title.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

### [Use the best tool of each category](SPECS.md#use-the-best-tool-of-each-category) ([`use-the-best-tool-of-each-category`](SPECS.md#use-the-best-tool-of-each-category))

**Purpose:** Let the AI use the best tool of each category (web search, reading files, editing files, connected systems, agent sessions) without a product wiring each one, refusing a category the Representative's authority does not allow and data outside its data scope.

**Approach:** Choose the best integration of each category by measurement, and keep the long tail as registry entries.

**Out of scope:** Which tool the system's own data uses (Internal Context declares that), judging whether a goal was met (Goal Completion does that) and the system's enduring integrations (Hands does that).

- **Problems:**
  - **[Every product wires its own tools](tools/SPECS.md#hprob-each-product-wires-its-own-tools):** Each product wires its own integrations and finds a person's data its own way, so a new kind of integration means new code and a person's data locations are asked for again by every product.
  - **[The outside is wired into each part by hand](SPECS.md#hprob-the-outside-is-wired-into-each-part-by-hand):** Each part that needs a model or a tool is wired to one vendor or one integration directly, so a better model or tool outside the system cannot be adopted without rewriting parts.
- **Ideals:**
  - **[The best tool for each kind of task](SPECS.md#hideal-tools-chosen-by-category):** For every kind of task, the AI uses the best tool available to it, and a person says where their data lives only once.
  - **[The best of the outside is in use](SPECS.md#hideal-the-outside-is-adopted-by-measurement):** A better model or tool outside the system is adopted because it measured better, with no part rewritten.
- **Uses:** [Execute actions in the model's format](tools/agent_action_format/README.md), [Run commands safely](tools/command_execution/README.md), [Operate connected systems](tools/connected_system_operations/README.md), [Read from a connected source](tools/connected_system_operations/README.md), [Write through MCP](tools/connected_system_operations/README.md), [Delegate work to agent sessions](tools/delegated_agent_sessions/README.md), [Edit files as asked](tools/file_editing/README.md), [Read files within a folder](tools/file_reading/README.md), [Search the web](tools/web_search/README.md)
- **Used by:** [Plan and respond to a request](../intelligence/SPECS.md#plan-and-respond-to-a-request), [Delegate work with its authority](../intelligence/mind/delegation/README.md), [Bring in the outside world](../README.md)
- **Entry call:** `hubofhubs.run("use-the-best-tool-of-each-category", ...)`
- **Selected implementation:** **[The Tools](tools/README.md):** Using the tools of the outside world. Uses a tool by its category and calls the category's entry point.
- **Latest result:** not measured yet
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-use-the-best-tool-of-each-category-the-tools):** The best integration of each category is chosen by measurement. Draft: no cases or runs exist yet.
  - **Formula:** [(measurement-harness, 1)]
  - **Measured by:**
    - **[measurement-harness](../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
- **Metric:** **[Build a world for a request to act on](tools/SPECS.md#metric-for-use-the-best-tool-of-each-category-integration-added-with-zero-code):** Build the accounts, records and outside services a request acts on and run the request end to end in them.
  - **Formula:** [(measurement-harness, 0.3333), (build-a-world-for-a-request-to-act-on, 0.3333), (scripted-check, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[Build a world for a request to act on](../self/integrity/measuring_methods/SPECS.md#build-a-world-for-a-request-to-act-on):** Build the accounts, records and outside services a request acts on and run the request end to end in them.
    - **[scripted-check](../self/integrity/measuring_methods/SPECS.md#scripted-check)**
- **Metric:** **[Measure implementations on real cases](tools/SPECS.md#metric-for-use-the-best-tool-of-each-category-integration-served-by-combined-hubs):** The share of an app's actions covered by the catalog entry, counting every hub it names.
  - **Formula:** [(measurement-harness, 0.5), (scripted-check, 0.5)]
  - **Measured by:**
    - **[measurement-harness](../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../self/integrity/measuring_methods/SPECS.md#scripted-check)**
- **Metric:** **[Measure implementations on real cases](tools/SPECS.md#metric-for-use-the-best-tool-of-each-category-integration-availability-lag):** Per integration a hub lists: days from the hub listing date to the first successful user connect in a test account (target at most 7, the weekly refresh). Read from catalog sync timestamps, never estimated. Draft: no run exists yet. Cannot see: It measures time to a first user connection, so it does not see an integration that connects but cannot be used.
  - **Formula:** [(measurement-harness, 0.5), (scripted-check, 0.5)]
  - **Measured by:**
    - **[measurement-harness](../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../self/integrity/measuring_methods/SPECS.md#scripted-check)**
- **Metric:** **[Build a world for a request to act on](tools/SPECS.md#metric-for-use-the-best-tool-of-each-category-integration-credential-isolation):** Build the accounts, records and outside services a request acts on and run the request end to end in them.
  - **Formula:** [(measurement-harness, 0.3333), (build-a-world-for-a-request-to-act-on, 0.3333), (scripted-check, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[Build a world for a request to act on](../self/integrity/measuring_methods/SPECS.md#build-a-world-for-a-request-to-act-on):** Build the accounts, records and outside services a request acts on and run the request end to end in them.
    - **[scripted-check](../self/integrity/measuring_methods/SPECS.md#scripted-check)**
- **Metric:** **[Measure implementations on real cases](tools/SPECS.md#metric-for-use-the-best-tool-of-each-category-connection-config-share):** Scores, per area, whether a hub is registered and connected by configuration, given a consumer's binding. A metric of Tools and of Hands (formerly the Connection Scorer solution). Cases passed over written bindings and registry facts. Cannot see: A fake hub proves the configuration path, not that every real integration fits it.
  - **Formula:** [(measurement-harness, 0.5), (scripted-check, 0.5)]
  - **Measured by:**
    - **[measurement-harness](../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../self/integrity/measuring_methods/SPECS.md#scripted-check)**

### [Keep recommendations current](learning/README.md) ([`keep-recommendations-current`](learning/SPECS.md#keep-recommendations-current))

**Purpose:** Keep what the hub recommends current with the outside.

**Approach:** Take a question and the decision it informs, size the review to that decision, fix the method before searching, search through Web Search and The Science, screen, extract and grade, synthesise, decide for each candidate, state what each item changed, set the revisit date, and return the investigation record of the ESOI knowledge search standard; report what is past its revisit date.

**Application question:** How much rides on your decision, and how old may the research be?

**Out of scope:** Judging whether a recommendation is still best (the metric of each solution does that), and acting on a finding (the applied part names what changes; the owner of the record changes it).

- **Problems:**
  - **[Picks go out of date](../SPECS.md#hp3):** A part that was best a few months ago can be overtaken by a newer one, and without a fresh comparison the team using it often does not notice.
  - **[One public benchmark trusted alone](SPECS.md#hprob-public-evals-relied-on-singly):** One public benchmark is trusted alone to rank parts, although it may measure a different task, be saturated or leaked into training data, and its source is rarely checked.
  - **[Best pick ignores circumstance](SPECS.md#hprob-one-best-pick-ignores-circumstance):** A part is ranked best overall, but which part is best depends on the circumstance (a cost limit, a speed limit, a language, the size of the input), so the single winner can be wrong for many users.
  - **[Research that decides a part is left in the chat](SPECS.md#hprob-research-is-left-in-the-chat):** A choice between parts rests on a web lookup whose queries, sources, exclusions and reasons stay in a conversation or a commit message, so the next person cannot see what was read, what was left out or when to redo it.
- **Ideals:**
  - **[Always current](../SPECS.md#hi3):** What the hub recommends reflects the best parts available now.
  - **[Common-sense metrics, sourced stages](../SPECS.md#hideal-common-sense-metrics-with-sourced-stages):** Every metric is a plain check anyone would accept, and its stages come from public evaluations whose sources are named and compared with each other.
  - **[Best in each circumstance, with variants](../SPECS.md#hideal-best-in-circumstance-with-variants):** Each user gets the part that is best under their own limits, such as cost, speed, language or input size.
- **Uses:** [Report research freshness](learning/research_freshness_reader/README.md), [Bring in public science](SPECS.md#bring-in-public-science), [Send model calls through one path](SPECS.md#send-model-calls-through-one-path), [Search the web](tools/web_search/README.md)
- **Used by:** [Verify system integrity](../self/integrity/README.md), [Bring in the outside world](../README.md)
- **Entry call:** `hubofhubs.run("keep-recommendations-current", '2026-11-03')`
- **Selected implementation:** **[Systematic Review](learning/SPECS.md#keep-recommendations-currentsystematic_review):** Does a knowledge search as a small systematic review sized to the decision, searches through Web Search and The Science, and returns the investigation record: protocol, queries with dates, counted screening, graded items, synthesis, decisions, the applied part and a revisit date. Reports what learning is due.
- **Latest result:** Systematic Review (`systematic_review`), 15% (5 of 33 cases), 2026-11-11
- **Metric:** **[Measure implementations on real cases](learning/SPECS.md#metric-for-keep-recommendations-current-learning):** Share of review cases passed over fixed fake search results (record parts, counted exclusions with reasons, grades by the rule, unknowns, a decision per candidate, the applied part, the revisit date), with the freshness of each seat. Cannot see: Scripted fake results show the arm applies the rules, not that its answers are right on the real web; the real stages read one and then three real reviews by hand.
  - **Formula:** [(measurement-harness, 0.3333), (scripted-check, 0.3333), (when-metrics-are-run, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[when-metrics-are-run](../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)**
- **Metric:** **[Measure implementations on real cases](learning/SPECS.md#metric-for-keep-recommendations-current-public-stage-sourced-and-triangulated):** The share of public stages with a named source and a second independent confirming result.
  - **Formula:** [(measurement-harness, 0.3333), (public-evidence, 0.3333), (scripted-check, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[public-evidence](../self/integrity/measuring_methods/SPECS.md#public-evidence)**
    - **[scripted-check](../self/integrity/measuring_methods/SPECS.md#scripted-check)**
- **Metric:** **[Measure implementations on real cases](learning/SPECS.md#metric-for-keep-recommendations-current-best-in-circumstance-with-variants):** Winners recorded per circumstance, and variants run beside their base on the same cases.
  - **Formula:** [(measurement-harness, 0.5), (scripted-check, 0.5)]
  - **Measured by:**
    - **[measurement-harness](../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../self/integrity/measuring_methods/SPECS.md#scripted-check)**
- **Metric:** **[Measure implementations on real cases](learning/SPECS.md#metric-for-keep-recommendations-current-research-recorded-and-reused):** Share of cases passed, each case weighing the same, read from the stores after the run (investigation files, knowledge files, context items) and the counted searches; the searches made on the reuse cases are reported as the cost saved. Cannot see: Scripted fake search results and a fixed judge reply show the arm records and reuses by its rules, not that a real judge picks the right earlier investigation on real questions; the real stages are a replay on a real consumer's chat.
  - **Formula:** [(measurement-harness, 0.25), (scripted-check, 0.25), (real-use-replay, 0.25), (resource-metering, 0.25)]
  - **Measured by:**
    - **[measurement-harness](../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[real-use-replay](../self/integrity/measuring_methods/SPECS.md#real-use-replay)**
    - **[resource-metering](../self/integrity/measuring_methods/SPECS.md#resource-metering)**

### [Report research freshness](learning/research_freshness_reader/README.md) ([`report-research-freshness`](learning/research_freshness_reader/SPECS.md#report-research-freshness))

**Purpose:** Read the registry's recorded dates and report how old each area's research is.

**Approach:** Read the recorded research dates and report the days since each.

**Out of scope:** Deciding which areas to research again (Learning does that) and doing the research.

**Normally carried out by:** registry scan (automation)

- **Problems:**
  - **[Picks go out of date](../SPECS.md#hp3):** A part that was best a few months ago can be overtaken by a newer one, and without a fresh comparison the team using it often does not notice.
  - **[Research dates read by hand](learning/research_freshness_reader/SPECS.md#hprob-research-dates-are-read-by-hand):** How old each area's research is has to be worked out by hand, so stale recommendations go unnoticed.
- **Ideals:**
  - **[Always current](../SPECS.md#hi3):** What the hub recommends reflects the best parts available now.
- **Used by:** [Keep recommendations current](learning/README.md), [Bring in the outside world](../README.md)
- **Entry call:** `hubofhubs.run("report-research-freshness", '2026-10-01')`
- **Selected implementation:** **[Registry Date Scan](learning/research_freshness_reader/SPECS.md#report-research-freshnessregistry_scan):** Reads the last researched date of each area in the registry and reports days since, with a 90 day staleness bar and the stale areas.
- **Latest result:** Registry Date Scan (`registry_scan`), 100% (41 of 41 cases), 2026-10-31
- **Metric:** **[Measure implementations on real cases](learning/research_freshness_reader/SPECS.md#metric-for-report-research-freshness):** Cases passed over a fixed set of registry dates, including edge dates. Cannot see: Reads the recorded date, not whether the recommendation is still the best.
  - **Formula:** [(measurement-harness, 0.3333), (scripted-check, 0.3333), (resource-metering, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[resource-metering](../self/integrity/measuring_methods/SPECS.md#resource-metering)**

## One level below

This intent is implemented by the sub-intents and solutions below it; each shows whether it goes deeper. A link to SPECS.md goes to a solution with no page of its own: its full specification, with its implementations, is there.

- **[Model Plumbing](model_plumbing/README.md)** (sub-intent): Every part asks a model through one path: the tier is chosen by measurement and the vendor behind it can change without any part noticing.
- **[The Tools](tools/README.md)** (sub-intent): The AI uses the tool of each category the person's authority allows, and a category gains a better integration without any product rewriting its code.
- **[Bring in public science](SPECS.md#bring-in-public-science)**: Bring in public science a reader can check.
- **[Keep recommendations current](learning/README.md)** (solution with implementations and parts below it): Keep what the hub recommends current with the outside.

## Specification files

- Specifications beside the code: [hubofhubs/world/learning](learning/README.md), [hubofhubs/world/science](science/README.md), [hubofhubs/world/learning/research_freshness_reader](learning/research_freshness_reader/README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)
- Specifications: [intent.csv](intent.csv), [problems.csv](problems.csv), [ideals.csv](ideals.csv), [solutions.csv](solutions.csv), [implementations.csv](implementations.csv), [metrics.csv](metrics.csv)
- This intent's solutions, problems and ideals are kept in the folders beside the code listed above; `esoi specs where ID` names the file of any specification
- Diagram page: [diagram.md](diagram.md)

*Generated from the CSV files beside this page by `esoi readmes`. Edit the CSV files, not this page.*
