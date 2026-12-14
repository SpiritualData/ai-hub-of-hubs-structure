# Specifications of neural_pathways

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Finding and preparing information for the Mind](../SPECS.md#subconscious)

## Problems

### hprob-common-steps-rediscovered-each-request

<!-- esoi-base: name=0e342401 description=3ef66e30 who_has_it=1763c0ae significance=6e241c94 impediment=0aad45bc workarounds=c3b87861 solution_ids=507c4b23 ideal_ids=b4fa8cae parent_problem_ids=64e5f6f4 -->

**Name**: Common steps are rediscovered for each request

**Description**: A request the system has served many times, such as what is on tomorrow's schedule, makes the Mind plan the same context reads and tool calls again before anything is gathered, though earlier similar requests already showed which steps served the answer.

**Who has it**: Assistants that answer recurring kinds of requests over the same systems.

**Significance**: Each planning round costs time and tokens, and a step that was sometimes forgotten or wrongly chosen makes the same request less reliable than it was.

**Impediment**: What earlier requests did and whether it served the goal sits in a log nothing reads back, and one exploratory step looks the same as a habit.

**Workarounds**: Prompt text listing the usual reads, hand-written routing by keyword inside each product.

**Solution ids**:
- [neural-pathways](#neural-pathways) (Neural Pathways)

**Ideal ids**:
- [hideal-common-steps-are-laid-down-by-use](#hideal-common-steps-are-laid-down-by-use) (Common steps are laid down by use)

**Parent problem ids**:
- [HP2](../../../SPECS.md#hp2) (Parts not compared on the job at hand)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints.

## Ideals

### hideal-common-steps-are-laid-down-by-use

<!-- esoi-base: name=4b8a7cc2 principle=3a6742a2 state_description=00998e89 hints_of_measurement=9b48fbf6 problem_ids=a68e4495 solution_ids=507c4b23 parent_ideal_ids=f52f1be1 -->

**Name**: Common steps are laid down by use

**Principle**: The steps that repeatedly served an answer become the quick way for similar requests, and a step that failed, was tried once or is no longer used does not.

**State description**: For a common request the consumer can run the usual reads before planning and show the usual tool calls as a hint, and the paths follow what works now.

**Hints of measurement**: Precision and recall of the offered steps against the steps a held-out request needed, with no step from failed, faded, single, dissimilar or out-of-scope runs.

**Problem ids**:
- [hprob-common-steps-rediscovered-each-request](#hprob-common-steps-rediscovered-each-request) (Common steps are rediscovered for each request)

**Solution ids**:
- [neural-pathways](#neural-pathways) (Neural Pathways)

**Parent ideal ids**:
- [HI4](../../../SPECS.md#hi4) (Swappable parts)

## Solutions

### neural-pathways

<!-- esoi-base: name=9002fade description=0a246881 purpose=d31fc718 approach=a3e12ff7 out_of_scope=2beb7ae5 measures_of_success=a4ea2e83 milestones=d9db73bc parameters=103ebe42 inputs=eac7631e outputs=101c31c8 effects=cf6a37a1 problem_ids=a68e4495 ideal_ids=b4fa8cae metric_ids=fe32fdd7 implementations=68d33b9e usage_notes=646b6820 interface_name=d7707a07 selected=0f71235b authoritative_metric_id=fe32fdd7 delegates_to=74071af3 milestones_sentence=1e88f731 -->

> Chosen now: [Strengthened paths](#neural-pathwaysstrengthened_paths) (it is the one selected and the metric determines it best, 28 of 28 cases).

**Name**: Neural Pathways

**Description**: Learns from what earlier requests did: for a request, offers the steps (context reads and tool calls) that similar earlier requests took and that served an answer which met its goal, strengthened by repeated success and fading with disuse. A path used often conducts faster and an unused path is pruned.

**Purpose**: Make common context gathering and tool calls faster and more reliable by offering the steps similar earlier requests took when they succeeded.

**Approach**: Learn from a log of earlier requests which steps repeatedly served an answer, offer them for a similar request, and say which may run ahead because they change nothing.

**Out of scope**: Running the steps (the consumer runs reads through its own read executor, and a mutating tool call is never run by this part, only offered), storing the log (the consumer passes it in), offering items such as cards (Intuition does that), answering a query with cards and file units (Context Retriever does that), declaring operations (Muscle Memory does that) and deciding whether to use a step (the Mind does that). Justification against each sibling: Intuition offers items for a request, this part offers steps to take; Context Retriever answers a query with cards and file units, this part says which reads and tool calls were usually made; Focus Context picks the notes of a named focus, this part has no focus; Local File Context makes the files of a working folder usable, this part reads no file; Relevant Solutions names the solutions a request concerns, this part names steps. Outside the Subconscious, Learning is the hub's own research upkeep, and Muscle Memory declares operations where this part learns them.

**Measures of success**: The offered steps match the steps a held-out request actually needed (precision and recall), and nothing from failed, faded, single, dissimilar or out-of-scope runs is offered.

**Milestones**:
- steps-offered-steps [metric=metric-neural-pathways@tier-2]
  - **Sentence**: The steps offered are the steps a held-out request needed, with no step from a failed run, a faded path, a single exploration, a dissimilar request or another scope (metric-neural-pathways).
- log-and-read-ahead [metric=metric-neural-pathways@tier-2]
  - **Sentence**: The log of earlier requests and the choice of steps safe to run ahead are held here, proven on scripted logs with a file store.

**Parameters**: The log of earlier requests (request, steps with kind, name and args, met, age_days, scope_tags), the tags of this turn, a request and a limit.

**Inputs**: A request in words, the consumer's log of earlier requests and the scope tags of the turn.

**Outputs**: Steps best first: kind (read or tool), name, args as recorded, strength, seen (how many similar requests that met their goal took it) and why.

**Effects**: Reads only the log it is given; writes nothing, runs nothing and makes no model call.

**Problem ids**:
- [hprob-common-steps-rediscovered-each-request](#hprob-common-steps-rediscovered-each-request) (Common steps are rediscovered for each request)

**Ideal ids**:
- [hideal-common-steps-are-laid-down-by-use](#hideal-common-steps-are-laid-down-by-use) (Common steps are laid down by use)

**Metric ids**:
- [metric-neural-pathways](#metric-neural-pathways) (Offered steps are the steps the request needed)

**Implementations**:
- [strengthened_paths](#neural-pathwaysstrengthened_paths) (Strengthened paths)
- [no_pathway](#neural-pathwaysno_pathway) (No pathway)

**Usage notes**: `hubofhubs.run("neural-pathways", {"request": "what is on my schedule tomorrow?"})` returns steps; the consumer passes its log as `history` and the turn's tags as `scope_tags`, runs the `read` steps through its own read executor before the Mind plans, and shows the `tool` steps as a hint. The Subconscious calls it as a supporting step that cannot fail the answer.

**Interface name**: Pathing

**Selected**: [strengthened_paths](#neural-pathwaysstrengthened_paths) (Strengthened paths)

**Authoritative metric id**: [metric-neural-pathways](#metric-neural-pathways) (Offered steps are the steps the request needed)

**Delegates to**:
- [intuition](../intuition/SPECS.md#intuition) (Intuition)
- [context-retriever](../context_retriever/SPECS.md#context-retriever) (Context Retriever)
- [muscle-memory](../../../body/muscle_memory/SPECS.md#muscle-memory) (Muscle Memory)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Application question**: text` to fill one): Application question, Application answer, Certainty, Knowledge, Tags, Change driver.

## Implementations

### neural-pathways:strengthened_paths

<!-- esoi-base: solution_id=507c4b23 name=85657e41 description=aeb4f646 advantages=e47ec558 disadvantages=b8046d21 artifacts=d989dbe1 -->

**Solution id**: [neural-pathways](#neural-pathways) (Neural Pathways)

**Name**: Strengthened paths

**Description**: A step similar earlier requests took gains similarity times a 14-day half-life fade when the request met its goal and loses half of that when it did not; identical steps merge, steps below a floor are pruned, and a step is offered only when at least two distinct similar requests that met their goal took it. A log entry whose scope tags share none with the turn's is ignored.

**Advantages**: Free and local; a path is laid down by repetition so one exploration is never replayed; failed runs weaken a path and old use fades; a step learned in one scope is never served in another.

**Disadvantages**: Needs the consumer's log; wording similarity can miss a request that means the same with other words; half-life, floor, penalty and minimum support are set by reading, not fitted.

**Artifacts**:
- [hubofhubs/intelligence/subconscious/neural_pathways/strengthened_paths.py](strengthened_paths.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent, Baseline.

## Baselines

### neural-pathways:no_pathway

<!-- esoi-base: solution_id=507c4b23 name=6003ea1d description=5d3ad332 advantages=b0b660d0 disadvantages=6a5b0f82 artifacts=3e84d855 baseline=4ac5034a -->

**Solution id**: [neural-pathways](#neural-pathways) (Neural Pathways)

**Name**: No pathway

**Description**: Offers no step for any request: the Mind plans every request from nothing, the baseline the learning arm has to beat.

**Advantages**: Free, nothing to keep, never offers a wrong step.

**Disadvantages**: Saves no planning round and gives no hint of the usual tool calls.

**Artifacts**:
- [hubofhubs/intelligence/subconscious/neural_pathways/no_pathway.py](no_pathway.py)

**Baseline**: 2026-12-14: A comparison that does not carry out the approach of its solution, kept to measure against.

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

## Metrics

### metric-neural-pathways

<!-- esoi-base: name=c04cb85a purpose=8174da81 record=c237de80 limitations=abcd9316 cascading_conditionals=d0d53fab cascading_conditionals_when=b5f1fe58 solution_ids=507c4b23 ideal_ids=b4fa8cae command=d40134b8 parent_metric_ids=991da9df -->

**Name**: Offered steps are the steps the request needed

**Purpose**: The steps offered for a request are the ones it needed, learned from earlier requests that met their goal, and none from a failed run, a faded path, a single exploration, a dissimilar request or another scope.

**Record**: Twenty-eight invented neutral cases (evaluation/neural_pathways/build_cases.py, source tag invented-neutral) built from a synthetic history of a made-up calendar-and-tasks app and a made-up notes app, four domains of seven kinds: repeated, single (one exploration is not replayed), fading, failed (a failed run's steps are not offered), dissimilar (nothing leaks), scope (another project's steps are not offered) and strengthened (a step taken by more requests is offered with a rival). Per case the F1 of the offered steps (kind, name and canonical arguments) against the steps the held-out request needed, equal weight on precision and recall, fixed before any arm was scored; a case that needs nothing scores 1 for offering nothing. A case passes at F1 0.8. One number: the share of cases passed; details carry mean precision, mean recall and the share per kind.

**Limitations**: Invented history: a consumer's real log and wording would test the half-life, the floor and the minimum support; the number is accuracy only and the balance in esoi.toml records that both arms are free and local.

**Cascading conditionals**:
- free [sample=full | real=no | gate=competitive | tier=2]
  - **When**: the arms that call no model were recorded on the same cases

**Solution ids**:
- [neural-pathways](#neural-pathways) (Neural Pathways)

**Ideal ids**:
- [hideal-common-steps-are-laid-down-by-use](#hideal-common-steps-are-laid-down-by-use) (Common steps are laid down by use)

**Command**: esoi run neural_pathways --impl no_pathway; esoi run neural_pathways --impl strengthened_paths

**Parent metric ids**:
- [metric-the-intelligence](../../../SPECS.md#metric-the-intelligence) (Requests meet their measure from what bears on them)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration.
