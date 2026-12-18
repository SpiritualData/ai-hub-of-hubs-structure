# Specifications of spec_search

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Finding and Preparing Information for the Mind](../SPECS.md#subconscious)

## Solutions

### spec-search

<!-- esoi-base: name=d49afa6f implementations=0ac94c5d adopts=94549c39 -->

> No implementation is selected yet.

**Name:** Search specifications

**Approach:**

**Purpose:**

**Description:**

**Measures of success:**

**Milestones:**

**Implementations:**
- [problems_then_ideals](#spec-searchproblems_then_ideals) (Problems Then Ideals by Fused Retrieval)

**Adopts:** @esoi/spec-search

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Out of scope:** text` to fill one): Out of scope, Knowledge, Tags, Parameters, Inputs, Outputs, Effects, Usage notes, Application question, Problem ids, Ideal ids, Metric ids, Interface name, Selected, Authoritative metric id.

## Implementations

### spec-search:problems_then_ideals

<!-- esoi-base: name=8ddabfbb description=745cabff advantages=903099b4 disadvantages=ba2ea0c9 artifacts=3f44e405 solution_id=d96dea04 -->

**Name:** Problems Then Ideals by Fused Retrieval

**Description:** The hub's ranking of specifications, which ESOI adopts for Specification search and for the candidates Consider existing solutions lists for a new solution. Every specification is given one similarity to the request by fusing a lexical ranking with a dense (embedding) ranking by reciprocal rank, with the Context Retriever's fusion code. Each specification then takes a problem similarity and an ideal similarity from the problems and ideals it links to, and the order is the problem similarity in bands of a tenth first and the ideal similarity within a band. A request that nothing is close to returns nothing, which the search reads as nothing bears.

**Advantages:** Orders candidates the way the owner asked, by the problem each one answers before the ideal it serves, so a candidate for a new solution is a solution of the same problem. Meaning is matched as well as words, and a hub installed without the embedding model still ranks by words alone. Reuses the retrieval code the hub already measures.

**Disadvantages:** Needs the bge-small embedding model on the machine for meaning (about 67 MB, never downloaded by the ranking). On the hub's relevance cases it returns fewer of the solutions a request concerns than the similarity of each specification alone (measured on the Relevant Solutions cases when it was written), because a solution's own words count less than its problems. Its bands, floor and damping were fixed from reading, not fitted, and no metric has chosen them yet.

**Artifacts:**
- [hubofhubs/intelligence/subconscious/spec_search/ranking.py](ranking.py)

**Solution id:** [spec-search](#spec-search) (Search specifications)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.
