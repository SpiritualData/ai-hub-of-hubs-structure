These are ESOI specifications rendered as a diagram (evolvable structure that optimizes intent). This page is generated from the solutions' outputs and the implementations' `uses_solution_ids` by `esoi diagram`; edit those specifications, not this page.

# Solution diagram: The World

World is how the system learns what is outside it and acts on it. Science returns observations of public research that a reader can cite. Tools lets the AI use the tool of a category through Web Search, File Reading, File Editing, Connected System Operations or Delegated Agent Sessions, and refuses a category the authority does not allow. File Editing makes its one-call edit through Vendor Model Caller at the tier that Model Tier Chooser picks. Model Plumbing is how every part asks a model, through Model Tier Chooser and Vendor Model Caller. Vendor Model Caller steps to the next provider when one fails. Learning keeps the research current by reading dates through Research Freshness Reader.

Each arrow points to a solution that uses the outputs of the one it comes from, and its label names those outputs.

```mermaid
flowchart LR
    s0["Send model calls through one path<br/>(send-model-calls-through-one-path)"]
    s1["Bring in public science<br/>(bring-in-public-science)"]
    s2["Keep recommendations current<br/>(keep-recommendations-current)"]
    s3["Report research freshness<br/>(report-research-freshness)"]
    s0 -->|"answer"| s1
    s0 -->|"answer"| s2
    s1 -->|"paper_observations"| s2
    s3 -->|"days_since, freshness_reading"| s2
```
