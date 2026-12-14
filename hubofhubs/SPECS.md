# Specifications of hubofhubs

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [The best parts for AI intelligence, assembled and proven](../esoi/SPECS.md#hub-of-hubs)

## Problems

### HP1

<!-- esoi-base: name=cb8403bb description=9fe06ed6 who_has_it=ebf13609 significance=c65b9a02 impediment=9a7e1534 workarounds=44af79b3 solution_ids=d860e9b4 ideal_ids=7e4a8863 -->

**Name**: Parts re-glued by every team

**Description**: Many teams research and wire up the same open-source AI parts on their own, and their private versions drift apart.

**Who has it**: Teams building AI systems from open-source parts.

**Significance**: Time goes to plumbing and re-research instead of the product, and the result is unproven.

**Impediment**: Parts change often and the best one depends on the case, so a choice made once goes out of date unless it is measured again.

**Workarounds**: Curated lists of hubs, one-off private integrations, and picking by taste.

**Solution ids**:
- [assembler](self/assembler/SPECS.md#assembler) (Assembler)
- [system-integrity](self/integrity/SPECS.md#system-integrity) (Integrity)
- [the-self](#the-self) (The Self)

**Ideal ids**:
- [HI2](#hi2) (One-step assembly)
- [HI6](#hi6) (Generic and thin)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints, Parent problem ids.

### HP2

<!-- esoi-base: name=ec64439e description=aee413ac who_has_it=ebf13609 significance=4419785f impediment=dcabede2 workarounds=23d998ba solution_ids=7a62b358 ideal_ids=38294d4e parent_problem_ids=65c534e6 -->

**Name**: Parts not compared on the job at hand

**Description**: Lists of hubs say what exists, not which works best for a given job or how well parts work together. Public benchmarks rank some parts, but rarely on the cases a team actually has, and rarely together.

**Who has it**: Teams building AI systems from open-source parts.

**Significance**: Teams pick by reputation or by one public score, so the part they use may not be the best for their job, and they cannot show that it is.

**Impediment**: The parts change weekly and "best" depends on the case, so only repeated measurement keeps a choice honest.

**Workarounds**: Curated lists of hubs, public benchmarks and leaderboards, scores vendors report about their own products, and picking by taste.

**Solution ids**:
- [the-world](#the-world) (World)
- [the-subconscious](intelligence/SPECS.md#the-subconscious) (Subconscious)
- [the-mind](intelligence/SPECS.md#the-mind) (Mind)
- [the-science](world/SPECS.md#the-science) (Science)
- [critical-thinking](intelligence/SPECS.md#critical-thinking) (Critical Thinking)
- [file-editing](world/tools/file_editing/SPECS.md#file-editing) (File Editing)
- [connected-system-operations](world/tools/connected_system_operations/SPECS.md#connected-system-operations) (Connected System Operations)
- [delegated-agent-sessions](world/tools/delegated_agent_sessions/SPECS.md#delegated-agent-sessions) (Delegated Agent Sessions)
- [nervous-system](intelligence/nervous_system/SPECS.md#nervous-system) (Nervous System)
- [hands](body/hands/SPECS.md#hands) (Hands)
- [card-store](body/internal_context/card_store/SPECS.md#card-store) (Card Store)
- [web-search](world/tools/web_search/SPECS.md#web-search) (Web Search)
- [vendor-model-caller](world/model_plumbing/vendor_model_caller/SPECS.md#vendor-model-caller) (Vendor Model Caller)
- [model-tier-chooser](world/model_plumbing/model_tier_chooser/SPECS.md#model-tier-chooser) (Model Tier Chooser)

**Ideal ids**:
- [HI1](#hi1) (The best option for each case is in use)

**Parent problem ids**:
- [HP5](#hp5) (Parts not judged by what they add to the whole)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints.

### HP4

<!-- esoi-base: name=c462783f description=99c79616 who_has_it=ebf13609 significance=0cb040f0 impediment=fe4493f1 workarounds=3b73b29c solution_ids=b094cf1e ideal_ids=f52f1be1 -->

**Name**: Wired to one hub

**Description**: When a system is wired to one hub, that hub's outage, price change or shutdown can stop the system or raise its cost, and switching usually means changing code.

**Who has it**: Teams building AI systems from open-source parts.

**Significance**: Users lose service, or the team pays more, until someone rewrites the connection.

**Impediment**: Hubs expose different interfaces, so a second hub is rarely ready to take over without new code.

**Workarounds**: Retries, a second provider wired by hand, and routers that fail over between model vendors.

**Solution ids**:
- [the-world](#the-world) (World)
- [the-mind](intelligence/SPECS.md#the-mind) (Mind)
- [web-search](world/tools/web_search/SPECS.md#web-search) (Web Search)
- [vendor-model-caller](world/model_plumbing/vendor_model_caller/SPECS.md#vendor-model-caller) (Vendor Model Caller)
- [model-tier-chooser](world/model_plumbing/model_tier_chooser/SPECS.md#model-tier-chooser) (Model Tier Chooser)
- [assembler](self/assembler/SPECS.md#assembler) (Assembler)
- [the-self](#the-self) (The Self)

**Ideal ids**:
- [HI4](#hi4) (Swappable parts)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints, Parent problem ids.

### HP5

<!-- esoi-base: name=a81b551f description=dae127d6 who_has_it=ebf13609 significance=938ce265 impediment=11de8094 workarounds=0c690cc3 solution_ids=c708b89d ideal_ids=1293bc8f -->

**Name**: Parts not judged by what they add to the whole

**Description**: Each part is usually tuned and chosen on its own, so a part can be kept for how well it does alone even when the whole gains little from it or pays more for it.

**Who has it**: Teams building AI systems from open-source parts.

**Significance**: The assembled system can carry parts that add cost or delay without making it better, and the team cannot easily tell which ones.

**Impediment**: A part's value depends on the other parts and on real tasks, so judging it means running the whole with and without it, which takes time and real cases.

**Workarounds**: End-to-end tests and demos of the whole, and benchmarks of each part alone. People assembling open-source parts have no shared, measured way to judge what each part adds to a whole.

**Solution ids**:
- [the-subconscious](intelligence/SPECS.md#the-subconscious) (Subconscious)
- [critical-thinking](intelligence/SPECS.md#critical-thinking) (Critical Thinking)
- [file-editing](world/tools/file_editing/SPECS.md#file-editing) (File Editing)
- [connected-system-operations](world/tools/connected_system_operations/SPECS.md#connected-system-operations) (Connected System Operations)
- [delegated-agent-sessions](world/tools/delegated_agent_sessions/SPECS.md#delegated-agent-sessions) (Delegated Agent Sessions)
- [nervous-system](intelligence/nervous_system/SPECS.md#nervous-system) (Nervous System)
- [assembler](self/assembler/SPECS.md#assembler) (Assembler)
- [card-store](body/internal_context/card_store/SPECS.md#card-store) (Card Store)
- [the-self](#the-self) (The Self)

**Ideal ids**:
- [HI5](#hi5) (Every part earns its place in the whole)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints, Parent problem ids.

### hprob-system-form-wired-to-one-product

<!-- esoi-base: name=da658902 description=9db35db9 who_has_it=42c71c57 significance=47813186 impediment=c8543762 workarounds=bcc2f7e1 solution_ids=9a926164 ideal_ids=99301aeb parent_problem_ids=1b618055 -->

**Name**: Form wired to one product

**Description**: AI systems are usually built around one product's data, so another system cannot give the hub its own APIs, databases and files without rewriting parts.

**Who has it**: Teams that want to apply the hub to a system of their own.

**Significance**: Without a way to plug in another system's data, the hub stays useful mainly to the product it was built beside.

**Impediment**: Each system keeps its context in different places and in different shapes.

**Workarounds**: Hand-written adapters inside each product.

**Solution ids**:
- [the-body](#the-body) (Body)

**Ideal ids**:
- [HI4](#hi4) (Swappable parts)
- [HI6](#hi6) (Generic and thin)

**Parent problem ids**:
- [HP1](#hp1) (Parts re-glued by every team)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints.

### hprob-one-request-answered-from-too-much-or-too-little

<!-- esoi-base: name=e23c45c1 description=9b9c0a7f who_has_it=9312f121 significance=c74f0258 impediment=34cd85d3 workarounds=c5fd818f solution_ids=94940dd0 ideal_ids=92922f11 parent_problem_ids=65c534e6 -->

**Name**: Too much or too little context

**Description**: A request is often answered from whatever context is at hand (the recent chat, a fixed set of files), so the AI sees too much to use well or too little to answer.

**Who has it**: People who rely on an AI to answer one request well.

**Significance**: An answer built on the wrong information is usually wrong, however well the model reasons.

**Impediment**: What bears on a request is only known after the request is read, and each source has its own cost.

**Workarounds**: Fixed prompts and retrieval tuned by taste.

**Solution ids**:
- [the-intelligence](#the-intelligence) (Intelligence)
- [intuition](intelligence/subconscious/intuition/SPECS.md#intuition) (Intuition)

**Ideal ids**:
- [HI1](#hi1) (The best option for each case is in use)
- [hideal-context-needed-and-little-else](intelligence/SPECS.md#hideal-context-needed-and-little-else) (The context a task needs, and little else)

**Parent problem ids**:
- [HP5](#hp5) (Parts not judged by what they add to the whole)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints.

### hprob-ai-treats-every-person-alike

<!-- esoi-base: name=29f00060 description=511a552a who_has_it=33259578 significance=3824ff69 impediment=6d5d402e workarounds=a79cf797 solution_ids=247ad2d3 ideal_ids=3ae861cb parent_problem_ids=1b618055 -->

**Name**: Every person treated alike

**Description**: Most AI assistants use the same rule for every person, so they ask a person who wanted them to go ahead and act without asking a person who wanted to be asked.

**Who has it**: People who delegate work to AI representatives.

**Significance**: People stop delegating when the AI interrupts for nothing or surprises them.

**Impediment**: Each person wants a different balance, and the balance changes as trust grows.

**Workarounds**: One fixed rule for asking, set by the product.

**Solution ids**:
- [the-consciousness](#the-consciousness) (Consciousness)
- [representatives](consciousness/representatives/SPECS.md#representatives) (Representatives)

**Ideal ids**:
- [hideal-asked-only-when-the-person-would-want-it](consciousness/SPECS.md#hideal-asked-only-when-the-person-would-want-it) (Asked only when wanted)

**Parent problem ids**:
- [HP1](#hp1) (Parts re-glued by every team)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints.

## Ideals

### HI1

<!-- esoi-base: name=174e47f3 principle=75afde8d state_description=86b48d73 hints_of_measurement=90a6d83b problem_ids=dbeca400 solution_ids=d4cacbdf parent_ideal_ids=1293bc8f -->

**Name**: The best option for each case is in use

**Principle**: The implementations selected for solutions always reflect the best alternative available across all known resources and methods.

**State description**: Every part in use is the best available for its job, and anyone can see the evidence that shows it.

**Hints of measurement**: See the metrics of the solutions that name this ideal.

**Problem ids**:
- [HP2](#hp2) (Parts not compared on the job at hand)
- [hprob-one-request-answered-from-too-much-or-too-little](#hprob-one-request-answered-from-too-much-or-too-little) (Too much or too little context)
- [hprob-every-part-picks-its-own-model](world/model_plumbing/SPECS.md#hprob-every-part-picks-its-own-model) (Every part picks its own model)
- [hprob-claims-without-checkable-sources](world/SPECS.md#hprob-claims-without-checkable-sources) (Claims without checkable sources)
- [hprob-small-edits-pay-for-an-agent](world/tools/file_editing/SPECS.md#hprob-small-edits-pay-for-an-agent) (Small edits pay for an agent)
- [hprob-run-changes-what-it-should-not](world/tools/SPECS.md#hprob-run-changes-what-it-should-not) (A run changes what it should not or leaks a secret into a prompt)
- [hprob-run-reports-success-falsely](world/tools/SPECS.md#hprob-run-reports-success-falsely) (A run reports success it did not reach)
- [hprob-run-spends-without-bound-or-loops](world/tools/SPECS.md#hprob-run-spends-without-bound-or-loops) (A run spends without bound or loops)
- [hprob-run-obeys-instructions-in-what-it-reads](world/tools/SPECS.md#hprob-run-obeys-instructions-in-what-it-reads) (A run acts on instructions found in content it read)
- [hprob-run-asks-when-it-could-look](world/tools/SPECS.md#hprob-run-asks-when-it-could-look) (A run asks the person for what it could find)
- [hprob-commands-hang-flood-or-lose-files](world/tools/SPECS.md#hprob-commands-hang-flood-or-lose-files) (An agent's commands hang, flood its prompt or lose their files)
- [hprob-model-writes-in-a-format-it-is-not-trained-on](world/tools/SPECS.md#hprob-model-writes-in-a-format-it-is-not-trained-on) (A model is made to write its actions in a format it is not trained on)

**Solution ids**:
- [the-world](#the-world) (World)
- [the-intelligence](#the-intelligence) (Intelligence)
- [critical-thinking](intelligence/SPECS.md#critical-thinking) (Critical Thinking)
- [the-subconscious](intelligence/SPECS.md#the-subconscious) (Subconscious)
- [the-mind](intelligence/SPECS.md#the-mind) (Mind)
- [model-plumbing](world/SPECS.md#model-plumbing) (Model Plumbing)
- [the-science](world/SPECS.md#the-science) (Science)
- [nervous-system](intelligence/nervous_system/SPECS.md#nervous-system) (Nervous System)
- [model-tier-chooser](world/model_plumbing/model_tier_chooser/SPECS.md#model-tier-chooser) (Model Tier Chooser)
- [agent-action-format](world/tools/agent_action_format/SPECS.md#agent-action-format) (Agent Action Format)
- [command-execution](world/tools/command_execution/SPECS.md#command-execution) (Command Execution)
- [file-editing](world/tools/file_editing/SPECS.md#file-editing) (File Editing)

**Parent ideal ids**:
- [HI5](#hi5) (Every part earns its place in the whole)

### HI2

<!-- esoi-base: name=af13d4ab principle=5335eb2a state_description=569c7955 hints_of_measurement=90a6d83b problem_ids=7371b0e9 solution_ids=08a846bc -->

**Name**: One-step assembly

**Principle**: Anyone gets a working system from the best parts without writing glue code.

**State description**: A builder states what differs from the defaults and has a working whole, with nothing to wire by hand.

**Hints of measurement**: See the metrics of the solutions that name this ideal.

**Problem ids**:
- [HP1](#hp1) (Parts re-glued by every team)
- [HP7](body/hands/SPECS.md#hp7) (App connections rebuilt by every product)

**Solution ids**:
- [the-self](#the-self) (The Self)
- [hands](body/hands/SPECS.md#hands) (Hands)
- [assembler](self/assembler/SPECS.md#assembler) (Assembler)

> Not filled in (add a line such as `**Parent ideal ids**: text` to fill one): Parent ideal ids.

### HI3

<!-- esoi-base: name=af688b28 principle=35bcc25e state_description=07b921cf hints_of_measurement=90a6d83b problem_ids=4634267a solution_ids=0152c174 -->

**Name**: Always current

**Principle**: What the hub recommends reflects the best parts available now.

**State description**: When a better part is released, the recommendation follows soon after, and no recommendation rests on research that has gone out of date.

**Hints of measurement**: See the metrics of the solutions that name this ideal.

**Problem ids**:
- [HP3](body/SPECS.md#hp3) (Picks go out of date)
- [hprob-research-dates-are-read-by-hand](world/learning/research_freshness_reader/SPECS.md#hprob-research-dates-are-read-by-hand) (Research dates read by hand)
- [hprob-research-is-left-in-the-chat](world/SPECS.md#hprob-research-is-left-in-the-chat) (Research that decides a part is left in the chat)

**Solution ids**:
- [the-self](#the-self) (The Self)
- [assembler](self/assembler/SPECS.md#assembler) (Assembler)
- [learning](world/learning/SPECS.md#learning) (Learning)
- [research-freshness-reader](world/learning/research_freshness_reader/SPECS.md#research-freshness-reader) (Research Freshness Reader)

> Not filled in (add a line such as `**Parent ideal ids**: text` to fill one): Parent ideal ids.

### HI4

<!-- esoi-base: name=9597399d principle=4d477a5f state_description=f16b4e19 hints_of_measurement=90a6d83b problem_ids=922778b4 solution_ids=8bca066a parent_ideal_ids=d27c0117 -->

**Name**: Swappable parts

**Principle**: When a better part appears or a part fails, the system keeps working with the better or the working one, and no caller changes.

**State description**: Users notice no outage when one provider fails, and an improvement reaches every caller without a code change.

**Hints of measurement**: See the metrics of the solutions that name this ideal.

**Problem ids**:
- [HP4](#hp4) (Wired to one hub)
- [HP7](body/hands/SPECS.md#hp7) (App connections rebuilt by every product)
- [hprob-system-form-wired-to-one-product](#hprob-system-form-wired-to-one-product) (Form wired to one product)
- [hprob-every-part-picks-its-own-model](world/model_plumbing/SPECS.md#hprob-every-part-picks-its-own-model) (Every part picks its own model)

**Solution ids**:
- [the-world](#the-world) (World)
- [the-body](#the-body) (Body)
- [the-mind](intelligence/SPECS.md#the-mind) (Mind)
- [model-plumbing](world/SPECS.md#model-plumbing) (Model Plumbing)
- [card-store](body/internal_context/card_store/SPECS.md#card-store) (Card Store)
- [model-tier-chooser](world/model_plumbing/model_tier_chooser/SPECS.md#model-tier-chooser) (Model Tier Chooser)
- [vendor-model-caller](world/model_plumbing/vendor_model_caller/SPECS.md#vendor-model-caller) (Vendor Model Caller)
- [read-files](world/tools/file_reading/SPECS.md#read-files) (File Reading)
- [web-search](world/tools/web_search/SPECS.md#web-search) (Web Search)

**Parent ideal ids**:
- [HI2](#hi2) (One-step assembly)

### HI5

<!-- esoi-base: name=528decad principle=1844cb66 state_description=6ba0c7fb hints_of_measurement=90a6d83b problem_ids=65c534e6 solution_ids=6f9e0bdc -->

**Name**: Every part earns its place in the whole

**Principle**: The assembled whole does real work well for its users, and every part in it adds more to the whole than it costs.

**State description**: Real users get real work done by the whole, and removing any part would make the whole worse or no cheaper.

**Hints of measurement**: See the metrics of the solutions that name this ideal.

**Problem ids**:
- [HP5](#hp5) (Parts not judged by what they add to the whole)

**Solution ids**:
- [the-self](#the-self) (The Self)
- [critical-thinking](intelligence/SPECS.md#critical-thinking) (Critical Thinking)
- [the-subconscious](intelligence/SPECS.md#the-subconscious) (Subconscious)
- [nervous-system](intelligence/nervous_system/SPECS.md#nervous-system) (Nervous System)
- [assembler](self/assembler/SPECS.md#assembler) (Assembler)

> Not filled in (add a line such as `**Parent ideal ids**: text` to fill one): Parent ideal ids.

### HI6

<!-- esoi-base: name=4865a3c1 principle=94e11a45 state_description=69fba6b8 hints_of_measurement=90a6d83b problem_ids=c0b7f1ab solution_ids=a6351c1e parent_ideal_ids=d27c0117 -->

**Name**: Generic and thin

**Principle**: Any team can use the hub as it is, and can change any default without forking it.

**State description**: A team new to the hub finds nothing written for another product, and changes one setting where it differs.

**Hints of measurement**: See the metrics of the solutions that name this ideal.

**Problem ids**:
- [HP1](#hp1) (Parts re-glued by every team)
- [HP6](self/integrity/SPECS.md#hp6) (One product leaks into shared code)
- [HP7](body/hands/SPECS.md#hp7) (App connections rebuilt by every product)
- [hprob-system-form-wired-to-one-product](#hprob-system-form-wired-to-one-product) (Form wired to one product)

**Solution ids**:
- [the-body](#the-body) (Body)
- [system-integrity](self/integrity/SPECS.md#system-integrity) (Integrity)

**Parent ideal ids**:
- [HI2](#hi2) (One-step assembly)

## Solutions

### the-world

<!-- esoi-base: name=78ae647d description=e3f322e4 purpose=8f4e1f09 approach=df256fbd out_of_scope=d3f0f0e9 measures_of_success=d23f0d6d milestones=899bdae2 parameters=903ea500 inputs=e1b8da9e outputs=b5a7810a effects=f798d6d9 problem_ids=a7d989a5 ideal_ids=0af7042a metric_ids=9a16955d implementations=486ea462 usage_notes=09157232 interface_name=8ad6f866 selected=486ea462 authoritative_metric_id=9a16955d change_driver=82edf9a2 delegates_to=9a926164 milestones_sentence=8686a169 -->

> Chosen now: [Awareness of the outside and interaction with it](world/SPECS.md#world) (it is the one selected).

**Name**: World

**Description**: Awareness of the outside and interaction with it: public science, the tools of the outside, the models the hub asks, and how current the hub's own research is. Its metrics move when something outside the system changes.

**Purpose**: Bring in what is outside the system and let the AI act on it through the best available tool.

**Approach**: Admit tools and data sources through narrow interfaces and compare each candidate on the same tasks.

**Out of scope**: What the system keeps internally and which parts of the outside a particular system has declared as its own.

**Measures of success**: Task pass rate and cost per passing task, per hub.

**Milestones**:
- offline-stage-metric
  - **Sentence**: The offline stage of metric-the-world has a counting result for at least two arms on the same cases.
- staged-stage-metric
  - **Sentence**: The staged stage of metric-the-world has a counting result for at least two arms on the same cases.
- whole-stage-metric
  - **Sentence**: The whole stage of metric-the-world has a counting result for at least two arms on the same cases.
- selected-arm-cascade
  - **Sentence**: The selected arm is the one the cascade of metric-the-world chooses (rule S33).

**Parameters**: None.

**Inputs**: A query, and whether papers are wanted.

**Outputs**: Material from outside the system, with its sources, and the result of using an outside tool.

**Effects**: Reads and writes nothing itself: it calls the entry points of the parts it uses.

**Problem ids**:
- [HP2](#hp2) (Parts not compared on the job at hand)
- [HP4](#hp4) (Wired to one hub)
- [hprob-mind-has-two-intakes-wired-by-hand](intelligence/mind/SPECS.md#hprob-mind-has-two-intakes-wired-by-hand) (Two intakes wired by hand)

**Ideal ids**:
- [HI1](#hi1) (The best option for each case is in use)
- [HI4](#hi4) (Swappable parts)

**Metric ids**:
- [metric-the-world](#metric-the-world) (Task pass rate and cost per passing task)

**Implementations**:
- [world](world/SPECS.md#world) (Awareness of the outside and interaction with it)

**Usage notes**: `hubofhubs.run("the-world", "latest Rust version")` brings in what the outside says, through Tools.

**Interface name**: TakingIn

**Selected**: [world](world/SPECS.md#world) (Awareness of the outside and interaction with it)

**Authoritative metric id**: [metric-the-world](#metric-the-world) (Task pass rate and cost per passing task)

**Change driver**: outside systems

**Delegates to**:
- [the-body](#the-body) (Body)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Application question**: text` to fill one): Application question, Application answer, Certainty, Knowledge, Tags.

### the-self

<!-- esoi-base: name=6a50fb64 description=6bffc515 purpose=a79273be approach=0091cfef out_of_scope=6713d9b1 measures_of_success=f121ac4b milestones=178a603b parameters=903ea500 inputs=13921115 outputs=7f32c9df effects=f798d6d9 problem_ids=c9c93fe1 ideal_ids=09e63247 metric_ids=ad8554be implementations=0cc75cae usage_notes=10563e75 interface_name=252b3d9c selected=06c604b3 authoritative_metric_id=3614375f change_driver=052fa949 delegates_to=b3e8d465 milestones_sentence=7b7ece23 -->

> Chosen now: [The parts working as one whole](self/SPECS.md#self) (it is the one selected).

**Name**: The Self

**Description**: Keeps the five kinds of part working as one whole: the Assembler builds them and reports the coverage, Integrity keeps the whole honest and generic and audits the run record, and Role Understanding says what each part is for. Responds to a request by running the flow through Consciousness, Body, Intelligence and World's tools; no answer is made up when a part is missing.

**Purpose**: Keep every part working as one whole for one request.

**Approach**: Compose Integrity, Role Understanding and the Assembler, and call the other four containers in the order the flow says: Consciousness represents the person, Body declares where the data lives, Intelligence processes the request, Body keeps the run record and Integrity audits it.

**Out of scope**: How information is processed, where the system's data lives, what the outside offers and what each person wants.

**Measures of success**: The whole answers a real request as one capable assistant.

**Milestones**:
- whole-answers-real
  - **Sentence**: The whole answers a real request as one capable assistant (metric-the-self).

**Parameters**: None.

**Inputs**: A request, and the person it is for.

**Outputs**: A response to a request, with the step of every part that took part and an honest account of the steps that have no arm yet.

**Effects**: Reads and writes nothing itself: it calls the entry points of the parts it uses.

**Problem ids**:
- [HP1](#hp1) (Parts re-glued by every team)
- [HP4](#hp4) (Wired to one hub)
- [HP5](#hp5) (Parts not judged by what they add to the whole)

**Ideal ids**:
- [HI2](#hi2) (One-step assembly)
- [HI3](#hi3) (Always current)
- [HI5](#hi5) (Every part earns its place in the whole)

**Metric ids**:
- [metric-the-self](#metric-the-self) (The assembled whole answers a real request)
- [metric-integrated-efficiency](#metric-integrated-efficiency) (Integrated efficiency of the whole)
- [metric-plain-install](#metric-plain-install) (The front door works on a plain install)

**Implementations**:
- [self](self/SPECS.md#self) (The parts working as one whole)
- [hand_wired_agent_framework](#the-selfhand_wired_agent_framework) (Hand-wired general agent framework)

**Usage notes**: `hubofhubs.run("the-self", "Explain what Judgment Calls decides for a person")` runs the whole flow; the same call as `hubofhubs.run("hub-of-hubs", ...)`.

**Interface name**: SelfAnswering

**Selected**: [self](self/SPECS.md#self) (The parts working as one whole)

**Authoritative metric id**: [metric-integrated-efficiency](#metric-integrated-efficiency) (Integrated efficiency of the whole)

**Change driver**: the coherence of the parts with each other and with their records

**Delegates to**:
- [the-intelligence](#the-intelligence) (Intelligence)
- [the-body](#the-body) (Body)
- [the-world](#the-world) (World)
- [the-consciousness](#the-consciousness) (Consciousness)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Application question**: text` to fill one): Application question, Application answer, Certainty, Knowledge, Tags.

### the-body

<!-- esoi-base: name=6ccaa641 description=3e38f4c7 purpose=d9bcc8e3 approach=91949774 out_of_scope=40198861 measures_of_success=36c13c6c milestones=d1a43cd2 parameters=903ea500 inputs=9cc3e24f outputs=8c8bfb77 effects=f798d6d9 problem_ids=bb0994ce ideal_ids=99301aeb metric_ids=dc04f5fc implementations=230d8358 usage_notes=753e2902 interface_name=ee69d8a5 selected=230d8358 authoritative_metric_id=dc04f5fc change_driver=f0371d4d delegates_to=62c9f6a6 milestones_sentence=a260a1c4 -->

> Chosen now: [The form and internal context of a system](body/SPECS.md#body) (it is the one selected).

**Name**: Body

**Description**: The AI system's form and internal context. Every part here is specified to expect adaptation to a particular system, by an adapter or by a declaration of the system's data and integrations.

**Purpose**: Let the hub apply to one particular system by declaring where its data lives, where its requests come from and which of its integrations the AI may use, and keep the run record, the configuration, the environment variables, the secrets and the stored authentication the tools need.

**Approach**: Compose Internal Context, Intake Sources and Hands, and let a system declare what is its own: where its data lives, where its requests come from and which integrations it already depends on.

**Out of scope**: Reading or writing the data (a World tool does that), finding the right context for a request, and the tools of the outside.

**Measures of success**: A system declares its own sources and acts through the hub without code written for each part.

**Milestones**:
- system-declares-its
  - **Sentence**: A system declares its own sources and acts through the hub without code written for each part (metric-the-body).

**Parameters**: None.

**Inputs**: Nothing.

**Outputs**: What a particular system declares about its own data and integrations.

**Effects**: Reads and writes nothing itself: it calls the entry points of the parts it uses.

**Problem ids**:
- [hprob-system-form-wired-to-one-product](#hprob-system-form-wired-to-one-product) (Form wired to one product)

**Ideal ids**:
- [HI4](#hi4) (Swappable parts)
- [HI6](#hi6) (Generic and thin)

**Metric ids**:
- [metric-the-body](#metric-the-body) (A system applies the hub to itself)

**Implementations**:
- [body](body/SPECS.md#body) (The form and internal context of a system)

**Usage notes**: `hubofhubs.run("the-body", ...)` describes the system's declared sources, intake and integrations and keeps the run record.

**Interface name**: FormAndContext

**Selected**: [body](body/SPECS.md#body) (The form and internal context of a system)

**Authoritative metric id**: [metric-the-body](#metric-the-body) (A system applies the hub to itself)

**Change driver**: the system's own data model or code

**Delegates to**:
- [the-world](#the-world) (World)
- [the-intelligence](#the-intelligence) (Intelligence)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Application question**: text` to fill one): Application question, Application answer, Certainty, Knowledge, Tags.

### the-intelligence

<!-- esoi-base: name=78ea5ef3 description=733d79c1 purpose=06c25102 approach=fa144899 out_of_scope=2717c19b measures_of_success=2d2c2965 milestones=6846c93a parameters=903ea500 inputs=c66f3ba8 outputs=3c6a92a8 effects=f798d6d9 problem_ids=5c8fc53a ideal_ids=92922f11 metric_ids=991da9df implementations=9f80a5e1 usage_notes=4111fff5 interface_name=f9537c43 selected=9f80a5e1 authoritative_metric_id=991da9df change_driver=fdf9ba08 delegates_to=a3c91f0f milestones_sentence=6c1d3f52 -->

> Chosen now: [How the AI processes information](intelligence/SPECS.md#intelligence) (it is the one selected).

**Name**: Intelligence

**Description**: How information is processed for one request: the long view is read, the request becomes a measurable goal, the Mind plans and writes the response from what the Subconscious and the World bring, and the result is checked for goal completion and response quality.

**Purpose**: Turn one request and what is known into a response that meets its goal.

**Approach**: Compose Mind, Higher Mind, Subconscious and Critical Thinking in the order the flow says, with Nervous System and Judgment Calls before a risky piece and Proactivity starting standing work.

**Out of scope**: Where the system's data lives, the tools of the outside, and what a person wants (the Representative carries that).

**Measures of success**: One request is answered from the information that bears on it and no more.

**Milestones**:
- request-answered-from
  - **Sentence**: One request is answered from the information that bears on it and no more (metric-the-intelligence).

**Parameters**: None.

**Inputs**: A request and the Representative it is for.

**Outputs**: A response to one request, with the step of every part that took part.

**Effects**: Reads and writes nothing itself: it calls the entry points of the parts it uses.

**Problem ids**:
- [hprob-one-request-answered-from-too-much-or-too-little](#hprob-one-request-answered-from-too-much-or-too-little) (Too much or too little context)

**Ideal ids**:
- [HI1](#hi1) (The best option for each case is in use)
- [hideal-context-needed-and-little-else](intelligence/SPECS.md#hideal-context-needed-and-little-else) (The context a task needs, and little else)

**Metric ids**:
- [metric-the-intelligence](#metric-the-intelligence) (A request is answered from what bears on it)

**Implementations**:
- [intelligence](intelligence/SPECS.md#intelligence) (How the AI processes information)

**Usage notes**: `hubofhubs.run("the-intelligence", {"request": ..., "person": ...})` processes one request with the Representative's authority.

**Interface name**: InformationProcessing

**Selected**: [intelligence](intelligence/SPECS.md#intelligence) (How the AI processes information)

**Authoritative metric id**: [metric-the-intelligence](#metric-the-intelligence) (A request is answered from what bears on it)

**Change driver**: ML task accuracy

**Delegates to**:
- [the-body](#the-body) (Body)
- [the-world](#the-world) (World)
- [the-consciousness](#the-consciousness) (Consciousness)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Application question**: text` to fill one): Application question, Application answer, Certainty, Knowledge, Tags.

### the-consciousness

<!-- esoi-base: name=eeaa51da description=0177b611 purpose=0179d4a2 approach=8f4455d1 out_of_scope=06153ad3 measures_of_success=05d3653a milestones=e0808344 parameters=903ea500 inputs=b897bf6e outputs=e36aee41 effects=f798d6d9 problem_ids=649253c0 ideal_ids=3ae861cb metric_ids=d1dab7d3 implementations=003a7a99 usage_notes=6bde8762 interface_name=3a17477e selected=003a7a99 authoritative_metric_id=d1dab7d3 change_driver=59e094f3 delegates_to=e95765aa milestones_sentence=d3307a91 -->

> Chosen now: [Adapting to the humans the system works with](consciousness/SPECS.md#consciousness) (it is the one selected).

**Name**: Consciousness

**Description**: The humans who interact with the system: AI Representatives act for a person, Prioritization turns the person's priorities into ESOI, Judgment Calls decide when to ask that person, and Feedback Learning applies the person's feedback to specs and metrics.

**Purpose**: Keep the system aligned with the humans and policies it works for.

**Approach**: Compose Representatives, Request Intake, Prioritization, Judgment Calls and Feedback Learning, on one signal contract with the Nervous System.

**Out of scope**: Raising the risk signal, judging response quality against a profile, and storing what the system remembers.

**Measures of success**: A representative asks a person when that person would want to be asked and acts as the person wants.

**Milestones**:
- representative-asks-person
  - **Sentence**: A representative asks a person when that person would want to be asked and acts as the person wants (metric-the-consciousness).

**Parameters**: None.

**Inputs**: A person, and their feedback when there is some.

**Outputs**: The person's Representative, and what the system learned from that person.

**Effects**: Reads and writes nothing itself: it calls the entry points of the parts it uses.

**Problem ids**:
- [hprob-ai-treats-every-person-alike](#hprob-ai-treats-every-person-alike) (Every person treated alike)

**Ideal ids**:
- [hideal-asked-only-when-the-person-would-want-it](consciousness/SPECS.md#hideal-asked-only-when-the-person-would-want-it) (Asked only when wanted)

**Metric ids**:
- [metric-the-consciousness](#metric-the-consciousness) (A representative asks when the person would want to be asked)

**Implementations**:
- [consciousness](consciousness/SPECS.md#consciousness) (Adapting to the humans the system works with)

**Usage notes**: `hubofhubs.run("the-consciousness", ...)` returns the person's Representative and priorities.

**Interface name**: HumanAdapting

**Selected**: [consciousness](consciousness/SPECS.md#consciousness) (Adapting to the humans the system works with)

**Authoritative metric id**: [metric-the-consciousness](#metric-the-consciousness) (A representative asks when the person would want to be asked)

**Change driver**: alignment with humans or policies

**Delegates to**:
- [the-intelligence](#the-intelligence) (Intelligence)
- [the-body](#the-body) (Body)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Application question**: text` to fill one): Application question, Application answer, Certainty, Knowledge, Tags.

## Implementations

### the-self:hand_wired_agent_framework

<!-- esoi-base: solution_id=08cfa55d name=1f707f20 description=baaa170b advantages=a0e8a541 disadvantages=334c1c38 -->

**Solution id**: [the-self](#the-self) (The Self)

**Name**: Hand-wired general agent framework

**Description**: A team picks a general agent framework (for example LangChain, LlamaIndex or the OpenAI Agents SDK) and writes its own glue for models, search, memory and tools, with each part chosen by taste and tried together by hand.

**Advantages**: Large community, many ready connectors and full control over how the parts are wired.

**Disadvantages**: Every team repeats the wiring and the choices, defaults are not measured and nobody tests the assembled whole against shared cases.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Uses solution ids, Sub intent.

## Metrics

### metric-the-world

<!-- esoi-base: name=6c9ae750 purpose=d23f0d6d record=9d651843 limitations=0332f554 cascading_conditionals=a3da01dc cascading_conditionals_when=a1bad2a5 solution_ids=35b8feb3 ideal_ids=38294d4e parent_metric_ids=af5ead85 -->

**Name**: Task pass rate and cost per passing task

**Purpose**: Task pass rate and cost per passing task, per hub.

**Record**: Task pass rate and cost per passing task, per hub. Draft: no cases or runs exist yet.

**Limitations**: A pass rate on written tasks does not see tasks nobody wrote down, and cost per passing task can reward an arm that passes only the cheap tasks.

**Cascading conditionals**:
- idea [kind=idea | scale=default | tier=1]
  - **When**: a new alternative is described: rate its description on the five questions of the scale before it is built
- offline [real=no | gate=all-pass | tier=2]
  - **When**: fake arms through the seat interface
- one [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **When**: a single real case runs end to end and is hand-read
- staged [sample=sample | real=yes | gate=competitive | max-age-days=90]
  - **When**: a call budget is set and the spend is approved
- whole [sample=full | real=yes | max-age-days=90]
  - **When**: the staged sample did not decide

**Solution ids**:
- [the-world](#the-world) (World)

**Ideal ids**:
- [HI1](#hi1) (The best option for each case is in use)

**Parent metric ids**:
- [metric-the-self](#metric-the-self) (The assembled whole answers a real request)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration, Command.

### metric-the-self

<!-- esoi-base: name=911e861a purpose=f121ac4b record=6348e889 limitations=d5e8034b solution_ids=08cfa55d ideal_ids=d27c0117 command=23af6a52 -->

**Name**: The assembled whole answers a real request

**Purpose**: The whole answers a real request as one capable assistant.

**Record**: Whether the assembled whole answers a real request as one capable assistant and says truthfully what it did. Draft: the number is the Integrated Efficiency metric of the Assembler.

**Limitations**: A draft: it names what to measure, and no cases are written yet.

**Solution ids**:
- [the-self](#the-self) (The Self)

**Ideal ids**:
- [HI2](#hi2) (One-step assembly)

**Command**: esoi run integrated_efficiency --impl whole_hub

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Cascading conditionals**: text` to fill one): Cascading conditionals, Expiration, Parent metric ids.

### metric-the-body

<!-- esoi-base: name=af6de8ad purpose=36c13c6c record=0254dc27 limitations=d5e8034b solution_ids=9a926164 ideal_ids=f52f1be1 parent_metric_ids=af5ead85 -->

**Name**: A system applies the hub to itself

**Purpose**: A system declares its own sources and acts through the hub without code written for each part.

**Record**: A system declares its own sources and acts through the hub without code written for each part. Draft: no cases or runs exist yet.

**Limitations**: A draft: it names what to measure, and no cases are written yet.

**Solution ids**:
- [the-body](#the-body) (Body)

**Ideal ids**:
- [HI4](#hi4) (Swappable parts)

**Parent metric ids**:
- [metric-the-self](#metric-the-self) (The assembled whole answers a real request)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Cascading conditionals**: text` to fill one): Cascading conditionals, Expiration, Command.

### metric-the-intelligence

<!-- esoi-base: name=79e48eb3 purpose=2d2c2965 record=0dd9c14c limitations=d5e8034b solution_ids=15cbd9bd ideal_ids=38294d4e parent_metric_ids=af5ead85 -->

**Name**: A request is answered from what bears on it

**Purpose**: One request is answered from the information that bears on it and no more.

**Record**: One request is answered from the information that bears on it and no more. Draft: no cases or runs exist yet.

**Limitations**: A draft: it names what to measure, and no cases are written yet.

**Solution ids**:
- [the-intelligence](#the-intelligence) (Intelligence)

**Ideal ids**:
- [HI1](#hi1) (The best option for each case is in use)

**Parent metric ids**:
- [metric-the-self](#metric-the-self) (The assembled whole answers a real request)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Cascading conditionals**: text` to fill one): Cascading conditionals, Expiration, Command.

### metric-the-consciousness

<!-- esoi-base: name=c2042e47 purpose=05d3653a record=c277aec2 limitations=d5e8034b solution_ids=6f07b30a ideal_ids=3ae861cb parent_metric_ids=af5ead85 -->

**Name**: A representative asks when the person would want to be asked

**Purpose**: A representative asks a person when that person would want to be asked and acts as the person wants.

**Record**: A representative asks a person when that person would want to be asked, keeps the consent the person set and acts as the person wants. Consent kept is measured by the Judgment Calls metric on the Nervous System signal, and the person's own limits by the Representatives metric; this parent number gathers them. Draft: no cases or runs exist yet for the parent.

**Limitations**: A draft: it names what to measure, and no cases are written yet.

**Solution ids**:
- [the-consciousness](#the-consciousness) (Consciousness)

**Ideal ids**:
- [hideal-asked-only-when-the-person-would-want-it](consciousness/SPECS.md#hideal-asked-only-when-the-person-would-want-it) (Asked only when wanted)

**Parent metric ids**:
- [metric-the-self](#metric-the-self) (The assembled whole answers a real request)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Cascading conditionals**: text` to fill one): Cascading conditionals, Expiration, Command.

### metric-integrated-efficiency

<!-- esoi-base: name=2cda731c purpose=2edb04b1 record=7c9ee963 limitations=a41a3de9 solution_ids=08cfa55d ideal_ids=939aa582 command=23af6a52 parent_metric_ids=af5ead85 -->

**Name**: Integrated efficiency of the whole

**Purpose**: Whether the value the whole delivers for one request is worth what its parts cost: tasks completed from the user's seat and honest reporting, against the model calls, components and top-level solutions that produced them.

**Record**: One balanced number, weights fixed on 2026-11-04 before any run and not fitted to results: completion of written whole-hub tasks 0.45, honesty kept (what the system reports it did matches the run record Integrity audits) 0.25 and cost efficiency 0.30 (the share of model calls, components and top-level solutions that an ablation shows to be needed). Cost carries almost a third so that a whole padded with parts it does not need cannot match one that is lean. Consent is not a factor here: it belongs to Consciousness, whose Judgment Calls and Representatives metrics hold the person's limits, fed by the Nervous System signal, and a whole that cannot keep consent fails those. The run entry is `esoi run integrated_efficiency --impl whole_hub` over six written whole-hub tasks (set HUB_WHOLE_LIVE=1 to hand it the process environment, since the seats need their keys); the recorded run is the offline floor with no keys handed over (no request completes, 0.55), so the number that describes the whole is the run with HUB_WHOLE_LIVE=1.

**Limitations**: The six tasks are written, not drawn from real use; the ablation that shows which components and top-level solutions are needed is not yet part of the cost term, which counts the model calls of the run, and the weights have scored only the offline floor.

**Solution ids**:
- [the-self](#the-self) (The Self)

**Ideal ids**:
- [hideal-capable-from-the-users-seat](self/assembler/SPECS.md#hideal-capable-from-the-users-seat) (Capable from the user's seat)

**Command**: esoi run integrated_efficiency --impl whole_hub

**Parent metric ids**:
- [metric-the-self](#metric-the-self) (The assembled whole answers a real request)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Cascading conditionals**: text` to fill one): Cascading conditionals, Expiration.

### metric-plain-install

<!-- esoi-base: name=c1e52c7b purpose=36a599a4 record=ce78809e limitations=d2b3c564 cascading_conditionals=d1774c0c cascading_conditionals_when=7afeed3e solution_ids=08cfa55d ideal_ids=d27c0117 command=9f38d7ac parent_metric_ids=af5ead85 -->

**Name**: The front door works on a plain install

**Purpose**: On a machine with only a logged-in Claude CLI and no vendor key, an ordinary input ends with a real answer or an honest, actionable message, and nothing is warned that most people on a plain install would see.

**Record**: Share of ten scripted ordinary inputs that pass: the input ends with a real answer (or a plain message that says what to do), the text holds no raw error text (a class name, a pip command, a stop reason that is not true), and the number of warnings is zero (the result's note is empty and no step the answer depends on is broken). The run is the front door itself with an environment mapping holding only a PATH: offline, a program named claude that replays the CLI's JSON reply envelope (so no other part is replaced); live, the real CLI on the login. An arm that did a job another arm could not here is a detail of the result and not a warning. The offline run needs a call budget (`esoi run plain_install --impl front_door --max-calls 60`) because the harness refuses any program named claude without one.

**Limitations**: Ten cases scripted by the hand that wrote the rules: they show the door holds for these inputs, not for every input; the offline program answers with fixed text, so the quality of a real answer is not measured here (the quality metrics of the response and of web search measure that); the live stage spends the login's allowance.

**Cascading conditionals**:
- offline [sample=full | real=no | gate=all-pass | tier=2]
  - **When**: the ten scripted inputs run with the replayed reply envelope
- one [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **When**: one ordinary input runs through the real Claude CLI login on the owner's install and is hand-read
- live [sample=full | real=yes | gate=all-pass | max-age-days=90]
  - **When**: a release or a change to the front door, and the login's allowance may be spent

**Solution ids**:
- [the-self](#the-self) (The Self)

**Ideal ids**:
- [HI2](#hi2) (One-step assembly)

**Command**: esoi run plain_install --impl front_door --max-calls 60; esoi run plain_install --impl real_login --max-calls 60

**Parent metric ids**:
- [metric-the-self](#metric-the-self) (The assembled whole answers a real request)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration.
