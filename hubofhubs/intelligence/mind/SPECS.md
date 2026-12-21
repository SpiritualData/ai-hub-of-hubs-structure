# Specifications of mind

**The Mind**
*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Parent intent: [Intelligence](../SPECS.md#intelligence)

## Intent

### mind

<!-- esoi-base: name=febc46e1 vision_statement=e7c491a3 opportunities=9943a817 solution_coherence=7bcf03cb implements=1796ac8f uses_solution_ids=a0d8e4b1 artifacts=5d8e292c description=f69546a9 advantages=e0eab558 disadvantages=4331b37d -->

**Name:** The Mind

**Vision statement:** For one request the Mind works from one view of the information, breaks the request into pieces, hands a piece on only when a worker is needed, and writes the plan, request or communication its reader needs.

**Opportunities:** What the Mind is shown, how it breaks a request into pieces and how it writes can each be improved on its own measure, and every handoff carries the person's authority and the done-standard of its sub-goal.

**Solution coherence:** Context Intake takes in what was prepared for a request and what the workers brought back, as one view. Resolve a Reference ties each phrase the prepared context lists (a person's name, a goal's title) to the one candidate it names, and abstains when it does not clearly name exactly one, so nothing acts on a guess. Planner breaks the request into pieces, each with the sub-goal it must meet. Route a Request reads what the plan asks of the system (to tell something, to change something, to write a text, or not yet understood), and a request that needs clarifying passes nothing on. For each piece, Nervous System gives a risk signal before the piece is passed on. Judgment Calls then decides for the person whether to proceed or ask. Delegation passes each allowed piece to the worker its category names, only when a worker is needed, with the Representative's authority and the done-standard of the sub-goal. Response Writer writes the plan, request or communication from the results, to the quality profile.

**Implements:** [plan-and-respond-to-a-request](../SPECS.md#plan-and-respond-to-a-request) (Plan and respond to a request)

**Uses solution ids:**
- [decide-when-to-ask-a-person](../../consciousness/judgment_calls/SPECS.md#decide-when-to-ask-a-person) (Decide when to ask a person)
- [signal-risks-before-risky-steps](../nervous_system/SPECS.md#signal-risks-before-risky-steps) (Signal risks before risky steps)

**Artifacts:**
- [hubofhubs/intelligence/mind/flow.py](flow.py)

**Description:** What the Mind sees and does for one request. Runs Context Intake, the Planner, Delegation and the Response Writer in order, checks the Nervous System and Judgment Calls before a risky piece, and reports every step, including the ones that have no arm yet.

**Advantages:** The flow is real code and reports what has no arm.

**Disadvantages:** Every part but the flow has no arm yet, so no response is written by it.

> Not filled in (add a line such as `**Solution diagram:** text` to fill one): Solution diagram.

## Problems

### hprob-one-prompt-carries-every-instruction

<!-- esoi-base: name=5ea38025 description=2308d9d3 who_has_it=cd58df8f significance=831d4c50 impediment=a3acb898 workarounds=67e01bbe solution_ids=dfdfa268 ideal_ids=6b6d74b6 parent_problem_ids=65c534e6 -->

**Name:** One prompt carries every instruction

**Description:** As standing instructions and corrections pile up, they are often all added to every task's prompt, so cost grows and quality can fall.

**Who has it:** Anyone who runs an AI over many kinds of task.

**Significance:** Prompt size is cost on every call, and unrelated instructions distract the model.

**Impediment:** The relevant instructions differ by task and are not labelled.

**Workarounds:** One long system prompt.

**Solution ids:**
- [plan-a-request-into-pieces](planner/SPECS.md#plan-a-request-into-pieces) (Plan a request into pieces)
- [write-the-response](response_writer/SPECS.md#write-the-response) (Write the response)

**Ideal ids:**
- [hideal-only-the-instructions-a-task-needs](#hideal-only-the-instructions-a-task-needs) (Only the instructions a task needs)

**Parent problem ids:**
- [HP5](../../SPECS.md#hp5) (Parts not judged by what they add to the whole)

> Not filled in (add a line such as `**Constraints:** text` to fill one): Constraints.

### hprob-mind-has-two-intakes-wired-by-hand

<!-- esoi-base: name=74e7d546 description=0fba9483 who_has_it=406acc10 significance=7403aa6f impediment=9fbcd28e workarounds=126c960c solution_ids=cf6eba64 ideal_ids=9bec5fe6 parent_problem_ids=65c534e6 -->

**Name:** Two intakes wired by hand

**Description:** What the Mind sees for a request comes from two sources, the system's internal context and the outside, and each product wires both to the Mind its own way.

**Who has it:** Teams that build an AI that plans and answers.

**Significance:** A request is answered from one source only when the other is not wired.

**Impediment:** The two sources differ in cost, trust and speed, so weighing them against each other for one request is not simple.

**Workarounds:** Separate prompts for retrieved context and for web results.

**Solution ids:**
- [plan-and-respond-to-a-request](../SPECS.md#plan-and-respond-to-a-request) (Plan and respond to a request)
- [assemble-the-whole-hub](../../self/assembler/SPECS.md#assemble-the-whole-hub) (Assemble the whole hub)
- [prepare-information-for-the-mind](../SPECS.md#prepare-information-for-the-mind) (Prepare information for the Mind)
- [bring-in-the-outside-world](../../SPECS.md#bring-in-the-outside-world) (Bring in the outside world)
- [merge-context-into-one-view](context_intake/SPECS.md#merge-context-into-one-view) (Merge context into one view)

**Ideal ids:**
- [hideal-one-intake-two-sources](../SPECS.md#hideal-one-intake-two-sources) (Answers draw on inside and outside together)

**Parent problem ids:**
- [HP5](../../SPECS.md#hp5) (Parts not judged by what they add to the whole)

> Not filled in (add a line such as `**Constraints:** text` to fill one): Constraints.

## Ideals

### hideal-only-the-instructions-a-task-needs

<!-- esoi-base: name=374a98e5 principle=ccd33f8e state_description=9ed03e84 hints_of_measurement=0deaa880 problem_ids=a13ac673 solution_ids=dfdfa268 parent_ideal_ids=38294d4e -->

**Name:** Only the instructions a task needs

**Principle:** Each task is given the instructions that bear on it and no others, so quality holds and cost stays low as the system learns more.

**State description:** Prompt size stays small as the system learns.

**Hints of measurement:** Instruction size per task falls at equal quality.

**Problem ids:**
- [hprob-one-prompt-carries-every-instruction](#hprob-one-prompt-carries-every-instruction) (One prompt carries every instruction)

**Solution ids:**
- [plan-a-request-into-pieces](planner/SPECS.md#plan-a-request-into-pieces) (Plan a request into pieces)
- [write-the-response](response_writer/SPECS.md#write-the-response) (Write the response)

**Parent ideal ids:**
- [HI1](../../SPECS.md#hi1) (The best option for each case is in use)
