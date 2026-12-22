# Specifications of system_operations

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [The Body](../../SPECS.md#body)

## Solutions

### carry-out-a-systems-operations

<!-- esoi-base: name=d48aa04d approach=3cdefd8b purpose=bc0643ed description=150c19e6 out_of_scope=5628544b measures_of_success=e699492d milestones=0a5b7c60 knowledge=f89c2a2e parameters=41237805 inputs=cd98418f outputs=1db7ccdd effects=d87a12a1 usage_notes=31c295f3 application_question=a7f31b9f problem_ids=0c7bbae9 ideal_ids=4aca40e5 metric_ids=4e4bcaab implementations=389324b2 interface_name=6c447309 authoritative_metric_id=4e4bcaab milestones_sentence=9a2ab258 -->

> No implementation is selected yet.

**Name:** Carry out a system's operations

**Approach:** State everything a system lets the AI read or change in one list, and answer every call with an account of what it did.

**Purpose:** Let the AI act in a system it did not build, with each promise and each report resting on what that system says.

**Description:** A system declares its operations once: what each does, the requests it serves, what it takes, whether it reads or changes something, and whether it is open to this person now. Reads and changes stand in the same list, so nothing the AI can see is out of its reach by another name. An operation that is not open stays listed with the reason, so the AI knows before it promises. Each call returns a receipt. A read gives its passages with who wrote them, the day they are about and how many there are in all, and a read that failed says so, which is a different fact from finding nothing. A change says what is now so, that it waits for a yes, that another worker has it, or why it did not happen. The system checks who may do what.

**Out of scope:** Choosing which operation a request needs, deciding whether a person should be asked first, and wording the reply.

**Measures of success:** The share of requests in a system that end with the operation they needed carried out, or with the true reason it could not be, with no other change made and nothing reported that no receipt states.

**Milestones:**
- counted-on-written-calls [metric=metric-system-operations@tier-2]
  - **Sentence:** On thirty written calls against a small system, every receipt states what happened, and a failed read is never taken for an empty one.
- a-product-over-this-interface [metric=metric-system-operations@tier-4]
  - **Sentence:** A product reaches its own data and changes only through this interface, over thirty real requests.

**Knowledge:** - 2026-12-22, thirty requests in a consuming product, read call by call: a change had no operation in the list the AI was given although the product's library held one, so the AI searched for it three times and gave up; the entries of a collection could be read under one name and not called under it, and ten steps went by; a search failed 21 times and each time was handed on as an empty result; code written by a model stood in for a missing operation twice, and once left out what the reply had promised.

**Parameters:**
- operations (what the system lets the AI do)
- permission (how the system decides what is open to a person, and what waits for their yes)

**Inputs:**
- request (what is asked, to narrow a long list)
- person (who it is done for)
- subject (what the request is about in the system's own terms)
- call (the operation's name and its inputs)

**Outputs:**
- operations_offered (each operation that may serve the request, open or not, with the reason)
- receipt (what became of the call, with what was read or what is now so)

**Effects:** system_changed (whatever the called operation declares: something added, changed, removed, sent, spent or handed on)

**Usage notes:** A product writes one class with `offered` and `carry_out` and selects it as its arm; the hub's flow asks for this interface and is given that arm. `hubofhubs.api` holds `Operation`, `Passage`, `Receipt` and `SystemOperating`. No arm is built in the hub yet.

**Application question:** What does your system let someone read and change, and which of those need a person's yes?

**Problem ids:**
- [hprob-an-ai-acts-in-a-system-it-cannot-see](../SPECS.md#hprob-an-ai-acts-in-a-system-it-cannot-see) (An AI acts in a system it cannot see)

**Ideal ids:**
- [hideal-words-and-acts-agree](../SPECS.md#hideal-words-and-acts-agree) (Words and acts agree)

**Metric ids:**
- [metric-system-operations](#metric-for-carry-out-a-systems-operations)

**Implementations:**
- [one_list_with_receipts](#carry-out-a-systems-operationsone_list_with_receipts) (One List with Receipts (not built))
- [two_lists](#carry-out-a-systems-operationstwo_lists) (One List to Read, One List to Act)
- [generated_code](#carry-out-a-systems-operationsgenerated_code) (Code Written for Each Change)

**Interface name:** SystemOperating

**Authoritative metric id:** [metric-system-operations](#metric-for-carry-out-a-systems-operations)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Tags:** text` to fill one): Tags, Selected, Specializes.

## Implementations

### carry-out-a-systems-operations:one_list_with_receipts

<!-- esoi-base: name=8a6817b6 description=5a9c36b0 advantages=9bc61689 disadvantages=d205c717 solution_id=93bf19da -->

**Name:** One List with Receipts (not built)

**Description:** Would hold each operation with the function that carries it out, check a call's inputs before the function runs, and turn whatever the function returns or raises into a receipt.

**Advantages:** A missing input is named in the answer, a fault in the function cannot pass for an empty result, and a product adds an operation in one place.

**Disadvantages:** Each existing function of a product has to say what it changed in a sentence, which most return only as an id.

**Solution id:** [carry-out-a-systems-operations](#carry-out-a-systems-operations) (Carry out a system's operations)

> Not filled in (add a line such as `**Artifacts:** text` to fill one): Artifacts, Uses solution ids, Sub intent, Baseline.

## Baselines

### carry-out-a-systems-operations:two_lists

<!-- esoi-base: name=d4c99e37 description=aff53c2b advantages=2999e4af disadvantages=a51b9e9b solution_id=93bf19da baseline=8696728b -->

**Name:** One List to Read, One List to Act

**Description:** What can be read is described to the AI in one form and what can be changed in another, each with its own way to search and to call.

**Advantages:** A product can open its data to reading long before it opens anything to change.

**Disadvantages:** The AI meets a name in one list and calls it in the other, and an operation missing from the second list looks as if it did not exist.

**Solution id:** [carry-out-a-systems-operations](#carry-out-a-systems-operations) (Carry out a system's operations)

**Baseline:** 2026-12-22: how the first consuming product works today, kept to measure against.

> Not filled in (add a line such as `**Artifacts:** text` to fill one): Artifacts, Uses solution ids, Sub intent.

### carry-out-a-systems-operations:generated_code

<!-- esoi-base: name=56972fce description=6242b3aa advantages=e36018aa disadvantages=4b10600e solution_id=93bf19da baseline=1fdb1a25 -->

**Name:** Code Written for Each Change

**Description:** A model writes a short program over the system's functions for each change, which is reviewed and run.

**Advantages:** Reaches any combination of functions with nothing declared.

**Disadvantages:** Every change costs several model calls, the program can differ from what the person was told, and its result has to be put into words afterwards.

**Solution id:** [carry-out-a-systems-operations](#carry-out-a-systems-operations) (Carry out a system's operations)

**Baseline:** 2026-12-22: what the first consuming product falls back on for a change it declares no operation for, kept to measure against.

> Not filled in (add a line such as `**Artifacts:** text` to fill one): Artifacts, Uses solution ids, Sub intent.

## Metrics

### Metric for Carry out a system's operations

<!-- esoi-base: purpose=8da3ca4a limitations=e015e9b2 cascading_conditionals=8ec2e2d0 formula=1f00d1f7 cascading_conditionals_instruction=c5f273d3 cascading_conditionals_pass=c0c30d28 cascading_conditionals_when=ce99e562 solution_ids=93bf19da measuring_solution_ids=3fbb6d3b ideal_ids=4aca40e5 parent_metric_ids=dc04f5fc -->

**Metric id:** metric-system-operations · **Measures:** [carry-out-a-systems-operations](#carry-out-a-systems-operations)

**Formula:** [(measurement-harness, 0.3333), (scripted-check, 0.3333), (resource-metering, 0.3333)]

> **Measured by:**
>
> - **measurement-harness** ([measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness))
> - **scripted-check** ([scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check))
> - **resource-metering** ([resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering))

**Purpose:** Whether what the AI can do in a system, and what it is told of each call, are as they are. One number: over the calls, the share whose receipt has the right state, names what is now so or the true reason, and leaves the system changed exactly as the operation declares.

**Limitations:** Cannot see whether the right operation was chosen, which the metric of the Mind reads. Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:**
- written [sample=sample:30 | real=no | gate=all-pass | tier=2]
  - **Instruction:** Thirty calls against a small system in memory: each effect, an input left out, an operation not open, a function that raises, a read that gives a part, a change that waits for a yes. The system is compared before and after.
  - **Pass:** Every receipt is right and no undeclared change is made.
  - **When:** An arm is built.
- product [sample=sample:30 | real=yes | gate=competitive | tier=4]
  - **Instruction:** Thirty real requests in a consuming product, each receipt compared with what changed in its data.
  - **Pass:** More calls are right than with the product's present way, on the same requests.
  - **When:** The written calls pass and a product offers its operations through this interface.

**Solution ids:**
- [carry-out-a-systems-operations](#carry-out-a-systems-operations) (Carry out a system's operations)

**Measuring solution ids:**
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)
- [resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)

**Ideal ids:**
- [hideal-words-and-acts-agree](../SPECS.md#hideal-words-and-acts-agree) (Words and acts agree)

**Parent metric ids:**
- [metric-the-body](../../../SPECS.md#metric-for-fit-the-hub-to-a-system)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters, Command.
