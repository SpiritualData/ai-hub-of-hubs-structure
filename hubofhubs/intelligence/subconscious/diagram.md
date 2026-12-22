These are ESOI specifications rendered as a diagram (evolvable structure that optimizes intent). This page is generated from the solutions' outputs and the implementations' `uses_solution_ids` by `esoi diagram`; edit those specifications, not this page.

# Solution diagram: The Subconscious

This part finds and prepares information before it is asked for. Local File Context makes the files of a working folder usable as context. It builds the cards of the folder through Cards From Files. Group overlapping topic cards decides which of the topic cards it built describe one concept, by one prompt formed from its own record. It chooses which files of the folder a piece of work sees first and which folders are left out through Folder View. Context Retriever picks the cards and file units that bear on the request. Focus Context gathers the notes a person saved about their own named focus, ranks that focus first through the Context Retriever and writes the brief and the one line a session starts with. Intuition offers what occurs to the system unasked. Neural Pathways offers, for a request, the steps (context reads and tool calls) that similar earlier requests took when they met their goal, strengthened by repetition and faded by disuse, as a supporting step that cannot fail the answer, so the consumer can run the reads before planning; it runs nothing. Relevant Solutions names the consumer's ESOI solutions a request concerns, with the scopes above each and the solutions relying on each.

Each arrow points to a solution that uses the outputs of the one it comes from, and its label names those outputs.

```mermaid
flowchart LR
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
