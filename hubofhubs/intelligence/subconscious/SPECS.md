# Specifications of subconscious

**The Subconscious**
*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Parent intent: [Intelligence](../SPECS.md#intelligence)

## Intent

### subconscious

<!-- esoi-base: name=309e92c7 vision_statement=8ce8d943 opportunities=730e9183 solution_coherence=03ffa7c8 implements=430c9acd uses_solution_ids=425e28cb artifacts=76f970d0 description=3de8ecf5 advantages=92838da0 disadvantages=f8277849 -->

**Name:** The Subconscious

**Vision statement:** The information a request needs is found and prepared before the Mind asks for it, from the system's own cards, its files and what comes to mind unasked.

**Opportunities:** How cards are built from files, how the right ones are picked for a request and what comes to mind unasked can each be improved on one measure without changing the Mind.

**Solution coherence:** This part finds and prepares information before it is asked for. Local File Context makes the files of a working folder usable as context. It builds the cards of the folder through Cards From Files. Group overlapping topic cards decides which of the topic cards it built describe one concept, by one prompt formed from its own record. It chooses which files of the folder a piece of work sees first and which folders are left out through Folder View. Context Retriever picks the cards and file units that bear on the request. Focus Context gathers the notes a person saved about their own named focus, ranks that focus first through the Context Retriever and writes the brief and the one line a session starts with. Find the guide sections that answer a question reads a product's published guide for a person who asks how to use it, and leaves out links that do not open yet. Intuition offers what occurs to the system unasked. Neural Pathways offers, for a request, the steps (context reads and tool calls) that similar earlier requests took when they met their goal, strengthened by repetition and faded by disuse, as a supporting step that cannot fail the answer, so the consumer can run the reads before planning; it runs nothing. Relevant Solutions names the consumer's ESOI solutions a request concerns, with the scopes above each and the solutions relying on each.

**Implements:** [prepare-information-for-the-mind](../SPECS.md#prepare-information-for-the-mind) (Prepare information for the Mind)

**Uses solution ids:**
- [give-the-ai-a-systems-internal-context](../../body/internal_context/SPECS.md#give-the-ai-a-systems-internal-context) (Give the AI a system's internal context)

**Artifacts:**
- [hubofhubs/intelligence/subconscious/card_recall.py](card_recall.py)

**Description:** Finding and preparing information for the Mind. Recalls the cards the context assembler names for a query, then the cards the store finds by its words, and fills the store from a folder's files through the card builder, and, given a working folder, the files of it to show first and the folders to leave out (Folder View).

**Advantages:** One store, one assembler and one builder serve every consumer; each is measured on its own.

**Disadvantages:** Recall is only as good as the cards the store holds and the assembler's ranking.

> Not filled in (add a line such as `**Solution diagram:** text` to fill one): Solution diagram.

## Problems

### hprob-context-too-broad-or-missing

<!-- esoi-base: name=797ec8d1 description=11e59460 who_has_it=442ec52b significance=67072810 impediment=fe39c351 workarounds=ceebe414 solution_ids=1901ab93 ideal_ids=b53ec256 parent_problem_ids=64e5f6f4 -->

**Name:** Context too broad or missing

**Description:** A task is shown too much of a codebase, the wrong part of it, or context it never needed, so the model pays for noise or misses the file that matters.

**Who has it:** Any assistant that answers or edits against a repository or a folder of documents; Quest AI's context selection is the first consumer.

**Significance:** Every token of irrelevant context costs money and attention, and a missing file makes the answer wrong or invented; a request that needs nothing from the corpus should not be sent any.

**Impediment:** Keywords find exact names but not the topic, meaning search finds the topic but not the exact name, and neither knows which files change together, which are close in the import graph or when to stay silent. Labels are costly and the best method differs by corpus.

**Workarounds:** BM25 and vector search (the context-assembler arms), hybrid rank fusion, cross-encoder and model rerankers, repository maps such as Aider's, learned rerankers trained on a team's own history.

**Solution ids:**
- [retrieve-context-within-a-token-budget](context_retriever/SPECS.md#retrieve-context-within-a-token-budget) (Retrieve context within a token budget)
- [surface-useful-information-unasked](intuition/SPECS.md#surface-useful-information-unasked) (Surface useful information unasked)
- [find-relevant-solutions](relevant_solutions/SPECS.md#find-relevant-solutions) (Find relevant solutions)
- [write-search-queries-for-a-task](context_retriever/SPECS.md#write-search-queries-for-a-task) (Write search queries for a task)
- [write-keyword-queries-for-a-task](context_retriever/SPECS.md#write-keyword-queries-for-a-task) (Write keyword queries for a task)
- [choose-relevant-candidates-for-a-task](context_retriever/SPECS.md#choose-relevant-candidates-for-a-task) (Choose relevant candidates for a task)
- [describe-what-a-task-touches](context_retriever/SPECS.md#describe-what-a-task-touches) (Describe what a task touches)
- [find-what-records-say-about-a-need](context_retriever/SPECS.md#find-what-records-say-about-a-need) (Find what records say about a need)

**Ideal ids:**
- [hideal-context-needed-and-little-else](../SPECS.md#hideal-context-needed-and-little-else) (The context a task needs, and little else)

**Parent problem ids:**
- [HP2](../../SPECS.md#hp2) (Parts not compared on the job at hand)

> Not filled in (add a line such as `**Constraints:** text` to fill one): Constraints.

### hprob-how-to-answered-without-the-guide

<!-- esoi-base: name=31ff67c3 description=1c32a984 who_has_it=18bc167d significance=a147f321 impediment=2577166a solution_ids=fe4850bf ideal_ids=49fa07b9 parent_problem_ids=9987dfe9 -->

**Name:** How-to questions are answered without the guide

**Description:** A person asks how to do something in a product and is told it is not there, is given steps the product does not have, or is sent to a page that is not published.

**Who has it:** Any product with a published user guide and an assistant that answers its people.

**Significance:** The person gives up on something the product can do, or follows a link that leads nowhere.

**Impediment:** The model that plans a reply can decide no reading is needed, people use other words than the guide, and the published guide can lag behind the copy the assistant reads.

**Solution ids:**
- [find-the-guide-sections-that-answer-a-question](guide_search/SPECS.md#find-the-guide-sections-that-answer-a-question) (Find the guide sections that answer a question)

**Ideal ids:**
- [hideal-a-how-to-answer-rests-on-the-published-guide](#hideal-a-how-to-answer-rests-on-the-published-guide) (A how-to answer rests on the published guide)

**Parent problem ids:**
- [hprob-context-too-broad-or-missing](#hprob-context-too-broad-or-missing) (Context too broad or missing)

> Not filled in (add a line such as `**Constraints:** text` to fill one): Constraints, Workarounds.

## Ideals

### hideal-a-how-to-answer-rests-on-the-published-guide

<!-- esoi-base: name=4ab3a4c8 principle=98918fcd state_description=91d3e294 hints_of_measurement=9a1bfafc problem_ids=ab2c432b solution_ids=fe4850bf parent_ideal_ids=b53ec256 -->

**Name:** A how-to answer rests on the published guide

**Principle:** What a person is told about using a product comes from its guide, with links they can open.

**State description:** Every how-to question is answered from the sections that cover it, in the person's words or not, and a question the guide does not cover reads nothing.

**Hints of measurement:** The share of questions whose answering section is among those read, and of uncovered questions that read nothing.

**Problem ids:**
- [hprob-how-to-answered-without-the-guide](#hprob-how-to-answered-without-the-guide) (How-to questions are answered without the guide)

**Solution ids:**
- [find-the-guide-sections-that-answer-a-question](guide_search/SPECS.md#find-the-guide-sections-that-answer-a-question) (Find the guide sections that answer a question)

**Parent ideal ids:**
- [hideal-context-needed-and-little-else](../SPECS.md#hideal-context-needed-and-little-else) (The context a task needs, and little else)
