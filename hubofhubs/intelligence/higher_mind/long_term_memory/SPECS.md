# Specifications of long_term_memory

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [The long view across requests](../SPECS.md#higher_mind)

## Solutions

### long-term-memory

<!-- esoi-base: name=56980fc7 description=145c3095 purpose=9ea085b9 approach=93c499cc out_of_scope=3a42d115 measures_of_success=264e4666 milestones=71685177 parameters=f43ea738 inputs=f711056b outputs=c24fea0b effects=5f6a5b75 usage_notes=6d86aa5a application_question=9c3d5630 problem_ids=4422a169 ideal_ids=f55d5af5 metric_ids=f9cd03fd implementations=87adf60f interface_name=0425a012 selected=b6edea32 authoritative_metric_id=f9cd03fd delegates_to=4754a917 milestones_sentence=3a15554a -->

> Chosen now: [File recall](#long-term-memoryfile_recall) (it is the one selected and the metric determines it best, 24 of 25 cases).

**Name**: Long-Term Memory

**Description**: The retention policy and the recall over the Body's store for one subject, a person or an AI representative: what is kept across requests, for how long, how it is found again and which askers may see it.

**Purpose**: Let the AI keep and recall what happened across requests for each subject it serves, a person or a representative, showing each asker only what they may see.

**Approach**: Keep dated records of what happened and recall them by relevance and recency.

**Out of scope**: Where the data is stored (Internal Context declares that) and finding information for one request (Subconscious does that).

**Measures of success**: A later request can use what an earlier one learned.

**Milestones**:
- later-request-can [metric=metric-long-term-memory@tier-2]
  - **Sentence**: A later request can use what an earlier one learned (metric-long-term-memory).

**Parameters**: How many items are recalled (5 when none is given) and the time (now when none is given).

**Inputs**: A query, the subject, and optionally the turn's scope and affinity tags; or an item to retain for the subject with its scope tags.

**Outputs**: The subject's retained items that bear on the request and pass the turn's scope (id, text, at, scope_tags), most relevant first, newer first on a tie.

**Effects**: Retains items in a file per person or in the Card Store, and drops what is older than the retention period; recall reads only.

**Usage notes**: `hubofhubs.run("long-term-memory", {"query": "rust release", "person": ""})` recalls; the consumer calls `retain` after a request with what is worth keeping. In a person's words it is asked for as: remind me what we decided or said before, what happened last time, recall an earlier conversation or note; and it is what a graph or memory product that keeps knowledge across sessions competes to be.

**Application question**: What do you want the AI to remember or recall, and who may see it?

**Problem ids**:
- [hprob-long-view-lost-between-requests](../SPECS.md#hprob-long-view-lost-between-requests) (Long view lost between requests)
- [hprob-a-representative-forgets-its-own-past](../../../consciousness/SPECS.md#hprob-a-representative-forgets-its-own-past) (A representative forgets its own past)

**Ideal ids**:
- [hideal-the-long-view-is-kept](../../SPECS.md#hideal-the-long-view-is-kept) (The long view is kept)
- [hideal-a-representative-is-one-continuous-self](../../../consciousness/SPECS.md#hideal-a-representative-is-one-continuous-self) (One continuous representative)

**Metric ids**:
- [metric-long-term-memory](#metric-long-term-memory)

**Implementations**:
- [file_recall](#long-term-memoryfile_recall) (File recall)
- [card_store_recall](#long-term-memorycard_store_recall) (Card Store recall)
- [recent_window](#long-term-memoryrecent_window) (Recent window)

**Interface name**: LongTermMemory

**Selected**: [file_recall](#long-term-memoryfile_recall) (File recall)

**Authoritative metric id**: [metric-long-term-memory](#metric-long-term-memory)

**Delegates to**:
- [internal-context](../../../body/internal_context/SPECS.md#internal-context) (Internal Context)
- [the-subconscious](../../SPECS.md#the-subconscious) (Subconscious)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Knowledge**: text` to fill one): Knowledge, Tags, Change driver.

## Implementations

### long-term-memory:file_recall

<!-- esoi-base: solution_id=1a53ed01 name=66e49158 description=f4ace5cb advantages=d6d74346 disadvantages=1dc88f57 artifacts=e1946e6c -->

**Solution id**: [long-term-memory](#long-term-memory) (Long-Term Memory)

**Name**: File recall

**Description**: One JSON file per person, a retention period after which items are dropped, and recall by the share of the request's keywords an item contains, damped by age with the newer ahead on a tie; an item that shares no keyword is not recalled.

**Advantages**: Standard library only, offline, deterministic; an unrelated or content-free request recalls nothing and one person's items never reach another.

**Disadvantages**: Matches words, not meaning: a paraphrase that shares no word is not recalled, and a linear scan per recall suits a person's thousands of items, not millions.

**Artifacts**:
- [hubofhubs/intelligence/higher_mind/long_term_memory/recall.py](recall.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### long-term-memory:card_store_recall

<!-- esoi-base: solution_id=1a53ed01 name=3689bdbc description=d8d23383 advantages=214b8d11 disadvantages=802f69c7 artifacts=e1946e6c uses_solution_ids=eb487a67 -->

**Solution id**: [long-term-memory](#long-term-memory) (Long-Term Memory)

**Name**: Card Store recall

**Description**: Items kept as cards in the Card Store (the person as the tag, the time as the source) and found with the store's own search one keyword at a time, ranked and aged like File recall.

**Advantages**: Memory lives where the system's other context lives, so a better store (embeddings, a server) improves recall with no change here.

**Disadvantages**: Inherits the store's matching: the local store matches substrings, so a short keyword can match inside an unrelated word, and each keyword is one search.

**Artifacts**:
- [hubofhubs/intelligence/higher_mind/long_term_memory/recall.py](recall.py)

**Uses solution ids**:
- [card-store](../../../body/internal_context/card_store/SPECS.md#card-store) (Card Store)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent.

### long-term-memory:recent_window

<!-- esoi-base: solution_id=1a53ed01 name=856f307c description=d109d856 advantages=d561c1c9 disadvantages=0a4709bb artifacts=e1946e6c -->

**Solution id**: [long-term-memory](#long-term-memory) (Long-Term Memory)

**Name**: Recent window

**Description**: The person's newest retained items whatever the request says, as a chat history window gives.

**Advantages**: Free and instant; a follow-up that shares no word with the last turn still gets it.

**Disadvantages**: Returns the latest items for an unrelated request and misses a relevant old one: the bound the keyword arms have to beat.

**Artifacts**:
- [hubofhubs/intelligence/higher_mind/long_term_memory/recall.py](recall.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

## Metrics

### metric-long-term-memory

<!-- esoi-base: record=ac38afbd cascading_conditionals=d0d53fab cascading_conditionals_when=2b7ff49e solution_ids=1a53ed01 measuring_solution_ids=df7138e5 parameters=59b1a817 ideal_ids=870cd1cc command=25df0418 parent_metric_ids=17e64993 -->

**Name**:

**Purpose**:

**Record**: Twenty-five invented, neutral cases (source tag invented-neutral, evaluation/long_term_memory/build_cases.py): items are retained for people, a request is recalled at a fixed clock, and the ids recalled must equal the expected ones in order. Rules exercised: the subject match, nothing for an unrelated or content-free request, newer first on equal relevance, a clearly better match over a weaker newer one, one subject (a person or an AI representative, with or without a person behind it) never sees another's items, an item carries the scope of the work it came from, the access fence is hard (a turn sees only scopes its asker may open, none at all when it carries none) and the selected scope only ranks first, never reaching past the fence, the retention period, the limit, one item per id, a paraphrase that shares no word. One number: the share of cases that recall exactly the expected ids, balanced with cost and time by [balance.long_term_memory] (weights and budgets fixed before any arm was scored). Cannot see: Twenty-four invented cases that test words, not meaning, so a meaning-based arm would need a paraphrase set and a paid second stage; a consumer's real histories are scored by the consumer's own arm over cases built on this metric.

**Cascading conditionals**:
- free [sample=full | real=no | gate=competitive | tier=2]
  - **When**: the arm and its rivals were recorded on the same cases

**Solution ids**:
- [long-term-memory](#long-term-memory) (Long-Term Memory)

**Measuring solution ids**:
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [labelled-answer-check](../../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)
- [resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)

**Parameters**: {"measurement-harness": "A case passes when the ids recalled equal the expected ids in order, over twenty-five invented neutral cases: the subject match, nothing for an unrelated request, newer first on equal relevance, a better match over a weaker newer one, one subject never sees another's items, the access fence is hard, the retention period, the limit, one item per id, a paraphrase that shares no word.", "labelled-answer-check": "The expected ids of each case, at a fixed clock, fixed before scoring. A consumer's real histories are scored by the consumer's own arm over cases built on this metric.", "resource-metering": "Per case at most $0.001 and 1 seconds ([balance.long_term_memory] in esoi.toml); an arm that spends the whole of either gets zero for it."}

**Ideal ids**:
- [hideal-the-long-view-is-kept](../../SPECS.md#hideal-the-long-view-is-kept) (The long view is kept)

**Command**: esoi run long_term_memory --impl file_recall; esoi run long_term_memory --impl card_store_recall; esoi run long_term_memory --impl recent_window

**Parent metric ids**:
- [metric-higher-mind](../../SPECS.md#metric-higher-mind)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration.
