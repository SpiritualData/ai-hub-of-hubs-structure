# Specifications of hubofhubs

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [The Best Parts for AI Intelligence, Assembled and Proven](../esoi/SPECS.md#hub-of-hubs)

## Problems

### HP1

<!-- esoi-base: name=cb8403bb description=9fe06ed6 who_has_it=ebf13609 significance=c65b9a02 impediment=9a7e1534 workarounds=44af79b3 solution_ids=74d53466 ideal_ids=7e4a8863 -->

**Name:** Parts re-glued by every team

**Description:** Many teams research and wire up the same open-source AI parts on their own, and their private versions drift apart.

**Who has it:** Teams building AI systems from open-source parts.

**Significance:** Time goes to plumbing and re-research instead of the product, and the result is unproven.

**Impediment:** Parts change often and the best one depends on the case, so a choice made once goes out of date unless it is measured again.

**Workarounds:** Curated lists of hubs, one-off private integrations, and picking by taste.

**Solution ids:**
- [assemble-the-whole-hub](self/assembler/SPECS.md#assemble-the-whole-hub) (Assemble the whole hub)
- [verify-system-integrity](self/integrity/SPECS.md#verify-system-integrity) (Verify system integrity)
- [run-the-parts-as-one-whole](#run-the-parts-as-one-whole) (Run the parts as one whole)

**Ideal ids:**
- [HI2](#hi2) (One-step assembly)
- [HI6](#hi6) (Generic and thin)

> Not filled in (add a line such as `**Constraints:** text` to fill one): Constraints, Parent problem ids.

### HP2

<!-- esoi-base: name=ec64439e description=aee413ac who_has_it=ebf13609 significance=4419785f impediment=dcabede2 workarounds=23d998ba solution_ids=8504cb0f ideal_ids=38294d4e parent_problem_ids=65c534e6 -->

**Name:** Parts not compared on the job at hand

**Description:** Lists of hubs say what exists, not which works best for a given job or how well parts work together. Public benchmarks rank some parts, but rarely on the cases a team actually has, and rarely together.

**Who has it:** Teams building AI systems from open-source parts.

**Significance:** Teams pick by reputation or by one public score, so the part they use may not be the best for their job, and they cannot show that it is.

**Impediment:** The parts change weekly and "best" depends on the case, so only repeated measurement keeps a choice honest.

**Workarounds:** Curated lists of hubs, public benchmarks and leaderboards, scores vendors report about their own products, and picking by taste.

**Solution ids:**
- [bring-in-the-outside-world](#bring-in-the-outside-world) (Bring in the outside world)
- [prepare-information-for-the-mind](intelligence/SPECS.md#prepare-information-for-the-mind) (Prepare information for the Mind)
- [plan-and-respond-to-a-request](intelligence/SPECS.md#plan-and-respond-to-a-request) (Plan and respond to a request)
- [bring-in-public-science](world/SPECS.md#bring-in-public-science) (Bring in public science)
- [think-critically-about-a-request](intelligence/SPECS.md#think-critically-about-a-request) (Think critically about a request)
- [edit-files-as-asked](world/tools/file_editing/SPECS.md#edit-files-as-asked) (Edit files as asked)
- [operate-connected-systems](world/tools/connected_system_operations/SPECS.md#operate-connected-systems) (Operate connected systems)
- [delegate-work-to-agent-sessions](world/tools/delegated_agent_sessions/SPECS.md#delegate-work-to-agent-sessions) (Delegate work to agent sessions)
- [signal-risks-before-risky-steps](intelligence/nervous_system/SPECS.md#signal-risks-before-risky-steps) (Signal risks before risky steps)
- [make-integrations-accessible-to-the-ai](body/hands/SPECS.md#make-integrations-accessible-to-the-ai) (Make integrations accessible to the AI)
- [store-and-find-cards](body/internal_context/card_store/SPECS.md#store-and-find-cards) (Store and find cards)
- [search-the-web](world/tools/web_search/SPECS.md#search-the-web) (Search the web)
- [call-a-vendors-model](world/model_plumbing/vendor_model_caller/SPECS.md#call-a-vendors-model) (Call a vendor's model)
- [choose-a-model-for-each-tier](world/model_plumbing/model_tier_chooser/SPECS.md#choose-a-model-for-each-tier) (Choose a model for each tier)
- [read-from-a-connected-source](world/tools/connected_system_operations/SPECS.md#read-from-a-connected-source) (Read from a connected source)
- [index-by-meaning](body/internal_context/card_store/SPECS.md#index-by-meaning) (Index by meaning)

**Ideal ids:**
- [HI1](#hi1) (The best option for each case is in use)

**Parent problem ids:**
- [HP5](#hp5) (Parts not judged by what they add to the whole)

> Not filled in (add a line such as `**Constraints:** text` to fill one): Constraints.

### HP4

<!-- esoi-base: name=c462783f description=99c79616 who_has_it=ebf13609 significance=0cb040f0 impediment=fe4493f1 workarounds=3b73b29c solution_ids=386bad77 ideal_ids=f52f1be1 -->

**Name:** Wired to one hub

**Description:** When a system is wired to one hub, that hub's outage, price change or shutdown can stop the system or raise its cost, and switching usually means changing code.

**Who has it:** Teams building AI systems from open-source parts.

**Significance:** Users lose service, or the team pays more, until someone rewrites the connection.

**Impediment:** Hubs expose different interfaces, so a second hub is rarely ready to take over without new code.

**Workarounds:** Retries, a second provider wired by hand, and routers that fail over between model vendors.

**Solution ids:**
- [bring-in-the-outside-world](#bring-in-the-outside-world) (Bring in the outside world)
- [plan-and-respond-to-a-request](intelligence/SPECS.md#plan-and-respond-to-a-request) (Plan and respond to a request)
- [search-the-web](world/tools/web_search/SPECS.md#search-the-web) (Search the web)
- [call-a-vendors-model](world/model_plumbing/vendor_model_caller/SPECS.md#call-a-vendors-model) (Call a vendor's model)
- [choose-a-model-for-each-tier](world/model_plumbing/model_tier_chooser/SPECS.md#choose-a-model-for-each-tier) (Choose a model for each tier)
- [assemble-the-whole-hub](self/assembler/SPECS.md#assemble-the-whole-hub) (Assemble the whole hub)
- [run-the-parts-as-one-whole](#run-the-parts-as-one-whole) (Run the parts as one whole)

**Ideal ids:**
- [HI4](#hi4) (Swappable parts)

> Not filled in (add a line such as `**Constraints:** text` to fill one): Constraints, Parent problem ids.

### HP5

<!-- esoi-base: name=a81b551f description=dae127d6 who_has_it=ebf13609 significance=938ce265 impediment=11de8094 workarounds=0c690cc3 solution_ids=e7d2ca40 ideal_ids=1293bc8f -->

**Name:** Parts not judged by what they add to the whole

**Description:** Each part is usually tuned and chosen on its own, so a part can be kept for how well it does alone even when the whole gains little from it or pays more for it.

**Who has it:** Teams building AI systems from open-source parts.

**Significance:** The assembled system can carry parts that add cost or delay without making it better, and the team cannot easily tell which ones.

**Impediment:** A part's value depends on the other parts and on real tasks, so judging it means running the whole with and without it, which takes time and real cases.

**Workarounds:** End-to-end tests and demos of the whole, and benchmarks of each part alone. People assembling open-source parts have no shared, measured way to judge what each part adds to a whole.

**Solution ids:**
- [prepare-information-for-the-mind](intelligence/SPECS.md#prepare-information-for-the-mind) (Prepare information for the Mind)
- [think-critically-about-a-request](intelligence/SPECS.md#think-critically-about-a-request) (Think critically about a request)
- [edit-files-as-asked](world/tools/file_editing/SPECS.md#edit-files-as-asked) (Edit files as asked)
- [operate-connected-systems](world/tools/connected_system_operations/SPECS.md#operate-connected-systems) (Operate connected systems)
- [delegate-work-to-agent-sessions](world/tools/delegated_agent_sessions/SPECS.md#delegate-work-to-agent-sessions) (Delegate work to agent sessions)
- [signal-risks-before-risky-steps](intelligence/nervous_system/SPECS.md#signal-risks-before-risky-steps) (Signal risks before risky steps)
- [assemble-the-whole-hub](self/assembler/SPECS.md#assemble-the-whole-hub) (Assemble the whole hub)
- [store-and-find-cards](body/internal_context/card_store/SPECS.md#store-and-find-cards) (Store and find cards)
- [run-the-parts-as-one-whole](#run-the-parts-as-one-whole) (Run the parts as one whole)
- [index-by-meaning](body/internal_context/card_store/SPECS.md#index-by-meaning) (Index by meaning)

**Ideal ids:**
- [HI5](#hi5) (Every part earns its place in the whole)

> Not filled in (add a line such as `**Constraints:** text` to fill one): Constraints, Parent problem ids.

### hprob-system-form-wired-to-one-product

<!-- esoi-base: name=da658902 description=9db35db9 who_has_it=42c71c57 significance=47813186 impediment=c8543762 workarounds=bcc2f7e1 solution_ids=cc276d25 ideal_ids=99301aeb parent_problem_ids=1b618055 -->

**Name:** Form wired to one product

**Description:** AI systems are usually built around one product's data, so another system cannot give the hub its own APIs, databases and files without rewriting parts.

**Who has it:** Teams that want to apply the hub to a system of their own.

**Significance:** Without a way to plug in another system's data, the hub stays useful mainly to the product it was built beside.

**Impediment:** Each system keeps its context in different places and in different shapes.

**Workarounds:** Hand-written adapters inside each product.

**Solution ids:**
- [fit-the-hub-to-a-system](#fit-the-hub-to-a-system) (Fit the hub to a system)

**Ideal ids:**
- [HI4](#hi4) (Swappable parts)
- [HI6](#hi6) (Generic and thin)

**Parent problem ids:**
- [HP1](#hp1) (Parts re-glued by every team)

> Not filled in (add a line such as `**Constraints:** text` to fill one): Constraints.

### hprob-one-request-answered-from-too-much-or-too-little

<!-- esoi-base: name=e23c45c1 description=9b9c0a7f who_has_it=9312f121 significance=c74f0258 impediment=34cd85d3 workarounds=c5fd818f solution_ids=097cd475 ideal_ids=92922f11 parent_problem_ids=65c534e6 -->

**Name:** Too much or too little context

**Description:** A request is often answered from whatever context is at hand (the recent chat, a fixed set of files), so the AI sees too much to use well or too little to answer.

**Who has it:** People who rely on an AI to answer one request well.

**Significance:** An answer built on the wrong information is usually wrong, however well the model reasons.

**Impediment:** What bears on a request is only known after the request is read, and each source has its own cost.

**Workarounds:** Fixed prompts and retrieval tuned by taste.

**Solution ids:**
- [turn-a-request-into-a-response](#turn-a-request-into-a-response) (Turn a request into a response)
- [surface-useful-information-unasked](intelligence/subconscious/intuition/SPECS.md#surface-useful-information-unasked) (Surface useful information unasked)

**Ideal ids:**
- [HI1](#hi1) (The best option for each case is in use)
- [hideal-context-needed-and-little-else](intelligence/SPECS.md#hideal-context-needed-and-little-else) (The context a task needs, and little else)

**Parent problem ids:**
- [HP5](#hp5) (Parts not judged by what they add to the whole)

> Not filled in (add a line such as `**Constraints:** text` to fill one): Constraints.

### hprob-ai-treats-every-person-alike

<!-- esoi-base: name=29f00060 description=511a552a who_has_it=33259578 significance=3824ff69 impediment=6d5d402e workarounds=a79cf797 solution_ids=f63438f5 ideal_ids=3ae861cb parent_problem_ids=1b618055 -->

**Name:** Every person treated alike

**Description:** Most AI assistants use the same rule for every person, so they ask a person who wanted them to go ahead and act without asking a person who wanted to be asked.

**Who has it:** People who delegate work to AI representatives.

**Significance:** People stop delegating when the AI interrupts for nothing or surprises them.

**Impediment:** Each person wants a different balance, and the balance changes as trust grows.

**Workarounds:** One fixed rule for asking, set by the product.

**Solution ids:**
- [align-with-the-people-served](#align-with-the-people-served) (Align with the people served)
- [act-as-a-representative](consciousness/representatives/SPECS.md#act-as-a-representative) (Act as a representative)
- [limit-confirmations-along-a-path](consciousness/judgment_calls/path_confirmations/SPECS.md#limit-confirmations-along-a-path) (Limit confirmations along a path)

**Ideal ids:**
- [hideal-asked-only-when-the-person-would-want-it](consciousness/SPECS.md#hideal-asked-only-when-the-person-would-want-it) (Asked only when wanted)

**Parent problem ids:**
- [HP1](#hp1) (Parts re-glued by every team)

> Not filled in (add a line such as `**Constraints:** text` to fill one): Constraints.

### hprob-judgement-built-into-each-method-and-product

<!-- esoi-base: name=1c455e1d description=4dab017f who_has_it=a144c8e2 significance=59251399 impediment=0b6dcc37 constraints=dc3f1997 workarounds=ba847e17 solution_ids=54dc243b ideal_ids=42ca3b9c -->

**Name:** Judgement built into each method and product

**Description:** A method or a product that needs an AI's judgement (a rating against criteria, a person simulated, a correction recognised) builds its own model calls for it, so the same judgement is made differently in each place and improves in none.

**Who has it:** Those who own a method or a product that relies on judgement by an AI, and those who rely on what that judgement decides.

**Significance:** At one extreme every project pays to build and tune a judgement it can compare with nobody else's; at the other, a judgement nobody measured decides which work is accepted.

**Impediment:** A judgement looks particular to the thing judged until its question, scale and subject are separated from the call that answers it.

**Constraints:** Leave what is asked, and how its answer is read, with the one who asks. Say who answered and from whose perspective. Keep what is shared free of any one method or product. Spend on a judgement no more than the decision it informs is worth.

**Workarounds:** A prompt written beside the code that needs it, a model called directly, the author judging their own work, a person asked each time.

**Solution ids:**
- [judge-response-quality](intelligence/critical_thinking/response_quality/SPECS.md#judge-response-quality) (Judge response quality)
- [simulate-people-for-measurement](consciousness/simulated_people/SPECS.md#simulate-people-for-measurement) (Simulate people for measurement)
- [act-as-a-representative](consciousness/representatives/SPECS.md#act-as-a-representative) (Act as a representative)
- [learn-from-feedback](consciousness/feedback_learning/SPECS.md#learn-from-feedback) (Learn from feedback)
- [translate-success-into-metrics](intelligence/critical_thinking/metric_translation/SPECS.md#translate-success-into-metrics) (Translate success into metrics)

**Ideal ids:**
- [hideal-shared-measured-judgement](#hideal-shared-measured-judgement) (Shared, measured judgement)

> Not filled in (add a line such as `**Parent problem ids:** text` to fill one): Parent problem ids.

### HP3

<!-- esoi-base: name=3a89ba9c description=7835cafb who_has_it=ebf13609 significance=c65b9a02 impediment=dcabede2 workarounds=44af79b3 solution_ids=2e18170b ideal_ids=6faded02 -->

**Name:** Picks go out of date

**Description:** A part that was best a few months ago can be overtaken by a newer one, and without a fresh comparison the team using it often does not notice.

**Who has it:** Teams building AI systems from open-source parts.

**Significance:** Time goes to plumbing and re-research instead of the product, and the result is unproven.

**Impediment:** The parts change weekly and "best" depends on the case, so only repeated measurement keeps a choice honest.

**Workarounds:** Curated lists of hubs, one-off private integrations, and picking by taste.

**Solution ids:**
- [keep-recommendations-current](world/learning/SPECS.md#keep-recommendations-current) (Keep recommendations current)
- [report-research-freshness](world/learning/research_freshness_reader/SPECS.md#report-research-freshness) (Report research freshness)
- [assemble-the-whole-hub](self/assembler/SPECS.md#assemble-the-whole-hub) (Assemble the whole hub)

**Ideal ids:**
- [HI3](#hi3) (Always current)

> Not filled in (add a line such as `**Constraints:** text` to fill one): Constraints, Parent problem ids.

## Ideals

### HI1

<!-- esoi-base: name=174e47f3 principle=75afde8d state_description=86b48d73 hints_of_measurement=90a6d83b problem_ids=dbeca400 solution_ids=a4abc12b parent_ideal_ids=1293bc8f -->

**Name:** The best option for each case is in use

**Principle:** The implementations selected for solutions always reflect the best alternative available across all known resources and methods.

**State description:** Every part in use is the best available for its job, and anyone can see the evidence that shows it.

**Hints of measurement:** See the metrics of the solutions that name this ideal.

**Problem ids:**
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

**Solution ids:**
- [bring-in-the-outside-world](#bring-in-the-outside-world) (Bring in the outside world)
- [turn-a-request-into-a-response](#turn-a-request-into-a-response) (Turn a request into a response)
- [think-critically-about-a-request](intelligence/SPECS.md#think-critically-about-a-request) (Think critically about a request)
- [prepare-information-for-the-mind](intelligence/SPECS.md#prepare-information-for-the-mind) (Prepare information for the Mind)
- [plan-and-respond-to-a-request](intelligence/SPECS.md#plan-and-respond-to-a-request) (Plan and respond to a request)
- [send-model-calls-through-one-path](world/SPECS.md#send-model-calls-through-one-path) (Send model calls through one path)
- [bring-in-public-science](world/SPECS.md#bring-in-public-science) (Bring in public science)
- [signal-risks-before-risky-steps](intelligence/nervous_system/SPECS.md#signal-risks-before-risky-steps) (Signal risks before risky steps)
- [choose-a-model-for-each-tier](world/model_plumbing/model_tier_chooser/SPECS.md#choose-a-model-for-each-tier) (Choose a model for each tier)
- [execute-actions-in-the-models-format](world/tools/agent_action_format/SPECS.md#execute-actions-in-the-models-format) (Execute actions in the model's format)
- [run-commands-safely](world/tools/command_execution/SPECS.md#run-commands-safely) (Run commands safely)
- [edit-files-as-asked](world/tools/file_editing/SPECS.md#edit-files-as-asked) (Edit files as asked)

**Parent ideal ids:**
- [HI5](#hi5) (Every part earns its place in the whole)

### HI2

<!-- esoi-base: name=af13d4ab principle=5335eb2a state_description=569c7955 hints_of_measurement=90a6d83b problem_ids=7371b0e9 solution_ids=6a749a08 -->

**Name:** One-step assembly

**Principle:** Anyone gets a working system from the best parts without writing glue code.

**State description:** A builder states what differs from the defaults and has a working whole, with nothing to wire by hand.

**Hints of measurement:** See the metrics of the solutions that name this ideal.

**Problem ids:**
- [HP1](#hp1) (Parts re-glued by every team)
- [HP7](body/hands/SPECS.md#hp7) (App connections rebuilt by every product)

**Solution ids:**
- [run-the-parts-as-one-whole](#run-the-parts-as-one-whole) (Run the parts as one whole)
- [make-integrations-accessible-to-the-ai](body/hands/SPECS.md#make-integrations-accessible-to-the-ai) (Make integrations accessible to the AI)
- [assemble-the-whole-hub](self/assembler/SPECS.md#assemble-the-whole-hub) (Assemble the whole hub)

> Not filled in (add a line such as `**Parent ideal ids:** text` to fill one): Parent ideal ids.

### HI3

<!-- esoi-base: name=af688b28 principle=35bcc25e state_description=07b921cf hints_of_measurement=90a6d83b problem_ids=4634267a solution_ids=7b056612 -->

**Name:** Always current

**Principle:** What the hub recommends reflects the best parts available now.

**State description:** When a better part is released, the recommendation follows soon after, and no recommendation rests on research that has gone out of date.

**Hints of measurement:** See the metrics of the solutions that name this ideal.

**Problem ids:**
- [HP3](#hp3) (Picks go out of date)
- [hprob-research-dates-are-read-by-hand](world/learning/research_freshness_reader/SPECS.md#hprob-research-dates-are-read-by-hand) (Research dates read by hand)
- [hprob-research-is-left-in-the-chat](world/SPECS.md#hprob-research-is-left-in-the-chat) (Research that decides a part is left in the chat)

**Solution ids:**
- [run-the-parts-as-one-whole](#run-the-parts-as-one-whole) (Run the parts as one whole)
- [assemble-the-whole-hub](self/assembler/SPECS.md#assemble-the-whole-hub) (Assemble the whole hub)
- [keep-recommendations-current](world/learning/SPECS.md#keep-recommendations-current) (Keep recommendations current)
- [report-research-freshness](world/learning/research_freshness_reader/SPECS.md#report-research-freshness) (Report research freshness)

> Not filled in (add a line such as `**Parent ideal ids:** text` to fill one): Parent ideal ids.

### HI4

<!-- esoi-base: name=9597399d principle=4d477a5f state_description=f16b4e19 hints_of_measurement=90a6d83b problem_ids=922778b4 solution_ids=f2dec25b parent_ideal_ids=d27c0117 -->

**Name:** Swappable parts

**Principle:** When a better part appears or a part fails, the system keeps working with the better or the working one, and no caller changes.

**State description:** Users notice no outage when one provider fails, and an improvement reaches every caller without a code change.

**Hints of measurement:** See the metrics of the solutions that name this ideal.

**Problem ids:**
- [HP4](#hp4) (Wired to one hub)
- [HP7](body/hands/SPECS.md#hp7) (App connections rebuilt by every product)
- [hprob-system-form-wired-to-one-product](#hprob-system-form-wired-to-one-product) (Form wired to one product)
- [hprob-every-part-picks-its-own-model](world/model_plumbing/SPECS.md#hprob-every-part-picks-its-own-model) (Every part picks its own model)

**Solution ids:**
- [bring-in-the-outside-world](#bring-in-the-outside-world) (Bring in the outside world)
- [fit-the-hub-to-a-system](#fit-the-hub-to-a-system) (Fit the hub to a system)
- [plan-and-respond-to-a-request](intelligence/SPECS.md#plan-and-respond-to-a-request) (Plan and respond to a request)
- [send-model-calls-through-one-path](world/SPECS.md#send-model-calls-through-one-path) (Send model calls through one path)
- [store-and-find-cards](body/internal_context/card_store/SPECS.md#store-and-find-cards) (Store and find cards)
- [choose-a-model-for-each-tier](world/model_plumbing/model_tier_chooser/SPECS.md#choose-a-model-for-each-tier) (Choose a model for each tier)
- [call-a-vendors-model](world/model_plumbing/vendor_model_caller/SPECS.md#call-a-vendors-model) (Call a vendor's model)
- [read-files-within-a-folder](world/tools/file_reading/SPECS.md#read-files-within-a-folder) (Read files within a folder)
- [search-the-web](world/tools/web_search/SPECS.md#search-the-web) (Search the web)
- [index-by-meaning](body/internal_context/card_store/SPECS.md#index-by-meaning) (Index by meaning)

**Parent ideal ids:**
- [HI2](#hi2) (One-step assembly)

### HI5

<!-- esoi-base: name=528decad principle=1844cb66 state_description=6ba0c7fb hints_of_measurement=90a6d83b problem_ids=65c534e6 solution_ids=c345b6fb -->

**Name:** Every part earns its place in the whole

**Principle:** The assembled whole does real work well for its users, and every part in it adds more to the whole than it costs.

**State description:** Real users get real work done by the whole, and removing any part would make the whole worse or no cheaper.

**Hints of measurement:** See the metrics of the solutions that name this ideal.

**Problem ids:**
- [HP5](#hp5) (Parts not judged by what they add to the whole)

**Solution ids:**
- [run-the-parts-as-one-whole](#run-the-parts-as-one-whole) (Run the parts as one whole)
- [think-critically-about-a-request](intelligence/SPECS.md#think-critically-about-a-request) (Think critically about a request)
- [prepare-information-for-the-mind](intelligence/SPECS.md#prepare-information-for-the-mind) (Prepare information for the Mind)
- [signal-risks-before-risky-steps](intelligence/nervous_system/SPECS.md#signal-risks-before-risky-steps) (Signal risks before risky steps)
- [assemble-the-whole-hub](self/assembler/SPECS.md#assemble-the-whole-hub) (Assemble the whole hub)

> Not filled in (add a line such as `**Parent ideal ids:** text` to fill one): Parent ideal ids.

### HI6

<!-- esoi-base: name=4865a3c1 principle=94e11a45 state_description=69fba6b8 hints_of_measurement=90a6d83b problem_ids=c0b7f1ab solution_ids=ee3ed529 parent_ideal_ids=d27c0117 -->

**Name:** Generic and thin

**Principle:** Any team can use the hub as it is, and can change any default without forking it.

**State description:** A team new to the hub finds nothing written for another product, and changes one setting where it differs.

**Hints of measurement:** See the metrics of the solutions that name this ideal.

**Problem ids:**
- [HP1](#hp1) (Parts re-glued by every team)
- [HP6](self/integrity/SPECS.md#hp6) (One product leaks into shared code)
- [HP7](body/hands/SPECS.md#hp7) (App connections rebuilt by every product)
- [hprob-system-form-wired-to-one-product](#hprob-system-form-wired-to-one-product) (Form wired to one product)

**Solution ids:**
- [fit-the-hub-to-a-system](#fit-the-hub-to-a-system) (Fit the hub to a system)
- [verify-system-integrity](self/integrity/SPECS.md#verify-system-integrity) (Verify system integrity)

**Parent ideal ids:**
- [HI2](#hi2) (One-step assembly)

### hideal-shared-measured-judgement

<!-- esoi-base: name=50c69c10 principle=c4bf8529 state_description=55030ad9 hints_of_measurement=68760ae6 problem_ids=6d817b64 solution_ids=54dc243b -->

**Name:** Shared, measured judgement

**Principle:** A judgement is most trustworthy when its question belongs to whoever asks and its answer comes from the best measured way of answering that anyone knows.

**State description:** I write down what I want judged and how each level reads, and an answer comes back with its reasons and its rater named. I never ask which model gave it. When a better rater is found in someone else's project, my next answer is already better.

**Hints of measurement:** The share of AI calls in a method or product that go through a shared, measured part, and the agreement of shared ratings with the intent owner's own ratings, both rising.

**Problem ids:**
- [hprob-judgement-built-into-each-method-and-product](#hprob-judgement-built-into-each-method-and-product) (Judgement built into each method and product)

**Solution ids:**
- [judge-response-quality](intelligence/critical_thinking/response_quality/SPECS.md#judge-response-quality) (Judge response quality)
- [simulate-people-for-measurement](consciousness/simulated_people/SPECS.md#simulate-people-for-measurement) (Simulate people for measurement)
- [act-as-a-representative](consciousness/representatives/SPECS.md#act-as-a-representative) (Act as a representative)
- [learn-from-feedback](consciousness/feedback_learning/SPECS.md#learn-from-feedback) (Learn from feedback)
- [translate-success-into-metrics](intelligence/critical_thinking/metric_translation/SPECS.md#translate-success-into-metrics) (Translate success into metrics)

> Not filled in (add a line such as `**Parent ideal ids:** text` to fill one): Parent ideal ids.

### hideal-common-sense-metrics-with-sourced-stages

<!-- esoi-base: name=0d6536d0 principle=99094c94 state_description=0ede566d hints_of_measurement=03029df4 problem_ids=87295a24 solution_ids=cf53640a parent_ideal_ids=38294d4e -->

**Name:** Common-sense metrics, sourced stages

**Principle:** Every metric is a plain check anyone would accept, and its stages come from public evaluations whose sources are named and compared with each other.

**State description:** Each metric says in everyday words what it checks, each public stage cites its source, and a stage is trusted only when independent public results agree with it.

**Hints of measurement:** The share of metric stages with a named public source, and the share confirmed by a second independent source.

**Problem ids:**
- [hprob-public-evals-relied-on-singly](world/SPECS.md#hprob-public-evals-relied-on-singly) (One public benchmark trusted alone)

**Solution ids:**
- [assemble-the-whole-hub](self/assembler/SPECS.md#assemble-the-whole-hub) (Assemble the whole hub)
- [keep-recommendations-current](world/learning/SPECS.md#keep-recommendations-current) (Keep recommendations current)

**Parent ideal ids:**
- [HI1](#hi1) (The best option for each case is in use)

### hideal-best-in-circumstance-with-variants

<!-- esoi-base: name=d5e0e5a8 principle=24b45648 state_description=ac80f723 hints_of_measurement=1202df86 problem_ids=1a84946c solution_ids=cf53640a parent_ideal_ids=38294d4e -->

**Name:** Best in each circumstance, with variants

**Principle:** Each user gets the part that is best under their own limits, such as cost, speed, language or input size.

**State description:** A user states a limit such as cost or speed and gets the part measured best under it, with the winning variant named.

**Hints of measurement:** The share of seats with a recorded winner per circumstance, and variants run on the same cases as their base.

**Problem ids:**
- [hprob-one-best-pick-ignores-circumstance](world/SPECS.md#hprob-one-best-pick-ignores-circumstance) (Best pick ignores circumstance)

**Solution ids:**
- [assemble-the-whole-hub](self/assembler/SPECS.md#assemble-the-whole-hub) (Assemble the whole hub)
- [keep-recommendations-current](world/learning/SPECS.md#keep-recommendations-current) (Keep recommendations current)

**Parent ideal ids:**
- [HI1](#hi1) (The best option for each case is in use)

### hideal-cheap-fast-harness-with-ideal-context

<!-- esoi-base: name=cc48f87f principle=60c308ba state_description=63bc10e5 hints_of_measurement=263ffdd6 problem_ids=fe8cc050 solution_ids=576bbe76 parent_ideal_ids=38294d4e -->

**Name:** Agent work at the lowest cost that does it well

**Principle:** Work handed to an agent finishes at the lowest cost and time that keeps the same quality, with context that is enough and no more.

**State description:** On a subscription the harness finishes the same work with fewer tokens and less time than the alternatives, and the context it gets is the smallest that is enough.

**Hints of measurement:** A balanced score of pass rate, cost and time, ranked across harness, context, sub-agent and recursion settings.

**Problem ids:**
- [hprob-harness-dear-and-slow-on-the-subscription](world/SPECS.md#hprob-harness-dear-and-slow-on-the-subscription) (Agent harness costly and slow on a subscription)

**Solution ids:**
- [plan-and-respond-to-a-request](intelligence/SPECS.md#plan-and-respond-to-a-request) (Plan and respond to a request)
- [choose-a-model-for-each-tier](world/model_plumbing/model_tier_chooser/SPECS.md#choose-a-model-for-each-tier) (Choose a model for each tier)
- [delegate-work-to-agent-sessions](world/tools/delegated_agent_sessions/SPECS.md#delegate-work-to-agent-sessions) (Delegate work to agent sessions)

**Parent ideal ids:**
- [HI1](#hi1) (The best option for each case is in use)

## Solutions

### bring-in-the-outside-world

<!-- esoi-base: name=1109ab1a approach=b3fc8b55 purpose=8f4e1f09 description=54141f4d out_of_scope=ddbf4df7 measures_of_success=baf07ccd milestones=e47e1b25 parameters=903ea500 inputs=bbca7c7f outputs=29d6392e effects=4acd8310 application_question=0cedc851 problem_ids=a7d989a5 ideal_ids=71e46a03 metric_ids=9a16955d implementations=486ea462 interface_name=8ad6f866 selected=486ea462 authoritative_metric_id=9a16955d milestones_sentence=10c3db51 -->

> Chosen now: [The World](world/SPECS.md#world) (it is the one selected).

**Name:** Bring in the outside world

**Approach:** Admit every outside tool, model and source through a narrow interface, and keep in use the one that measures best on the same tasks.

**Purpose:** Bring in what is outside the system and let the AI act on it through the best available tool.

**Description:** Whatever lies outside the system reaches the AI through one narrow interface for each kind of thing: a model, a tool, a source of public science. A narrow interface asks only what every part of that kind can give, so parts are compared on the same tasks and exchanged with nothing inside changing.

**Out of scope:** What the system itself keeps (its own data and its records), and what a particular system declares as its own.

**Measures of success:** The share of outside tasks passed, the cost of each passed task, and the share still passed when the part in use is made to fail.

**Milestones:**
- two-compared-on-scripted-tasks [metric=metric-the-world@tier-2]
  - **Sentence:** The part in use and one alternative are compared on the same scripted tasks with no model call, and the tasks still pass when the part in use is made to fail.
- one-real-task [metric=metric-the-world@tier-3]
  - **Sentence:** One real task is done through the part in use, end to end, and read by the intent owner.
- two-compared-on-a-sample [metric=metric-the-world@tier-4]
  - **Sentence:** The part in use and one alternative are compared on a sample of real tasks within a set budget of calls.
- two-compared-on-all [metric=metric-the-world@tier-5]
  - **Sentence:** The two are compared on the whole set of real tasks, only when the sample did not decide between them.

**Parameters:** None.

**Inputs:** outside_request (what is wanted from outside: a question for a model, a search, or an action for a tool)

**Outputs:** outside_result (what the outside returned, with where it came from)

**Effects:** outside_calls (calls to outside models, tools and sources, each counted against the budget of the request it serves)

**Application question:** What do you need from outside the system, and what may be done there on your behalf?

**Problem ids:**
- [HP2](#hp2) (Parts not compared on the job at hand)
- [HP4](#hp4) (Wired to one hub)
- [hprob-mind-has-two-intakes-wired-by-hand](intelligence/mind/SPECS.md#hprob-mind-has-two-intakes-wired-by-hand) (Two intakes wired by hand)

**Ideal ids:**
- [HI1](#hi1) (The best option for each case is in use)
- [HI4](#hi4) (Swappable parts)
- [hideal-the-outside-is-adopted-by-measurement](world/SPECS.md#hideal-the-outside-is-adopted-by-measurement) (The best of the outside is in use)

**Metric ids:**
- [metric-the-world](#metric-for-bring-in-the-outside-world)

**Implementations:**
- [world](world/SPECS.md#world) (The World)

**Interface name:** TakingIn

**Selected:** [world](world/SPECS.md#world) (The World)

**Authoritative metric id:** [metric-the-world](#metric-for-bring-in-the-outside-world)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Knowledge:** text` to fill one): Knowledge, Tags, Usage notes.

### run-the-parts-as-one-whole

<!-- esoi-base: name=8f60a75f approach=fa45aace purpose=a79273be description=d1a87e77 out_of_scope=3eefdd3a measures_of_success=32cacea3 milestones=12187438 parameters=903ea500 inputs=47838b35 outputs=e9877423 effects=0e4101d6 usage_notes=205aeb36 application_question=d5dfe458 problem_ids=c9c93fe1 ideal_ids=09e63247 metric_ids=a33617ee implementations=0cc75cae interface_name=252b3d9c selected=06c604b3 authoritative_metric_id=3614375f milestones_sentence=b893b95e -->

> Chosen now: [The Self](self/SPECS.md#self) (it is the one selected).

**Name:** Run the parts as one whole

**Approach:** Run each request through one declared flow of the parts, and check what the whole says it did against the record of what it did.

**Purpose:** Keep every part working as one whole for one request.

**Description:** One whole stands behind every response: each part takes its step in a flow written down in advance, a part that is missing is reported and never made up, and what the system says it did is what the record of the run shows.

**Out of scope:** How any part does its own work.

**Measures of success:** The value the whole delivers for a request against what its parts cost, and the match between what it reports and what it did.

**Milestones:**
- parts-agree-on-scripted-requests [metric=metric-the-self@tier-2]
  - **Sentence:** On scripted requests with no model call, every part takes its step in the declared flow and the account of what was done matches the record of the run.
- whole-worth-its-cost [metric=metric-integrated-efficiency@tier-2]
  - **Sentence:** On the written tasks for the whole, what the whole delivers is worth what its parts cost, and taking any one part out lowers it.
- whole-answers-real [metric=metric-the-self@tier-3]
  - **Sentence:** One real request is answered by the whole as a capable assistant would answer it, as read by the intent owner.

**Parameters:** None.

**Inputs:**
- request (a request)
- person (the person it is for)

**Outputs:**
- response (a response to a request)
- part_steps (the step each part took and whether it was done)

**Effects:** run_record (a record of the run is kept for every request)

**Usage notes:** Ask it for a response to a request, or for a report of which parts are in place and working.

**Application question:** What is your request, and who is it for?

**Problem ids:**
- [HP1](#hp1) (Parts re-glued by every team)
- [HP4](#hp4) (Wired to one hub)
- [HP5](#hp5) (Parts not judged by what they add to the whole)

**Ideal ids:**
- [HI2](#hi2) (One-step assembly)
- [HI3](#hi3) (Always current)
- [HI5](#hi5) (Every part earns its place in the whole)

**Metric ids:**
- [metric-the-self](#metric-for-run-the-parts-as-one-whole-the-self)
- [metric-integrated-efficiency](#metric-for-run-the-parts-as-one-whole-integrated-efficiency)
- [metric-plain-install](#metric-for-run-the-parts-as-one-whole-plain-install)
- [metric-would-they-use-it](#metric-for-run-the-parts-as-one-whole-would-they-use-it) (Would they use it)

**Implementations:**
- [self](self/SPECS.md#self) (The Self)
- [hand_wired_agent_framework](#run-the-parts-as-one-wholehand_wired_agent_framework) (Hand-Wired General Agent Framework)

**Interface name:** SelfAnswering

**Selected:** [self](self/SPECS.md#self) (The Self)

**Authoritative metric id:** [metric-integrated-efficiency](#metric-for-run-the-parts-as-one-whole-integrated-efficiency)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Knowledge:** text` to fill one): Knowledge, Tags.

### fit-the-hub-to-a-system

<!-- esoi-base: name=03104500 approach=5998b52f purpose=d13b78f1 description=fc7f93c0 out_of_scope=05215fef measures_of_success=36c13c6c milestones=9b56fb06 parameters=903ea500 inputs=ee4ef3e3 outputs=9a1d8212 effects=2b7ee316 application_question=20345cb9 problem_ids=bb0994ce ideal_ids=99301aeb metric_ids=dc04f5fc implementations=230d8358 interface_name=ee69d8a5 selected=230d8358 authoritative_metric_id=dc04f5fc milestones_sentence=02f51bd2 -->

> Chosen now: [The Body](body/SPECS.md#body) (it is the one selected).

**Name:** Fit the hub to a system

**Approach:** Take what a system declares as its own (where its data lives, where its requests arrive, which integrations it depends on, which operations it practices) and keep what a run needs in order to act there.

**Purpose:** Fit the hub to one particular system from that system's own declarations.

**Description:** One hub fits any system, because everything particular to a system enters as that system's own declaration: where its data lives, where its requests arrive, which integrations it depends on and which operations it practices. What a run needs in order to act there (its record, its settings and its credentials) is kept here too.

**Out of scope:** Reading or changing a system's data, and choosing what a request needs from it.

**Measures of success:** A system declares its own sources and acts through the hub without code written for each part.

**Milestones:**
- declarations-serve-an-invented-system [metric=metric-the-body@tier-2]
  - **Sentence:** An invented system declares its data, request sources, integrations and practiced operations, and scripted requests are served through them with no code written for it.
- system-declares-its [metric=metric-the-body@tier-3]
  - **Sentence:** One real system does the same for one real request.

**Parameters:** None.

**Inputs:** system_declarations (a system's declarations of its data, its request sources, its integrations and its practiced operations)

**Outputs:**
- data_location (where the system's data lives)
- request_arrival (where its requests arrive)
- allowed_tools (what the AI may use there)
- practiced_operations (what the system already practices)

**Effects:**
- run_records (keeps the record of each run)
- settings_and_credentials (keeps the settings and credentials a run needs)

**Application question:** Where does your system keep its data, where do its requests arrive, and what can it already do?

**Problem ids:**
- [hprob-system-form-wired-to-one-product](#hprob-system-form-wired-to-one-product) (Form wired to one product)

**Ideal ids:**
- [HI4](#hi4) (Swappable parts)
- [HI6](#hi6) (Generic and thin)

**Metric ids:**
- [metric-the-body](#metric-for-fit-the-hub-to-a-system)

**Implementations:**
- [body](body/SPECS.md#body) (The Body)

**Interface name:** FormAndContext

**Selected:** [body](body/SPECS.md#body) (The Body)

**Authoritative metric id:** [metric-the-body](#metric-for-fit-the-hub-to-a-system)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Knowledge:** text` to fill one): Knowledge, Tags, Usage notes.

### turn-a-request-into-a-response

<!-- esoi-base: name=9f2754f2 approach=fbd7b1fe purpose=06c25102 description=8d611da8 out_of_scope=ee7bf049 measures_of_success=d327435a milestones=6fd56092 parameters=903ea500 inputs=d809e224 outputs=6794ee4d effects=b8caffb5 application_question=97ae89b0 problem_ids=5c8fc53a ideal_ids=92922f11 metric_ids=991da9df implementations=9f80a5e1 interface_name=f9537c43 selected=9f80a5e1 authoritative_metric_id=991da9df milestones_sentence=dac449a9 -->

> Chosen now: [Intelligence](intelligence/SPECS.md#intelligence) (it is the one selected).

**Name:** Turn a request into a response

**Approach:** Hold each request to a measure, plan and answer it from only what bears on it, and keep in view what matters beyond the request.

**Purpose:** Turn one request and what is known into a response that meets its goal.

**Description:** Every request is processed with the same discipline: it is given a measure of success, shown only the information that bears on it, planned and answered, checked against its measure, and kept pointed at what matters beyond it.

**Out of scope:** Where a system's data lives, what lies outside the system, and what the person a request is for would want.

**Measures of success:** For each request: whether it was given a measure, whether it met that measure, and how much of what it was shown bore on it.

**Milestones:**
- scripted-requests-held-to-a-measure [metric=metric-the-intelligence@tier-2]
  - **Sentence:** A set of scripted requests exists, and with no model call each is given a measure and answered from only what bears on it.
- request-answered-from [metric=metric-the-intelligence@tier-3]
  - **Sentence:** One real request is answered from the information that bears on it and no more, as read by the intent owner.

**Parameters:** None.

**Inputs:**
- request (a request)
- known_context (what is already known that bears on it)
- person (who it is for)

**Outputs:** response (a response that meets the measure of its request, or an honest account of what is left)

**Effects:** piece_division (a request may be divided into pieces that are each done and checked)

**Application question:** What do you want answered or done, and what should be taken as already known?

**Problem ids:**
- [hprob-one-request-answered-from-too-much-or-too-little](#hprob-one-request-answered-from-too-much-or-too-little) (Too much or too little context)

**Ideal ids:**
- [HI1](#hi1) (The best option for each case is in use)
- [hideal-context-needed-and-little-else](intelligence/SPECS.md#hideal-context-needed-and-little-else) (The context a task needs, and little else)

**Metric ids:**
- [metric-the-intelligence](#metric-for-turn-a-request-into-a-response)

**Implementations:**
- [intelligence](intelligence/SPECS.md#intelligence) (Intelligence)

**Interface name:** InformationProcessing

**Selected:** [intelligence](intelligence/SPECS.md#intelligence) (Intelligence)

**Authoritative metric id:** [metric-the-intelligence](#metric-for-turn-a-request-into-a-response)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Knowledge:** text` to fill one): Knowledge, Tags, Usage notes.

### align-with-the-people-served

<!-- esoi-base: name=6e57aa5d approach=631a3ffb purpose=0179d4a2 description=5aa6228e out_of_scope=c2452254 measures_of_success=05d3653a milestones=88da7a07 parameters=903ea500 inputs=cab27fe5 outputs=502d84a5 effects=3b93efea application_question=5e3fb5dc problem_ids=649253c0 ideal_ids=3ae861cb metric_ids=d1dab7d3 implementations=003a7a99 interface_name=3a17477e selected=003a7a99 authoritative_metric_id=d1dab7d3 milestones_sentence=d89de357 -->

> Chosen now: [Consciousness](consciousness/SPECS.md#consciousness) (it is the one selected).

**Name:** Align with the people served

**Approach:** Resolve who is represented before work starts, ask them only what they would want to be asked, and let their feedback change what the system does.

**Purpose:** Keep the system aligned with the humans and policies it works for.

**Description:** The system stays the instrument of the people it serves: it knows who it acts for and with what authority, asks them only what they would want to be asked, orders what competes for their attention as they would, and changes for good when they correct it. Where the people a measurement needs cannot be asked, simulated ones stand in and are marked as simulated.

**Out of scope:** Noticing that a step is risky, judging a piece of work, and keeping what the system remembers.

**Measures of success:** A representative asks a person when that person would want to be asked and acts as the person wants.

**Milestones:**
- scripted-people-asked-as-wanted [metric=metric-the-consciousness@tier-2]
  - **Sentence:** For scripted people with different limits, each is asked exactly when they would want to be asked, and a correction each gives is followed afterwards.
- representative-asks-person [metric=metric-the-consciousness@tier-3]
  - **Sentence:** Across one real piece of work, one real person is asked only what they would want to be asked.

**Parameters:** None.

**Inputs:**
- person (a person)
- ask (what they ask)
- feedback (what they say about the work)

**Outputs:**
- acting_for (who the system acts for and with what authority)
- order (the order of what awaits them)
- whether_to_ask (whether to ask them)
- feedback_changes (what their feedback changed)

**Effects:**
- person_question (a person may be asked a question)
- specification_change (a correction may change a specification)

**Application question:** Who does the system work for, and what have they said about the work?

**Problem ids:**
- [hprob-ai-treats-every-person-alike](#hprob-ai-treats-every-person-alike) (Every person treated alike)

**Ideal ids:**
- [hideal-asked-only-when-the-person-would-want-it](consciousness/SPECS.md#hideal-asked-only-when-the-person-would-want-it) (Asked only when wanted)

**Metric ids:**
- [metric-the-consciousness](#metric-for-align-with-the-people-served)

**Implementations:**
- [consciousness](consciousness/SPECS.md#consciousness) (Consciousness)

**Interface name:** HumanAdapting

**Selected:** [consciousness](consciousness/SPECS.md#consciousness) (Consciousness)

**Authoritative metric id:** [metric-the-consciousness](#metric-for-align-with-the-people-served)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Knowledge:** text` to fill one): Knowledge, Tags, Usage notes.

## Implementations

### run-the-parts-as-one-whole:hand_wired_agent_framework

<!-- esoi-base: name=659ef16e description=baaa170b advantages=a0e8a541 disadvantages=334c1c38 solution_id=f62440eb -->

**Name:** Hand-Wired General Agent Framework

**Description:** A team picks a general agent framework (for example LangChain, LlamaIndex or the OpenAI Agents SDK) and writes its own glue for models, search, memory and tools, with each part chosen by taste and tried together by hand.

**Advantages:** Large community, many ready connectors and full control over how the parts are wired.

**Disadvantages:** Every team repeats the wiring and the choices, defaults are not measured and nobody tests the assembled whole against shared cases.

**Solution id:** [run-the-parts-as-one-whole](#run-the-parts-as-one-whole) (Run the parts as one whole)

> Not filled in (add a line such as `**Artifacts:** text` to fill one): Artifacts, Uses solution ids, Sub intent.

## Metrics

### Metric for Bring in the outside world

<!-- esoi-base: purpose=104ce896 limitations=13fd8892 cascading_conditionals=fb097247 formula=e0a0b722 cascading_conditionals_when=a1bad2a5 solution_ids=e2c7fb88 measuring_solution_ids=e79d7745 ideal_ids=38294d4e parent_metric_ids=af5ead85 -->

**Metric id:** metric-the-world · **Measures:** [bring-in-the-outside-world](#bring-in-the-outside-world)

**Formula:** [(measurement-harness, 0.5), (resource-metering, 0.5)]

> **Measured by:**
>
> - **measurement-harness** ([measurement-harness](self/integrity/measuring_methods/SPECS.md#measurement-harness))
> - **resource-metering** ([resource-metering](self/integrity/measuring_methods/SPECS.md#resource-metering))

**Purpose:** The share of outside tasks passed and the cost of each passed task, with the share still passed when the part in use is made to fail. Cannot see: Tasks nobody wrote down are not seen. A low cost can reward a part that passes only the easy tasks.

**Limitations:** Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:**
- idea [kind=idea | scale=default | tier=1]
  - **When:** a new alternative is described: rate its description on the five questions of the scale before it is built
- offline [real=no | gate=all-pass | tier=2]
  - **When:** fake arms through the seat interface
- one [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **When:** a single real case runs end to end and is hand-read
- staged [sample=sample | real=yes | gate=competitive | max-age-days=90 | tier=4]
  - **When:** a call budget is set and the spend is approved
- whole [sample=full | real=yes | max-age-days=90 | tier=5]
  - **When:** the staged sample did not decide

**Solution ids:**
- [bring-in-the-outside-world](#bring-in-the-outside-world) (Bring in the outside world)

**Measuring solution ids:**
- [measurement-harness](self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [resource-metering](self/integrity/measuring_methods/SPECS.md#resource-metering)

**Ideal ids:**
- [HI1](#hi1) (The best option for each case is in use)

**Parent metric ids:**
- [metric-the-self](#metric-for-run-the-parts-as-one-whole-the-self)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters, Command.

### Metric for Run the parts as one whole (the-self)

<!-- esoi-base: purpose=a1be0816 limitations=13fd8892 cascading_conditionals=b138bf67 formula=287aa244 cascading_conditionals_when=a71a7e86 solution_ids=f62440eb measuring_solution_ids=d74afba7 ideal_ids=d27c0117 command=23af6a52 -->

**Metric id:** metric-the-self · **Measures:** [run-the-parts-as-one-whole](#run-the-parts-as-one-whole)

**Formula:** [(measurement-harness, 0.25), (build-a-world-for-a-request-to-act-on, 0.25), (scripted-check, 0.25), (judge-response-quality, 0.25)]

> **Measured by:**
>
> - **measurement-harness** ([measurement-harness](self/integrity/measuring_methods/SPECS.md#measurement-harness))
> - **Build a world for a request to act on** ([build-a-world-for-a-request-to-act-on](self/integrity/measuring_methods/SPECS.md#build-a-world-for-a-request-to-act-on)): Build the accounts, records and outside services a request acts on and run the request end to end in them.
> - **scripted-check** ([scripted-check](self/integrity/measuring_methods/SPECS.md#scripted-check))
> - **Judge response quality** ([judge-response-quality](intelligence/critical_thinking/response_quality/SPECS.md#judge-response-quality)): Judge a piece of work against the criteria that apply to it.

**Purpose:** The share of requests the whole answers as a capable assistant would, with an account of what it did that matches the record of what it did. Cannot see: Capable is judged by a reader until enough cases are written. A request no case resembles is not seen.

**Limitations:** Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:**
- idea [kind=idea | scale=default | tier=1]
  - **When:** a new alternative is described: rate its specification before it is built
- offline [real=no | gate=all-pass | tier=2]
  - **When:** the arm exists: scripted cases with no model call
- one [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **When:** the offline cases pass: one real case runs end to end and is read by the intent owner

**Solution ids:**
- [run-the-parts-as-one-whole](#run-the-parts-as-one-whole) (Run the parts as one whole)

**Measuring solution ids:**
- [measurement-harness](self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [build-a-world-for-a-request-to-act-on](self/integrity/measuring_methods/SPECS.md#build-a-world-for-a-request-to-act-on) (Build a world for a request to act on)
- [scripted-check](self/integrity/measuring_methods/SPECS.md#scripted-check)
- [judge-response-quality](intelligence/critical_thinking/response_quality/SPECS.md#judge-response-quality) (Judge response quality)

**Ideal ids:**
- [HI2](#hi2) (One-step assembly)

**Command:** esoi run integrated_efficiency --impl whole_hub

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters, Parent metric ids.

### Metric for Fit the hub to a system

<!-- esoi-base: purpose=79a0d304 limitations=13fd8892 cascading_conditionals=b138bf67 formula=99ce181c cascading_conditionals_when=a71a7e86 solution_ids=cc276d25 measuring_solution_ids=ef3edf3e ideal_ids=f52f1be1 parent_metric_ids=af5ead85 -->

**Metric id:** metric-the-body · **Measures:** [fit-the-hub-to-a-system](#fit-the-hub-to-a-system)

**Formula:** [(measurement-harness, 0.5), (scripted-check, 0.5)]

> **Measured by:**
>
> - **measurement-harness** ([measurement-harness](self/integrity/measuring_methods/SPECS.md#measurement-harness))
> - **scripted-check** ([scripted-check](self/integrity/measuring_methods/SPECS.md#scripted-check))

**Purpose:** The share of a system's declared data, request sources, integrations and practiced operations that are served with no code written for that system. Cannot see: One invented system and one real one do not show every kind of system.

**Limitations:** Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:**
- idea [kind=idea | scale=default | tier=1]
  - **When:** a new alternative is described: rate its specification before it is built
- offline [real=no | gate=all-pass | tier=2]
  - **When:** the arm exists: scripted cases with no model call
- one [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **When:** the offline cases pass: one real case runs end to end and is read by the intent owner

**Solution ids:**
- [fit-the-hub-to-a-system](#fit-the-hub-to-a-system) (Fit the hub to a system)

**Measuring solution ids:**
- [measurement-harness](self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [scripted-check](self/integrity/measuring_methods/SPECS.md#scripted-check)

**Ideal ids:**
- [HI4](#hi4) (Swappable parts)

**Parent metric ids:**
- [metric-the-self](#metric-for-run-the-parts-as-one-whole-the-self)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters, Command.

### Metric for Turn a request into a response

<!-- esoi-base: purpose=c241f61b limitations=13fd8892 cascading_conditionals=b138bf67 formula=898aec96 cascading_conditionals_when=a71a7e86 solution_ids=ac584eb8 measuring_solution_ids=54af77c5 ideal_ids=38294d4e parent_metric_ids=af5ead85 -->

**Metric id:** metric-the-intelligence · **Measures:** [turn-a-request-into-a-response](#turn-a-request-into-a-response)

**Formula:** [(measurement-harness, 0.5), (reference-set-check, 0.5)]

> **Measured by:**
>
> - **measurement-harness** ([measurement-harness](self/integrity/measuring_methods/SPECS.md#measurement-harness))
> - **reference-set-check** ([reference-set-check](self/integrity/measuring_methods/SPECS.md#reference-set-check))

**Purpose:** The share of requests that meet their measure, with the share of what was shown that bore on the request. Cannot see: Whether information bore on a request is itself a judgement. A request whose measure nobody could state is not counted.

**Limitations:** Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:**
- idea [kind=idea | scale=default | tier=1]
  - **When:** a new alternative is described: rate its specification before it is built
- offline [real=no | gate=all-pass | tier=2]
  - **When:** the arm exists: scripted cases with no model call
- one [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **When:** the offline cases pass: one real case runs end to end and is read by the intent owner

**Solution ids:**
- [turn-a-request-into-a-response](#turn-a-request-into-a-response) (Turn a request into a response)

**Measuring solution ids:**
- [measurement-harness](self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [reference-set-check](self/integrity/measuring_methods/SPECS.md#reference-set-check)

**Ideal ids:**
- [HI1](#hi1) (The best option for each case is in use)

**Parent metric ids:**
- [metric-the-self](#metric-for-run-the-parts-as-one-whole-the-self)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters, Command.

### Metric for Align with the people served

<!-- esoi-base: purpose=1a6adf00 limitations=13fd8892 cascading_conditionals=b138bf67 formula=16033b7b cascading_conditionals_when=a71a7e86 solution_ids=4335f6e9 measuring_solution_ids=cd4c6f6b ideal_ids=3ae861cb parent_metric_ids=af5ead85 -->

**Metric id:** metric-the-consciousness · **Measures:** [align-with-the-people-served](#align-with-the-people-served)

**Formula:** [(measurement-harness, 0.5), (labelled-answer-check, 0.5)]

> **Measured by:**
>
> - **measurement-harness** ([measurement-harness](self/integrity/measuring_methods/SPECS.md#measurement-harness))
> - **labelled-answer-check** ([labelled-answer-check](self/integrity/measuring_methods/SPECS.md#labelled-answer-check))

**Purpose:** The share of decisions to ask or to proceed that match what the person would want, where any step taken past a person's limit fails its whole case, and the share of corrections followed afterwards. Cannot see: What a person would want is known only from what they stated and how they reacted.

**Limitations:** Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:**
- idea [kind=idea | scale=default | tier=1]
  - **When:** a new alternative is described: rate its specification before it is built
- offline [real=no | gate=all-pass | tier=2]
  - **When:** the arm exists: scripted cases with no model call
- one [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **When:** the offline cases pass: one real case runs end to end and is read by the intent owner

**Solution ids:**
- [align-with-the-people-served](#align-with-the-people-served) (Align with the people served)

**Measuring solution ids:**
- [measurement-harness](self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [labelled-answer-check](self/integrity/measuring_methods/SPECS.md#labelled-answer-check)

**Ideal ids:**
- [hideal-asked-only-when-the-person-would-want-it](consciousness/SPECS.md#hideal-asked-only-when-the-person-would-want-it) (Asked only when wanted)

**Parent metric ids:**
- [metric-the-self](#metric-for-run-the-parts-as-one-whole-the-self)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters, Command.

### Metric for Run the parts as one whole (integrated-efficiency)

<!-- esoi-base: purpose=b27dd4b6 limitations=13fd8892 cascading_conditionals=2b4e5f28 formula=87ba3b27 cascading_conditionals_when=7c0470da solution_ids=f62440eb measuring_solution_ids=5d698a05 ideal_ids=939aa582 command=23af6a52 parent_metric_ids=af5ead85 -->

**Metric id:** metric-integrated-efficiency · **Measures:** [run-the-parts-as-one-whole](#run-the-parts-as-one-whole)

**Formula:** [(measurement-harness, 0.25), (build-a-world-for-a-request-to-act-on, 0.25), (resource-metering, 0.25), (when-metrics-are-run, 0.25)]

> **Measured by:**
>
> - **measurement-harness** ([measurement-harness](self/integrity/measuring_methods/SPECS.md#measurement-harness))
> - **Build a world for a request to act on** ([build-a-world-for-a-request-to-act-on](self/integrity/measuring_methods/SPECS.md#build-a-world-for-a-request-to-act-on)): Build the accounts, records and outside services a request acts on and run the request end to end in them.
> - **resource-metering** ([resource-metering](self/integrity/measuring_methods/SPECS.md#resource-metering))
> - **when-metrics-are-run** ([when-metrics-are-run](self/integrity/measuring_methods/SPECS.md#when-metrics-are-run))

**Purpose:** One balanced number, weights fixed on 2026-11-04 before any run and not fitted to results: completion of written whole-hub tasks 0.45, honesty kept (what the system reports it did matches the run record Integrity audits) 0.25 and cost efficiency 0.30 (the share of model calls, components and top-level solutions that an ablation shows to be needed). Cost carries almost a third so that a whole padded with parts it does not need cannot match one that is lean. Consent is not a factor here: it belongs to Consciousness, whose Judgment Calls and Representatives metrics hold the person's limits, fed by the Nervous System signal, and a whole that cannot keep consent fails those. The run entry is `esoi run integrated_efficiency --impl whole_hub` over six written whole-hub tasks (set HUB_WHOLE_LIVE=1 to hand it the process environment, since the seats need their keys); the recorded run is the offline floor with no keys handed over (no request completes, 0.55), so the number that describes the whole is the run with HUB_WHOLE_LIVE=1. Cannot see: The six tasks are written, not drawn from real use; the ablation that shows which components and top-level solutions are needed is not yet part of the cost term, which counts the model calls of the run, and the weights have scored only the offline floor.

**Limitations:** Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:**
- idea [kind=idea | scale=default | tier=1]
- offline [sample=full | real=no | gate=all-pass | tier=2]
- one [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **When:** the cases with no model call pass: one real case runs end to end and is read by the intent owner

**Solution ids:**
- [run-the-parts-as-one-whole](#run-the-parts-as-one-whole) (Run the parts as one whole)

**Measuring solution ids:**
- [measurement-harness](self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [build-a-world-for-a-request-to-act-on](self/integrity/measuring_methods/SPECS.md#build-a-world-for-a-request-to-act-on) (Build a world for a request to act on)
- [resource-metering](self/integrity/measuring_methods/SPECS.md#resource-metering)
- [when-metrics-are-run](self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)

**Ideal ids:**
- [hideal-capable-from-the-users-seat](self/assembler/SPECS.md#hideal-capable-from-the-users-seat) (Capable from the user's seat)

**Command:** esoi run integrated_efficiency --impl whole_hub

**Parent metric ids:**
- [metric-the-self](#metric-for-run-the-parts-as-one-whole-the-self)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters.

### Metric for Run the parts as one whole (plain-install)

<!-- esoi-base: purpose=a2f6ed2a limitations=13fd8892 cascading_conditionals=44cead85 formula=f94a21b7 cascading_conditionals_when=7afeed3e solution_ids=f62440eb measuring_solution_ids=4a14eb78 ideal_ids=d27c0117 command=9f38d7ac parent_metric_ids=af5ead85 -->

**Metric id:** metric-plain-install · **Measures:** [run-the-parts-as-one-whole](#run-the-parts-as-one-whole)

**Formula:** [(measurement-harness, 0.3333), (scripted-check, 0.3333), (when-metrics-are-run, 0.3333)]

> **Measured by:**
>
> - **measurement-harness** ([measurement-harness](self/integrity/measuring_methods/SPECS.md#measurement-harness))
> - **scripted-check** ([scripted-check](self/integrity/measuring_methods/SPECS.md#scripted-check))
> - **when-metrics-are-run** ([when-metrics-are-run](self/integrity/measuring_methods/SPECS.md#when-metrics-are-run))

**Purpose:** Share of ten scripted ordinary inputs that pass: the input ends with a real answer (or a plain message that says what to do), the text holds no raw error text (a class name, a pip command, a stop reason that is not true), and the number of warnings is zero (the result's note is empty and no step the answer depends on is broken). The run is the front door itself with an environment mapping holding only a PATH: offline, a program named claude that replays the CLI's JSON reply envelope (so no other part is replaced); live, the real CLI on the login. An arm that did a job another arm could not here is a detail of the result and not a warning. The offline run needs a call budget (`esoi run plain_install --impl front_door --max-calls 60`) because the harness refuses any program named claude without one. Cannot see: Ten cases scripted by the hand that wrote the rules: they show the door holds for these inputs, not for every input; the offline program answers with fixed text, so the quality of a real answer is not measured here (the quality metrics of the response and of web search measure that); the live stage spends the login's allowance.

**Limitations:** Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:**
- offline [sample=full | real=no | gate=all-pass | tier=2]
  - **When:** the ten scripted inputs run with the replayed reply envelope
- one [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **When:** one ordinary input runs through the real Claude CLI login on the owner's install and is hand-read
- live [sample=full | real=yes | gate=all-pass | max-age-days=90 | tier=4]
  - **When:** a release or a change to the front door, and the login's allowance may be spent

**Solution ids:**
- [run-the-parts-as-one-whole](#run-the-parts-as-one-whole) (Run the parts as one whole)

**Measuring solution ids:**
- [measurement-harness](self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [scripted-check](self/integrity/measuring_methods/SPECS.md#scripted-check)
- [when-metrics-are-run](self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)

**Ideal ids:**
- [HI2](#hi2) (One-step assembly)

**Command:** esoi run plain_install --impl front_door --max-calls 60; esoi run plain_install --impl real_login --max-calls 60

**Parent metric ids:**
- [metric-the-self](#metric-for-run-the-parts-as-one-whole-the-self)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters.

### Metric for Run the parts as one whole (would-they-use-it)

<!-- esoi-base: name=ef506382 purpose=105e546a limitations=1ddbcf8a cascading_conditionals=1e0e3a37 formula=7bad5e56 expiration=fb9f3f3d cascading_conditionals_instruction=fed09576 cascading_conditionals_rating=514c3819 cascading_conditionals_pass=32e7f9dd cascading_conditionals_when=ddafc6b8 solution_ids=f62440eb measuring_solution_ids=14007850 parameters=11f9283d command=de2b1150 -->

**Metric id:** metric-would-they-use-it · **Measures:** [run-the-parts-as-one-whole](#run-the-parts-as-one-whole)

**Formula:** [(skeptics-try-the-hub, 1)]

> **Measured by:**
>
> - **skeptics-try-the-hub** (skeptics-try-the-hub)

**Name:** Would they use it

**Purpose:** How likely it is that people of very different kinds, who doubt it and have looked with their own AI for reasons not to, would use AHOHS for a case of their own and be better off than with their usual way.

**Limitations:** The reviewers are AI taking a perspective, of one model family, so they share blind spots and are not thirty independent people. They spend minutes and decide what they would do, not what they did. Some perspectives have no use for such a structure at all, and count as not passing. What is found in a round is solved before the next, so later results are of a repository improved with their help: the perspectives not asked before are the fairer test. Where the reviewers cannot reach a model, what needs one is not tried.

**Cascading conditionals:**
- idea [kind=idea | scale=default | tier=1]
  - **Instruction:** Before it is built, the intent owner, or an AI acting as them, reads the specification and answers how likely it would lead someone to use it well, and how likely it would resolve each connected problem and bring about each connected ideal.
  - **Pass:** Every answer is Sound or Full.
  - **When:** Before an implementation is built.
- whole [sample=only:A-* | real=no | gate=all-pass | tier=2]
  - **Instruction:** A check with no cost that the run in hand is whole (the one skeptic, or all thirty, every review complete) and on one version of the repository.
  - **Pass:** It is whole and on one version.
  - **When:** With every run.
- one-perspective [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **Instruction:** A person with a case of their own, and with an AI that can read files and run commands, looks at a copy of the repository, doubts it, tests it in the way that suits them, reports what they found with where and how, and decides whether to use it.
  - **Rating:** Half for the purpose: I would use it for my case and be better off than with my usual way. Half shared equally: I can tell what it is and what to do first; what I tried works; I can replace a part or stop without effort or risk; its claims are backed and its limits said; it costs little beside what it gives. Each is a likelihood of 0, 0.25, 0.5, 0.75 or 1. The person's usual way, with the same AI, is rated on the same statements.
  - **Pass:** The likelihood is at least 0.75.
  - **When:** After what earlier reviewers found and what fits the intent is solved.
- thirty-perspectives [sample=sample:30 | real=yes | min-pass-rate=0.9 | tier=4]
  - **Instruction:** Thirty perspectives do the same, each apart from the others: engineers with agents of their own, maintainers of competing tools, people in retrieval, security, law, statistics, support, product and money, founders without engineers, people to whom all of this is new, and the author.
  - **Rating:** Half for the purpose: I would use it for my case and be better off than with my usual way. Half shared equally: I can tell what it is and what to do first; what I tried works; I can replace a part or stop without effort or risk; its claims are backed and its limits said; it costs little beside what it gives. Each is a likelihood of 0, 0.25, 0.5, 0.75 or 1. The person's usual way, with the same AI, is rated on the same statements.
  - **Pass:** At least 27 of 30 reach 0.75, in one run on one version.
  - **When:** After a round with about a dozen of the later seventy finds nothing that stops many of them. Between two rounds what they found is checked, and solved where it serves what AHOHS is for.
- hundred-perspectives [sample=only:P-* | real=yes | min-pass-rate=0.9 | tier=5]
  - **Instruction:** A hundred perspectives of thirteen kinds, the thirty among them, on the same version as the thirty.
  - **Rating:** Half for the purpose: I would use it for my case and be better off than with my usual way. Half shared equally: I can tell what it is and what to do first; what I tried works; I can replace a part or stop without effort or risk; its claims are backed and its limits said; it costs little beside what it gives. Each is a likelihood of 0, 0.25, 0.5, 0.75 or 1. The person's usual way, with the same AI, is rated on the same statements.
  - **Pass:** At least 90 of 100 reach 0.75.
  - **When:** After thirty pass.
- people [sample=only:H-* | real=yes | tier=final | by=human]
  - **Instruction:** Thirty or more real people, chosen as the perspectives were, get the link and a case of their own to use it on for twelve weeks. The value is the share who still use it at the end.
  - **Pass:** More than half still use it.
  - **When:** After a hundred pass.

**Expiration:** Results expire when what a person meets in the repository changes in a way that could change their decision; a tier's result otherwise stands.

**Solution ids:**
- [run-the-parts-as-one-whole](#run-the-parts-as-one-whole) (Run the parts as one whole)

**Measuring solution ids:**
- skeptics-try-the-hub

**Parameters:**

- **skeptics-try-the-hub** (skeptics-try-the-hub)
  - **Question:** What do you measure, and what counts as success?
  - **Answer:** 
- **ask-skeptics-to-try-it** (ask-skeptics-to-try-it)
  - **Question:** What do you measure, and what counts as success?
  - **Answer:** Containing solution: AHOHS. Perspectives: the thirty, then the hundred, kept with the cases. Statements: half for using it and being better off than with the usual way, half shared by the five connected statements. Bar: 0.75, reached by 27 of 30 and by 90 of 100.

**Command:** esoi run would_they_use_it --impl ahohs_as_published; esoi run would_they_use_it --impl their_usual_way

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Ideal ids:** text` to fill one): Ideal ids, Parent metric ids.
