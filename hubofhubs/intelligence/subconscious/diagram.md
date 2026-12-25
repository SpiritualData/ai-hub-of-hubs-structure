These are ESOI specifications rendered as a diagram (evolvable structure that optimizes intent). This page is generated from the solutions' outputs and the implementations' `uses_solution_ids` by `esoi diagram`; edit those specifications, not this page.

# Solution diagram: The Subconscious

This part finds and prepares information before it is asked for. Local File Context makes the files of a working folder usable as context. It builds the cards of the folder through Cards From Files. Group overlapping topic cards decides which of the topic cards it built describe one concept, by one prompt formed from its own record. It chooses which files of the folder a piece of work sees first and which folders are left out through Folder View. Context Retriever picks the cards and file units that bear on the request. Focus Context gathers the notes a person saved about their own named focus, ranks that focus first through the Context Retriever and writes the brief and the one line a session starts with. Find the guide sections that answer a question reads a product's published guide for a person who asks how to use it, and leaves out links that do not open yet. Intuition offers what occurs to the system unasked. Neural Pathways offers, for a request, the steps (context reads and tool calls) that similar earlier requests took when they met their goal, strengthened by repetition and faded by disuse, as a supporting step that cannot fail the answer, so the consumer can run the reads before planning; it runs nothing. Relevant Solutions names the consumer's ESOI solutions a request concerns, with the scopes above each and the solutions relying on each.

Each arrow points to a solution that uses the outputs of the one it comes from, and its label names those outputs.

```mermaid
flowchart LR
    accTitle: How the solutions of The Subconscious connect
    accDescr: 10 solutions and 7 arrows. Each arrow runs from a solution to one that uses what it gives. The list below the diagram says the same in words.
    s0["Retrieve context within a token budget<br/>(retrieve-context-within-a-token-budget)"]
    s1["Write search queries for a task<br/>(write-search-queries-for-a-task)"]
    s2["Write keyword queries for a task<br/>(write-keyword-queries-for-a-task)"]
    s3["Choose relevant candidates for a task<br/>(choose-relevant-candidates-for-a-task)"]
    s4["Describe what a task touches<br/>(describe-what-a-task-touches)"]
    s5["Find an applicable solution<br/>(find-applicable-solution)"]
    s6["Measure solution applicability<br/>(measure-solution-applicability)"]
    s7["Provide local file context<br/>(provide-local-file-context)"]
    s8["Propose cards from files<br/>(propose-cards-from-files)"]
    s9["Choose folder files to show first<br/>(choose-folder-files-to-show-first)"]
    s1 -->|"hits"| s0
    s2 -->|"hits"| s0
    s3 -->|"kept"| s0
    s4 -->|"association"| s0
    s6 --> s5
    s8 -->|"cards, changed_card_ids"| s7
    s9 -->|"picks, left_out, pass_over_counts"| s7
```

The same in words:

- Write search queries for a task gives hits to Retrieve context within a token budget
- Write keyword queries for a task gives hits to Retrieve context within a token budget
- Choose relevant candidates for a task gives kept to Retrieve context within a token budget
- Describe what a task touches gives association to Retrieve context within a token budget
- Measure solution applicability gives its result to Find an applicable solution
- Propose cards from files gives cards, changed card ids to Provide local file context
- Choose folder files to show first gives picks, left out, pass over counts to Provide local file context
