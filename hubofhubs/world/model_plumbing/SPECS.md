# Specifications of model_plumbing

**Model Plumbing**
*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Parent intent: [The World](../SPECS.md#world)

## Intent

### model_plumbing

<!-- esoi-base: name=84f7f436 vision_statement=bf15636e opportunities=cb74ef90 solution_coherence=283ffeca implements=b6c95c58 artifacts=af493b85 disadvantages=40c72582 advantages=d4ee7b40 description=017f5c91 -->

**Name:** Model Plumbing

**Vision statement:** Every part asks a model through one path: the tier is chosen by measurement and the vendor behind it can change without any part noticing.

**Opportunities:** New models, vendors and prices appear outside the system, so the tier choice and the vendor adapters are improved by what is measured about them and not by what was configured once.

**Solution coherence:** Model Plumbing is how every part asks a model. Model Tier Chooser picks, per tier, the model that did the most passing work per unit of cost. Vendor Model Caller asks that vendor and steps to the next provider when one fails.

**Implements:** [send-model-calls-through-one-path](../SPECS.md#send-model-calls-through-one-path) (Send model calls through one path)

**Artifacts:**
- [hubofhubs/world/model_plumbing/via_vendor.py](via_vendor.py)

**Disadvantages:** Needs a vendor arm and, for a tier name, the chooser's measurements.

**Advantages:** A consumer needs no model object of its own; cost and failover are chosen once.

**Description:** Asking a model through one measured path. Asks the vendor the hub assembled with the model the tier chooser measured best for the tier, a model id used as given, and spends the goal record's model calls.

> Not filled in (add a line such as `**Solution diagram:** text` to fill one): Solution diagram.

## Problems

### hprob-every-part-picks-its-own-model

<!-- esoi-base: name=8ac095ba description=c94d7fb2 who_has_it=ad2197d4 significance=bc9f5aac impediment=803a54e7 workarounds=4d078b75 solution_ids=91f65627 ideal_ids=7eb5f03d parent_problem_ids=bc98d611 -->

**Name:** Every part picks its own model

**Description:** When each part that needs a model chooses and calls it its own way, tier choice, cost and failover are repeated in each part and drift apart.

**Who has it:** Teams whose parts all call models.

**Significance:** A price or vendor change then needs a change in every part.

**Impediment:** Models, prices and failures change weekly, and each part sees only its own calls.

**Workarounds:** A model name written into each part.

**Solution ids:**
- [send-model-calls-through-one-path](../SPECS.md#send-model-calls-through-one-path) (Send model calls through one path)
- [choose-a-model-for-each-tier](model_tier_chooser/SPECS.md#choose-a-model-for-each-tier) (Choose a model for each tier)
- [call-a-vendors-model](vendor_model_caller/SPECS.md#call-a-vendors-model) (Call a vendor's model)

**Ideal ids:**
- [HI4](../../SPECS.md#hi4) (Swappable parts)
- [HI1](../../SPECS.md#hi1) (The best option for each case is in use)

**Parent problem ids:**
- [HP4](../../SPECS.md#hp4) (Wired to one hub)

> Not filled in (add a line such as `**Constraints:** text` to fill one): Constraints.

### hprob-prompts-written-by-hand

<!-- esoi-base: name=c204af21 description=86e2a854 who_has_it=f24c8a6d significance=24b7d517 impediment=73cc634f constraints=111377ac workarounds=d1b10083 solution_ids=3c4a1be5 ideal_ids=d5456260 parent_problem_ids=bc98d611 -->

**Name:** Prompts written by hand at each call site

**Description:** When each call site writes its own prompt text, the same parts (the question, what each value means, how sure the model is, the reply shape) are written again in each, in different words, and none of them can be rated or improved with the others.

**Who has it:** Anyone who builds on the hub and anyone who improves a prompt.

**Significance:** A better way of asking reaches only the prompt it was written in, and a prompt that omits a slot or a risk is found only when a reply breaks.

**Impediment:** A prompt is quick to write as a string, and its parts do not look like a specification.

**Constraints:** A prompt must still be able to add what only its own purpose needs.

**Workarounds:** Shared rule constants and a registry of prompt templates.

**Solution ids:**
- [form-a-prompt-from-its-solution](solution_prompts/SPECS.md#form-a-prompt-from-its-solution) (Form a prompt from its solution)
- [write-a-prompt-solution-spec](solution_prompts/SPECS.md#write-a-prompt-solution-spec) (Write a prompt solution spec)
- [read-how-sure-a-person-is-from-their-words](../../intelligence/critical_thinking/esoi_application/SPECS.md#read-how-sure-a-person-is-from-their-words) (Read how sure a person is from their words)
- [brief-a-worker-session](solution_prompts/SPECS.md#brief-a-worker-session) (Brief a worker session)
- [group-overlapping-topic-cards](../../intelligence/subconscious/local_file_context/cards_from_files/SPECS.md#group-overlapping-topic-cards) (Group overlapping topic cards)
- [write-search-queries-for-a-task](../../intelligence/subconscious/context_retriever/SPECS.md#write-search-queries-for-a-task) (Write search queries for a task)
- [write-keyword-queries-for-a-task](../../intelligence/subconscious/context_retriever/SPECS.md#write-keyword-queries-for-a-task) (Write keyword queries for a task)
- [choose-relevant-candidates-for-a-task](../../intelligence/subconscious/context_retriever/SPECS.md#choose-relevant-candidates-for-a-task) (Choose relevant candidates for a task)
- [describe-what-a-task-touches](../../intelligence/subconscious/context_retriever/SPECS.md#describe-what-a-task-touches) (Describe what a task touches)
- [find-what-records-say-about-a-need](../../intelligence/subconscious/context_retriever/SPECS.md#find-what-records-say-about-a-need) (Find what records say about a need)
- [judge-a-claim-against-evidence](../../intelligence/critical_thinking/decision_check/SPECS.md#judge-a-claim-against-evidence) (Judge a claim against evidence)
- [form-a-compact-prompt-from-its-solution](solution_prompts/SPECS.md#form-a-compact-prompt-from-its-solution) (Form a compact prompt from its solution)

**Ideal ids:**
- [hideal-every-prompt-is-a-solution](#hideal-every-prompt-is-a-solution) (Every prompt is a solution)

**Parent problem ids:**
- [HP4](../../SPECS.md#hp4) (Wired to one hub)

### hprob-prompt-knowledge-all-or-nothing

<!-- esoi-base: name=64d2ac7a description=e1a63d6d who_has_it=a3f62467 significance=6f961d85 impediment=e42cdc51 constraints=b1c665c7 workarounds=365095ce solution_ids=78e73c7f ideal_ids=303df38e parent_problem_ids=9987dfe9 -->

**Name:** Prompt knowledge is all or nothing

**Description:** Knowledge for a prompt is either left out or put in whole, so a prompt with a few lessons is fine and a prompt with hundreds either grows without bound or loses them.

**Who has it:** Prompts whose solution keeps lessons over time.

**Significance:** Cost and noise rise with every lesson recorded, which discourages recording them.

**Impediment:** The few-item case and the thousand-item case look like different problems and are handled by different code.

**Constraints:** The few-item case must not slow down.

**Workarounds:** Trimming a prompt by hand when it grows.

**Solution ids:**
- [select-knowledge-for-a-slot](solution_prompts/SPECS.md#select-knowledge-for-a-slot) (Select knowledge for a slot)

**Ideal ids:**
- [hideal-prompt-knowledge-fits-the-slot](#hideal-prompt-knowledge-fits-the-slot) (Prompt knowledge fits the slot)

**Parent problem ids:**
- [hprob-context-too-broad-or-missing](../../intelligence/subconscious/SPECS.md#hprob-context-too-broad-or-missing) (Context too broad or missing)

### hprob-prompt-quality-unrated

<!-- esoi-base: name=8ac0964f description=8fad01b5 who_has_it=e5c87dc3 significance=a8dc300a impediment=f9060de2 constraints=ff07061b workarounds=c67bafbb solution_ids=53c95f97 ideal_ids=1d0a6cfe parent_problem_ids=e761637b -->

**Name:** Prompt quality is unrated

**Description:** A prompt is judged by whether the one reply seen worked, so a prompt that leaves a slot unexplained, grows past its budget or is never read by a rater passes unnoticed.

**Who has it:** Agents and owners who change prompts.

**Significance:** Nobody can say whether a changed prompt is better, so changes are made by feel.

**Impediment:** Rating a prompt needs both cheap checks and a judgement, and no standard says which comes first.

**Constraints:** A rating must use ESOI's defined levels and never a bare number.

**Workarounds:** Reading the prompt over before a release.

**Solution ids:**
- [rate-a-prompt-solution](solution_prompts/SPECS.md#rate-a-prompt-solution) (Rate a prompt solution)

**Ideal ids:**
- [hideal-prompt-quality-known-before-use](#hideal-prompt-quality-known-before-use) (Prompt quality known before use)

**Parent problem ids:**
- [hprob-goal-not-turned-into-a-metric](../../intelligence/critical_thinking/SPECS.md#hprob-goal-not-turned-into-a-metric) (Goal not turned into a metric)

### hprob-prompt-data-unnamed

<!-- esoi-base: name=101448c7 description=a41a4c92 who_has_it=9bdd3a43 significance=e58efc56 impediment=8f8a7350 constraints=4c85112e workarounds=1f2684b9 solution_ids=cb10b744 ideal_ids=ceac2c01 parent_problem_ids=f1d33b65 -->

**Name:** Prompt data is an unnamed blob

**Description:** Data that reaches a prompt as text pasted into a string has no name, no source and no certainty, so the prompt cannot say what it is, and a new source means a change to the prompt's code.

**Who has it:** Anyone who adds a data source to a prompt.

**Significance:** The model cannot tell data from instruction, and nothing records where a value came from.

**Impediment:** Pasting text is the shortest way to give a prompt data.

**Constraints:** Large sources must not slow or swell a prompt that needs little.

**Workarounds:** Wrapping text in tags by hand.

**Solution ids:**
- [get-the-data-for-named-slots](solution_prompts/SPECS.md#get-the-data-for-named-slots) (Get the data for named slots)

**Ideal ids:**
- [hideal-every-datum-has-a-name-and-source](#hideal-every-datum-has-a-name-and-source) (Every datum has a name and a source)

**Parent problem ids:**
- [hprob-prompts-written-by-hand](#hprob-prompts-written-by-hand) (Prompts written by hand at each call site)

### hprob-migration-loses-instructions

<!-- esoi-base: name=7afc354a description=f9fa9404 who_has_it=e8aadf26 significance=8a634e7a impediment=2dc17eba constraints=68c32d01 workarounds=a8b3bf79 solution_ids=2d24511f ideal_ids=f25d56d7 parent_problem_ids=f1d33b65 -->

**Name:** Migration loses instructions

**Description:** When a prompt is rebuilt from a specification, a rule written only in the old text is dropped without anyone noticing, and the new prompt reads well while doing the job worse.

**Who has it:** Whoever moves a prompt into a solution.

**Significance:** Quality falls on cases nobody ran, and the rule is gone from the system.

**Impediment:** A sentence of an old prompt does not say whether it is a rule, an instruction for one call or a format.

**Constraints:** The old prompt must keep working until the new one is proven.

**Workarounds:** Reading both prompts side by side.

**Solution ids:**
- [migrate-a-prompt-to-a-solution](solution_prompts/SPECS.md#migrate-a-prompt-to-a-solution) (Migrate a prompt to a solution)

**Ideal ids:**
- [hideal-migration-loses-nothing](#hideal-migration-loses-nothing) (Migration loses nothing)

**Parent problem ids:**
- [hprob-prompts-written-by-hand](#hprob-prompts-written-by-hand) (Prompts written by hand at each call site)

## Ideals

### hideal-every-prompt-is-a-solution

<!-- esoi-base: name=02805c29 principle=ad103764 state_description=8eb99ed9 hints_of_measurement=ba93cdba problem_ids=f1d33b65 solution_ids=3c4a1be5 parent_ideal_ids=f52f1be1 -->

**Name:** Every prompt is a solution

**Principle:** A prompt is the application of a solution, so it has the solution's purpose, interface, risks and metric, and nothing about it is written twice.

**State description:** You open any prompt of the system and find a solution record: its question, its slots with what each means, its risks and its rating. Changing how the system asks changes one record, and every prompt that specializes the core asks better.

**Hints of measurement:** Every model call site names a prompt solution that specializes the core, and the share of prompt text written by hand is zero.

**Problem ids:**
- [hprob-prompts-written-by-hand](#hprob-prompts-written-by-hand) (Prompts written by hand at each call site)

**Solution ids:**
- [form-a-prompt-from-its-solution](solution_prompts/SPECS.md#form-a-prompt-from-its-solution) (Form a prompt from its solution)
- [write-a-prompt-solution-spec](solution_prompts/SPECS.md#write-a-prompt-solution-spec) (Write a prompt solution spec)
- [read-how-sure-a-person-is-from-their-words](../../intelligence/critical_thinking/esoi_application/SPECS.md#read-how-sure-a-person-is-from-their-words) (Read how sure a person is from their words)
- [brief-a-worker-session](solution_prompts/SPECS.md#brief-a-worker-session) (Brief a worker session)
- [group-overlapping-topic-cards](../../intelligence/subconscious/local_file_context/cards_from_files/SPECS.md#group-overlapping-topic-cards) (Group overlapping topic cards)
- [write-search-queries-for-a-task](../../intelligence/subconscious/context_retriever/SPECS.md#write-search-queries-for-a-task) (Write search queries for a task)
- [write-keyword-queries-for-a-task](../../intelligence/subconscious/context_retriever/SPECS.md#write-keyword-queries-for-a-task) (Write keyword queries for a task)
- [choose-relevant-candidates-for-a-task](../../intelligence/subconscious/context_retriever/SPECS.md#choose-relevant-candidates-for-a-task) (Choose relevant candidates for a task)
- [describe-what-a-task-touches](../../intelligence/subconscious/context_retriever/SPECS.md#describe-what-a-task-touches) (Describe what a task touches)
- [find-what-records-say-about-a-need](../../intelligence/subconscious/context_retriever/SPECS.md#find-what-records-say-about-a-need) (Find what records say about a need)
- [judge-a-claim-against-evidence](../../intelligence/critical_thinking/decision_check/SPECS.md#judge-a-claim-against-evidence) (Judge a claim against evidence)
- [form-a-compact-prompt-from-its-solution](solution_prompts/SPECS.md#form-a-compact-prompt-from-its-solution) (Form a compact prompt from its solution)

**Parent ideal ids:**
- [HI4](../../SPECS.md#hi4) (Swappable parts)

### hideal-prompt-knowledge-fits-the-slot

<!-- esoi-base: name=268ffd15 principle=a1abec14 state_description=f3483bdf hints_of_measurement=cf2a62a6 problem_ids=d1f725e5 solution_ids=78e73c7f parent_ideal_ids=b53ec256 -->

**Name:** Prompt knowledge fits the slot

**Principle:** Each parameter or input is asked about with the knowledge that bears on it, and the cost of a prompt does not depend on how much knowledge exists.

**State description:** A prompt with no recorded lessons is as light as ever, one with a few shows them all, and one with thousands shows the handful that bear on this request and slot.

**Hints of measurement:** At or below the threshold no retrieval runs; above it the prompt holds at most the limit and the items a person wrote come first.

**Problem ids:**
- [hprob-prompt-knowledge-all-or-nothing](#hprob-prompt-knowledge-all-or-nothing) (Prompt knowledge is all or nothing)

**Solution ids:**
- [select-knowledge-for-a-slot](solution_prompts/SPECS.md#select-knowledge-for-a-slot) (Select knowledge for a slot)

**Parent ideal ids:**
- [hideal-context-needed-and-little-else](../../intelligence/SPECS.md#hideal-context-needed-and-little-else) (The context a task needs, and little else)

### hideal-prompt-quality-known-before-use

<!-- esoi-base: name=9155fe8e principle=5d8311c8 state_description=e95a8968 hints_of_measurement=d2de3543 problem_ids=5870ed1c solution_ids=53c95f97 parent_ideal_ids=f52f1be1 -->

**Name:** Prompt quality known before use

**Principle:** A prompt is rated, cheaply first and then by judgement, before it is relied on.

**State description:** You see for each prompt which checks pass, what it costs in tokens and how likely it is to reach its purpose, each in defined levels with a reason.

**Hints of measurement:** Every prompt solution has deterministic check results and an ESOI Tier 1 rating that counts only while its spec is unchanged.

**Problem ids:**
- [hprob-prompt-quality-unrated](#hprob-prompt-quality-unrated) (Prompt quality is unrated)

**Solution ids:**
- [rate-a-prompt-solution](solution_prompts/SPECS.md#rate-a-prompt-solution) (Rate a prompt solution)

**Parent ideal ids:**
- [HI4](../../SPECS.md#hi4) (Swappable parts)

### hideal-every-datum-has-a-name-and-source

<!-- esoi-base: name=40a100b8 principle=698c8658 state_description=20c1dd53 hints_of_measurement=a68e7abe problem_ids=1719d3e2 solution_ids=cb10b744 parent_ideal_ids=d5456260 -->

**Name:** Every datum has a name and a source

**Principle:** Every value in a prompt is a named slot whose source is known: given, or supplied by a solution that declares it.

**State description:** You read a prompt and see each value labeled by its slot, and the spec says where each came from. Adding a source means specifying a solution that outputs the slot.

**Hints of measurement:** No slot of a formed prompt is unnamed, and each carries its provenance.

**Problem ids:**
- [hprob-prompt-data-unnamed](#hprob-prompt-data-unnamed) (Prompt data is an unnamed blob)

**Solution ids:**
- [get-the-data-for-named-slots](solution_prompts/SPECS.md#get-the-data-for-named-slots) (Get the data for named slots)

**Parent ideal ids:**
- [hideal-every-prompt-is-a-solution](#hideal-every-prompt-is-a-solution) (Every prompt is a solution)

### hideal-migration-loses-nothing

<!-- esoi-base: name=46f09399 principle=b2db9267 state_description=9f783883 hints_of_measurement=384da565 problem_ids=5395782c solution_ids=2d24511f parent_ideal_ids=d5456260 -->

**Name:** Migration loses nothing

**Principle:** Every instruction of an old prompt lives on in exactly one place of its solution, and the new prompt does the job at least as well.

**State description:** You move a prompt and see a table: each of its sentences, where it went and why, with the old and new scores side by side. Changing a field later reruns the checks.

**Hints of measurement:** No unit without a home, a paired difference of zero or more, and a digest that triggers the checks.

**Problem ids:**
- [hprob-migration-loses-instructions](#hprob-migration-loses-instructions) (Migration loses instructions)

**Solution ids:**
- [migrate-a-prompt-to-a-solution](solution_prompts/SPECS.md#migrate-a-prompt-to-a-solution) (Migrate a prompt to a solution)

**Parent ideal ids:**
- [hideal-every-prompt-is-a-solution](#hideal-every-prompt-is-a-solution) (Every prompt is a solution)
