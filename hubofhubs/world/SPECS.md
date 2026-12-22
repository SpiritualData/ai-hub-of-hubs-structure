# Specifications of world

**The World**
*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Parent intent: [The Best Parts for AI Intelligence, Assembled and Proven](../../esoi/SPECS.md#hub-of-hubs)

**Sub-intents**:
- [model_plumbing](model_plumbing/SPECS.md#model_plumbing) (Model Plumbing)
- [tools](tools/SPECS.md#tools) (The Tools)

## Intent

### world

<!-- esoi-base: name=7ab29133 vision_statement=5b9ba22c opportunities=243c968f solution_coherence=0151cf24 implements=e2c7fb88 artifacts=383c0274 disadvantages=22854a53 advantages=87dc7173 description=62f8a7fd -->

**Name:** The World

**Vision statement:** The AI system optimally learns and interacts with the world outside of it.

**Opportunities:** Tool categories as solutions, with integrations as their implementations, go beyond bringing in a web search, and a category can gain a better integration without any product rewriting its code. The models the hub asks and the freshness of its research change with the outside too.

**Solution coherence:** World is how the system learns what is outside it and acts on it. Science returns observations of public research that a reader can cite. Tools lets the AI use the tool of a category through Web Search, File Reading, File Editing, Connected System Operations or Delegated Agent Sessions, and refuses a category the authority does not allow. File Editing makes its one-call edit through Vendor Model Caller at the tier that Model Tier Chooser picks. Model Plumbing is how every part asks a model, through Model Tier Chooser and Vendor Model Caller. Vendor Model Caller steps to the next provider when one fails. Learning keeps the research current by reading dates through Research Freshness Reader.

**Implements:** [bring-in-the-outside-world](../SPECS.md#bring-in-the-outside-world) (Bring in the outside world)

**Artifacts:**
- [hubofhubs/world/flow.py](flow.py)

**Disadvantages:** Only the web search and papers are brought in today.

**Advantages:** One call brings in sources and papers.

**Description:** Awareness of the outside and interaction with it. Brings the outside in through Tools (Web Search) and Science. Model Plumbing and Learning are the other parts of World and have their own entries.

> Not filled in (add a line such as `**Solution diagram:** text` to fill one): Solution diagram.

## Problems

### hprob-public-evals-relied-on-singly

<!-- esoi-base: name=3deef385 description=c577bec8 who_has_it=011e3a32 significance=f5bdaf53 impediment=0445473d workarounds=ff24b1e3 solution_ids=669bd83f ideal_ids=42bd65ff parent_problem_ids=64e5f6f4 -->

**Name:** One public benchmark trusted alone

**Description:** One public benchmark is trusted alone to rank parts, although it may measure a different task, be saturated or leaked into training data, and its source is rarely checked.

**Who has it:** Anyone choosing AI parts from published scores.

**Significance:** A pick that rests on one score can be wrong for the job and still look certain.

**Impediment:** Public numbers differ in task, date and method, and a stage built from one source cannot tell which differences matter.

**Workarounds:** Leaderboards quoted whole, and figures a vendor reports about its own product.

**Solution ids:**
- [keep-recommendations-current](learning/SPECS.md#keep-recommendations-current) (Keep recommendations current)
- [assemble-the-whole-hub](../self/assembler/SPECS.md#assemble-the-whole-hub) (Assemble the whole hub)

**Ideal ids:**
- [hideal-common-sense-metrics-with-sourced-stages](../SPECS.md#hideal-common-sense-metrics-with-sourced-stages) (Common-sense metrics, sourced stages)

**Parent problem ids:**
- [HP2](../SPECS.md#hp2) (Parts not compared on the job at hand)

> Not filled in (add a line such as `**Constraints:** text` to fill one): Constraints.

### hprob-one-best-pick-ignores-circumstance

<!-- esoi-base: name=27539906 description=c3b7d8d8 who_has_it=e2f009d5 significance=74dfdd51 impediment=028ac3b3 workarounds=5719f575 solution_ids=669bd83f ideal_ids=d9b8770d parent_problem_ids=64e5f6f4 -->

**Name:** Best pick ignores circumstance

**Description:** A part is ranked best overall, but which part is best depends on the circumstance (a cost limit, a speed limit, a language, the size of the input), so the single winner can be wrong for many users.

**Who has it:** Teams that use the hub's default with a budget or latency limit that differs from the measured one.

**Significance:** The default is right on average and wrong for a case that is common for the user.

**Impediment:** Every circumstance multiplies the cases to run, and a variant of a part is easy to leave out of the comparison.

**Workarounds:** One overall leaderboard per task, with the settings left to each user.

**Solution ids:**
- [keep-recommendations-current](learning/SPECS.md#keep-recommendations-current) (Keep recommendations current)
- [assemble-the-whole-hub](../self/assembler/SPECS.md#assemble-the-whole-hub) (Assemble the whole hub)

**Ideal ids:**
- [hideal-best-in-circumstance-with-variants](../SPECS.md#hideal-best-in-circumstance-with-variants) (Best in each circumstance, with variants)

**Parent problem ids:**
- [HP2](../SPECS.md#hp2) (Parts not compared on the job at hand)

> Not filled in (add a line such as `**Constraints:** text` to fill one): Constraints.

### hprob-harness-dear-and-slow-on-the-subscription

<!-- esoi-base: name=42fe07ac description=42763db1 who_has_it=7c206500 significance=a405634a impediment=0142dee5 workarounds=9ca82e56 solution_ids=7230f5fc ideal_ids=73ee30da parent_problem_ids=64e5f6f4 -->

**Name:** Agent harness costly and slow on a subscription

**Description:** An agent harness used on a flat subscription is slow and spends more tokens than the work needs, partly because the context it is given is poor and partly because it repeats work through sub-agents and recursion.

**Who has it:** Teams that run agents on a Claude Code or similar subscription.

**Significance:** Cost shows up as time and as the usage limit, so a dear harness stops other work.

**Impediment:** Cost depends on the harness, the context handed to it, its use of sub-agents and the model together, so changing one at a time hides the effect of the others.

**Workarounds:** Picking a harness by reputation, and trimming prompts by hand.

**Solution ids:**
- [edit-files-as-asked](tools/file_editing/SPECS.md#edit-files-as-asked) (Edit files as asked)
- [operate-connected-systems](tools/connected_system_operations/SPECS.md#operate-connected-systems) (Operate connected systems)
- [delegate-work-to-agent-sessions](tools/delegated_agent_sessions/SPECS.md#delegate-work-to-agent-sessions) (Delegate work to agent sessions)
- [plan-and-respond-to-a-request](../intelligence/SPECS.md#plan-and-respond-to-a-request) (Plan and respond to a request)
- [choose-a-model-for-each-tier](model_plumbing/model_tier_chooser/SPECS.md#choose-a-model-for-each-tier) (Choose a model for each tier)

**Ideal ids:**
- [hideal-cheap-fast-harness-with-ideal-context](../SPECS.md#hideal-cheap-fast-harness-with-ideal-context) (Agent work at the lowest cost that does it well)

**Parent problem ids:**
- [HP2](../SPECS.md#hp2) (Parts not compared on the job at hand)

> Not filled in (add a line such as `**Constraints:** text` to fill one): Constraints.

### hprob-claims-without-checkable-sources

<!-- esoi-base: name=8c084fc5 description=4e19d4aa who_has_it=c4f7a380 significance=1eadec04 impediment=95fbb9cd workarounds=3bd3e340 solution_ids=70777f15 ideal_ids=38294d4e parent_problem_ids=64e5f6f4 -->

**Name:** Claims without checkable sources

**Description:** A factual or research answer often cites a web page, or nothing, instead of the papers and data that bear on it, so the reader cannot check it.

**Who has it:** Anyone who asks an AI a factual or research question.

**Significance:** A claim that cannot be checked cannot be trusted.

**Impediment:** Papers and data sit behind many different search interfaces, and relevance is judged case by case.

**Workarounds:** Web search alone.

**Solution ids:**
- [bring-in-public-science](#bring-in-public-science) (Bring in public science)

**Ideal ids:**
- [HI1](../SPECS.md#hi1) (The best option for each case is in use)

**Parent problem ids:**
- [HP2](../SPECS.md#hp2) (Parts not compared on the job at hand)

> Not filled in (add a line such as `**Constraints:** text` to fill one): Constraints.

### hprob-the-outside-is-wired-into-each-part-by-hand

<!-- esoi-base: name=7e6d6e15 description=2617dce3 who_has_it=0bf1914d significance=75371822 impediment=ecf8de5e workarounds=f7dbe612 solution_ids=e8f6e2ca ideal_ids=6577f985 -->

**Name:** The outside is wired into each part by hand

**Description:** Each part that needs a model or a tool is wired to one vendor or one integration directly, so a better model or tool outside the system cannot be adopted without rewriting parts.

**Who has it:** Anyone building on the hub, and every part that asks a model or uses a tool.

**Significance:** Models, prices and tools change outside the system faster than any part is rewritten, so hand wiring turns each improvement into a project.

**Impediment:** The measure that decides a good model or tool is external and changes with the outside, so no fixed wiring stays right.

**Workarounds:** One vendor SDK called from every part, and per-product tool lists.

**Solution ids:**
- [send-model-calls-through-one-path](#send-model-calls-through-one-path) (Send model calls through one path)
- [use-the-best-tool-of-each-category](#use-the-best-tool-of-each-category) (Use the best tool of each category)

**Ideal ids:**
- [hideal-the-outside-is-adopted-by-measurement](#hideal-the-outside-is-adopted-by-measurement) (The best of the outside is in use)

> Not filled in (add a line such as `**Constraints:** text` to fill one): Constraints, Parent problem ids.

### hprob-research-is-left-in-the-chat

<!-- esoi-base: name=cac48daa description=2a528e65 who_has_it=27745ce5 significance=96cf79fe impediment=4cf537e3 workarounds=37fc1d18 solution_ids=6ab31132 ideal_ids=6faded02 parent_problem_ids=727330a2 -->

**Name:** Research that decides a part is left in the chat

**Description:** A choice between parts rests on a web lookup whose queries, sources, exclusions and reasons stay in a conversation or a commit message, so the next person cannot see what was read, what was left out or when to redo it.

**Who has it:** Contributors and consumers who change a solution, an arm, a metric or a registry finding on what they looked up.

**Significance:** A recommendation that cannot show its sources and gaps cannot be checked or refreshed, and the same search is repeated by the next person.

**Impediment:** Looking things up is quick and the record of it is extra work at the moment the change feels done, so it is skipped unless the process asks for it.

**Workarounds:** Notes in a commit message or a chat, and registry rows with a date but no record of how they were found.

**Solution ids:**
- [keep-recommendations-current](learning/SPECS.md#keep-recommendations-current) (Keep recommendations current)

**Ideal ids:**
- [HI3](../SPECS.md#hi3) (Always current)

**Parent problem ids:**
- [HP3](../SPECS.md#hp3) (Picks go out of date)

> Not filled in (add a line such as `**Constraints:** text` to fill one): Constraints.

### hprob-what-a-request-did-outside-is-taken-from-its-reply

<!-- esoi-base: name=7d7a523b description=911f0a30 who_has_it=e47952ad significance=800fb3b4 solution_ids=92e1f051 ideal_ids=9dbfb85f -->

**Name:** What a request did outside is taken from its reply

**Description:** What the AI did to accounts, records and outside services is read from its own reply, because no built copy of the world it acted on is there to be read afterwards.

**Who has it:** Intent owners whose metrics name a request that acts outside the system.

**Significance:** A reply that says the work was done can be wrong in both directions, and a change that should not have happened goes unseen.

**Solution ids:**
- [build-a-world-for-a-request-to-act-on](../self/integrity/measuring_methods/SPECS.md#build-a-world-for-a-request-to-act-on) (Build a world for a request to act on)

**Ideal ids:**
- [hideal-what-changed-is-what-was-meant](../self/integrity/measuring_methods/built_world/SPECS.md#hideal-what-changed-is-what-was-meant) (Changes that match the request)

> Not filled in (add a line such as `**Impediment:** text` to fill one): Impediment, Constraints, Workarounds, Parent problem ids.

## Ideals

### hideal-tools-chosen-by-category

<!-- esoi-base: name=a780500a principle=6e999f89 state_description=a419609b hints_of_measurement=964420b8 problem_ids=c86910a7 solution_ids=fdc5a66b parent_ideal_ids=f52f1be1 -->

**Name:** The best tool for each kind of task

**Principle:** For every kind of task, the AI uses the best tool available to it, and a person says where their data lives only once.

**State description:** The AI uses the best tool of each kind, and a better one replaces it as data.

**Hints of measurement:** Integrations of a category are compared on the same cases.

**Problem ids:**
- [hprob-each-product-wires-its-own-tools](tools/SPECS.md#hprob-each-product-wires-its-own-tools) (Every product wires its own tools)
- [hprob-each-system-operation-is-wired-by-hand](tools/connected_system_operations/SPECS.md#hprob-each-system-operation-is-wired-by-hand) (System operations wired by hand)

**Solution ids:**
- [use-the-best-tool-of-each-category](#use-the-best-tool-of-each-category) (Use the best tool of each category)
- [operate-connected-systems](tools/connected_system_operations/SPECS.md#operate-connected-systems) (Operate connected systems)
- [read-from-a-connected-source](tools/connected_system_operations/SPECS.md#read-from-a-connected-source) (Read from a connected source)
- [write-through-mcp](tools/connected_system_operations/SPECS.md#write-through-mcp) (Write through MCP)

**Parent ideal ids:**
- [HI4](../SPECS.md#hi4) (Swappable parts)

### hideal-the-outside-is-adopted-by-measurement

<!-- esoi-base: name=1dcc0da4 principle=bcd6f924 state_description=71701e7e hints_of_measurement=b0b38d83 problem_ids=abefcf00 solution_ids=66cf990f -->

**Name:** The best of the outside is in use

**Principle:** A better model or tool outside the system is adopted because it measured better, with no part rewritten.

**State description:** Every model and tool a part uses is the one that currently does the job best, and a better one takes its place when it appears.

**Hints of measurement:** The number of parts changed when a new vendor or tool is adopted, and the score of the arm in use against its rivals.

**Problem ids:**
- [hprob-the-outside-is-wired-into-each-part-by-hand](#hprob-the-outside-is-wired-into-each-part-by-hand) (The outside is wired into each part by hand)

**Solution ids:**
- [bring-in-the-outside-world](../SPECS.md#bring-in-the-outside-world) (Bring in the outside world)
- [use-the-best-tool-of-each-category](#use-the-best-tool-of-each-category) (Use the best tool of each category)

> Not filled in (add a line such as `**Parent ideal ids:** text` to fill one): Parent ideal ids.

## Solutions

> **Solutions of this intent at a glance** (generated)
>
> - [send-model-calls-through-one-path](#send-model-calls-through-one-path): Choose the measured model for the tier, ask it through the vendor caller and report the text. Chosen now: [Model Plumbing](model_plumbing/SPECS.md#model_plumbing) (it is the one selected and the metric determines it best, 30 of 30 cases).
> - [bring-in-public-science](#bring-in-public-science): Search the strongest sources available and return their findings as citable observations. Chosen now: [OpenAlex Semantic Search](science/SPECS.md#bring-in-public-scienceopenalex_semantic) (it is the one selected and the metric determines it best, 52 of 150 cases).
> - [use-the-best-tool-of-each-category](#use-the-best-tool-of-each-category): Choose the best integration of each category by measurement, and keep the long tail as registry entries. Chosen now: [The Tools](tools/SPECS.md#tools) (it is the one selected).
> - [keep-recommendations-current](learning/SPECS.md#keep-recommendations-current): Take a question and the decision it informs, size the review to that decision, fix the method before searching, search through Web Search and The Science, screen, extract and grade, synthesise, decide for each candidate, state what each item changed, set the revisit date, and return the investigation record of the ESOI knowledge search standard; report what is past its revisit date. Chosen now: [Systematic Review](learning/SPECS.md#keep-recommendations-currentsystematic_review) (it is the one selected and it leads the metric, 30 of 30 cases).
> - [report-research-freshness](learning/research_freshness_reader/SPECS.md#report-research-freshness): Read the recorded research dates and report the days since each. Chosen now: [Registry Date Scan](learning/research_freshness_reader/SPECS.md#report-research-freshnessregistry_scan) (it is the one selected and the metric determines it best, 41 of 41 cases).

### send-model-calls-through-one-path

<!-- esoi-base: name=7a8d75aa approach=2319f83d purpose=057147f6 description=7d5174ac out_of_scope=a046bb64 measures_of_success=d384a7b6 milestones=ac965803 parameters=b3b2b662 inputs=9b480ac8 outputs=5df9d02d effects=a05c2e34 usage_notes=ddc1f6ee application_question=e13c4d1e problem_ids=cf1e61bb ideal_ids=7eb5f03d metric_ids=10771f41 implementations=a7d79fd4 interface_name=af86f66e selected=a7d79fd4 authoritative_metric_id=10771f41 milestones_sentence=fc38b265 -->

> Chosen now: [Model Plumbing](model_plumbing/SPECS.md#model_plumbing) (it is the one selected and the metric determines it best, 30 of 30 cases).

**Name:** Send model calls through one path

**Approach:** Choose the measured model for the tier, ask it through the vendor caller and report the text.

**Purpose:** Give every part one measured path to a model, so cost and failover are chosen once, and spend the model calls of the goal record's budget.

**Description:** The one measured path every part uses to ask a model: the Model Tier Chooser picks the model for a tier and the Vendor Model Caller reaches the vendor and steps to the next provider when one fails. Its prompt standard (model_plumbing/prompt_spec.py) also holds the rules every prompt of a consumer shares: the no-em-dash rule, the American-spelling rule (English text only) and the rule for prompts that generate solutions (priority order, sub-intents only).

**Out of scope:** What to ask the model (each part does that), writing the response (the Response Writer does that) and the language models themselves, which are the vendors'.

**Measures of success:** Every part asks a model through one measured path.

**Milestones:**
- part-asks-model [metric=metric-model-plumbing@tier-2]
  - **Sentence:** Every part asks a model through one measured path (metric-model-plumbing).

**Parameters:**
- tier (how capable the model must be, a default one when none is given)
- spend_limit (the most the call may spend, the goal record's budget when none is given)

**Inputs:** prompt (a prompt)

**Outputs:** answer (the model's answer to a prompt at a tier)

**Effects:** delegated_calls (reads and writes nothing itself: it calls the entry points of the parts it uses)

**Usage notes:** `hubofhubs.run("send-model-calls-through-one-path", {"prompt": ..., "tier": "cheap"})` asks the model measured best for the tier.

**Application question:** What do you want to ask a model, and how much may the answer cost?

**Problem ids:**
- [hprob-every-part-picks-its-own-model](model_plumbing/SPECS.md#hprob-every-part-picks-its-own-model) (Every part picks its own model)
- [hprob-the-outside-is-wired-into-each-part-by-hand](#hprob-the-outside-is-wired-into-each-part-by-hand) (The outside is wired into each part by hand)

**Ideal ids:**
- [HI4](../SPECS.md#hi4) (Swappable parts)
- [HI1](../SPECS.md#hi1) (The best option for each case is in use)

**Metric ids:**
- [metric-model-plumbing](#metric-for-send-model-calls-through-one-path)

**Implementations:**
- [model_plumbing](model_plumbing/SPECS.md#model_plumbing) (Model Plumbing)

**Interface name:** ModelPlumbing

**Selected:** [model_plumbing](model_plumbing/SPECS.md#model_plumbing) (Model Plumbing)

**Authoritative metric id:** [metric-model-plumbing](#metric-for-send-model-calls-through-one-path)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Knowledge:** text` to fill one): Knowledge, Tags.

### bring-in-public-science

<!-- esoi-base: name=19b24091 approach=8aa8aa2d purpose=a6bf1286 description=28f7a0ae out_of_scope=cc937b67 measures_of_success=380a139b milestones=b83bbfd3 parameters=55690bea inputs=60b7be3d outputs=463739f8 effects=fb11fbc5 usage_notes=0519a890 application_question=5c7247a0 problem_ids=6b4c44d7 ideal_ids=38294d4e metric_ids=b2f5c9df implementations=a3be24c5 interface_name=47244438 selected=c46651c2 authoritative_metric_id=b2f5c9df milestones_sentence=4f1186c4 -->

> Chosen now: [OpenAlex Semantic Search](science/SPECS.md#bring-in-public-scienceopenalex_semantic) (it is the one selected and the metric determines it best, 52 of 150 cases).

**Name:** Bring in public science

**Approach:** Search the strongest sources available and return their findings as citable observations.

**Purpose:** Bring in public science a reader can check.

**Description:** Looks up what public research says and returns observations a reader can cite.

**Out of scope:** Searching the web in general (Web Search does that) and reading a person's own data (Internal Context declares where it is and File Reading reads it).

**Measures of success:** Claims supported by sources; evidence weighed.

**Milestones:**
- offline-stage-metric [metric=metric-the-science@tier-2]
  - **Sentence:** The offline stage of metric-the-science has a counting result for at least two arms on the same cases.
- staged-stage-metric [metric=metric-the-science@tier-4]
  - **Sentence:** The staged stage of metric-the-science has a counting result for at least two arms on the same cases.
- whole-stage-metric [metric=metric-the-science@tier-5]
  - **Sentence:** The whole stage of metric-the-science has a counting result for at least two arms on the same cases.
- selected-arm-cascade [metric=metric-the-science@tier-5]
  - **Sentence:** The selected arm is the one the cascade of metric-the-science chooses (rule S33).

**Parameters:**
- result_limit (how many results are returned, the search arm's default when none is given)
- require_fresh (whether fresh results are required, no when none is given)
- web_search (the search-the-web a search arm needs)
- api_key (an optional API key for the scholarly service)
- contact_address (an optional contact address for the scholarly service)
- timeout (a timeout)

**Inputs:**
- queries (one query or a list of queries)
- result_limit (an optional result limit)
- fresh_flag (a freshness flag)
- page_address (a page address)
- focus (an optional focus on a page)
- part (an optional part of a page)
- full_flag (a full flag)

**Outputs:** paper_observations (observations of papers, with their sources)

**Effects:**
- network_requests (makes network requests to the scholarly service or the web)
- cache (keeps a short cache)
- daily_limit (counts calls against a daily limit when one is set)

**Usage notes:** Pass a query and read the hits of the returned observation, each with a link a reader can check.

**Application question:** What question do you want public science to answer, and how recent must it be?

**Problem ids:**
- [HP2](../SPECS.md#hp2) (Parts not compared on the job at hand)
- [hprob-claims-without-checkable-sources](#hprob-claims-without-checkable-sources) (Claims without checkable sources)

**Ideal ids:**
- [HI1](../SPECS.md#hi1) (The best option for each case is in use)

**Metric ids:**
- [metric-the-science](#metric-for-bring-in-public-science)

**Implementations:**
- [openalex](science/SPECS.md#bring-in-public-scienceopenalex) (OpenAlex Keyword Search)
- [openalex_semantic](science/SPECS.md#bring-in-public-scienceopenalex_semantic) (OpenAlex Semantic Search)
- [openalex_keywords](science/SPECS.md#bring-in-public-scienceopenalex_keywords) (OpenAlex Keywords, Rule Rewrite)
- [openalex_keywords_model](science/SPECS.md#bring-in-public-scienceopenalex_keywords_model) (OpenAlex Keywords, Model Rewrite)
- [openalex_semantic_and_web](science/SPECS.md#bring-in-public-scienceopenalex_semantic_and_web) (Semantic and Web Paper Search)
- [web_research](#bring-in-public-scienceweb_research) (Web Research)

**Interface name:** WorldKnowing

**Selected:** [openalex_semantic](science/SPECS.md#bring-in-public-scienceopenalex_semantic) (OpenAlex Semantic Search)

**Authoritative metric id:** [metric-the-science](#metric-for-bring-in-public-science)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Knowledge:** text` to fill one): Knowledge, Tags.

### use-the-best-tool-of-each-category

<!-- esoi-base: name=d2cac205 approach=338914a7 purpose=981546b9 description=167ebe91 out_of_scope=32d5774b measures_of_success=6b06a643 milestones=13d9c4d0 parameters=903ea500 inputs=eae6bdf2 outputs=d6f1a6a0 effects=a05c2e34 usage_notes=393f3f14 application_question=d46d55de problem_ids=c79e5a6b ideal_ids=dccfc1db metric_ids=36dc7984 implementations=f9d35d43 interface_name=71ef5392 selected=f9d35d43 authoritative_metric_id=dccdef10 milestones_sentence=c8220c5a -->

> Chosen now: [The Tools](tools/SPECS.md#tools) (it is the one selected).

**Name:** Use the best tool of each category

**Approach:** Choose the best integration of each category by measurement, and keep the long tail as registry entries.

**Purpose:** Let the AI use the best tool of each category (web search, reading files, editing files, connected systems, agent sessions) without a product wiring each one, refusing a category the Representative's authority does not allow and data outside its data scope.

**Description:** What the AI can use or do outside the system, grouped by category. A category is a solution and its integrations are its implementations, and every implementation of a category does the same job. Web Search, File Reading, File Editing, Connected System Operations and Delegated Agent Sessions are the categories.

**Out of scope:** Which tool the system's own data uses (Internal Context declares that), judging whether a goal was met (Goal Completion does that) and the system's enduring integrations (Hands does that).

**Measures of success:** The best integration of each category is chosen by measurement.

**Milestones:**
- best-integration-category [metric=metric-the-tools@tier-3]
  - **Sentence:** The best integration of each category is chosen by measurement (metric-the-tools).

**Parameters:** None.

**Inputs:**
- category (a category)
- request (a request)

**Outputs:** tool_result (the result of using a tool, by category)

**Effects:** delegated_calls (reads and writes nothing itself: it calls the entry points of the parts it uses)

**Usage notes:** `hubofhubs.run("use-the-best-tool-of-each-category", {"category": "search-the-web", "request": "latest Rust version"})` uses the tool of a category, refusing one the authority does not allow.

**Application question:** What do you want done with a tool, and what is the AI allowed to reach?

**Problem ids:**
- [hprob-each-product-wires-its-own-tools](tools/SPECS.md#hprob-each-product-wires-its-own-tools) (Every product wires its own tools)
- [hprob-the-outside-is-wired-into-each-part-by-hand](#hprob-the-outside-is-wired-into-each-part-by-hand) (The outside is wired into each part by hand)

**Ideal ids:**
- [hideal-tools-chosen-by-category](#hideal-tools-chosen-by-category) (The best tool for each kind of task)
- [hideal-the-outside-is-adopted-by-measurement](#hideal-the-outside-is-adopted-by-measurement) (The best of the outside is in use)

**Metric ids:**
- [metric-the-tools](#metric-for-use-the-best-tool-of-each-category-the-tools)
- [metric-connection-config-share](tools/SPECS.md#metric-for-use-the-best-tool-of-each-category-connection-config-share)
- [metric-integration-added-with-zero-code](tools/SPECS.md#metric-for-use-the-best-tool-of-each-category-integration-added-with-zero-code)
- [metric-integration-served-by-combined-hubs](tools/SPECS.md#metric-for-use-the-best-tool-of-each-category-integration-served-by-combined-hubs)
- [metric-integration-availability-lag](tools/SPECS.md#metric-for-use-the-best-tool-of-each-category-integration-availability-lag)
- [metric-integration-credential-isolation](tools/SPECS.md#metric-for-use-the-best-tool-of-each-category-integration-credential-isolation)

**Implementations:**
- [tools](tools/SPECS.md#tools) (The Tools)

**Interface name:** Tooling

**Selected:** [tools](tools/SPECS.md#tools) (The Tools)

**Authoritative metric id:** [metric-the-tools](#metric-for-use-the-best-tool-of-each-category-the-tools)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Knowledge:** text` to fill one): Knowledge, Tags.

## Implementations

### bring-in-public-science:web_research

<!-- esoi-base: name=28c434ea description=3fb48f79 advantages=f9c63259 disadvantages=ffa1ac23 artifacts=7ad12b62 solution_id=70777f15 uses_solution_ids=a95d326d -->

**Name:** Web Research

**Description:** Snippet-first web search over the chosen search backend, plus a focused page fetch, returned as citable observations.

**Advantages:** Cheap search results first and a page read only when needed.

**Disadvantages:** Finds pages, not papers by meaning; weak on research-paper questions.

**Artifacts:**
- [hubofhubs/world/tools/web_search/research.py](tools/web_search/research.py)

**Solution id:** [bring-in-public-science](#bring-in-public-science) (Bring in public science)

**Uses solution ids:**
- [search-the-web](tools/web_search/SPECS.md#search-the-web) (Search the web)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

## Metrics

### Metric for Send model calls through one path

<!-- esoi-base: purpose=8f87f8f9 limitations=13fd8892 cascading_conditionals=4a64665a formula=1f00d1f7 cascading_conditionals_when=942dabb5 solution_ids=b6c95c58 measuring_solution_ids=3fbb6d3b ideal_ids=f52f1be1 command=898ee60b parent_metric_ids=9a16955d -->

**Metric id:** metric-model-plumbing · **Measures:** [send-model-calls-through-one-path](#send-model-calls-through-one-path)

**Formula:** [(measurement-harness, 0.3333), (scripted-check, 0.3333), (resource-metering, 0.3333)]

> **Measured by:**
>
> - **measurement-harness** ([measurement-harness](../self/integrity/measuring_methods/SPECS.md#measurement-harness))
> - **scripted-check** ([scripted-check](../self/integrity/measuring_methods/SPECS.md#scripted-check))
> - **resource-metering** ([resource-metering](../self/integrity/measuring_methods/SPECS.md#resource-metering))

**Purpose:** Thirty written tier cases against a recording provider (evaluation/model_call) and the budget cases of hubofhubs/world/model_plumbing/tests/test_models_via_provider.py. Cannot see: Checks the call, not that the answer is any good.

**Limitations:** Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:**
- offline [sample=full | real=no | gate=all-pass | tier=2]
  - **When:** hubofhubs/world/model_plumbing/tests/test_models_via_provider.py passes

**Solution ids:**
- [send-model-calls-through-one-path](#send-model-calls-through-one-path) (Send model calls through one path)

**Measuring solution ids:**
- [measurement-harness](../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [scripted-check](../self/integrity/measuring_methods/SPECS.md#scripted-check)
- [resource-metering](../self/integrity/measuring_methods/SPECS.md#resource-metering)

**Ideal ids:**
- [HI4](../SPECS.md#hi4) (Swappable parts)

**Command:** esoi run model_call --impl model_plumbing

**Parent metric ids:**
- [metric-the-world](../SPECS.md#metric-for-bring-in-the-outside-world)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters.

### Metric for Bring in public science

<!-- esoi-base: purpose=c1689100 limitations=13fd8892 cascading_conditionals=fb097247 formula=69fd59f8 cascading_conditionals_when=fb22dcf1 solution_ids=70777f15 measuring_solution_ids=0277f39e ideal_ids=38294d4e command=48ef7005 parent_metric_ids=9a16955d -->

**Metric id:** metric-the-science · **Measures:** [bring-in-public-science](#bring-in-public-science)

**Formula:** [(measurement-harness, 0.25), (reference-set-check, 0.25), (when-metrics-are-run, 0.25), (resource-metering, 0.25)]

> **Measured by:**
>
> - **measurement-harness** ([measurement-harness](../self/integrity/measuring_methods/SPECS.md#measurement-harness))
> - **reference-set-check** ([reference-set-check](../self/integrity/measuring_methods/SPECS.md#reference-set-check))
> - **when-metrics-are-run** ([when-metrics-are-run](../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run))
> - **resource-metering** ([resource-metering](../self/integrity/measuring_methods/SPECS.md#resource-metering))

**Purpose:** Cases passed over LitSearch questions, matched by exact title. Cannot see: A title printed differently is missed, and a summary that names the paper is counted as found.

**Limitations:** Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:**
- idea [kind=idea | scale=default | tier=1]
  - **When:** a new alternative is described: rate its description on the five questions of the scale before it is built
- offline [real=no | gate=all-pass | tier=2]
  - **When:** claims checked against fixed fake sources
- one [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **When:** a single real case runs end to end and is hand-read
- staged [sample=sample | real=yes | gate=competitive | max-age-days=90 | tier=4]
  - **When:** a call budget is set and the spend is approved
- whole [sample=full | real=yes | max-age-days=90 | tier=5]
  - **When:** the staged sample did not decide

**Solution ids:**
- [bring-in-public-science](#bring-in-public-science) (Bring in public science)

**Measuring solution ids:**
- [measurement-harness](../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [reference-set-check](../self/integrity/measuring_methods/SPECS.md#reference-set-check)
- [when-metrics-are-run](../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)
- [resource-metering](../self/integrity/measuring_methods/SPECS.md#resource-metering)

**Ideal ids:**
- [HI1](../SPECS.md#hi1) (The best option for each case is in use)

**Command:** esoi run know_the_world --impl openalex_semantic_and_web; esoi run know_the_world --impl openalex_semantic; esoi run know_the_world --impl web_research; esoi run know_the_world --impl openalex; esoi run know_the_world --impl openalex_keywords; esoi run know_the_world --impl openalex_keywords_model

**Parent metric ids:**
- [metric-the-world](../SPECS.md#metric-for-bring-in-the-outside-world)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters.

### Metric for Use the best tool of each category (the-tools)

<!-- esoi-base: purpose=31e1865e limitations=13fd8892 cascading_conditionals=b138bf67 formula=0099c5fa cascading_conditionals_when=a71a7e86 solution_ids=552e045a measuring_solution_ids=554efb0d ideal_ids=218dc476 parent_metric_ids=9a16955d -->

**Metric id:** metric-the-tools · **Measures:** [use-the-best-tool-of-each-category](#use-the-best-tool-of-each-category)

**Formula:** [(measurement-harness, 1)]

> **Measured by:**
>
> - **measurement-harness** ([measurement-harness](../self/integrity/measuring_methods/SPECS.md#measurement-harness))

**Purpose:** The best integration of each category is chosen by measurement. Draft: no cases or runs exist yet.

**Limitations:** Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:**
- idea [kind=idea | scale=default | tier=1]
  - **When:** a new alternative is described: rate its specification before it is built
- offline [real=no | gate=all-pass | tier=2]
  - **When:** the arm exists: scripted cases with no model call
- one [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **When:** the offline cases pass: one real case runs end to end and is read by the intent owner

**Solution ids:**
- [use-the-best-tool-of-each-category](#use-the-best-tool-of-each-category) (Use the best tool of each category)

**Measuring solution ids:**
- [measurement-harness](../self/integrity/measuring_methods/SPECS.md#measurement-harness)

**Ideal ids:**
- [hideal-tools-chosen-by-category](#hideal-tools-chosen-by-category) (The best tool for each kind of task)

**Parent metric ids:**
- [metric-the-world](../SPECS.md#metric-for-bring-in-the-outside-world)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters, Command.
