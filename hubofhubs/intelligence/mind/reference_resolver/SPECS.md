# Specifications of reference_resolver

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [What the Mind sees and does for one request](../SPECS.md#mind)

## Problems

### hprob-reference-settled-by-shared-words

<!-- esoi-base: name=f0c41513 description=6dec851c who_has_it=95b1239c significance=178ef174 impediment=78e9a97d workarounds=55e41e9d solution_ids=81228ef2 ideal_ids=e604fad1 parent_problem_ids=65c534e6 -->

**Name**: A reference is settled by shared words

**Description**: A phrase that refers to a person, a goal or a post is matched to a candidate by the words they share, in several parts that each do it their own way, and none of them can say that no candidate is meant.

**Who has it**: Anyone who runs an AI that writes to a shared tool of a team: owners, goals, posts.

**Significance**: A wrong match overwrites what a person wrote (five people's goals were overwritten once) or pairs a post with an unrelated goal; the damage is silent and lands on someone else.

**Impediment**: Right matches and look-alikes share the same words, and a model that must always choose will choose.

**Workarounds**: Substring and shared-word matching; a guard that limits which goals may be written, which contains the harm but does not fix the match.

**Solution ids**:
- [resolve-a-reference](#resolve-a-reference) (Resolve a Reference)

**Ideal ids**:
- [hideal-no-reference-without-the-thing-itself](#hideal-no-reference-without-the-thing-itself) (No match without the thing itself)

**Parent problem ids**:
- [HP5](../../../SPECS.md#hp5) (Parts not judged by what they add to the whole)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints.

## Ideals

### hideal-no-reference-without-the-thing-itself

<!-- esoi-base: name=08849423 principle=7394d8b5 state_description=3b12489a hints_of_measurement=7d973f67 problem_ids=8ff14744 solution_ids=81228ef2 parent_ideal_ids=38294d4e -->

**Name**: No match without the thing itself

**Principle**: A phrase is tied to a candidate only when it is that candidate; otherwise the system says it does not know and goes on without guessing.

**State description**: Every tie between a phrase and a person, goal or post is either the one right candidate or an explicit abstain.

**Hints of measurement**: The number of wrong matches falls to zero on look-alike cases while the right matches stay found.

**Problem ids**:
- [hprob-reference-settled-by-shared-words](#hprob-reference-settled-by-shared-words) (A reference is settled by shared words)

**Solution ids**:
- [resolve-a-reference](#resolve-a-reference) (Resolve a Reference)

**Parent ideal ids**:
- [HI1](../../../SPECS.md#hi1) (The best option for each case is in use)

## Solutions

### resolve-a-reference

<!-- esoi-base: name=3ccab0c2 description=79545eb9 purpose=61939f73 approach=64964c5b out_of_scope=99d3baf0 measures_of_success=d1465c64 milestones=c855749e parameters=903ea500 inputs=d4de4597 outputs=c0682ace effects=c77b6f46 usage_notes=5a273789 application_question=26bb6b1e problem_ids=8ff14744 ideal_ids=e604fad1 metric_ids=5fbb9f35 implementations=7976fbab interface_name=6d278b4e selected=80c5e504 authoritative_metric_id=5fbb9f35 delegates_to=a154addd milestones_sentence=4f6658c6 -->

> Chosen now: [Id and exact match](#resolve-a-referenceexact_match) (it is the one selected and the metric determines it best, 28 of 32 cases).

**Name**: Resolve a Reference

**Description**: Says which one of a list of candidates a phrase refers to (a person for an owner's name, a goal for a draft's title, a post for a version of it), or abstains. The arms are an id and exact match, a model that judges sameness, and the shared-word match as the bound.

**Purpose**: Tie a phrase to the thing it names only when it is that thing.

**Approach**: Offer the phrase and the candidates to an arm that returns match with the one candidate's id, or abstain; a match is always a candidate offered, and the caller does nothing on an abstain except say it did not find the thing.

**Out of scope**: Deciding whether the matched thing may be changed (the caller's own safety rule decides that) and finding the candidates (the caller supplies them).

**Measures of success**: The share of cases settled correctly, and the number of wrong matches.

**Milestones**:
- no-look-alike [metric=metric-resolve-a-reference@tier-5]
  - **Sentence**: No look-alike is matched and the right candidates are found on the labelled set (authoritative metric metric-resolve-a-reference).

**Parameters**: None.

**Inputs**: A phrase and the candidates (id, name, optional aliases and text); optionally the model call to use.

**Outputs**: The outcome (match or abstain), the candidate's id and a reason.

**Effects**: Reads and writes nothing itself; the model-judged arm makes one model call through Model Plumbing, or through the call the caller hands in.

**Usage notes**: `hubofhubs.run("resolve-a-reference", {"phrase": ..., "candidates": [...]})`. A near-miss is an abstain, never the closest candidate. In a person's words it is asked for as: which one does it mean, what does this or that or the report refer to, who is meant by them, the thing we talked about.

**Application question**: What are you referring to, and what are the things it could mean?

**Problem ids**:
- [hprob-reference-settled-by-shared-words](#hprob-reference-settled-by-shared-words) (A reference is settled by shared words)

**Ideal ids**:
- [hideal-no-reference-without-the-thing-itself](#hideal-no-reference-without-the-thing-itself) (No match without the thing itself)

**Metric ids**:
- [metric-resolve-a-reference](#metric-resolve-a-reference)

**Implementations**:
- [exact_match](#resolve-a-referenceexact_match) (Id and exact match)
- [model_judged](#resolve-a-referencemodel_judged) (A model judges sameness)
- [shared_words](#resolve-a-referenceshared_words) (Most shared words)

**Interface name**: ReferenceResolving

**Selected**: [exact_match](#resolve-a-referenceexact_match) (Id and exact match)

**Authoritative metric id**: [metric-resolve-a-reference](#metric-resolve-a-reference)

**Delegates to**:
- [model-plumbing](../../../world/SPECS.md#model-plumbing) (Model Plumbing)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Knowledge**: text` to fill one): Knowledge, Tags, Change driver.

## Implementations

### resolve-a-reference:exact_match

<!-- esoi-base: solution_id=81228ef2 name=74169d78 description=8b567a32 advantages=8e9758b0 disadvantages=1e0b563b artifacts=f388104f -->

**Solution id**: [resolve-a-reference](#resolve-a-reference) (Resolve a Reference)

**Name**: Id and exact match

**Description**: Matches by id, by the whole name or an alias, or by every word of the phrase being a whole word of one candidate's name (a caller can ask for the whole name only); two candidates that fit, or none, is an abstain.

**Advantages**: Free, instant and readable; never matches a look-alike or a part of a word; abstains on a name two candidates share.

**Disadvantages**: Misses a paraphrase of a title or a post (it abstains rather than guesses).

**Artifacts**:
- [hubofhubs/intelligence/mind/reference_resolver/resolving.py](resolving.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### resolve-a-reference:model_judged

<!-- esoi-base: solution_id=81228ef2 name=9beaab86 description=f44e9c58 advantages=e21e2947 disadvantages=2c02094c artifacts=f388104f uses_solution_ids=a154addd -->

**Solution id**: [resolve-a-reference](#resolve-a-reference) (Resolve a Reference)

**Name**: A model judges sameness

**Description**: One model call is shown the phrase and the candidates and says which is the very same thing, or none; an answer outside the candidates offered raises.

**Advantages**: Reads meaning, so a paraphrase of a title or a post is found.

**Disadvantages**: Costs a call; a wrong same is possible and is the harm to measure; needs a model.

**Artifacts**:
- [hubofhubs/intelligence/mind/reference_resolver/resolving.py](resolving.py)

**Uses solution ids**:
- [model-plumbing](../../../world/SPECS.md#model-plumbing) (Model Plumbing)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent.

### resolve-a-reference:shared_words

<!-- esoi-base: solution_id=81228ef2 name=35d66c77 description=153c8e7b advantages=0217fff8 disadvantages=4264a931 artifacts=f388104f -->

**Solution id**: [resolve-a-reference](#resolve-a-reference) (Resolve a Reference)

**Name**: Most shared words

**Description**: The candidate sharing the most words with the phrase wins; it abstains only when no word is shared.

**Advantages**: Free and always answers.

**Disadvantages**: Matches look-alikes; the way references were settled before this solution, and the bound.

**Artifacts**:
- [hubofhubs/intelligence/mind/reference_resolver/resolving.py](resolving.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

## Metrics

### metric-resolve-a-reference

<!-- esoi-base: record=9df0e270 cascading_conditionals=9d63bfe0 cascading_conditionals_when=eeef9659 solution_ids=81228ef2 measuring_solution_ids=fead4496 parameters=2db39507 ideal_ids=e604fad1 command=92b86464 parent_metric_ids=1660c6b4 -->

**Name**:

**Purpose**:

**Record**: Thirty-two invented cases (evaluation/resolve_a_reference/build_cases.py): people named by id, name, first name and email, goals named by title, posts paired with the goal that holds them, and look-alikes that must be abstained on: two unrelated goals sharing words with the request, a first name two people have, a name that is a part of another name, words of two different people. One number: the share settled correctly; beside it, the count of wrong matches. Cannot see: Invented look-alikes show the failure kinds seen, not the frequency; some correct positives are paraphrases only a model can read, which is why the exact arm scores below 100 percent.

**Cascading conditionals**:
- idea [kind=idea | scale=default | tier=1]
  - **When**: a new alternative is described: rate its description on the five questions of the scale before it is built
- offline [sample=full | real=no | gate=competitive | tier=2]
  - **When**: the model-free arms and their rivals were recorded on the same cases
- one [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **When**: a single real case runs end to end through the paid arm and is hand-read
- staged [sample=sample | real=yes | gate=competitive | max-age-days=90 | tier=4]
  - **When**: a call budget is set and the spend is approved
- whole [sample=full | real=yes | max-age-days=90 | tier=5]
  - **When**: the staged sample did not decide

**Solution ids**:
- [resolve-a-reference](#resolve-a-reference) (Resolve a Reference)

**Measuring solution ids**:
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [labelled-answer-check](../../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)
- [parent-confirmation](../../../self/integrity/measuring_methods/SPECS.md#parent-confirmation)
- [when-metrics-are-run](../../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)

**Parameters**: {"measurement-harness": "A case passes when a phrase is tied to the candidate it refers to, and to none when it refers to none. Thirty-two invented cases: people named by id, name, first name and email, goals named by title, posts paired with their goal, and look-alikes that must be abstained on. The count of wrong matches is recorded beside the share settled correctly.", "labelled-answer-check": "The one accepted answer of each case, including 'none', fixed before scoring. Labels and the decisions the readers accept are fixed before any implementation is scored; an implementation that learns from labelled requests is scored only on requests it did not learn from. Some correct positives are paraphrases only a model can read, which is why the exact arm scores below 100 percent. The staged and whole stages score the arm on the consumer's labelled requests; none is recorded yet.", "parent-confirmation": "Parent metric: metric-the-mind, a draft with no cases yet, so a confirmation of the leaders through it cannot run until it has cases. The setting that puts an arm in place is not yet defined.", "when-metrics-are-run": "The spend bound for one run is not set for this metric; paid arms are never run by `esoi run --stale` without `--include-paid`."}

**Ideal ids**:
- [hideal-no-reference-without-the-thing-itself](#hideal-no-reference-without-the-thing-itself) (No match without the thing itself)

**Command**: esoi run resolve_a_reference --impl exact_match; esoi run resolve_a_reference --impl shared_words; esoi run resolve_a_reference --impl model_judged --max-calls 32

**Parent metric ids**:
- [metric-the-mind](../../SPECS.md#metric-the-mind)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration.
