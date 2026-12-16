# Specifications of integrity

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [The parts working as one whole](../SPECS.md#self)

## Problems

### HP6

<!-- esoi-base: name=deb2ba2c description=cf78478a who_has_it=ebf13609 significance=9d9e03d6 impediment=b730cda1 workarounds=0ebb7f2f solution_ids=8509050a ideal_ids=d54f15d3 parent_problem_ids=1b618055 -->

**Name**: One product leaks into shared code

**Description**: One product's prompts and settings creep into shared code, so others have to find and strip them out before they can reuse it.

**Who has it**: Teams building AI systems from open-source parts.

**Significance**: Shared code that carries one product's wording or defaults behaves oddly for other products, and each case has to be found by hand.

**Impediment**: Product details enter a little at a time, through prompts, defaults and examples, and each looks harmless where it is added.

**Workarounds**: Code review, and searching the code for the product's name.

**Solution ids**:
- [system-integrity](#system-integrity) (Integrity)

**Ideal ids**:
- [HI6](../../SPECS.md#hi6) (Generic and thin)

**Parent problem ids**:
- [HP1](../../SPECS.md#hp1) (Parts re-glued by every team)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints.

## Solutions

### system-integrity

<!-- esoi-base: name=ad5ea6aa description=1f1266d3 purpose=a88821f4 approach=858923d1 out_of_scope=8aba4ebf measures_of_success=7b5dc591 milestones=895d83ef parameters=903ea500 inputs=70423188 outputs=fcdc73b7 effects=f798d6d9 usage_notes=c16aaec5 application_question=cd9dfe70 problem_ids=f0ef3a34 ideal_ids=d54f15d3 metric_ids=34d16efe implementations=0abf58c6 interface_name=535e8624 selected=c99b0d91 authoritative_metric_id=fae4558f change_driver=f0371d4d delegates_to=1ca89e86 milestones_sentence=0f042972 -->

> Chosen now: [Audit of vendor wording, staleness and configuration](#system-integrityprompts_as_data) (it is the one selected).

**Name**: Integrity

**Description**: Keeps the hub generic: claims match evidence, records match code, and only failures that are hidden are reported. Audits the hub for consumer wording and how stale its research is. A documented default is never an integrity finding.

**Purpose**: Keep the whole honest and usable by any consumer: what the system says about itself and what it did matches the record.

**Approach**: Audit what the hub says about itself against what it holds and did: consumer wording found by scan, the steps of a run record that do not say why they did not run, and answers given with no Response Writer step.

**Out of scope**: Judging whether an answer to a person is good (Response Quality does that), fixing what it finds, and choosing which arm is best.

**Measures of success**: Consumer-specific strings found by scan (target 0).

**Milestones**:
- top-level-specifications-sound [metric=metric-specification-quality@tier-2 | met=2026-12-14]
  - **Sentence**: Every specification of the top intent and of each of its five solutions is rated Sound or Full in all three areas by a rater that did not write it.
- consumer-specific-strings [metric=metric-system-integrity@tier-2]
  - **Sentence**: Consumer-specific strings found by the scan: none (metric-system-integrity).

**Parameters**: None.

**Inputs**: The terms that count as consumer wording.

**Outputs**: Consumer-specific strings found, the findings against a run record, stale areas and the share of connections that need no code.

**Effects**: Reads and writes nothing itself: it calls the entry points of the parts it uses.

**Usage notes**: `hubofhubs.run("system-integrity", ["examplevendor"])` audits the hub for the terms given; `audit_run` audits one run record.

**Application question**: What names or terms belong only to your system and should never appear in the shared parts?

**Problem ids**:
- [HP1](../../SPECS.md#hp1) (Parts re-glued by every team)
- [HP6](#hp6) (One product leaks into shared code)
- [hprob-parts-forget-their-role](../SPECS.md#hprob-parts-forget-their-role) (Parts forget their role)

**Ideal ids**:
- [HI6](../../SPECS.md#hi6) (Generic and thin)

**Metric ids**:
- [metric-system-integrity](#metric-system-integrity)
- [metric-solution-coherence](#metric-solution-coherence)
- [metric-specification-quality](#metric-specification-quality)

**Implementations**:
- [prompts_as_data](#system-integrityprompts_as_data) (Audit of vendor wording, staleness and configuration)
- [measuring_methods](measuring_methods/SPECS.md#measuring_methods) (Naming the ways of measuring that the hub's metrics use)

**Interface name**: Genericity

**Selected**: [prompts_as_data](#system-integrityprompts_as_data) (Audit of vendor wording, staleness and configuration)

**Authoritative metric id**: [metric-system-integrity](#metric-system-integrity)

**Change driver**: the system's own data model or code

**Delegates to**:
- [assembler](../assembler/SPECS.md#assembler) (Assembler)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Knowledge**: text` to fill one): Knowledge, Tags.

## Implementations

### system-integrity:prompts_as_data

<!-- esoi-base: solution_id=8509050a name=e9d11315 description=bec5ab07 advantages=b46fc987 disadvantages=e70d4803 artifacts=5ef8104a uses_solution_ids=edd95740 -->

**Solution id**: [system-integrity](#system-integrity) (Integrity)

**Name**: Audit of vendor wording, staleness and configuration

**Description**: Scans the hub for vendor-name branches and reports how stale its research is and how much of it connects by configuration.

**Advantages**: The same audit runs for every consumer.

**Disadvantages**: It finds the terms it is given and no others.

**Artifacts**:
- [hubofhubs/self/integrity/audit.py](audit.py)

**Uses solution ids**:
- [learning](../../world/learning/SPECS.md#learning) (Learning)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent.

## Metrics

### metric-system-integrity

<!-- esoi-base: record=b94153a7 cascading_conditionals=4a64665a cascading_conditionals_when=a55ccae1 solution_ids=8509050a measuring_solution_ids=ef3edf3e parameters=79da78ca ideal_ids=d54f15d3 parent_metric_ids=af5ead85 -->

**Name**:

**Purpose**:

**Record**: Consumer-specific strings found by scan (target 0). Draft: no cases or runs exist yet. Cannot see: A scan finds consumer-specific strings, not consumer-specific behaviour written without those words.

**Cascading conditionals**:
- offline [sample=full | real=no | gate=all-pass | tier=2]
  - **When**: tests/test_example_consumer.py and tests/test_import_boundary.py pass

**Solution ids**:
- [system-integrity](#system-integrity) (Integrity)

**Measuring solution ids**:
- [measurement-harness](measuring_methods/SPECS.md#measurement-harness)
- [scripted-check](measuring_methods/SPECS.md#scripted-check)

**Parameters**: {"measurement-harness": "Draft. Ensures consumer-specific strings found by scan stay at zero (target 0).", "scripted-check": "Promise: the hub holds no consumer-specific strings. The script is the scan itself, over the terms that count as consumer wording. Held-out scripts, written after the implementation last changed by someone other than its implementer: none recorded yet. A script that involves timing, injected failure or concurrency is repeated and fails if its runs disagree. A clause with no script is reported."}

**Ideal ids**:
- [HI6](../../SPECS.md#hi6) (Generic and thin)

**Parent metric ids**:
- [metric-the-self](../../SPECS.md#metric-the-self)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration, Command.

### metric-solution-coherence

<!-- esoi-base: record=12d89aee cascading_conditionals=4a64665a cascading_conditionals_when=8a62034c solution_ids=8509050a measuring_solution_ids=e373b141 parameters=dfcf6f8a ideal_ids=d54f15d3 command=3c4131ac parent_metric_ids=fae4558f -->

**Name**:

**Purpose**:

**Record**: Per intent, from `python3 -m esoi.structure.structure_check.coherence --json`: whether solution_coherence names every solution and states every uses edge in one sentence, the roots (one for the top intent) and the solutions no edge reaches, whether solution_diagram draws exactly the uses edges with what each passes, the share of uses edges with both ends in code that the code shows (an import or the used id or interface named), the share of import edges between the intent's solutions that a uses path covers, the largest fan-out and the depth. Cannot see: Reads the selected implementation's uses only; the code evidence is an import or a named id, not a proof that one part calls the other; whether the paragraph reads as one line of thought is for the next stage, a model judge, run only when this stage passes and a reader still finds it unclear.

**Cascading conditionals**:
- offline [sample=full | real=no | gate=all-pass | tier=2]
  - **When**: python3 -m esoi.structure.structure_check.coherence --gate exits 0 on the committed records after any change to a solution, an implementation's uses or an intent's paragraph or diagram

**Solution ids**:
- [system-integrity](#system-integrity) (Integrity)

**Measuring solution ids**:
- [measurement-harness](measuring_methods/SPECS.md#measurement-harness)
- [scripted-check](measuring_methods/SPECS.md#scripted-check)
- [response-quality](../../intelligence/critical_thinking/response_quality/SPECS.md#response-quality) (Response Quality)

**Parameters**: {"measurement-harness": "A case is an intent, and it passes when one paragraph and one diagram explain its solutions as the code builds them, in a hierarchy a reader can take in. Recorded per intent, from `python3 -m esoi.structure.structure_check.coherence --json`: whether solution_coherence names every solution and states every uses edge in one sentence, the roots and the solutions no edge reaches, whether solution_diagram draws exactly the uses edges with what each passes, the share of uses edges with both ends in code that the code shows, the share of import edges that a uses path covers, the largest fan-out and the depth.", "scripted-check": "Promises: the paragraph and the diagram match the uses edges in the records and the import edges in the code. One script per intent, run with `--gate`. Held-out scripts, written after the implementation last changed by someone other than its implementer: none recorded yet. A script that involves timing, injected failure or concurrency is repeated and fails if its runs disagree. A clause with no script is reported.", "response-quality": "A later model judge reads whether the paragraph reads as one line of thought, run only when the scripted stage passes and a reader still finds it unclear."}

**Ideal ids**:
- [HI6](../../SPECS.md#hi6) (Generic and thin)

**Command**: python3 -m esoi.structure.structure_check.coherence --gate

**Parent metric ids**:
- [metric-system-integrity](#metric-system-integrity)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration.

### metric-specification-quality

<!-- esoi-base: record=0129403c cascading_conditionals=6a1b5b28 cascading_conditionals_instruction=04487549 cascading_conditionals_rating=a4aeebff cascading_conditionals_pass=b7886a2f cascading_conditionals_when=0953d3a2 expiration=a42bf60b solution_ids=8509050a measuring_solution_ids=2b88aaea parameters=6df60410 -->

**Name**:

**Purpose**:

**Record**: The weighted average of the three ratings (half precision, half efficiency and clarity). Cannot see: It judges words against the owner's stated meaning, so an intent that is mistaken but clearly stated passes. Requires a blind rater to be objective, which may be costly. A rating is a judgement, so two raters can differ.

**Cascading conditionals**:
- self-rating [kind=idea | scale=specification-quality | tier=1 | by=either]
  - **Instruction**: The writer rates the specification on the specification quality scale, with no blind rater. A whole intent is rated the same way, as all the specifications directly in the intent container; this is the most important measurement.
  - **Pass**: Sound or Full in all three areas.
  - **When**: Each time a specification is written or changed.
- review [kind=idea | scale=specification-quality | tier=2 | by=either]
  - **Instruction**: A rater that did not write the specification rates it blind on the same scale, representing the intent owner's perspective: The rater is given the intent owner's previous feedback, which the knowledge of the relevant solutions holds, and context about the intent owner where possible.
  - **Pass**: Sound or Full in all three areas.
  - **When**: Only when improving the specification is the current task, or the specification is worth it as a foundation for other work expected.
- trial [sample=full | real=yes | gate=all-pass | tier=3 | by=either]
  - **Instruction**: For the set of specifications being measured, a delegate intent owner is told to apply their understanding of them. The intent owner (AI or human) rates how well it matches how they would apply the specifications. Every correction improves the specification that allowed the mistake before it is applied to the work, so the specifications continually improve.
  - **Rating**: On the metric's scale, how closely a delegate intent owner's application of the specifications matches how the intent owner would apply them. Full: The owner would change nothing. Sound: The owner would change only what is unlikely to affect the outcome. Partial: The owner corrects something likely to affect the outcome. Slight: The owner corrects most of it. Absent: The delegate acted against what the owner meant. The human intent owner's rating most often comes implicitly: Each correction they give to a delegate's work on the intent is translated into a rating of the specifications that work rested on. Where there is no human feedback, an AI intent owner rates instead, from the parent intent's perspective; the highest intent's perspective has the highest priority, and AI can simulate it. A human's rating overrides an AI's.
  - **Pass**: Sound or Full.
  - **When**: Whenever a delegate works from the specifications. No separate run is needed: The work is the trial.
- confirmation [sample=full | real=yes | tier=final | by=human]
  - **Instruction**: Human intent owner ratings with optional feedback, or direct confirmation, in which case their words or the prompt they were given is used to translate the confirmation into the rating values. The human or a project-specific policy may also define a non-human intent owner delegate for confirmation.

**Expiration**: Per specification, when the language of its fields is changed.

**Solution ids**:
- [system-integrity](#system-integrity) (Integrity)

**Measuring solution ids**:
- [measure-measurement-quality](measuring_methods/SPECS.md#measure-measurement-quality)

**Parameters**: {"measure-measurement-quality": "Every specification is rated for how well it represents its intent owner by the role each field serves. The result is the weighted average of three ratings (half precision, half efficiency and clarity), at the tiers self-rating, review, trial and confirmation by a human; results expire per specification when the language of its fields changes. A blind rater is needed to be objective, which may be costly, and two raters can differ."}

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Ideal ids**: text` to fill one): Ideal ids, Command, Parent metric ids.
