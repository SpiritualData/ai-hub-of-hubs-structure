# Specifications of body

**The form and internal context of a system**
*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Parent intent: [The best parts for AI intelligence, assembled and proven](../../esoi/SPECS.md#hub-of-hubs)

## Intent

### body

<!-- esoi-base: name=ce747159 vision_statement=f5becc4b implements=9a926164 opportunities=11a4a121 artifacts=080c313f disadvantages=3da9c4fc advantages=78f6ce55 description=e75707ab solution_coherence=391d5b4e -->

**Name**: The form and internal context of a system

**Vision statement**: The AI system fits the particular system it lives in.

**Implements**: [the-body](../SPECS.md#the-body) (Body)

**Opportunities**: A system's own data and the integrations it already runs change for reasons of their own, apart from the outside world and from model accuracy. If a system can declare its own sources instead of having parts rewritten for it, any product can adopt the hub.

**Artifacts**:
- [hubofhubs/body/flow.py](flow.py)

**Disadvantages**: A specification only: each second-level solution has its own implementations, and this one adds none.

**Advantages**: A system adopts the parts it needs and declares the rest.

**Description**: Describes the form of the system: where its data lives which enduring integrations the AI may use and which common operations it supports.

**Solution coherence**: Body is the form of the system and the context that belongs to it, and it lets anyone apply the hub to their own system by declaring where the data lives, where requests come from and which enduring integrations the AI may use. Internal Context declares where the system's data lives, whether each source belongs to the system or to a person, and which outside tool reads it, keeps what the system knows in Card Store and keeps the run record. Intake Sources declares where the requests come from. Hands makes sure that the system's own AI tool registry, LLM platform and guardrails are accessible to the AI and used by it. Muscle Memory declares the common operations the system supports and the response each one supports, so a common request is carried out by its practiced operation instead of being planned or coded from scratch; it only offers candidates, and running one and choosing to use one belong to others.

> Not filled in (add a line such as `**Solution diagram**: text` to fill one): Solution diagram.

## Problems

### HP3

<!-- esoi-base: name=3a89ba9c description=7835cafb who_has_it=ebf13609 significance=c65b9a02 impediment=dcabede2 workarounds=44af79b3 solution_ids=66eac222 ideal_ids=6faded02 -->

**Name**: Picks go out of date

**Description**: A part that was best a few months ago can be overtaken by a newer one, and without a fresh comparison the team using it often does not notice.

**Who has it**: Teams building AI systems from open-source parts.

**Significance**: Time goes to plumbing and re-research instead of the product, and the result is unproven.

**Impediment**: The parts change weekly and "best" depends on the case, so only repeated measurement keeps a choice honest.

**Workarounds**: Curated lists of hubs, one-off private integrations, and picking by taste.

**Solution ids**:
- [learning](../world/learning/SPECS.md#learning) (Learning)
- [research-freshness-reader](../world/learning/research_freshness_reader/SPECS.md#research-freshness-reader) (Research Freshness Reader)
- [assembler](../self/assembler/SPECS.md#assembler) (Assembler)

**Ideal ids**:
- [HI3](../SPECS.md#hi3) (Always current)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints, Parent problem ids.

### hprob-system-context-not-declared

<!-- esoi-base: name=34b3469a description=6047c92d who_has_it=ea9fbb6c significance=4c84a12f impediment=71cfd6ec workarounds=bcc2f7e1 solution_ids=0c8db3ae ideal_ids=ab2a0581 parent_problem_ids=64e5f6f4 -->

**Name**: System context not declared

**Description**: A system's own knowledge, in its internal APIs, databases and local files, cannot be offered to the AI without code written for that system.

**Who has it**: Teams that apply the hub to a system of their own.

**Significance**: The AI then answers from the web and its model, and misses what the system itself knows.

**Impediment**: Each system keeps its knowledge in different places, formats and permissions.

**Workarounds**: Hand-written adapters inside each product.

**Solution ids**:
- [internal-context](internal_context/SPECS.md#internal-context) (Internal Context)
- [card-store](internal_context/card_store/SPECS.md#card-store) (Card Store)
- [intake-sources](intake_sources/SPECS.md#intake-sources) (Intake Sources)

**Ideal ids**:
- [hideal-a-system-offers-its-own-context](#hideal-a-system-offers-its-own-context) (A system offers its own context)

**Parent problem ids**:
- [HP2](../SPECS.md#hp2) (Parts not compared on the job at hand)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints.

## Ideals

### hideal-common-sense-metrics-with-sourced-stages

<!-- esoi-base: name=0d6536d0 principle=99094c94 state_description=0ede566d hints_of_measurement=03029df4 problem_ids=87295a24 solution_ids=fb2338b6 parent_ideal_ids=38294d4e -->

**Name**: Common-sense metrics, sourced stages

**Principle**: Every metric is a plain check anyone would accept, and its stages come from public evaluations whose sources are named and compared with each other.

**State description**: Each metric says in everyday words what it checks, each public stage cites its source, and a stage is trusted only when independent public results agree with it.

**Hints of measurement**: The share of metric stages with a named public source, and the share confirmed by a second independent source.

**Problem ids**:
- [hprob-public-evals-relied-on-singly](../world/SPECS.md#hprob-public-evals-relied-on-singly) (One public benchmark trusted alone)

**Solution ids**:
- [assembler](../self/assembler/SPECS.md#assembler) (Assembler)
- [learning](../world/learning/SPECS.md#learning) (Learning)

**Parent ideal ids**:
- [HI1](../SPECS.md#hi1) (The best option for each case is in use)

### hideal-best-in-circumstance-with-variants

<!-- esoi-base: name=d5e0e5a8 principle=24b45648 state_description=ac80f723 hints_of_measurement=1202df86 problem_ids=1a84946c solution_ids=fb2338b6 parent_ideal_ids=38294d4e -->

**Name**: Best in each circumstance, with variants

**Principle**: Each user gets the part that is best under their own limits, such as cost, speed, language or input size.

**State description**: A user states a limit such as cost or speed and gets the part measured best under it, with the winning variant named.

**Hints of measurement**: The share of seats with a recorded winner per circumstance, and variants run on the same cases as their base.

**Problem ids**:
- [hprob-one-best-pick-ignores-circumstance](../world/SPECS.md#hprob-one-best-pick-ignores-circumstance) (Best pick ignores circumstance)

**Solution ids**:
- [assembler](../self/assembler/SPECS.md#assembler) (Assembler)
- [learning](../world/learning/SPECS.md#learning) (Learning)

**Parent ideal ids**:
- [HI1](../SPECS.md#hi1) (The best option for each case is in use)

### hideal-guards-earn-their-place

<!-- esoi-base: name=7f053ccb principle=6c549dca state_description=33e56c7d hints_of_measurement=1ec7418d problem_ids=5429c869 solution_ids=60a1b155 parent_ideal_ids=1293bc8f -->

**Name**: Guards earn their place

**Principle**: A guard is kept only when it catches something the model or harness would miss.

**State description**: Every guard has a recorded gain over the native checks, and a guard with no gain is removed.

**Hints of measurement**: Catches per case with the guard minus without it, beside its cost and delay.

**Problem ids**:
- [hprob-addon-guard-without-marginal-value](../intelligence/SPECS.md#hprob-addon-guard-without-marginal-value) (Guards without proven value)

**Solution ids**:
- [critical-thinking](../intelligence/SPECS.md#critical-thinking) (Critical Thinking)
- [nervous-system](../intelligence/nervous_system/SPECS.md#nervous-system) (Nervous System)

**Parent ideal ids**:
- [HI5](../SPECS.md#hi5) (Every part earns its place in the whole)

### hideal-cheap-fast-harness-with-ideal-context

<!-- esoi-base: name=cc48f87f principle=60c308ba state_description=63bc10e5 hints_of_measurement=263ffdd6 problem_ids=fe8cc050 solution_ids=88e530a5 parent_ideal_ids=38294d4e -->

**Name**: Agent work at the lowest cost that does it well

**Principle**: Work handed to an agent finishes at the lowest cost and time that keeps the same quality, with context that is enough and no more.

**State description**: On a subscription the harness finishes the same work with fewer tokens and less time than the alternatives, and the context it gets is the smallest that is enough.

**Hints of measurement**: A balanced score of pass rate, cost and time, ranked across harness, context, sub-agent and recursion settings.

**Problem ids**:
- [hprob-harness-dear-and-slow-on-the-subscription](../world/SPECS.md#hprob-harness-dear-and-slow-on-the-subscription) (Agent harness costly and slow on a subscription)

**Solution ids**:
- [the-mind](../intelligence/SPECS.md#the-mind) (Mind)
- [model-tier-chooser](../world/model_plumbing/model_tier_chooser/SPECS.md#model-tier-chooser) (Model Tier Chooser)
- [delegated-agent-sessions](../world/tools/delegated_agent_sessions/SPECS.md#delegated-agent-sessions) (Delegated Agent Sessions)

**Parent ideal ids**:
- [HI1](../SPECS.md#hi1) (The best option for each case is in use)

### hideal-cards-proportionate-and-current

<!-- esoi-base: name=ca0dac76 principle=9afd488b state_description=d82138fb hints_of_measurement=311b7ef6 problem_ids=1b94ac86 solution_ids=4871c0da parent_ideal_ids=38294d4e -->

**Name**: Proportionate, current cards

**Principle**: A folder's cards cover what is in it, about one card per thing people ask about, and change when the files change.

**State description**: Asking about any part of a folder finds a card that names the right files, the store stays about the size of the folder's topics, and no card describes code that is gone.

**Hints of measurement**: The file a task needs is among the first files of the cards a fixed selector picks; cards per folder stay level across rebuilds; an edited file's cards are reported stale.

**Problem ids**:
- [hprob-files-without-cards](../intelligence/subconscious/local_file_context/cards_from_files/SPECS.md#hprob-files-without-cards) (Files without cards)

**Solution ids**:
- [cards-from-files](../intelligence/subconscious/local_file_context/cards_from_files/SPECS.md#cards-from-files) (Cards From Files)

**Parent ideal ids**:
- [HI1](../SPECS.md#hi1) (The best option for each case is in use)

### hideal-a-system-offers-its-own-context

<!-- esoi-base: name=26cff895 principle=9e94cdee state_description=bb70575f hints_of_measurement=27290ab9 problem_ids=9869cd33 solution_ids=4fe70674 parent_ideal_ids=f52f1be1 -->

**Name**: A system offers its own context

**Principle**: The AI can draw on everything a system knows, in any system, without code written for that system.

**State description**: The AI answers from what the system knows without code written for each system.

**Hints of measurement**: A new source is declared with no change to the hub's parts.

**Problem ids**:
- [hprob-system-context-not-declared](#hprob-system-context-not-declared) (System context not declared)

**Solution ids**:
- [internal-context](internal_context/SPECS.md#internal-context) (Internal Context)

**Parent ideal ids**:
- [HI4](../SPECS.md#hi4) (Swappable parts)
