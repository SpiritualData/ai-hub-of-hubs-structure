These are ESOI specifications rendered as a diagram (evolvable structure that optimizes intent). This page is generated from the solutions' outputs and the implementations' `uses_solution_ids` by `esoi diagram`; edit those specifications, not this page.

# Solution diagram: The Mind

Context Intake takes in what was prepared for a request and what the workers brought back, as one view. Resolve a Reference ties each phrase the prepared context lists (a person's name, a goal's title) to the one candidate it names, and abstains when it does not clearly name exactly one, so nothing acts on a guess. Planner breaks the request into pieces, each with the sub-goal it must meet. Route a Request reads what the plan asks of the system (to tell something, to change something, to write a text, or not yet understood), and a request that needs clarifying passes nothing on. For each piece, Gate a Piece before it is handed on applies the Nervous System's risk signal for the kind of step the piece's own solution declares, and then Judgment Calls' decision for the person whether to proceed or ask; a piece it does not let through is not passed on. After an attempt that fell short, Replan the Pieces that Did Not Deliver reads from the last results which pieces failed and gives the Planner those, so Plan a Request into Pieces plans only them again. Delegation passes each allowed piece to the worker its category names, only when a worker is needed, with the Representative's authority and the done-standard of the sub-goal. A piece that changes a project's code can be handed on through Change a Project's Code, which takes the done-standard from that project's own records, tells the worker before it writes and sends the work back while something is missing. Response Writer writes the plan, request or communication from the results, to the quality profile. Continue a path from kept outputs uses Limit confirmations along a path when work made of several steps stops for a person, and goes on with their answers without running again what did not change.

Each arrow points to a solution that uses the outputs of the one it comes from, and its label names those outputs.

```mermaid
flowchart LR
    accTitle: How the solutions of The Mind connect
    accDescr: 3 solutions and 2 arrows. Each arrow runs from a solution to one that uses what it gives. The list below the diagram says the same in words.
    s0["Plan a request into pieces<br/>(plan-a-request-into-pieces)"]
    s1["Replan the pieces that did not deliver<br/>(replan-the-pieces-that-did-not-deliver)"]
    s2["Route a request<br/>(route-a-request)"]
    s0 -->|"pieces"| s1
    s0 -->|"pieces"| s2
```

The same in words:

- Plan a request into pieces gives pieces to Replan the pieces that did not deliver
- Plan a request into pieces gives pieces to Route a request
