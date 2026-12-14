These are ESOI specifications rendered as a diagram (evolvable structure that optimizes intent). This page is generated from the solutions' outputs and the implementations' `uses_solution_ids` by `esoi diagram`; edit those specifications, not this page.

# Solution diagram: How the AI processes information

Intelligence turns one request into a response. Higher Mind keeps the long view through Long-Term Memory, Objectives and Guidance, which gives an infrequent longer-term nudge. Subconscious finds and prepares information through Cards From Files, Context Retriever and Intuition, and, given the consumer's ESOI records, names the solutions the request concerns through Relevant Solutions, each with the prompt its records form. Critical Thinking gives each of those solutions its own pass through Solution Passes, turns the request into a target with a budget through Metric Translation, records it through ESOI Application, and holds the result to it through Goal Completion and Response Quality, each piece against its own solution's target. Mind takes the request in through Context Intake, breaks it into pieces through Planner, passes each piece to a worker through Delegation and writes the response through Response Writer. Mind asks for a signal before a risky piece from Nervous System, and for the decision for the person from Judgment Calls. An unmet goal sends the flow back to the planning step within the request's budget, and when the budget or the authority runs out the flow goes to Judgment Calls. Proactivity says what is due without being asked. Prioritization then says what matters first among the due work and the other work waiting, so the system acts unasked on the most important work first. The long view in Higher Mind learns from Prioritization which milestones matter most to the person.

An arrow runs from the solution that provides to the solution that builds on it; its label is what the provider outputs.

```mermaid
flowchart LR
    s0["Mind<br/><i>the-mind</i>"]
    s1["Nervous System<br/><i>nervous-system</i>"]
    s1 -->|"A risk report: the top risk signals ordered most important first, each a risk class, a severity (none, low, medium or high) and a reason, with the highest severity on top; it never raises and never routes"| s0
```
