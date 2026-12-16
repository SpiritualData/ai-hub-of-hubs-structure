# Specifications of world

**Awareness of the outside and interaction with it**
*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Parent intent: [The best parts for AI intelligence, assembled and proven](../../esoi/SPECS.md#hub-of-hubs)

**Sub-intents**:
- [built_world](built_world/SPECS.md#built_world) (Standing in for the world a request acts on)
- [model_plumbing](model_plumbing/SPECS.md#model_plumbing) (Asking a model through one measured path)
- [tools](tools/SPECS.md#tools) (Using the tools of the outside world)

## Intent

### world

<!-- esoi-base: name=a3df8f05 vision_statement=5b9ba22c implements=35b8feb3 opportunities=243c968f artifacts=383c0274 disadvantages=22854a53 advantages=87dc7173 description=69189797 solution_coherence=db88a4ae -->

**Name**: Awareness of the outside and interaction with it

**Vision statement**: The AI system optimally learns and interacts with the world outside of it.

**Implements**: [the-world](../SPECS.md#the-world) (World)

**Opportunities**: Tool categories as solutions, with integrations as their implementations, go beyond bringing in a web search, and a category can gain a better integration without any product rewriting its code. The models the hub asks and the freshness of its research change with the outside too.

**Artifacts**:
- [hubofhubs/world/flow.py](flow.py)

**Disadvantages**: Only the web search and papers are brought in today.

**Advantages**: One call brings in sources and papers.

**Description**: Brings the outside in through Tools (Web Search) and Science. Model Plumbing and Learning are the other parts of World and have their own entries.

**Solution coherence**: World is how the system learns what is outside it and acts on it. Science returns observations of public research that a reader can cite. Tools lets the AI use the tool of a category through Web Search, File Reading, File Editing, Connected System Operations or Delegated Agent Sessions, and refuses a category the authority does not allow. File Editing makes its one-call edit through Vendor Model Caller at the tier that Model Tier Chooser picks. Model Plumbing is how every part asks a model, through Model Tier Chooser and Vendor Model Caller. Vendor Model Caller steps to the next provider when one fails. Learning keeps the research current by reading dates through Research Freshness Reader. Built World stands in for the accounts, records and outside services a request acts on, so a request can be run end to end in a built copy and what it changed can be checked.

> Not filled in (add a line such as `**Solution diagram**: text` to fill one): Solution diagram.

## Problems

### hprob-public-evals-relied-on-singly

<!-- esoi-base: name=3deef385 description=c577bec8 who_has_it=011e3a32 significance=f5bdaf53 impediment=0445473d workarounds=ff24b1e3 solution_ids=e9325d7e ideal_ids=42bd65ff parent_problem_ids=64e5f6f4 -->

**Name**: One public benchmark trusted alone

**Description**: One public benchmark is trusted alone to rank parts, although it may measure a different task, be saturated or leaked into training data, and its source is rarely checked.

**Who has it**: Anyone choosing AI parts from published scores.

**Significance**: A pick that rests on one score can be wrong for the job and still look certain.

**Impediment**: Public numbers differ in task, date and method, and a stage built from one source cannot tell which differences matter.

**Workarounds**: Leaderboards quoted whole, and figures a vendor reports about its own product.

**Solution ids**:
- [learning](learning/SPECS.md#learning) (Learning)
- [assembler](../self/assembler/SPECS.md#assembler) (Assembler)

**Ideal ids**:
- [hideal-common-sense-metrics-with-sourced-stages](../SPECS.md#hideal-common-sense-metrics-with-sourced-stages) (Common-sense metrics, sourced stages)

**Parent problem ids**:
- [HP2](../SPECS.md#hp2) (Parts not compared on the job at hand)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints.

### hprob-one-best-pick-ignores-circumstance

<!-- esoi-base: name=27539906 description=c3b7d8d8 who_has_it=e2f009d5 significance=74dfdd51 impediment=028ac3b3 workarounds=5719f575 solution_ids=e9325d7e ideal_ids=d9b8770d parent_problem_ids=64e5f6f4 -->

**Name**: Best pick ignores circumstance

**Description**: A part is ranked best overall, but which part is best depends on the circumstance (a cost limit, a speed limit, a language, the size of the input), so the single winner can be wrong for many users.

**Who has it**: Teams that use the hub's default with a budget or latency limit that differs from the measured one.

**Significance**: The default is right on average and wrong for a case that is common for the user.

**Impediment**: Every circumstance multiplies the cases to run, and a variant of a part is easy to leave out of the comparison.

**Workarounds**: One overall leaderboard per task, with the settings left to each user.

**Solution ids**:
- [learning](learning/SPECS.md#learning) (Learning)
- [assembler](../self/assembler/SPECS.md#assembler) (Assembler)

**Ideal ids**:
- [hideal-best-in-circumstance-with-variants](../SPECS.md#hideal-best-in-circumstance-with-variants) (Best in each circumstance, with variants)

**Parent problem ids**:
- [HP2](../SPECS.md#hp2) (Parts not compared on the job at hand)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints.

### hprob-harness-dear-and-slow-on-the-subscription

<!-- esoi-base: name=42fe07ac description=42763db1 who_has_it=7c206500 significance=a405634a impediment=0142dee5 workarounds=9ca82e56 solution_ids=3e3ba836 ideal_ids=73ee30da parent_problem_ids=64e5f6f4 -->

**Name**: Agent harness costly and slow on a subscription

**Description**: An agent harness used on a flat subscription is slow and spends more tokens than the work needs, partly because the context it is given is poor and partly because it repeats work through sub-agents and recursion.

**Who has it**: Teams that run agents on a Claude Code or similar subscription.

**Significance**: Cost shows up as time and as the usage limit, so a dear harness stops other work.

**Impediment**: Cost depends on the harness, the context handed to it, its use of sub-agents and the model together, so changing one at a time hides the effect of the others.

**Workarounds**: Picking a harness by reputation, and trimming prompts by hand.

**Solution ids**:
- [file-editing](tools/file_editing/SPECS.md#file-editing) (File Editing)
- [connected-system-operations](tools/connected_system_operations/SPECS.md#connected-system-operations) (Connected System Operations)
- [delegated-agent-sessions](tools/delegated_agent_sessions/SPECS.md#delegated-agent-sessions) (Delegated Agent Sessions)
- [the-mind](../intelligence/SPECS.md#the-mind) (Mind)
- [model-tier-chooser](model_plumbing/model_tier_chooser/SPECS.md#model-tier-chooser) (Model Tier Chooser)

**Ideal ids**:
- [hideal-cheap-fast-harness-with-ideal-context](../SPECS.md#hideal-cheap-fast-harness-with-ideal-context) (Agent work at the lowest cost that does it well)

**Parent problem ids**:
- [HP2](../SPECS.md#hp2) (Parts not compared on the job at hand)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints.

### hprob-claims-without-checkable-sources

<!-- esoi-base: name=8c084fc5 description=4e19d4aa who_has_it=c4f7a380 significance=1eadec04 impediment=95fbb9cd workarounds=3bd3e340 solution_ids=ba4f5e73 ideal_ids=38294d4e parent_problem_ids=64e5f6f4 -->

**Name**: Claims without checkable sources

**Description**: A factual or research answer often cites a web page, or nothing, instead of the papers and data that bear on it, so the reader cannot check it.

**Who has it**: Anyone who asks an AI a factual or research question.

**Significance**: A claim that cannot be checked cannot be trusted.

**Impediment**: Papers and data sit behind many different search interfaces, and relevance is judged case by case.

**Workarounds**: Web search alone.

**Solution ids**:
- [the-science](#the-science) (Science)

**Ideal ids**:
- [HI1](../SPECS.md#hi1) (The best option for each case is in use)

**Parent problem ids**:
- [HP2](../SPECS.md#hp2) (Parts not compared on the job at hand)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints.

### hprob-the-outside-is-wired-into-each-part-by-hand

<!-- esoi-base: name=7e6d6e15 description=2617dce3 who_has_it=0bf1914d significance=75371822 impediment=ecf8de5e workarounds=f7dbe612 solution_ids=55e57e7a ideal_ids=6577f985 -->

**Name**: The outside is wired into each part by hand

**Description**: Each part that needs a model or a tool is wired to one vendor or one integration directly, so a better model or tool outside the system cannot be adopted without rewriting parts.

**Who has it**: Anyone building on the hub, and every part that asks a model or uses a tool.

**Significance**: Models, prices and tools change outside the system faster than any part is rewritten, so hand wiring turns each improvement into a project.

**Impediment**: The measure that decides a good model or tool is external and changes with the outside, so no fixed wiring stays right.

**Workarounds**: One vendor SDK called from every part, and per-product tool lists.

**Solution ids**:
- [model-plumbing](#model-plumbing) (Model Plumbing)
- [the-tools](#the-tools) (Tools)

**Ideal ids**:
- [hideal-the-outside-is-adopted-by-measurement](#hideal-the-outside-is-adopted-by-measurement) (The best of the outside is in use)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints, Parent problem ids.

### hprob-research-is-left-in-the-chat

<!-- esoi-base: name=cac48daa description=2a528e65 who_has_it=27745ce5 significance=96cf79fe impediment=4cf537e3 workarounds=37fc1d18 solution_ids=edd95740 ideal_ids=6faded02 parent_problem_ids=727330a2 -->

**Name**: Research that decides a part is left in the chat

**Description**: A choice between parts rests on a web lookup whose queries, sources, exclusions and reasons stay in a conversation or a commit message, so the next person cannot see what was read, what was left out or when to redo it.

**Who has it**: Contributors and consumers who change a solution, an arm, a metric or a registry finding on what they looked up.

**Significance**: A recommendation that cannot show its sources and gaps cannot be checked or refreshed, and the same search is repeated by the next person.

**Impediment**: Looking things up is quick and the record of it is extra work at the moment the change feels done, so it is skipped unless the process asks for it.

**Workarounds**: Notes in a commit message or a chat, and registry rows with a date but no record of how they were found.

**Solution ids**:
- [learning](learning/SPECS.md#learning) (Learning)

**Ideal ids**:
- [HI3](../SPECS.md#hi3) (Always current)

**Parent problem ids**:
- [HP3](../SPECS.md#hp3) (Picks go out of date)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints.

### hprob-what-a-request-did-outside-is-taken-from-its-reply

<!-- esoi-base: name=7d7a523b description=911f0a30 who_has_it=e47952ad significance=800fb3b4 solution_ids=a5cc5c00 ideal_ids=9dbfb85f -->

**Name**: What a request did outside is taken from its reply

**Description**: What the AI did to accounts, records and outside services is read from its own reply, because no built copy of the world it acted on is there to be read afterwards.

**Who has it**: Intent owners whose metrics name a request that acts outside the system.

**Significance**: A reply that says the work was done can be wrong in both directions, and a change that should not have happened goes unseen.

**Solution ids**:
- [built-world](#built-world) (Built World)

**Ideal ids**:
- [hideal-what-changed-is-what-was-meant](built_world/SPECS.md#hideal-what-changed-is-what-was-meant) (Changes that match the request)

> Not filled in (add a line such as `**Impediment**: text` to fill one): Impediment, Constraints, Workarounds, Parent problem ids.

## Ideals

### hideal-tools-chosen-by-category

<!-- esoi-base: name=a780500a principle=6e999f89 state_description=a419609b hints_of_measurement=964420b8 problem_ids=c86910a7 solution_ids=6aacf1f6 parent_ideal_ids=f52f1be1 -->

**Name**: The best tool for each kind of task

**Principle**: For every kind of task, the AI uses the best tool available to it, and a person says where their data lives only once.

**State description**: The AI uses the best tool of each kind, and a better one replaces it as data.

**Hints of measurement**: Integrations of a category are compared on the same cases.

**Problem ids**:
- [hprob-each-product-wires-its-own-tools](tools/SPECS.md#hprob-each-product-wires-its-own-tools) (Every product wires its own tools)
- [hprob-each-system-operation-is-wired-by-hand](tools/connected_system_operations/SPECS.md#hprob-each-system-operation-is-wired-by-hand) (System operations wired by hand)

**Solution ids**:
- [the-tools](#the-tools) (Tools)
- [connected-system-operations](tools/connected_system_operations/SPECS.md#connected-system-operations) (Connected System Operations)

**Parent ideal ids**:
- [HI4](../SPECS.md#hi4) (Swappable parts)

### hideal-the-outside-is-adopted-by-measurement

<!-- esoi-base: name=1dcc0da4 principle=bcd6f924 state_description=71701e7e hints_of_measurement=b0b38d83 problem_ids=abefcf00 solution_ids=0e080f75 -->

**Name**: The best of the outside is in use

**Principle**: A better model or tool outside the system is adopted because it measured better, with no part rewritten.

**State description**: Every model and tool a part uses is the one that currently does the job best, and a better one takes its place when it appears.

**Hints of measurement**: The number of parts changed when a new vendor or tool is adopted, and the score of the arm in use against its rivals.

**Problem ids**:
- [hprob-the-outside-is-wired-into-each-part-by-hand](#hprob-the-outside-is-wired-into-each-part-by-hand) (The outside is wired into each part by hand)

**Solution ids**:
- [the-world](../SPECS.md#the-world) (World)
- [the-tools](#the-tools) (Tools)

> Not filled in (add a line such as `**Parent ideal ids**: text` to fill one): Parent ideal ids.

## Solutions

> **Solutions of this intent at a glance** (generated)
>
> - [model-plumbing](#model-plumbing): Choose the measured model for the tier, ask it through the vendor caller and report the text. Chosen now: [Asking a model through one measured path](model_plumbing/SPECS.md#model_plumbing) (it is the one selected and the metric determines it best, 30 of 30 cases).
> - [the-science](#the-science): Search the strongest sources available and return their findings as citable observations. Chosen now: [OpenAlex semantic search](science/SPECS.md#the-scienceopenalex_semantic) (it is the one selected and the metric determines it best, 52 of 150 cases).
> - [the-tools](#the-tools): Choose the best integration of each category by measurement, and keep the long tail as registry entries. Chosen now: [Using the tools of the outside world](tools/SPECS.md#tools) (it is the one selected).
> - [built-world](#built-world): Build the accounts, records and earlier conversation a case needs, run the request through the implementation, and record what changed and the reply. Chosen now: [Standing in for the world a request acts on](built_world/SPECS.md#built_world) (it is the one selected).
> - [learning](learning/SPECS.md#learning): Take a question and the decision it informs, size the review to that decision, fix the method before searching, search through Web Search and The Science, screen, extract and grade, synthesise, decide for each candidate, state what each item changed, set the revisit date, and return the investigation record of the ESOI knowledge search standard; report what is past its revisit date. Chosen now: [Systematic review](learning/SPECS.md#learningsystematic_review) (it is the one selected and it leads the metric, 30 of 30 cases).
> - [research-freshness-reader](learning/research_freshness_reader/SPECS.md#research-freshness-reader): Read the recorded research dates and report the days since each. Chosen now: [Registry date scan](learning/research_freshness_reader/SPECS.md#research-freshness-readerregistry_scan) (it is the one selected and the metric determines it best, 41 of 41 cases).

### model-plumbing

<!-- esoi-base: name=84f7f436 description=7d5174ac purpose=057147f6 approach=2319f83d out_of_scope=a046bb64 measures_of_success=d384a7b6 milestones=ac965803 parameters=a824b1b7 inputs=2ec24b71 outputs=bb39f3a1 effects=f798d6d9 usage_notes=f084625a application_question=e13c4d1e problem_ids=cf1e61bb ideal_ids=7eb5f03d metric_ids=10771f41 implementations=a7d79fd4 interface_name=af86f66e selected=a7d79fd4 authoritative_metric_id=10771f41 delegates_to=8a6ced94 milestones_sentence=fc38b265 -->

> Chosen now: [Asking a model through one measured path](model_plumbing/SPECS.md#model_plumbing) (it is the one selected and the metric determines it best, 30 of 30 cases).

**Name**: Model Plumbing

**Description**: The one measured path every part uses to ask a model: the Model Tier Chooser picks the model for a tier and the Vendor Model Caller reaches the vendor and steps to the next provider when one fails. Its prompt standard (model_plumbing/prompt_spec.py) also holds the rules every prompt of a consumer shares: the no-em-dash rule, the American-spelling rule (English text only) and the rule for prompts that generate solutions (priority order, sub-intents only).

**Purpose**: Give every part one measured path to a model, so cost and failover are chosen once, and spend the model calls of the goal record's budget.

**Approach**: Choose the measured model for the tier, ask it through the vendor caller and report the text.

**Out of scope**: What to ask the model (each part does that), writing the response (the Response Writer does that) and the language models themselves, which are the vendors'.

**Measures of success**: Every part asks a model through one measured path.

**Milestones**:
- part-asks-model [metric=metric-model-plumbing@tier-2]
  - **Sentence**: Every part asks a model through one measured path (metric-model-plumbing).

**Parameters**: How capable the model must be (the tier; a default one when none is given) and the most the call may spend (the goal record's budget when none is given).

**Inputs**: A prompt.

**Outputs**: The model's answer to a prompt at a tier.

**Effects**: Reads and writes nothing itself: it calls the entry points of the parts it uses.

**Usage notes**: `hubofhubs.run("model-plumbing", {"prompt": ..., "tier": "cheap"})` asks the model measured best for the tier.

**Application question**: What do you want to ask a model, and how much may the answer cost?

**Problem ids**:
- [hprob-every-part-picks-its-own-model](model_plumbing/SPECS.md#hprob-every-part-picks-its-own-model) (Every part picks its own model)
- [hprob-the-outside-is-wired-into-each-part-by-hand](#hprob-the-outside-is-wired-into-each-part-by-hand) (The outside is wired into each part by hand)

**Ideal ids**:
- [HI4](../SPECS.md#hi4) (Swappable parts)
- [HI1](../SPECS.md#hi1) (The best option for each case is in use)

**Metric ids**:
- [metric-model-plumbing](#metric-model-plumbing)

**Implementations**:
- [model_plumbing](model_plumbing/SPECS.md#model_plumbing) (Asking a model through one measured path)

**Interface name**: ModelPlumbing

**Selected**: [model_plumbing](model_plumbing/SPECS.md#model_plumbing) (Asking a model through one measured path)

**Authoritative metric id**: [metric-model-plumbing](#metric-model-plumbing)

**Delegates to**:
- [model-tier-chooser](model_plumbing/model_tier_chooser/SPECS.md#model-tier-chooser) (Model Tier Chooser)
- [vendor-model-caller](model_plumbing/vendor_model_caller/SPECS.md#vendor-model-caller) (Vendor Model Caller)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Knowledge**: text` to fill one): Knowledge, Tags, Change driver.

### the-science

<!-- esoi-base: name=9d948c73 description=28f7a0ae purpose=a6bf1286 approach=8aa8aa2d out_of_scope=cc937b67 measures_of_success=380a139b milestones=b83bbfd3 parameters=0a36d6a4 inputs=caf379bf outputs=38c9cd20 effects=c5a5e6cb usage_notes=0519a890 application_question=5c7247a0 problem_ids=6b4c44d7 ideal_ids=38294d4e metric_ids=b2f5c9df implementations=a3be24c5 interface_name=47244438 selected=c46651c2 authoritative_metric_id=b2f5c9df delegates_to=c3242295 milestones_sentence=4f1186c4 -->

> Chosen now: [OpenAlex semantic search](science/SPECS.md#the-scienceopenalex_semantic) (it is the one selected and the metric determines it best, 52 of 150 cases).

**Name**: Science

**Description**: Looks up what public research says and returns observations a reader can cite.

**Purpose**: Bring in public science a reader can check.

**Approach**: Search the strongest sources available and return their findings as citable observations.

**Out of scope**: Searching the web in general (Web Search does that) and reading a person's own data (Internal Context declares where it is and File Reading reads it).

**Measures of success**: Claims supported by sources; evidence weighed.

**Milestones**:
- offline-stage-metric [metric=metric-the-science@tier-2]
  - **Sentence**: The offline stage of metric-the-science has a counting result for at least two arms on the same cases.
- staged-stage-metric [metric=metric-the-science@tier-4]
  - **Sentence**: The staged stage of metric-the-science has a counting result for at least two arms on the same cases.
- whole-stage-metric [metric=metric-the-science@tier-5]
  - **Sentence**: The whole stage of metric-the-science has a counting result for at least two arms on the same cases.
- selected-arm-cascade [metric=metric-the-science@tier-5]
  - **Sentence**: The selected arm is the one the cascade of metric-the-science chooses (rule S33).

**Parameters**: How many results are returned (the search arm's default when none is given), whether fresh results are required (no when none is given), the web-search a search arm needs, an optional API key and contact address for the scholarly service, and a timeout.

**Inputs**: One query or a list of queries with an optional result limit and a freshness flag; or a page address with an optional focus, part and full flag.

**Outputs**: Observations of papers, with their sources.

**Effects**: Makes network requests to the scholarly service or the web and keeps a short cache; counts calls against a daily limit when one is set.

**Usage notes**: Pass a query and read the hits of the returned observation, each with a link a reader can check.

**Application question**: What question do you want public science to answer, and how recent must it be?

**Problem ids**:
- [HP2](../SPECS.md#hp2) (Parts not compared on the job at hand)
- [hprob-claims-without-checkable-sources](#hprob-claims-without-checkable-sources) (Claims without checkable sources)

**Ideal ids**:
- [HI1](../SPECS.md#hi1) (The best option for each case is in use)

**Metric ids**:
- [metric-the-science](#metric-the-science)

**Implementations**:
- [openalex](science/SPECS.md#the-scienceopenalex) (OpenAlex keyword search)
- [openalex_semantic](science/SPECS.md#the-scienceopenalex_semantic) (OpenAlex semantic search)
- [openalex_keywords](science/SPECS.md#the-scienceopenalex_keywords) (OpenAlex keywords, rule rewrite)
- [openalex_keywords_model](science/SPECS.md#the-scienceopenalex_keywords_model) (OpenAlex keywords, model rewrite)
- [openalex_semantic_and_web](science/SPECS.md#the-scienceopenalex_semantic_and_web) (Semantic and web paper search)
- [web_research](#the-scienceweb_research) (Web research)

**Interface name**: WorldKnowing

**Selected**: [openalex_semantic](science/SPECS.md#the-scienceopenalex_semantic) (OpenAlex semantic search)

**Authoritative metric id**: [metric-the-science](#metric-the-science)

**Delegates to**:
- [web-search](tools/web_search/SPECS.md#web-search) (Web Search)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Knowledge**: text` to fill one): Knowledge, Tags, Change driver.

### the-tools

<!-- esoi-base: name=ea93d6a2 description=167ebe91 purpose=981546b9 approach=338914a7 out_of_scope=32d5774b measures_of_success=6b06a643 milestones=13d9c4d0 parameters=903ea500 inputs=5fb67b8e outputs=78dc0d24 effects=f798d6d9 usage_notes=9467c521 application_question=d46d55de problem_ids=c79e5a6b ideal_ids=dccfc1db metric_ids=36dc7984 implementations=f9d35d43 interface_name=71ef5392 selected=f9d35d43 authoritative_metric_id=dccdef10 delegates_to=45a229d5 milestones_sentence=c8220c5a -->

> Chosen now: [Using the tools of the outside world](tools/SPECS.md#tools) (it is the one selected).

**Name**: Tools

**Description**: What the AI can use or do outside the system, grouped by category. A category is a solution and its integrations are its implementations, and every implementation of a category does the same job. Web Search, File Reading, File Editing, Connected System Operations and Delegated Agent Sessions are the categories.

**Purpose**: Let the AI use the best tool of each category (web search, reading files, editing files, connected systems, agent sessions) without a product wiring each one, refusing a category the Representative's authority does not allow and data outside its data scope.

**Approach**: Choose the best integration of each category by measurement, and keep the long tail as registry entries.

**Out of scope**: Which tool the system's own data uses (Internal Context declares that), judging whether a goal was met (Goal Completion does that) and the system's enduring integrations (Hands does that).

**Measures of success**: The best integration of each category is chosen by measurement.

**Milestones**:
- best-integration-category [metric=metric-the-tools@tier-3]
  - **Sentence**: The best integration of each category is chosen by measurement (metric-the-tools).

**Parameters**: None.

**Inputs**: A category and a request.

**Outputs**: The result of using a tool, by category.

**Effects**: Reads and writes nothing itself: it calls the entry points of the parts it uses.

**Usage notes**: `hubofhubs.run("the-tools", {"category": "web-search", "request": "latest Rust version"})` uses the tool of a category, refusing one the authority does not allow.

**Application question**: What do you want done with a tool, and what is the AI allowed to reach?

**Problem ids**:
- [hprob-each-product-wires-its-own-tools](tools/SPECS.md#hprob-each-product-wires-its-own-tools) (Every product wires its own tools)
- [hprob-the-outside-is-wired-into-each-part-by-hand](#hprob-the-outside-is-wired-into-each-part-by-hand) (The outside is wired into each part by hand)

**Ideal ids**:
- [hideal-tools-chosen-by-category](#hideal-tools-chosen-by-category) (The best tool for each kind of task)
- [hideal-the-outside-is-adopted-by-measurement](#hideal-the-outside-is-adopted-by-measurement) (The best of the outside is in use)

**Metric ids**:
- [metric-the-tools](#metric-the-tools)
- [metric-connection-config-share](tools/SPECS.md#metric-connection-config-share)
- [metric-integration-added-with-zero-code](tools/SPECS.md#metric-integration-added-with-zero-code)
- [metric-integration-served-by-combined-hubs](tools/SPECS.md#metric-integration-served-by-combined-hubs)
- [metric-integration-availability-lag](tools/SPECS.md#metric-integration-availability-lag)
- [metric-integration-credential-isolation](tools/SPECS.md#metric-integration-credential-isolation)

**Implementations**:
- [tools](tools/SPECS.md#tools) (Using the tools of the outside world)

**Interface name**: Tooling

**Selected**: [tools](tools/SPECS.md#tools) (Using the tools of the outside world)

**Authoritative metric id**: [metric-the-tools](#metric-the-tools)

**Delegates to**:
- [hands](../body/hands/SPECS.md#hands) (Hands)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Knowledge**: text` to fill one): Knowledge, Tags, Change driver.

### built-world

<!-- esoi-base: name=d817711a description=e0390e23 purpose=4118f389 approach=e740e524 out_of_scope=d6e82fd6 measures_of_success=7db4079d milestones=9e24a0c7 parameters=077f476f inputs=601a27a9 outputs=9f460959 effects=43a01fae usage_notes=61437e56 application_question=fc02b407 problem_ids=dc36817f ideal_ids=9dbfb85f metric_ids=c37fc242 implementations=83c421a6 selected=83c421a6 authoritative_metric_id=c37fc242 change_driver=82edf9a2 milestones_sentence=b9cb374d -->

> Chosen now: [Standing in for the world a request acts on](built_world/SPECS.md#built_world) (it is the one selected).

**Name**: Built World

**Description**: The accounts and records a request acts on, and the outside services it calls, are built for each case and the request is run end to end in them, so what changed can be checked against what must and must not change. It stands in for the world a request acts on, as Simulated People stands in for the people a measurement needs.

**Purpose**: Build the accounts, records and outside services a request acts on and run the request end to end in them.

**Approach**: Build the accounts, records and earlier conversation a case needs, run the request through the implementation, and record what changed and the reply.

**Out of scope**: Deciding whether the change was right (a scripted check does that), judging the reply, and reaching a real outside system.

**Measures of success**: Every case builds the same state each time it is run, and what changed in it is recorded exactly.

**Milestones**:
- interface-and-scripted-check
  - **Sentence**: An interface for building a case's world exists, and a scripted check compares what changed in it with what must and must not change.
- systems-implementation-adopts
  - **Sentence**: A systems implementation adopts the interface and runs a request end to end in a built world.

**Parameters**: Each case's built state, its earlier turns, its expected changes and forbidden changes; outside services stood in by recorded responses; a fixed calendar day for the run.

**Inputs**: The implementation or variant to run.

**Outputs**: For each case, what changed and the reply.

**Effects**: Builds state and runs the request in it; nothing real is read or changed.

**Usage notes**: No code exists for it yet. Checking what changed against what must and must not change is done by the scripted-check method of ESOI (id scripted-check). Outside services are stood in by recorded responses, built on the cassette support of ESOI's measurement harness. A request that needs a real outside system is measured only against its stand-in.

**Application question**: What does each request act on, and what must and must not change?

**Problem ids**:
- [hprob-requests-judged-without-the-world-they-act-on](built_world/SPECS.md#hprob-requests-judged-without-the-world-they-act-on) (Requests judged by reply, not by what they changed)
- [hprob-what-a-request-did-outside-is-taken-from-its-reply](#hprob-what-a-request-did-outside-is-taken-from-its-reply) (What a request did outside is taken from its reply)

**Ideal ids**:
- [hideal-what-changed-is-what-was-meant](built_world/SPECS.md#hideal-what-changed-is-what-was-meant) (Changes that match the request)

**Metric ids**:
- [metric-built-world](#metric-built-world)

**Implementations**:
- [built_world](built_world/SPECS.md#built_world) (Standing in for the world a request acts on)

**Selected**: [built_world](built_world/SPECS.md#built_world) (Standing in for the world a request acts on)

**Authoritative metric id**: [metric-built-world](#metric-built-world)

**Change driver**: outside systems

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Knowledge**: text` to fill one): Knowledge, Tags, Interface name, Delegates to.

## Implementations

### the-science:web_research

<!-- esoi-base: solution_id=ba4f5e73 name=85087f84 description=3fb48f79 advantages=f9c63259 disadvantages=ffa1ac23 artifacts=7ad12b62 uses_solution_ids=c3242295 -->

**Solution id**: [the-science](#the-science) (Science)

**Name**: Web research

**Description**: Snippet-first web search over the chosen search backend, plus a focused page fetch, returned as citable observations.

**Advantages**: Cheap search results first and a page read only when needed.

**Disadvantages**: Finds pages, not papers by meaning; weak on research-paper questions.

**Artifacts**:
- [hubofhubs/world/tools/web_search/research.py](tools/web_search/research.py)

**Uses solution ids**:
- [web-search](tools/web_search/SPECS.md#web-search) (Web Search)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent.

## Metrics

### metric-model-plumbing

<!-- esoi-base: record=8f87f8f9 cascading_conditionals=4a64665a cascading_conditionals_when=942dabb5 solution_ids=a154addd measuring_solution_ids=3fbb6d3b parameters=56947b8d ideal_ids=f52f1be1 command=898ee60b parent_metric_ids=9a16955d -->

**Name**:

**Purpose**:

**Record**: Thirty written tier cases against a recording provider (evaluation/model_call) and the budget cases of hubofhubs/world/model_plumbing/tests/test_models_via_provider.py. Cannot see: Checks the call, not that the answer is any good.

**Cascading conditionals**:
- offline [sample=full | real=no | gate=all-pass | tier=2]
  - **When**: hubofhubs/world/model_plumbing/tests/test_models_via_provider.py passes

**Solution ids**:
- [model-plumbing](#model-plumbing) (Model Plumbing)

**Measuring solution ids**:
- [measurement-harness](../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [scripted-check](../self/integrity/measuring_methods/SPECS.md#scripted-check)
- [resource-metering](../self/integrity/measuring_methods/SPECS.md#resource-metering)

**Parameters**: {"measurement-harness": "A case passes when a question asked at a tier is answered by the model that tier names, and the goal record's model calls are spent one per question. Thirty written tier cases against a recording provider and the budget cases of hubofhubs/world/model_plumbing/tests/test_models_via_provider.py.", "scripted-check": "Promises: the tier names the model; one model call per question. One script per tier case, against a recording provider. Held-out scripts, written after the implementation last changed by someone other than its implementer: none recorded yet. A script that involves timing, injected failure or concurrency is repeated and fails if its runs disagree. A clause with no script is reported.", "resource-metering": "Per case at most $0.001 and 1 seconds ([balance.model_call] in esoi.toml); an arm that spends the whole of either gets zero for it."}

**Ideal ids**:
- [HI4](../SPECS.md#hi4) (Swappable parts)

**Command**: esoi run model_call --impl model_plumbing

**Parent metric ids**:
- [metric-the-world](../SPECS.md#metric-the-world)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration.

### metric-the-science

<!-- esoi-base: record=c1689100 cascading_conditionals=fb097247 cascading_conditionals_when=fb22dcf1 solution_ids=ba4f5e73 measuring_solution_ids=0277f39e parameters=b0e88562 ideal_ids=38294d4e command=48ef7005 parent_metric_ids=9a16955d -->

**Name**:

**Purpose**:

**Record**: Cases passed over LitSearch questions, matched by exact title. Cannot see: A title printed differently is missed, and a summary that names the paper is counted as found.

**Cascading conditionals**:
- idea [kind=idea | scale=default | tier=1]
  - **When**: a new alternative is described: rate its description on the five questions of the scale before it is built
- offline [real=no | gate=all-pass | tier=2]
  - **When**: claims checked against fixed fake sources
- one [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **When**: a single real case runs end to end and is hand-read
- staged [sample=sample | real=yes | gate=competitive | max-age-days=90 | tier=4]
  - **When**: a call budget is set and the spend is approved
- whole [sample=full | real=yes | max-age-days=90 | tier=5]
  - **When**: the staged sample did not decide

**Solution ids**:
- [the-science](#the-science) (Science)

**Measuring solution ids**:
- [measurement-harness](../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [reference-set-check](../self/integrity/measuring_methods/SPECS.md#reference-set-check)
- [when-metrics-are-run](../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)
- [resource-metering](../self/integrity/measuring_methods/SPECS.md#resource-metering)

**Parameters**: {"measurement-harness": "A case passes when the paper that answers a research question is among the observations an arm returns, matched by exact title, over LitSearch questions. A title printed differently is missed, and a summary that names the paper is counted as found.", "reference-set-check": "Needed item: the one paper the question's answer is in, by exact title; forbidden items: none; the cap is the observations an arm returns. The item cap is the most items the step that uses the set can take in, from that step's own limit. Gate: an item the asker may not see comes back. Some questions need nothing, and any item returned for them fails the question.", "when-metrics-are-run": "The spend bound for one run is not set for this metric; paid arms are never run by `esoi run --stale` without `--include-paid`.", "resource-metering": "Per case at most $0.01 and 30 seconds ([balance.know_the_world] in esoi.toml); an arm that spends the whole of either gets zero for it."}

**Ideal ids**:
- [HI1](../SPECS.md#hi1) (The best option for each case is in use)

**Command**: esoi run know_the_world --impl openalex_semantic_and_web; esoi run know_the_world --impl openalex_semantic; esoi run know_the_world --impl web_research; esoi run know_the_world --impl openalex; esoi run know_the_world --impl openalex_keywords; esoi run know_the_world --impl openalex_keywords_model

**Parent metric ids**:
- [metric-the-world](../SPECS.md#metric-the-world)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration.

### metric-the-tools

<!-- esoi-base: record=31e1865e cascading_conditionals=b138bf67 cascading_conditionals_when=a71a7e86 solution_ids=24b21775 measuring_solution_ids=554efb0d parameters=519714fd ideal_ids=218dc476 parent_metric_ids=9a16955d -->

**Name**:

**Purpose**:

**Record**: The best integration of each category is chosen by measurement. Draft: no cases or runs exist yet.

**Cascading conditionals**:
- idea [kind=idea | scale=default | tier=1]
  - **When**: a new alternative is described: rate its specification before it is built
- offline [real=no | gate=all-pass | tier=2]
  - **When**: the arm exists: scripted cases with no model call
- one [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **When**: the offline cases pass: one real case runs end to end and is read by the intent owner

**Solution ids**:
- [the-tools](#the-tools) (Tools)

**Measuring solution ids**:
- [measurement-harness](../self/integrity/measuring_methods/SPECS.md#measurement-harness)

**Parameters**: {"measurement-harness": "Draft, no cases or runs yet. Intended pass rule: the best integration of each category is chosen by measurement."}

**Ideal ids**:
- [hideal-tools-chosen-by-category](#hideal-tools-chosen-by-category) (The best tool for each kind of task)

**Parent metric ids**:
- [metric-the-world](../SPECS.md#metric-the-world)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration, Command.

### metric-built-world

<!-- esoi-base: record=7469ad67 cascading_conditionals=b138bf67 cascading_conditionals_when=a71a7e86 solution_ids=a5cc5c00 measuring_solution_ids=ef3edf3e parameters=f3ba60aa ideal_ids=9dbfb85f parent_metric_ids=9a16955d -->

**Name**:

**Purpose**:

**Record**: What a request changes in the world built for it matches what must change and nothing that must not. Draft: no cases or runs exist yet. Cannot see: A request that needs a real outside system is measured only against recorded responses.

**Cascading conditionals**:
- idea [kind=idea | scale=default | tier=1]
  - **When**: a new alternative is described: rate its specification before it is built
- offline [real=no | gate=all-pass | tier=2]
  - **When**: the arm exists: scripted cases with no model call
- one [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **When**: the offline cases pass: one real case runs end to end and is read by the intent owner

**Solution ids**:
- [built-world](#built-world) (Built World)

**Measuring solution ids**:
- [measurement-harness](../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [scripted-check](../self/integrity/measuring_methods/SPECS.md#scripted-check)

**Parameters**: {"measurement-harness": "Draft, no cases or runs yet. Intended pass rule: what a request changes in the world built for it matches what must change and nothing that must not.", "scripted-check": "Promise: the changes the built state shows equal the expected changes and include no forbidden change. No scripts are written yet. A request that needs a real outside system is measured only against recorded responses."}

**Ideal ids**:
- [hideal-what-changed-is-what-was-meant](built_world/SPECS.md#hideal-what-changed-is-what-was-meant) (Changes that match the request)

**Parent metric ids**:
- [metric-the-world](../SPECS.md#metric-the-world)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration, Command.
