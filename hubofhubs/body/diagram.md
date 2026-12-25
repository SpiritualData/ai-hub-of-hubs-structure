These are ESOI specifications rendered as a diagram (evolvable structure that optimizes intent). This page is generated from the solutions' outputs and the implementations' `uses_solution_ids` by `esoi diagram`; edit those specifications, not this page.

# Solution diagram: The Body

Body is the form of the system and the context that belongs to it, and it lets anyone apply the hub to their own system by declaring where the data lives, where requests come from and which enduring integrations the AI may use. Internal Context declares where the system's data lives, whether each source belongs to the system or to a person, and which outside tool reads it, keeps what the system knows in Card Store and keeps the run record. Intake Sources declares where the requests come from. Hands makes sure that the system's own AI tool registry, LLM platform and guardrails are accessible to the AI and used by it. Carry out a system's operations is how the AI then reads and changes the system: one list of what it may do, and a receipt for every call. Muscle Memory declares the common operations the system supports with the reply each one supports, and carries out a request that a model confirms is one of them, directly and in seconds, leaving every other request to the Mind. Example Matching finds, by nearness in meaning to labeled example requests, the few candidates that Muscle Memory puts to that confirmation, and it measures how often the right one is among them.

Each arrow points to a solution that uses the outputs of the one it comes from, and its label names those outputs.

```mermaid
flowchart LR
    accTitle: How the solutions of The Body connect
    accDescr: 2 solutions and 1 arrow. Each arrow runs from a solution to one that uses what it gives. The list below the diagram says the same in words.
    s0["Give the AI a system's internal context<br/>(give-the-ai-a-systems-internal-context)"]
    s1["Store and find cards<br/>(store-and-find-cards)"]
    s1 -->|"added_card_id, card, matching_cards, deleted, card_count"| s0
```

The same in words:

- Store and find cards gives added card id, card, matching cards, deleted, card count to Give the AI a system's internal context
