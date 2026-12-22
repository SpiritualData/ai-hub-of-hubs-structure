# Specifications of hands

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [The Body](../SPECS.md#body)

## Problems

### HP7

<!-- esoi-base: name=bf174f78 description=1263cfc2 who_has_it=a761baeb significance=67c1e55d impediment=ecf0b305 workarounds=6eb219df solution_ids=c35197ef ideal_ids=939b99c1 parent_problem_ids=1b618055 -->

**Name:** App connections rebuilt by every product

**Description:** Many products rebuild each app connection (calendar, drive, notes, chat) with their own screen, storage and tool code, so a new app costs code in every layer and often arrives months after hubs list it.

**Who has it:** Teams whose users want their own apps connected to an AI.

**Significance:** Users get the apps a team had time to wire, not the apps they use, and each connection is a new place for credentials to leak.

**Impediment:** Each app has its own sign-in, scopes and tools, and a user's credentials must never reach another user's turns.

**Workarounds:** Hand-written adapters per app; integration hubs that expose many apps as MCP tools but leave the connect screen, credential storage and consent to each product.

**Solution ids:**
- [make-integrations-accessible-to-the-ai](#make-integrations-accessible-to-the-ai) (Make integrations accessible to the AI)

**Ideal ids:**
- [HI2](../../SPECS.md#hi2) (One-step assembly)
- [HI4](../../SPECS.md#hi4) (Swappable parts)
- [HI6](../../SPECS.md#hi6) (Generic and thin)

**Parent problem ids:**
- [HP1](../../SPECS.md#hp1) (Parts re-glued by every team)

> Not filled in (add a line such as `**Constraints:** text` to fill one): Constraints.

### hprob-one-integration-needs-several-hubs

<!-- esoi-base: name=0ea36179 description=427043df who_has_it=c7f2a7ec significance=dbc94bf1 impediment=0dc45944 workarounds=f34fca75 solution_ids=c35197ef ideal_ids=c059520f parent_problem_ids=b24cc6ba -->

**Name:** One integration needs several hubs

**Description:** An app connection (a calendar, a drive, a chat) is often served better by several hubs combined than by any one, but a product usually wires a single hub and hand-writes the rest.

**Who has it:** Teams whose users connect their own apps to an AI.

**Significance:** The user gets the part of the app one hub exposes, and every gap becomes new code in the product.

**Impediment:** Each hub has its own sign-in, scopes and tools, so combining them means mapping which hub serves which action, and that mapping is usually written by hand.

**Workarounds:** One integration hub per product, and hand-written adapters for what it misses.

**Solution ids:**
- [make-integrations-accessible-to-the-ai](#make-integrations-accessible-to-the-ai) (Make integrations accessible to the AI)

**Ideal ids:**
- [hideal-hubs-combined-per-integration](#hideal-hubs-combined-per-integration) (Every connected app fully usable)

**Parent problem ids:**
- [HP7](#hp7) (App connections rebuilt by every product)

> Not filled in (add a line such as `**Constraints:** text` to fill one): Constraints.

### hprob-enduring-integrations-unused

<!-- esoi-base: name=e2cd5ee9 description=6276bcb8 who_has_it=f4baac5e significance=19688bd7 impediment=0c2c120e workarounds=39c108b6 solution_ids=c35197ef ideal_ids=86a18d75 parent_problem_ids=b24cc6ba -->

**Name:** Enduring integrations unused

**Description:** A system often already has enduring integrations, such as its own AI tool registry, LLM platform and guardrails, and the AI cannot reach them or does not use them.

**Who has it:** Teams that run AI inside an enterprise system.

**Significance:** Duplicate tools and unguarded calls appear beside the ones the system already governs.

**Impediment:** Each system declares its integrations in its own way.

**Workarounds:** Hand-wired connections per product.

**Solution ids:**
- [make-integrations-accessible-to-the-ai](#make-integrations-accessible-to-the-ai) (Make integrations accessible to the AI)

**Ideal ids:**
- [hideal-enduring-integrations-reach-the-ai](#hideal-enduring-integrations-reach-the-ai) (Enduring integrations reach the AI)

**Parent problem ids:**
- [HP7](#hp7) (App connections rebuilt by every product)

> Not filled in (add a line such as `**Constraints:** text` to fill one): Constraints.

### hprob-an-ai-acts-in-a-system-it-cannot-see

<!-- esoi-base: name=623388ba description=1390555b who_has_it=8ddfc1c2 significance=006eb274 impediment=37939c64 constraints=e568a1a5 workarounds=7411c68d solution_ids=93bf19da ideal_ids=4aca40e5 parent_problem_ids=64e5f6f4 -->

**Name:** An AI acts in a system it cannot see

**Description:** The AI does not know everything a system lets it do, and is not told plainly what became of what it tried.

**Who has it:** Anyone who asks an AI to change something in a product they use.

**Significance:** They are told something was done that was not, or that it cannot be done when it can, and stop trusting every other report.

**Impediment:** Products describe reading and changing in separate ways, and their functions answer with ids and errors meant for programmers.

**Constraints:** Who may do what stays the system's own decision.

**Workarounds:** A second model reads the reply afterwards and looks for claims with nothing behind them.

**Solution ids:**
- [carry-out-a-systems-operations](system_operations/SPECS.md#carry-out-a-systems-operations) (Carry out a system's operations)

**Ideal ids:**
- [hideal-words-and-acts-agree](#hideal-words-and-acts-agree) (Words and acts agree)

**Parent problem ids:**
- [HP2](../../SPECS.md#hp2) (Parts not compared on the job at hand)

## Ideals

### hideal-hubs-combined-per-integration

<!-- esoi-base: name=27ee88ae principle=9a40fbb9 state_description=de8bdb12 hints_of_measurement=73538626 problem_ids=88d98742 solution_ids=c35197ef parent_ideal_ids=d27c0117 -->

**Name:** Every connected app fully usable

**Principle:** Each app a user connects offers everything the AI may do with it, and a new app needs no new code.

**State description:** A user connects an app once and the AI can use all of it, whichever hubs serve which actions behind the scenes.

**Hints of measurement:** The share of an app's actions served through the catalog entry, and the code added per new app (target zero).

**Problem ids:**
- [hprob-one-integration-needs-several-hubs](#hprob-one-integration-needs-several-hubs) (One integration needs several hubs)

**Solution ids:**
- [make-integrations-accessible-to-the-ai](#make-integrations-accessible-to-the-ai) (Make integrations accessible to the AI)

**Parent ideal ids:**
- [HI2](../../SPECS.md#hi2) (One-step assembly)

### hideal-enduring-integrations-reach-the-ai

<!-- esoi-base: name=2df70a87 principle=30200cf0 state_description=88bfe759 hints_of_measurement=56bc4124 problem_ids=1ae09139 solution_ids=c35197ef parent_ideal_ids=f52f1be1 -->

**Name:** Enduring integrations reach the AI

**Principle:** The integrations a system already governs are accessible to the AI and used by it.

**State description:** The AI uses the system's own registry and guardrails, and no parallel copy exists.

**Hints of measurement:** The declared integrations are reachable and used.

**Problem ids:**
- [hprob-enduring-integrations-unused](#hprob-enduring-integrations-unused) (Enduring integrations unused)

**Solution ids:**
- [make-integrations-accessible-to-the-ai](#make-integrations-accessible-to-the-ai) (Make integrations accessible to the AI)

**Parent ideal ids:**
- [HI4](../../SPECS.md#hi4) (Swappable parts)

### hideal-words-and-acts-agree

<!-- esoi-base: name=8b90ad0a principle=1bcde875 state_description=e8a54149 hints_of_measurement=8f109483 problem_ids=0c7bbae9 solution_ids=93bf19da parent_ideal_ids=f52f1be1 -->

**Name:** Words and acts agree

**Principle:** What an AI says it did is what the system says was done.

**State description:** You ask for a change and read one sentence about it. You open the page, and there it is, as the sentence said.

**Hints of measurement:** Compare each statement about an action with the system before and after.

**Problem ids:**
- [hprob-an-ai-acts-in-a-system-it-cannot-see](#hprob-an-ai-acts-in-a-system-it-cannot-see) (An AI acts in a system it cannot see)

**Solution ids:**
- [carry-out-a-systems-operations](system_operations/SPECS.md#carry-out-a-systems-operations) (Carry out a system's operations)

**Parent ideal ids:**
- [HI4](../../SPECS.md#hi4) (Swappable parts)

## Solutions

### make-integrations-accessible-to-the-ai

<!-- esoi-base: name=c10bb8a7 approach=1996314d purpose=609810a2 description=937fbc1b out_of_scope=dc61740d measures_of_success=3f6c9265 milestones=40041eaf parameters=903ea500 inputs=7a9823f4 outputs=b92bf9b0 effects=359f90c0 usage_notes=5ec7a5ac application_question=9f8583fa problem_ids=72cf4a45 ideal_ids=1d49f707 metric_ids=501525cb implementations=e97f68d0 interface_name=d403c686 selected=d3ab81d7 authoritative_metric_id=501525cb milestones_sentence=19cfb3a5 -->

> Chosen now: [Declared and Used](#make-integrations-accessible-to-the-aideclared_and_used) (it is the one selected and the metric determines it best, 8 of 8 cases).

**Name:** Make integrations accessible to the AI

**Approach:** Read the system's declaration of its integrations, check that each is reachable by the AI, and report the ones that are declared but unused.

**Purpose:** Make the integrations a system already depends on accessible to the AI and actually used.

**Description:** Makes sure a system's enduring integrations, such as an enterprise system's own AI tool registry, its LLM platform and its guardrails, are appropriately accessible to the system and used by it. The language models and guardrails themselves come from World, and generic tool calling such as MCP belongs to World as well. Specified to expect adaptation to a particular system.

**Out of scope:** Calling a tool (Tools does that), supplying the models and guardrails (World and Model Plumbing do that), and measuring how much code a connection needs (a metric of Tools).

**Measures of success:** Per-integration code changes (target 0); days from a hub listing an integration to a user connecting it; credential isolation checks all pass.

**Milestones:**
- declared-enterprise-integratio [metric=metric-integration-added-with-zero-code@tier-2]
  - **Sentence:** A declared enterprise integration is reachable by the AI and used (metric-integration-added-with-zero-code).

**Parameters:** None.

**Inputs:** declared_integrations (a system's declared integrations)

**Outputs:** integration_status (which of the system's enduring integrations are accessible to the AI and which are used)

**Effects:** read_only (reads the declaration and run records it was handed; writes nothing and makes no call)

**Usage notes:** Construct with the system's declaration (`name`, `kind`, `system`, `tool`, optional `disabled`) and its run records (`used`: the names an AI run used); call `integrations(system)`.

**Application question:** What outside services does your system depend on, and what should the AI be able to use?

**Problem ids:**
- [HP7](#hp7) (App connections rebuilt by every product)
- [hprob-enduring-integrations-unused](#hprob-enduring-integrations-unused) (Enduring integrations unused)
- [HP2](../../SPECS.md#hp2) (Parts not compared on the job at hand)
- [hprob-one-integration-needs-several-hubs](#hprob-one-integration-needs-several-hubs) (One integration needs several hubs)

**Ideal ids:**
- [HI2](../../SPECS.md#hi2) (One-step assembly)
- [hideal-enduring-integrations-reach-the-ai](#hideal-enduring-integrations-reach-the-ai) (Enduring integrations reach the AI)
- [hideal-hubs-combined-per-integration](#hideal-hubs-combined-per-integration) (Every connected app fully usable)

**Metric ids:**
- [metric-hands-integrations-used](#metric-for-make-integrations-accessible-to-the-ai)

**Implementations:**
- [declared_and_used](#make-integrations-accessible-to-the-aideclared_and_used) (Declared and Used)
- [declaration_only](#make-integrations-accessible-to-the-aideclaration_only) (Declaration Only)

**Interface name:** Connecting

**Selected:** [declared_and_used](#make-integrations-accessible-to-the-aideclared_and_used) (Declared and Used)

**Authoritative metric id:** [metric-hands-integrations-used](#metric-for-make-integrations-accessible-to-the-ai)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Knowledge:** text` to fill one): Knowledge, Tags.

## Implementations

### make-integrations-accessible-to-the-ai:declaration_only

<!-- esoi-base: name=71e68c87 description=924985db advantages=59392692 disadvantages=4ecd5839 artifacts=89c05b9a solution_id=c35197ef -->

**Name:** Declaration Only

**Description:** Lists the declared integrations as the declaration gives them and checks neither reach nor use: a list a registry can print, which cannot say that a declared integration is idle or cut off.

**Advantages:** Needs no run records.

**Disadvantages:** Repeats the declaration, so a cut off or idle integration looks fine: the plain registry list the check has to beat.

**Artifacts:**
- [hubofhubs/body/hands/integrations.py](integrations.py)

**Solution id:** [make-integrations-accessible-to-the-ai](#make-integrations-accessible-to-the-ai) (Make integrations accessible to the AI)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### make-integrations-accessible-to-the-ai:declared_and_used

<!-- esoi-base: name=80ee4963 description=93b96f5e advantages=83b68325 disadvantages=80d5785e artifacts=89c05b9a solution_id=c35197ef -->

**Name:** Declared and Used

**Description:** Lists each declared integration of the system with ``reachable`` (it names a ``tool`` the AI can call and is not marked ``disabled``) and ``used`` (a recent run record lists it in ``used``), and marks the ones declared but never used so they are reported rather than forgotten.

**Advantages:** Says for each declared integration whether the AI can reach it and whether recent runs used it, and marks the ones that are declared but idle.

**Disadvantages:** Reads only the declaration and run records it is handed; it cannot see an integration the system never declared.

**Artifacts:**
- [hubofhubs/body/hands/integrations.py](integrations.py)

**Solution id:** [make-integrations-accessible-to-the-ai](#make-integrations-accessible-to-the-ai) (Make integrations accessible to the AI)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

## Metrics

### Metric for Make integrations accessible to the AI

<!-- esoi-base: purpose=31e29b2a limitations=13fd8892 cascading_conditionals=d0d53fab formula=1f00d1f7 cascading_conditionals_when=ad1bda31 solution_ids=c35197ef measuring_solution_ids=3fbb6d3b ideal_ids=86a18d75 command=87c83798 parent_metric_ids=dc04f5fc -->

**Metric id:** metric-hands-integrations-used · **Measures:** [make-integrations-accessible-to-the-ai](#make-integrations-accessible-to-the-ai)

**Formula:** [(measurement-harness, 0.3333), (scripted-check, 0.3333), (resource-metering, 0.3333)]

> **Measured by:**
>
> - **measurement-harness** ([measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness))
> - **scripted-check** ([scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check))
> - **resource-metering** ([resource-metering](../../self/integrity/measuring_methods/SPECS.md#resource-metering))

**Purpose:** Eight written cases (evaluation/hands/build_cases.py): a declaration and the run records of a period with the expected list: integrations that are used, declared but idle, cut off (no tool named or disabled), two systems in one declaration, a system that declares nothing and a run that names an integration nobody declared. One number: the share of cases whose list equals the expected list. A real system's own declaration and runs are not in this set. Cannot see: The declarations and run records are written, not a real system's.

**Limitations:** Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:**
- free [sample=full | real=no | gate=competitive | tier=2]
  - **When:** the arm and its rival were recorded on the same cases

**Solution ids:**
- [make-integrations-accessible-to-the-ai](#make-integrations-accessible-to-the-ai) (Make integrations accessible to the AI)

**Measuring solution ids:**
- [measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)
- [resource-metering](../../self/integrity/measuring_methods/SPECS.md#resource-metering)

**Ideal ids:**
- [hideal-enduring-integrations-reach-the-ai](#hideal-enduring-integrations-reach-the-ai) (Enduring integrations reach the AI)

**Command:** esoi run hands --impl declared_and_used; esoi run hands --impl declaration_only

**Parent metric ids:**
- [metric-the-body](../../SPECS.md#metric-for-fit-the-hub-to-a-system)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters.
