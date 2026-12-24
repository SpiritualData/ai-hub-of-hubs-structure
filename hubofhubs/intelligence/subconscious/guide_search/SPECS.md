# Specifications of guide_search

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [The Subconscious](../SPECS.md#subconscious)

## Solutions

### find-the-guide-sections-that-answer-a-question

<!-- esoi-base: name=9a083d96 approach=80371406 purpose=9ad7c1ff description=0de95b64 out_of_scope=d1c3883b measures_of_success=a4f3fcdb milestones=d3dc42d3 parameters=d97b4e92 inputs=e97824a2 outputs=4b20f624 effects=9ac639b7 usage_notes=66728c20 application_question=d044d27c problem_ids=ab2c432b ideal_ids=49fa07b9 metric_ids=01b8a0c2 implementations=2ea64469 interface_name=667383cc selected=03a54842 authoritative_metric_id=01b8a0c2 milestones_sentence=f4972aec -->

> Chosen now: [A Word Shortlist and a Model's Choice](#find-the-guide-sections-that-answer-a-questionshortlist_model_choice) (it is the one selected). [The Words Alone](#find-the-guide-sections-that-answer-a-questionwords_alone) is a challenger at written.

**Name:** Find the guide sections that answer a question

**Approach:** Cut the guide at its headings, let code read it before the reply is planned, rank by the question's words and let a model choose from the shortlist by meaning, and give each section its public address only when the page opens.

**Purpose:** Put in front of an assistant the sections of a product's published guide that answer a person's question, with only links the person can open.

**Description:** Takes the guide's pages, a page address function and the product's own words. Returns the sections led by their links (best last), the screen the best one describes, and whether the message asks for something outside what the assistant may do. Unlike Retrieve context within a token budget, which picks pieces of any corpus for a task and is scored on recall of files within a budget, this answers a person about using a product: it knows pages have public addresses that may not be up yet, sections describe screens, a page's opening is read on into what follows, and nothing covering the question is itself an answer.

**Out of scope:** Writing the reply, publishing the guide and checking the links in a written reply (the link check of response quality does that). Picking from files, cards or memory (Retrieve context within a token budget does that).

**Measures of success:** The share of questions whose answering section is read, and of uncovered questions that read nothing, for the cost and time of one turn.

**Milestones:**
- answering-section-read [metric=metric-guide-search@tier-4]
  - **Sentence:** On written questions about a product's guide, the answering section is read, and a question it does not cover reads nothing (metric-guide-search).

**Parameters:** None: a product's own words and pages are inputs.

**Inputs:**
- question (the person's question)
- pages (each guide page's markdown by its path)
- address (the public address of a page from its path)
- settings (the product's synonyms, stopwords, design pages and the screen the person is on)
- ask (a prompt to text, for the arm that chooses by meaning)
- scope (what the assistant may do here)
- conversation (the turns before, only to understand the question)

**Outputs:**
- reads (the sections led by their public links, best last)
- screen (the screen of the best section, or none)
- outside (whether the message asks for something outside the scope, or none when not judged)

**Effects:**
- published_check (asks the public guide site whether a page opens, at most once an hour a page)
- model_calls (the model arm makes one small call)

**Usage notes:** `hubofhubs.run("find-the-guide-sections-that-answer-a-question", {"question": "How do I share a list?", "pages": {...}})`. A product keeps its own words in `GuideSettings`.

**Application question:** Which sections of the product's guide answer what the person asked?

**Problem ids:**
- [hprob-how-to-answered-without-the-guide](../SPECS.md#hprob-how-to-answered-without-the-guide) (How-to questions are answered without the guide)

**Ideal ids:**
- [hideal-a-how-to-answer-rests-on-the-published-guide](../SPECS.md#hideal-a-how-to-answer-rests-on-the-published-guide) (A how-to answer rests on the published guide)

**Metric ids:**
- [metric-guide-search](#metric-for-find-the-guide-sections-that-answer-a-question)

**Implementations:**
- [words_alone](#find-the-guide-sections-that-answer-a-questionwords_alone) (The Words Alone)
- [shortlist_model_choice](#find-the-guide-sections-that-answer-a-questionshortlist_model_choice) (A Word Shortlist and a Model's Choice)

**Interface name:** GuideSearching

**Selected:** [shortlist_model_choice](#find-the-guide-sections-that-answer-a-questionshortlist_model_choice) (A Word Shortlist and a Model's Choice)

**Authoritative metric id:** [metric-guide-search](#metric-for-find-the-guide-sections-that-answer-a-question)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Knowledge:** text` to fill one): Knowledge, Tags, Specializes.

## Implementations

### find-the-guide-sections-that-answer-a-question:words_alone

<!-- esoi-base: name=a22f48f6 description=af8d1330 advantages=77ee55ae disadvantages=cf1d978f artifacts=a955fc6e solution_id=fe4850bf -->

**Name:** The Words Alone

**Description:** BM25 over each heading section, heading weighted, with the product's synonyms and a typo's closest word.

**Advantages:** Free, instant and needs no model.

**Disadvantages:** Misses a section when the person uses other words, and reads something for a question the guide does not cover.

**Artifacts:**
- [hubofhubs/intelligence/subconscious/guide_search/searching.py](searching.py)

**Solution id:** [find-the-guide-sections-that-answer-a-question](#find-the-guide-sections-that-answer-a-question) (Find the guide sections that answer a question)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent, Baseline.

### find-the-guide-sections-that-answer-a-question:shortlist_model_choice

<!-- esoi-base: name=ec2cbd52 description=fd9f254d advantages=d7e42eaf disadvantages=7f06216e artifacts=a955fc6e solution_id=fe4850bf -->

**Name:** A Word Shortlist and a Model's Choice

**Description:** The best sections by words and the opening of every how-to page are offered one line each, and one small model call chooses by meaning and says whether the message is outside the scope.

**Advantages:** Finds a section said in other words and can choose none.

**Disadvantages:** One model call a turn; falls back to the words when the reply cannot be read.

**Artifacts:**
- [hubofhubs/intelligence/subconscious/guide_search/searching.py](searching.py)

**Solution id:** [find-the-guide-sections-that-answer-a-question](#find-the-guide-sections-that-answer-a-question) (Find the guide sections that answer a question)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent, Baseline.

## Metrics

### Metric for Find the guide sections that answer a question

<!-- esoi-base: purpose=fe12c153 limitations=da00ebc5 cascading_conditionals=bd8ff87f formula=b802b04e cascading_conditionals_instruction=0ff0c9cf solution_ids=fe4850bf measuring_solution_ids=df7138e5 ideal_ids=49fa07b9 command=b52ee664 -->

**Metric id:** metric-guide-search · **Measures:** [find-the-guide-sections-that-answer-a-question](#find-the-guide-sections-that-answer-a-question)

**Formula:** [(measurement-harness, 0.3333), (labelled-answer-check, 0.3333), (resource-metering, 0.3333)]

> **Measured by:**
>
> - **measurement-harness** ([measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness))
> - **labelled-answer-check** ([labelled-answer-check](../../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check))
> - **resource-metering** ([resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering))

**Purpose:** Twenty-two written questions about a made-up reading app's guide (evaluation/guide_search): in the guide's words, in the person's own words, and not covered. A case passes when the answering section is among those read, or nothing is read for a question not covered. One number: the share that pass.

**Limitations:** Cannot see: the guide is small and made up, the questions are the author's, the reply written from the sections is not judged, and the check of published pages is replaced. Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3).

**Cascading conditionals:**
- written [sample=full | real=no | gate=competitive | tier=4]
  - **Instruction:** Each arm answers the written questions about the made-up guide.
- asked [sample=sample:50 | real=yes | tier=5]
  - **Instruction:** Fifty real how-to questions about a real product's guide: whether the answering section was read.

**Solution ids:**
- [find-the-guide-sections-that-answer-a-question](#find-the-guide-sections-that-answer-a-question) (Find the guide sections that answer a question)

**Measuring solution ids:**
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [labelled-answer-check](../../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)
- [resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)

**Ideal ids:**
- [hideal-a-how-to-answer-rests-on-the-published-guide](../SPECS.md#hideal-a-how-to-answer-rests-on-the-published-guide) (A how-to answer rests on the published guide)

**Command:** esoi run guide_search --impl words_alone; esoi run guide_search --impl shortlist_model_choice

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters, Parent metric ids.
