These are ESOI specifications rendered as a diagram (evolvable structure that optimizes intent). This page is generated from the solutions' outputs and the implementations' `uses_solution_ids` by `esoi diagram`; edit those specifications, not this page.

# Solution diagram: Model Plumbing

Model Plumbing is how every part asks a model. Model Tier Chooser picks, per tier, the model that did the most passing work per unit of cost. Vendor Model Caller asks that vendor and steps to the next provider when one fails.

Each arrow points to a solution that uses the outputs of the one it comes from, and its label names those outputs.

```mermaid
flowchart LR
    accTitle: How the solutions of Model Plumbing connect
    accDescr: 8 solutions and 9 arrows. Each arrow runs from a solution to one that uses what it gives. The list below the diagram says the same in words.
    s0["Form a prompt from its solution<br/>(form-a-prompt-from-its-solution)"]
    s1["Select knowledge for a slot<br/>(select-knowledge-for-a-slot)"]
    s2["Rate a prompt solution<br/>(rate-a-prompt-solution)"]
    s3["Write a prompt solution spec<br/>(write-a-prompt-solution-spec)"]
    s4["specification-writing"]
    s5["Get the data for named slots<br/>(get-the-data-for-named-slots)"]
    s6["Migrate a prompt to a solution<br/>(migrate-a-prompt-to-a-solution)"]
    s7["Form a compact prompt from its solution<br/>(form-a-compact-prompt-from-its-solution)"]
    s0 -->|"prompt, schema, filled"| s2
    s0 -->|"prompt, schema, filled"| s3
    s0 -->|"prompt, schema, filled"| s6
    s0 -->|"prompt, schema, filled"| s7
    s1 -->|"selection, standards"| s0
    s1 -->|"selection, standards"| s5
    s2 -->|"checks, brief, rating"| s6
    s4 --> s3
    s5 -->|"data, selections, problems"| s0
```

The same in words:

- Form a prompt from its solution gives prompt, schema, filled to Rate a prompt solution
- Form a prompt from its solution gives prompt, schema, filled to Write a prompt solution spec
- Form a prompt from its solution gives prompt, schema, filled to Migrate a prompt to a solution
- Form a prompt from its solution gives prompt, schema, filled to Form a compact prompt from its solution
- Select knowledge for a slot gives selection, standards to Form a prompt from its solution
- Select knowledge for a slot gives selection, standards to Get the data for named slots
- Rate a prompt solution gives checks, brief, rating to Migrate a prompt to a solution
- specification-writing gives its result to Write a prompt solution spec
- Get the data for named slots gives data, selections, problems to Form a prompt from its solution
