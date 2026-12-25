These are ESOI specifications rendered as a diagram (evolvable structure that optimizes intent). This page is generated from the solutions' outputs and the implementations' `uses_solution_ids` by `esoi diagram`; edit those specifications, not this page.

# Solution diagram: Consciousness

Consciousness is where the system adapts to the humans and policies it works for. Each AI rep is a consciousness of its own, real or imagined, and the rest of the system serves it the way it serves a person. Representatives hold who a rep is and the authority, data scope, preferences and quality profile it carries, with or without a person behind it, and delegate keeping and recalling its history to Long-Term Memory, which recalls through Context Retriever. Request Intake takes in what people ask through Intake Sources. The interactive entry is AI Session Experience: a person types in a plain terminal and each line goes through the front door, and a person can also work with the AI while it works, whatever harness does the work, watching each step and helper, stopping and resuming, sending a correction and seeing it taken up, and approving a risky step. It has three parts on one event and control contract: Terminal Experience draws the work and any question in a terminal, so the next line answers an open question; Frontend Interface carries the same session as plain data for a separate web or mobile frontend; and Structure In View shows which solutions the AI is working on and what each sub-agent does there, opened only on request. Prioritization is the one place that orders three things for a person: the work the system is about to start unasked, which Intelligence says is due; the asks that arrive from Judgment Calls once it has decided to ask; and the person's own goals, which Intelligence keeps live. It also turns priorities a person states or implies into ESOI. Judgment Calls decides whether to ask, proceed or decline when a step is risky, and how the ask is timed. Who Answers decides, for a pending input of a solution, whether a person or an AI representative answers it (what only a person holds goes to the person, an AI default is confirmed, what is already known is never asked, and alternatives become buttons), using the standing answers the person's Representative holds. Asks and Answers then carries an ask to the person as a plain mapping with one button per choice and carries the pressed button back to the source of the decision, applied once, from the source's own record. Feedback Learning proposes edits to specs and metrics, never to prompts. Those edits are applied directly, with no approval step, unless Judgment Calls decides to ask. Simulated People stand in for the people a measurement needs when the real ones cannot be asked: each is cast from a stated population, acts as a Representative of its own, and its judgement is recorded as simulated so that a real person's overrides it. Limit confirmations along a path uses Confirm or proceed on an AI answer to choose, over a whole path of work, the few answers an AI gave that the person confirms now, in one batch, and those they confirm afterwards. Ask the question that matters most looks beyond any one piece of work: among what a person has left open in what they care about, it chooses the one question whose answer would settle more than the asking costs them, or none.

Each arrow points to a solution that uses the outputs of the one it comes from, and its label names those outputs.

```mermaid
flowchart LR
    accTitle: How the solutions of Consciousness connect
    accDescr: 4 solutions and 2 arrows. Each arrow runs from a solution to one that uses what it gives. The list below the diagram says the same in words.
    s0["Confirm or proceed on an AI answer<br/>(confirm-or-proceed-on-an-ai-answer)"]
    s1["Understand next focus<br/>(understand-next-focus)"]
    s2["Ask the question that matters most<br/>(ask-the-question-that-matters-most)"]
    s3["Limit confirmations along a path<br/>(limit-confirmations-along-a-path)"]
    s0 -->|"decision, holds, chance_wrong, loss, reason"| s3
    s2 -->|"question, why, worth, others, quiet, next_at"| s1
```

The same in words:

- Confirm or proceed on an AI answer gives decision, holds, chance wrong, loss, reason to Limit confirmations along a path
- Ask the question that matters most gives question, why, worth, others, quiet, next at to Understand next focus
