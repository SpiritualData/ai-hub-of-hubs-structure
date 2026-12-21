These are ESOI specifications rendered as a diagram (evolvable structure that optimizes intent). This page is generated from the solutions' outputs and the implementations' `uses_solution_ids` by `esoi diagram`; edit those specifications, not this page.

# Solution diagram: The Subconscious

This part finds and prepares information before it is asked for. Local File Context makes the files of a working folder usable as context. It builds the cards of the folder through Cards From Files. It chooses which files of the folder a piece of work sees first and which folders are left out through Folder View. Context Retriever picks the cards and file units that bear on the request. Focus Context gathers the notes a person saved about their own named focus, ranks that focus first through the Context Retriever and writes the brief and the one line a session starts with. Intuition offers what occurs to the system unasked. Neural Pathways offers, for a request, the steps (context reads and tool calls) that similar earlier requests took when they met their goal, strengthened by repetition and faded by disuse, as a supporting step that cannot fail the answer, so the consumer can run the reads before planning; it runs nothing. Relevant Solutions names the consumer's ESOI solutions a request concerns, with the scopes above each and the solutions relying on each.

Each arrow points to a solution that uses the outputs of the one it comes from, and its label names those outputs.

```mermaid
flowchart LR
    s0["Find an applicable solution<br/>(find-applicable-solution)"]
    s1["Measure solution applicability<br/>(measure-solution-applicability)"]
    s2["Provide local file context<br/>(provide-local-file-context)"]
    s3["Propose cards from files<br/>(propose-cards-from-files)"]
    s4["Choose folder files to show first<br/>(choose-folder-files-to-show-first)"]
    s1 --> s0
    s3 -->|"cards, changed_card_ids"| s2
    s4 -->|"picks, left_out, pass_over_counts"| s2
```
