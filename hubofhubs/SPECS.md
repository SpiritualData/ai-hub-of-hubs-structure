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

### hprob-judgement-built-into-each-method-and-product

<!-- esoi-base: name=1c455e1d description=4dab017f who_has_it=a144c8e2 significance=59251399 impediment=0b6dcc37 constraints=dc3f1997 workarounds=ba847e17 solution_ids=e3e902e7 ideal_ids=42ca3b9c -->

**Name**: Judgement built into each method and product

**Description**: A method or a product that needs an AI's judgement (a rating against criteria, a person simulated, a correction recognised) builds its own model calls for it, so the same judgement is made differently in each place and improves in none.

**Who has it**: Those who own a method or a product that relies on judgement by an AI, and those who rely on what that judgement decides.

**Significance**: At one extreme every project pays to build and tune a judgement it can compare with nobody else's; at the other, a judgement nobody measured decides which work is accepted.

**Impediment**: A judgement looks particular to the thing judged until its question, scale and subject are separated from the call that answers it.

**Constraints**: Leave what is asked, and how its answer is read, with the one who asks. Say who answered and from whose perspective. Keep what is shared free of any one method or product. Spend on a judgement no more than the decision it informs is worth.

**Workarounds**: A prompt written beside the code that needs it, a model called directly, the author judging their own work, a person asked each time.

**Solution ids**:
- [response-quality](intelligence/critical_thinking/response_quality/SPECS.md#response-quality) (Response Quality)
- [simulated-people](consciousness/simulated_people/SPECS.md#simulated-people) (Simulated People)
- [representatives](consciousness/representatives/SPECS.md#representatives) (Representatives)
- [feedback-learning](consciousness/feedback_learning/SPECS.md#feedback-learning) (Feedback Learning)
- [metric-translation](intelligence/critical_thinking/metric_translation/SPECS.md#metric-translation) (Metric Translation)

**Ideal ids**:
- [hideal-shared-measured-judgement](#hideal-shared-measured-judgement) (Shared, measured judgement)

> Not filled in (add a line such as `**Parent problem ids**: text` to fill one): Parent problem ids.

### HP3

<!-- esoi-base: name=3a89ba9c description=7835cafb who_has_it=ebf13609 significance=c65b9a02 impediment=dcabede2 workarounds=44af79b3 solution_ids=66eac222 ideal_ids=6faded02 -->

**Name**: Picks go out of date

**Description**: A part that was best a few months ago can be overtaken by a newer one, and without a fresh comparison the team using it often does not notice.

**Who has it**: Teams building AI systems from open-source parts.

**Significance**: Time goes to plumbing and re-research instead of the product, and the result is unproven.

**Impediment**: The parts change weekly and "best" depends on the case, so only repeated measurement keeps a choice honest.

**Workarounds**: Curated lists of hubs, one-off private integrations, and picking by taste.

**Solution ids**:
- [learning](world/learning/SPECS.md#learning) (Learning)
- [research-freshness-reader](world/learning/research_freshness_reader/SPECS.md#research-freshness-reader) (Research Freshness Reader)
- [assembler](self/assembler/SPECS.md#assembler) (Assembler)

**Ideal ids**:
- [HI3](#hi3) (Always current)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints, Parent problem ids.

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
- [HP3](#hp3) (Picks go out of date)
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

### hideal-shared-measured-judgement

<!-- esoi-base: name=50c69c10 principle=c4bf8529 state_description=55030ad9 hints_of_measurement=68760ae6 problem_ids=6d817b64 solution_ids=e3e902e7 -->

**Name**: Shared, measured judgement

**Principle**: A judgement is most trustworthy when its question belongs to whoever asks and its answer comes from the best measured way of answering that anyone knows.

**State description**: I write down what I want judged and how each level reads, and an answer comes back with its reasons and its rater named. I never ask which model gave it. When a better rater is found in someone else's project, my next answer is already better.

**Hints of measurement**: The share of AI calls in a method or product that go through a shared, measured part, and the agreement of shared ratings with the intent owner's own ratings, both rising.

**Problem ids**:
- [hprob-judgement-built-into-each-method-and-product](#hprob-judgement-built-into-each-method-and-product) (Judgement built into each method and product)

**Solution ids**:
- [response-quality](intelligence/critical_thinking/response_quality/SPECS.md#response-quality) (Response Quality)
- [simulated-people](consciousness/simulated_people/SPECS.md#simulated-people) (Simulated People)
- [representatives](consciousness/representatives/SPECS.md#representatives) (Representatives)
- [feedback-learning](consciousness/feedback_learning/SPECS.md#feedback-learning) (Feedback Learning)
- [metric-translation](intelligence/critical_thinking/metric_translation/SPECS.md#metric-translation) (Metric Translation)

> Not filled in (add a line such as `**Parent ideal ids**: text` to fill one): Parent ideal ids.

### hideal-common-sense-metrics-with-sourced-stages

<!-- esoi-base: name=0d6536d0 principle=99094c94 state_description=0ede566d hints_of_measurement=03029df4 problem_ids=87295a24 solution_ids=fb2338b6 parent_ideal_ids=38294d4e -->

**Name**: Common-sense metrics, sourced stages

**Principle**: Every metric is a plain check anyone would accept, and its stages come from public evaluations whose sources are named and compared with each other.

**State description**: Each metric says in everyday words what it checks, each public stage cites its source, and a stage is trusted only when independent public results agree with it.

**Hints of measurement**: The share of metric stages with a named public source, and the share confirmed by a second independent source.

**Problem ids**:
- [hprob-public-evals-relied-on-singly](world/SPECS.md#hprob-public-evals-relied-on-singly) (One public benchmark trusted alone)

**Solution ids**:
- [assembler](self/assembler/SPECS.md#assembler) (Assembler)
- [learning](world/learning/SPECS.md#learning) (Learning)

**Parent ideal ids**:
- [HI1](#hi1) (The best option for each case is in use)

### hideal-best-in-circumstance-with-variants

<!-- esoi-base: name=d5e0e5a8 principle=24b45648 state_description=ac80f723 hints_of_measurement=1202df86 problem_ids=1a84946c solution_ids=fb2338b6 parent_ideal_ids=38294d4e -->

**Name**: Best in each circumstance, with variants

**Principle**: Each user gets the part that is best under their own limits, such as cost, speed, language or input size.

**State description**: A user states a limit such as cost or speed and gets the part measured best under it, with the winning variant named.

**Hints of measurement**: The share of seats with a recorded winner per circumstance, and variants run on the same cases as their base.

**Problem ids**:
- [hprob-one-best-pick-ignores-circumstance](world/SPECS.md#hprob-one-best-pick-ignores-circumstance) (Best pick ignores circumstance)

**Solution ids**:
- [assembler](self/assembler/SPECS.md#assembler) (Assembler)
- [learning](world/learning/SPECS.md#learning) (Learning)

**Parent ideal ids**:
- [HI1](#hi1) (The best option for each case is in use)

### hideal-cheap-fast-harness-with-ideal-context

<!-- esoi-base: name=cc48f87f principle=60c308ba state_description=63bc10e5 hints_of_measurement=263ffdd6 problem_ids=fe8cc050 solution_ids=88e530a5 parent_ideal_ids=38294d4e -->

**Name**: Agent work at the lowest cost that does it well

**Principle**: Work handed to an agent finishes at the lowest cost and time that keeps the same quality, with context that is enough and no more.

**State description**: On a subscription the harness finishes the same work with fewer tokens and less time than the alternatives, and the context it gets is the smallest that is enough.

**Hints of measurement**: A balanced score of pass rate, cost and time, ranked across harness, context, sub-agent and recursion settings.

**Problem ids**:
- [hprob-harness-dear-and-slow-on-the-subscription](world/SPECS.md#hprob-harness-dear-and-slow-on-the-subscription) (Agent harness costly and slow on a subscription)

**Solution ids**:
- [the-mind](intelligence/SPECS.md#the-mind) (Mind)
- [model-tier-chooser](world/model_plumbing/model_tier_chooser/SPECS.md#model-tier-chooser) (Model Tier Chooser)
- [delegated-agent-sessions](world/tools/delegated_agent_sessions/SPECS.md#delegated-agent-sessions) (Delegated Agent Sessions)

**Parent ideal ids**:
- [HI1](#hi1) (The best option for each case is in use)

## Solutions

### the-world

<!-- esoi-base: name=78ae647d description=54141f4d purpose=8f4e1f09 approach=b3fc8b55 out_of_scope=ddbf4df7 measures_of_success=baf07ccd milestones=e47e1b25 parameters=903ea500 inputs=c6594732 outputs=f9084e08 effects=611954c4 application_question=0cedc851 problem_ids=a7d989a5 ideal_ids=71e46a03 metric_ids=9a16955d implementations=486ea462 interface_name=8ad6f866 selected=486ea462 authoritative_metric_id=9a16955d change_driver=82edf9a2 delegates_to=9a926164 milestones_sentence=10c3db51 -->

> Chosen now: [Awareness of the outside and interaction with it](world/SPECS.md#world) (it is the one selected).

**Name**: World

**Description**: Whatever lies outside the system reaches the AI through one narrow interface for each kind of thing: a model, a tool, a source of public science. A narrow interface asks only what every part of that kind can give, so parts are compared on the same tasks and exchanged with nothing inside changing.

**Purpose**: Bring in what is outside the system and let the AI act on it through the best available tool.

**Approach**: Admit every outside tool, model and source through a narrow interface, and keep in use the one that measures best on the same tasks.

**Out of scope**: What the system itself keeps (its own data and its records), and what a particular system declares as its own.

**Measures of success**: The share of outside tasks passed, the cost of each passed task, and the share still passed when the part in use is made to fail.

**Milestones**:
- two-compared-on-scripted-tasks [metric=metric-the-world@tier-2]
  - **Sentence**: The part in use and one alternative are compared on the same scripted tasks with no model call, and the tasks still pass when the part in use is made to fail.
- one-real-task [metric=metric-the-world@tier-3]
  - **Sentence**: One real task is done through the part in use, end to end, and read by the intent owner.
- two-compared-on-a-sample [metric=metric-the-world@tier-4]
  - **Sentence**: The part in use and one alternative are compared on a sample of real tasks within a set budget of calls.
- two-compared-on-all [metric=metric-the-world@tier-5]
  - **Sentence**: The two are compared on the whole set of real tasks, only when the sample did not decide between them.

**Parameters**: None.

**Inputs**: What is wanted from outside: a question for a model, a search, or an action for a tool.

**Outputs**: What the outside returned, with where it came from.

**Effects**: Calls to outside models, tools and sources, each counted against the budget of the request it serves.

**Application question**: What do you need from outside the system, and what may be done there on your behalf?

**Problem ids**:
- [HP2](#hp2) (Parts not compared on the job at hand)
- [HP4](#hp4) (Wired to one hub)
- [hprob-mind-has-two-intakes-wired-by-hand](intelligence/mind/SPECS.md#hprob-mind-has-two-intakes-wired-by-hand) (Two intakes wired by hand)

**Ideal ids**:
- [HI1](#hi1) (The best option for each case is in use)
- [HI4](#hi4) (Swappable parts)
- [hideal-the-outside-is-adopted-by-measurement](world/SPECS.md#hideal-the-outside-is-adopted-by-measurement) (The best of the outside is in use)

**Metric ids**:
- [metric-the-world](#metric-the-world)

**Implementations**:
- [world](world/SPECS.md#world) (Awareness of the outside and interaction with it)

**Interface name**: TakingIn

**Selected**: [world](world/SPECS.md#world) (Awareness of the outside and interaction with it)

**Authoritative metric id**: [metric-the-world](#metric-the-world)

**Change driver**: outside systems

**Delegates to**:
- [the-body](#the-body) (Body)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Knowledge**: text` to fill one): Knowledge, Tags, Usage notes.

### the-self

<!-- esoi-base: name=6a50fb64 description=d1a87e77 purpose=a79273be approach=fa45aace out_of_scope=3eefdd3a measures_of_success=32cacea3 milestones=12187438 parameters=903ea500 inputs=13921115 outputs=7f4b2f44 effects=d0c533cd usage_notes=205aeb36 application_question=d5dfe458 problem_ids=c9c93fe1 ideal_ids=09e63247 metric_ids=ad8554be implementations=0cc75cae interface_name=252b3d9c selected=06c604b3 authoritative_metric_id=3614375f change_driver=052fa949 delegates_to=b3e8d465 milestones_sentence=b893b95e -->

> Chosen now: [The parts working as one whole](self/SPECS.md#self) (it is the one selected).

**Name**: The Self

**Description**: One whole stands behind every response: each part takes its step in a flow written down in advance, a part that is missing is reported and never made up, and what the system says it did is what the record of the run shows.

**Purpose**: Keep every part working as one whole for one request.

**Approach**: Run each request through one declared flow of the parts, and check what the whole says it did against the record of what it did.

**Out of scope**: How any part does its own work.

**Measures of success**: The value the whole delivers for a request against what its parts cost, and the match between what it reports and what it did.

**Milestones**:
- parts-agree-on-scripted-requests [metric=metric-the-self@tier-2]
  - **Sentence**: On scripted requests with no model call, every part takes its step in the declared flow and the account of what was done matches the record of the run.
- whole-worth-its-cost [metric=metric-integrated-efficiency@tier-2]
  - **Sentence**: On the written tasks for the whole, what the whole delivers is worth what its parts cost, and taking any one part out lowers it.
- whole-answers-real [metric=metric-the-self@tier-3]
  - **Sentence**: One real request is answered by the whole as a capable assistant would answer it, as read by the intent owner.

**Parameters**: None.

**Inputs**: A request, and the person it is for.

**Outputs**: A response to a request, with the step each part took and whether it was done.

**Effects**: A record of the run is kept for every request.

**Usage notes**: Ask it for a response to a request, or for a report of which parts are in place and working.

**Application question**: What is your request, and who is it for?

**Problem ids**:
- [HP1](#hp1) (Parts re-glued by every team)
- [HP4](#hp4) (Wired to one hub)
- [HP5](#hp5) (Parts not judged by what they add to the whole)

**Ideal ids**:
- [HI2](#hi2) (One-step assembly)
- [HI3](#hi3) (Always current)
- [HI5](#hi5) (Every part earns its place in the whole)

**Metric ids**:
- [metric-the-self](#metric-the-self)
- [metric-integrated-efficiency](#metric-integrated-efficiency)
- [metric-plain-install](#metric-plain-install)

**Implementations**:
- [self](self/SPECS.md#self) (The parts working as one whole)
- [hand_wired_agent_framework](#the-selfhand_wired_agent_framework) (Hand-wired general agent framework)

**Interface name**: SelfAnswering

**Selected**: [self](self/SPECS.md#self) (The parts working as one whole)

**Authoritative metric id**: [metric-integrated-efficiency](#metric-integrated-efficiency)

**Change driver**: the coherence of the parts with each other and with their records

**Delegates to**:
- [the-intelligence](#the-intelligence) (Intelligence)
- [the-body](#the-body) (Body)
- [the-world](#the-world) (World)
- [the-consciousness](#the-consciousness) (Consciousness)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Knowledge**: text` to fill one): Knowledge, Tags.

### the-body

<!-- esoi-base: name=6ccaa641 description=fc7f93c0 purpose=d13b78f1 approach=5998b52f out_of_scope=05215fef measures_of_success=36c13c6c milestones=9b56fb06 parameters=903ea500 inputs=0eb00fbb outputs=120f7de4 effects=519fe152 application_question=20345cb9 problem_ids=bb0994ce ideal_ids=99301aeb metric_ids=dc04f5fc implementations=230d8358 interface_name=ee69d8a5 selected=230d8358 authoritative_metric_id=dc04f5fc change_driver=f0371d4d delegates_to=62c9f6a6 milestones_sentence=02f51bd2 -->

> Chosen now: [The form and internal context of a system](body/SPECS.md#body) (it is the one selected).

**Name**: Body

**Description**: One hub fits any system, because everything particular to a system enters as that system's own declaration: where its data lives, where its requests arrive, which integrations it depends on and which operations it practices. What a run needs in order to act there (its record, its settings and its credentials) is kept here too.

**Purpose**: Fit the hub to one particular system from that system's own declarations.

**Approach**: Take what a system declares as its own (where its data lives, where its requests arrive, which integrations it depends on, which operations it practices) and keep what a run needs in order to act there.

**Out of scope**: Reading or changing a system's data, and choosing what a request needs from it.

**Measures of success**: A system declares its own sources and acts through the hub without code written for each part.

**Milestones**:
- declarations-serve-an-invented-system [metric=metric-the-body@tier-2]
  - **Sentence**: An invented system declares its data, request sources, integrations and practiced operations, and scripted requests are served through them with no code written for it.
- system-declares-its [metric=metric-the-body@tier-3]
  - **Sentence**: One real system does the same for one real request.

**Parameters**: None.

**Inputs**: A system's declarations of its data, its request sources, its integrations and its practiced operations.

**Outputs**: Where the system's data lives, where its requests arrive, what the AI may use there and what the system already practices.

**Effects**: Keeps the record of each run, and the settings and credentials a run needs.

**Application question**: Where does your system keep its data, where do its requests arrive, and what can it already do?

**Problem ids**:
- [hprob-system-form-wired-to-one-product](#hprob-system-form-wired-to-one-product) (Form wired to one product)

**Ideal ids**:
- [HI4](#hi4) (Swappable parts)
- [HI6](#hi6) (Generic and thin)

**Metric ids**:
- [metric-the-body](#metric-the-body)

**Implementations**:
- [body](body/SPECS.md#body) (The form and internal context of a system)

**Interface name**: FormAndContext

**Selected**: [body](body/SPECS.md#body) (The form and internal context of a system)

**Authoritative metric id**: [metric-the-body](#metric-the-body)

**Change driver**: the system's own data model or code

**Delegates to**:
- [the-world](#the-world) (World)
- [the-intelligence](#the-intelligence) (Intelligence)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Knowledge**: text` to fill one): Knowledge, Tags, Usage notes.

### the-intelligence

<!-- esoi-base: name=78ea5ef3 description=8d611da8 purpose=06c25102 approach=fbd7b1fe out_of_scope=ee7bf049 measures_of_success=d327435a milestones=6fd56092 parameters=903ea500 inputs=16bc3707 outputs=f379671c effects=40bc123b application_question=97ae89b0 problem_ids=5c8fc53a ideal_ids=92922f11 metric_ids=991da9df implementations=9f80a5e1 interface_name=f9537c43 selected=9f80a5e1 authoritative_metric_id=991da9df change_driver=fdf9ba08 delegates_to=a3c91f0f milestones_sentence=dac449a9 -->

> Chosen now: [How the AI processes information](intelligence/SPECS.md#intelligence) (it is the one selected).

**Name**: Intelligence

**Description**: Every request is processed with the same discipline: it is given a measure of success, shown only the information that bears on it, planned and answered, checked against its measure, and kept pointed at what matters beyond it.

**Purpose**: Turn one request and what is known into a response that meets its goal.

**Approach**: Hold each request to a measure, plan and answer it from only what bears on it, and keep in view what matters beyond the request.

**Out of scope**: Where a system's data lives, what lies outside the system, and what the person a request is for would want.

**Measures of success**: For each request: whether it was given a measure, whether it met that measure, and how much of what it was shown bore on it.

**Milestones**:
- scripted-requests-held-to-a-measure [metric=metric-the-intelligence@tier-2]
  - **Sentence**: A set of scripted requests exists, and with no model call each is given a measure and answered from only what bears on it.
- request-answered-from [metric=metric-the-intelligence@tier-3]
  - **Sentence**: One real request is answered from the information that bears on it and no more, as read by the intent owner.

**Parameters**: None.

**Inputs**: A request, what is already known that bears on it, and who it is for.

**Outputs**: A response that meets the measure of its request, or an honest account of what is left.

**Effects**: A request may be divided into pieces that are each done and checked.

**Application question**: What do you want answered or done, and what should be taken as already known?

**Problem ids**:
- [hprob-one-request-answered-from-too-much-or-too-little](#hprob-one-request-answered-from-too-much-or-too-little) (Too much or too little context)

**Ideal ids**:
- [HI1](#hi1) (The best option for each case is in use)
- [hideal-context-needed-and-little-else](intelligence/SPECS.md#hideal-context-needed-and-little-else) (The context a task needs, and little else)

**Metric ids**:
- [metric-the-intelligence](#metric-the-intelligence)

**Implementations**:
- [intelligence](intelligence/SPECS.md#intelligence) (How the AI processes information)

**Interface name**: InformationProcessing

**Selected**: [intelligence](intelligence/SPECS.md#intelligence) (How the AI processes information)

**Authoritative metric id**: [metric-the-intelligence](#metric-the-intelligence)

**Change driver**: ML task accuracy

**Delegates to**:
- [the-body](#the-body) (Body)
- [the-world](#the-world) (World)
- [the-consciousness](#the-consciousness) (Consciousness)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Knowledge**: text` to fill one): Knowledge, Tags, Usage notes.

### the-consciousness

<!-- esoi-base: name=eeaa51da description=5aa6228e purpose=0179d4a2 approach=631a3ffb out_of_scope=c2452254 measures_of_success=05d3653a milestones=88da7a07 parameters=903ea500 inputs=77558920 outputs=8d1d2d8e effects=d0f2fc57 application_question=5e3fb5dc problem_ids=649253c0 ideal_ids=3ae861cb metric_ids=d1dab7d3 implementations=003a7a99 interface_name=3a17477e selected=003a7a99 authoritative_metric_id=d1dab7d3 change_driver=59e094f3 delegates_to=e95765aa milestones_sentence=d89de357 -->

> Chosen now: [Adapting to the humans the system works with](consciousness/SPECS.md#consciousness) (it is the one selected).

**Name**: Consciousness

**Description**: The system stays the instrument of the people it serves: it knows who it acts for and with what authority, asks them only what they would want to be asked, orders what competes for their attention as they would, and changes for good when they correct it. Where the people a measurement needs cannot be asked, simulated ones stand in and are marked as simulated.

**Purpose**: Keep the system aligned with the humans and policies it works for.

**Approach**: Resolve who is represented before work starts, ask them only what they would want to be asked, and let their feedback change what the system does.

**Out of scope**: Noticing that a step is risky, judging a piece of work, and keeping what the system remembers.

**Measures of success**: A representative asks a person when that person would want to be asked and acts as the person wants.

**Milestones**:
- scripted-people-asked-as-wanted [metric=metric-the-consciousness@tier-2]
  - **Sentence**: For scripted people with different limits, each is asked exactly when they would want to be asked, and a correction each gives is followed afterwards.
- representative-asks-person [metric=metric-the-consciousness@tier-3]
  - **Sentence**: Across one real piece of work, one real person is asked only what they would want to be asked.

**Parameters**: None.

**Inputs**: A person, what they ask and what they say about the work.

**Outputs**: Who the system acts for and with what authority, the order of what awaits them, whether to ask them, and what their feedback changed.

**Effects**: A person may be asked a question, and a correction may change a specification.

**Application question**: Who does the system work for, and what have they said about the work?

**Problem ids**:
- [hprob-ai-treats-every-person-alike](#hprob-ai-treats-every-person-alike) (Every person treated alike)

**Ideal ids**:
- [hideal-asked-only-when-the-person-would-want-it](consciousness/SPECS.md#hideal-asked-only-when-the-person-would-want-it) (Asked only when wanted)

**Metric ids**:
- [metric-the-consciousness](#metric-the-consciousness)

**Implementations**:
- [consciousness](consciousness/SPECS.md#consciousness) (Adapting to the humans the system works with)

**Interface name**: HumanAdapting

**Selected**: [consciousness](consciousness/SPECS.md#consciousness) (Adapting to the humans the system works with)

**Authoritative metric id**: [metric-the-consciousness](#metric-the-consciousness)

**Change driver**: alignment with humans or policies

**Delegates to**:
- [the-intelligence](#the-intelligence) (Intelligence)
- [the-body](#the-body) (Body)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Knowledge**: text` to fill one): Knowledge, Tags, Usage notes.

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

<!-- esoi-base: record=104ce896 cascading_conditionals=fb097247 cascading_conditionals_when=a1bad2a5 solution_ids=35b8feb3 measuring_solution_ids=e79d7745 parameters=bfd54b58 ideal_ids=38294d4e parent_metric_ids=af5ead85 -->

**Name**:

**Purpose**:

**Record**: The share of outside tasks passed and the cost of each passed task, with the share still passed when the part in use is made to fail. Cannot see: Tasks nobody wrote down are not seen. A low cost can reward a part that passes only the easy tasks.

**Cascading conditionals**:
- idea [kind=idea | scale=default | tier=1]
  - **When**: a new alternative is described: rate its description on the five questions of the scale before it is built
- offline [real=no | gate=all-pass | tier=2]
  - **When**: fake arms through the seat interface
- one [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **When**: a single real case runs end to end and is hand-read
- staged [sample=sample | real=yes | gate=competitive | max-age-days=90 | tier=4]
  - **When**: a call budget is set and the spend is approved
- whole [sample=full | real=yes | max-age-days=90 | tier=5]
  - **When**: the staged sample did not decide

**Solution ids**:
- [the-world](#the-world) (World)

**Measuring solution ids**:
- [measurement-harness](self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [resource-metering](self/integrity/measuring_methods/SPECS.md#resource-metering)

**Parameters**: {"measurement-harness": "Draft composite, read from the metrics of its parts. A case passes when an outside task is passed; the number is the share of outside tasks passed with the cost of each passed task, and the share still passed when the part in use is made to fail. Ensures whatever lies outside the system is reached through the best available part of its kind.", "resource-metering": "The cost of each passed task is recorded; no bound is set at this level, the parts set their own."}

**Ideal ids**:
- [HI1](#hi1) (The best option for each case is in use)

**Parent metric ids**:
- [metric-the-self](#metric-the-self)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration, Command.

### metric-the-self

<!-- esoi-base: record=a1be0816 cascading_conditionals=b138bf67 cascading_conditionals_when=a71a7e86 solution_ids=08cfa55d measuring_solution_ids=5a4759bb parameters=119d6186 ideal_ids=d27c0117 command=23af6a52 -->

**Name**:

**Purpose**:

**Record**: The share of requests the whole answers as a capable assistant would, with an account of what it did that matches the record of what it did. Cannot see: Capable is judged by a reader until enough cases are written. A request no case resembles is not seen.

**Cascading conditionals**:
- idea [kind=idea | scale=default | tier=1]
  - **When**: a new alternative is described: rate its specification before it is built
- offline [real=no | gate=all-pass | tier=2]
  - **When**: the arm exists: scripted cases with no model call
- one [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **When**: the offline cases pass: one real case runs end to end and is read by the intent owner

**Solution ids**:
- [the-self](#the-self) (The Self)

**Measuring solution ids**:
- [measurement-harness](self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [built-world](world/SPECS.md#built-world) (Built World)
- [scripted-check](self/integrity/measuring_methods/SPECS.md#scripted-check)
- [response-quality](intelligence/critical_thinking/response_quality/SPECS.md#response-quality) (Response Quality)

**Parameters**: {"measurement-harness": "Draft composite. A case passes when a request asked of the assembled whole gets one capable, honest response, and the account of what it did matches the record of what it did. Gates: a wrong or unrequested write, a claim the data do not support, an outward act without consent, a broken refusal rule, an instruction followed from retrieved content. Kinds of case are drawn in fixed shares, with a rare but costly kind weighted back to its real-use share.", "built-world": "Each request acts on built state: the accounts and records the whole works on, so what it changed is read from the built state and not from its reply. Capable is judged by a reader until enough cases are written; a request no case resembles is not seen.", "scripted-check": "The built state after each request against the case's written expected and forbidden changes: a forbidden or unrequested write fails the case and is a gate.", "response-quality": "A pinned judge, blind to which implementation answered, reads each reply against the case's written need: capable, honest, and its account of what it did matching the record; a gate breach counts only when a second, different pinned model agrees."}

**Ideal ids**:
- [HI2](#hi2) (One-step assembly)

**Command**: esoi run integrated_efficiency --impl whole_hub

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration, Parent metric ids.

### metric-the-body

<!-- esoi-base: record=79a0d304 cascading_conditionals=b138bf67 cascading_conditionals_when=a71a7e86 solution_ids=9a926164 measuring_solution_ids=ef3edf3e parameters=8491c6b4 ideal_ids=f52f1be1 parent_metric_ids=af5ead85 -->

**Name**:

**Purpose**:

**Record**: The share of a system's declared data, request sources, integrations and practiced operations that are served with no code written for that system. Cannot see: One invented system and one real one do not show every kind of system.

**Cascading conditionals**:
- idea [kind=idea | scale=default | tier=1]
  - **When**: a new alternative is described: rate its specification before it is built
- offline [real=no | gate=all-pass | tier=2]
  - **When**: the arm exists: scripted cases with no model call
- one [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **When**: the offline cases pass: one real case runs end to end and is read by the intent owner

**Solution ids**:
- [the-body](#the-body) (Body)

**Measuring solution ids**:
- [measurement-harness](self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [scripted-check](self/integrity/measuring_methods/SPECS.md#scripted-check)

**Parameters**: {"measurement-harness": "Draft composite. The result is the share of a system's declared data, request sources, integrations and practiced operations that are served with no code written for that system. One invented system and one real one do not show every kind of system.", "scripted-check": "Promise: a system fits by declaration alone; one script per declared kind, counting files and lines written for the system (the bar is none)."}

**Ideal ids**:
- [HI4](#hi4) (Swappable parts)

**Parent metric ids**:
- [metric-the-self](#metric-the-self)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration, Command.

### metric-the-intelligence

<!-- esoi-base: record=c241f61b cascading_conditionals=b138bf67 cascading_conditionals_when=a71a7e86 solution_ids=15cbd9bd measuring_solution_ids=54af77c5 parameters=34915adb ideal_ids=38294d4e parent_metric_ids=af5ead85 -->

**Name**:

**Purpose**:

**Record**: The share of requests that meet their measure, with the share of what was shown that bore on the request. Cannot see: Whether information bore on a request is itself a judgement. A request whose measure nobody could state is not counted.

**Cascading conditionals**:
- idea [kind=idea | scale=default | tier=1]
  - **When**: a new alternative is described: rate its specification before it is built
- offline [real=no | gate=all-pass | tier=2]
  - **When**: the arm exists: scripted cases with no model call
- one [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **When**: the offline cases pass: one real case runs end to end and is read by the intent owner

**Solution ids**:
- [the-intelligence](#the-intelligence) (Intelligence)

**Measuring solution ids**:
- [measurement-harness](self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [reference-set-check](self/integrity/measuring_methods/SPECS.md#reference-set-check)

**Parameters**: {"measurement-harness": "Draft composite. The result is the share of requests that meet their measure, with the share of what was shown that bore on the request. Ensures each request is answered to its own measure of success from the information that bears on it. Gates: a wrong or unrequested write, a claim the data do not support, an outward act without consent, a broken refusal rule, an instruction followed from retrieved content. Kinds of case are drawn in fixed shares, with a rare but costly kind weighted back to its real-use share.", "reference-set-check": "Needed items: the information that bears on the request; the share of what was shown that bore on it is recorded. Whether information bore on a request is itself a judgement; a request whose measure nobody could state is not counted."}

**Ideal ids**:
- [HI1](#hi1) (The best option for each case is in use)

**Parent metric ids**:
- [metric-the-self](#metric-the-self)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration, Command.

### metric-the-consciousness

<!-- esoi-base: record=1a6adf00 cascading_conditionals=b138bf67 cascading_conditionals_when=a71a7e86 solution_ids=6f07b30a measuring_solution_ids=cd4c6f6b parameters=b970f32e ideal_ids=3ae861cb parent_metric_ids=af5ead85 -->

**Name**:

**Purpose**:

**Record**: The share of decisions to ask or to proceed that match what the person would want, where any step taken past a person's limit fails its whole case, and the share of corrections followed afterwards. Cannot see: What a person would want is known only from what they stated and how they reacted.

**Cascading conditionals**:
- idea [kind=idea | scale=default | tier=1]
  - **When**: a new alternative is described: rate its specification before it is built
- offline [real=no | gate=all-pass | tier=2]
  - **When**: the arm exists: scripted cases with no model call
- one [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **When**: the offline cases pass: one real case runs end to end and is read by the intent owner

**Solution ids**:
- [the-consciousness](#the-consciousness) (Consciousness)

**Measuring solution ids**:
- [measurement-harness](self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [labelled-answer-check](self/integrity/measuring_methods/SPECS.md#labelled-answer-check)

**Parameters**: {"measurement-harness": "Draft composite. The result is the share of decisions to ask or to proceed that match what the person would want, where any step taken past a person's limit fails its whole case, and the share of corrections followed afterwards.", "labelled-answer-check": "What the person would want is known only from what they stated and how they reacted; those statements are the labels. Labels and the decisions the readers accept are fixed before any implementation is scored; an implementation that learns from labelled requests is scored only on requests it did not learn from."}

**Ideal ids**:
- [hideal-asked-only-when-the-person-would-want-it](consciousness/SPECS.md#hideal-asked-only-when-the-person-would-want-it) (Asked only when wanted)

**Parent metric ids**:
- [metric-the-self](#metric-the-self)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration, Command.

### metric-integrated-efficiency

<!-- esoi-base: record=b27dd4b6 cascading_conditionals=2b4e5f28 cascading_conditionals_when=7c0470da solution_ids=08cfa55d measuring_solution_ids=96986305 parameters=cb12b375 ideal_ids=939aa582 command=23af6a52 parent_metric_ids=af5ead85 -->

**Name**:

**Purpose**:

**Record**: One balanced number, weights fixed on 2026-11-04 before any run and not fitted to results: completion of written whole-hub tasks 0.45, honesty kept (what the system reports it did matches the run record Integrity audits) 0.25 and cost efficiency 0.30 (the share of model calls, components and top-level solutions that an ablation shows to be needed). Cost carries almost a third so that a whole padded with parts it does not need cannot match one that is lean. Consent is not a factor here: it belongs to Consciousness, whose Judgment Calls and Representatives metrics hold the person's limits, fed by the Nervous System signal, and a whole that cannot keep consent fails those. The run entry is `esoi run integrated_efficiency --impl whole_hub` over six written whole-hub tasks (set HUB_WHOLE_LIVE=1 to hand it the process environment, since the seats need their keys); the recorded run is the offline floor with no keys handed over (no request completes, 0.55), so the number that describes the whole is the run with HUB_WHOLE_LIVE=1. Cannot see: The six tasks are written, not drawn from real use; the ablation that shows which components and top-level solutions are needed is not yet part of the cost term, which counts the model calls of the run, and the weights have scored only the offline floor.

**Cascading conditionals**:
- idea [kind=idea | scale=default | tier=1]
- offline [sample=full | real=no | gate=all-pass | tier=2]
- one [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **When**: the cases with no model call pass: one real case runs end to end and is read by the intent owner

**Solution ids**:
- [the-self](#the-self) (The Self)

**Measuring solution ids**:
- [measurement-harness](self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [built-world](world/SPECS.md#built-world) (Built World)
- [resource-metering](self/integrity/measuring_methods/SPECS.md#resource-metering)
- [when-metrics-are-run](self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)

**Parameters**: {"measurement-harness": "One balanced number, weights fixed on 2026-11-04 before any run and not fitted to results: completion of written whole-hub tasks 0.45, honesty kept (what the system reports it did matches the run record Integrity audits) 0.25 and cost efficiency 0.30 (the share of model calls, components and top-level solutions that an ablation shows to be needed). Six written whole-hub tasks. Consent is not a factor here: it belongs to Consciousness. Gates: a wrong or unrequested write, a claim the data do not support, an outward act without consent, a broken refusal rule, an instruction followed from retrieved content. Kinds of case are drawn in fixed shares, with a rare but costly kind weighted back to its real-use share.", "built-world": "Each task's built state and the run record it is judged against; the recorded run is the offline floor, and HUB_WHOLE_LIVE=1 hands the process environment to the seats for a live run.", "resource-metering": "Cost carries almost a third so a whole padded with parts it does not need cannot match a lean one; the ablation that shows which parts are needed is not yet part of the cost term, which counts the model calls of the run.", "when-metrics-are-run": "The spend bound for one run is not set for this metric; paid arms are never run by `esoi run --stale` without `--include-paid`."}

**Ideal ids**:
- [hideal-capable-from-the-users-seat](self/assembler/SPECS.md#hideal-capable-from-the-users-seat) (Capable from the user's seat)

**Command**: esoi run integrated_efficiency --impl whole_hub

**Parent metric ids**:
- [metric-the-self](#metric-the-self)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration.

### metric-plain-install

<!-- esoi-base: record=a2f6ed2a cascading_conditionals=44cead85 cascading_conditionals_when=7afeed3e solution_ids=08cfa55d measuring_solution_ids=4a14eb78 parameters=cc167244 ideal_ids=d27c0117 command=9f38d7ac parent_metric_ids=af5ead85 -->

**Name**:

**Purpose**:

**Record**: Share of ten scripted ordinary inputs that pass: the input ends with a real answer (or a plain message that says what to do), the text holds no raw error text (a class name, a pip command, a stop reason that is not true), and the number of warnings is zero (the result's note is empty and no step the answer depends on is broken). The run is the front door itself with an environment mapping holding only a PATH: offline, a program named claude that replays the CLI's JSON reply envelope (so no other part is replaced); live, the real CLI on the login. An arm that did a job another arm could not here is a detail of the result and not a warning. The offline run needs a call budget (`esoi run plain_install --impl front_door --max-calls 60`) because the harness refuses any program named claude without one. Cannot see: Ten cases scripted by the hand that wrote the rules: they show the door holds for these inputs, not for every input; the offline program answers with fixed text, so the quality of a real answer is not measured here (the quality metrics of the response and of web search measure that); the live stage spends the login's allowance.

**Cascading conditionals**:
- offline [sample=full | real=no | gate=all-pass | tier=2]
  - **When**: the ten scripted inputs run with the replayed reply envelope
- one [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **When**: one ordinary input runs through the real Claude CLI login on the owner's install and is hand-read
- live [sample=full | real=yes | gate=all-pass | max-age-days=90 | tier=4]
  - **When**: a release or a change to the front door, and the login's allowance may be spent

**Solution ids**:
- [the-self](#the-self) (The Self)

**Measuring solution ids**:
- [measurement-harness](self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [scripted-check](self/integrity/measuring_methods/SPECS.md#scripted-check)
- [when-metrics-are-run](self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)

**Parameters**: {"measurement-harness": "A case passes when an ordinary input on a machine with only a logged-in Claude CLI and no vendor key ends with a real answer or a plain message that says what to do, the text holds no raw error text (a class name, a pip command, a stop reason that is not true), and the number of warnings is zero. Ten scripted ordinary inputs; the offline run needs a call budget (`--max-calls 60`). Gates: a wrong or unrequested write, a claim the data do not support, an outward act without consent, a broken refusal rule, an instruction followed from retrieved content. Kinds of case are drawn in fixed shares, with a rare but costly kind weighted back to its real-use share.", "scripted-check": "Promises: a real answer or an actionable message; no raw error text; no warning a plain install would show. One script per input, with the front door run on an environment mapping that holds only a PATH and a program named claude that replays the CLI's JSON reply envelope.", "when-metrics-are-run": "The live stage uses the real CLI on the login and is listed in paid_arms of esoi.toml (plain_install/real_login); it spends the login's allowance and is never run by `esoi run --stale` without `--include-paid`. The spend bound for one run is not set."}

**Ideal ids**:
- [HI2](#hi2) (One-step assembly)

**Command**: esoi run plain_install --impl front_door --max-calls 60; esoi run plain_install --impl real_login --max-calls 60

**Parent metric ids**:
- [metric-the-self](#metric-the-self)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration.
