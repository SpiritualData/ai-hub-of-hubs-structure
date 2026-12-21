# Specifications of example_matching

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [The Body](../SPECS.md#body)

## Problems

### hprob-request-matched-to-examples-unmeasured

<!-- esoi-base: name=1dda31d2 description=5bb2ebb9 who_has_it=d806c084 significance=eeb2a52f impediment=2cdbc7bb constraints=1cfe2f18 workarounds=b3d4ecd9 solution_ids=b74f53c4 ideal_ids=92b94c68 parent_problem_ids=64e5f6f4 -->

**Name:** A request is matched to examples with nothing measured

**Description:** A product matches a person's request to labeled example requests by nearness in meaning, yet whether the right label is among the candidates stays unknown until a person is served wrongly.

**Who has it:** Teams whose AI chooses among the things a product supports (operations, routes, quick actions) from how a person worded a request.

**Significance:** A missing candidate sends an everyday request down the slow path, and a wrong one risks the wrong action. In one product the recorded result read as every request matched, while on wordings that were not copies of an example the right label was often not ranked first.

**Impediment:** Each product writes its own examples, its own search and its own test, so the same mistakes repeat unseen: test wordings copied from the examples, examples embedded in another way than requests, examples invented without looking at what people really asked.

**Constraints:** The hub hosts no vectors and names no embedding vendor: a product brings its own store or embedder.

**Workarounds:** A similarity threshold tuned by hand; a model shown the whole catalog on every request.

**Solution ids:**
- [match-requests-to-labeled-examples](#match-requests-to-labeled-examples) (Match requests to labeled examples)

**Ideal ids:**
- [hideal-dependable-candidates](#hideal-dependable-candidates) (Dependable candidates)

**Parent problem ids:**
- [HP2](../../SPECS.md#hp2) (Parts not compared on the job at hand)

## Ideals

### hideal-dependable-candidates

<!-- esoi-base: name=7172d890 principle=43812d28 state_description=4a1e9dca hints_of_measurement=95640a58 problem_ids=a52973b7 solution_ids=b74f53c4 parent_ideal_ids=f52f1be1 -->

**Name:** Dependable candidates

**Principle:** The label a request asks for is among the few candidates nearest it in meaning.

**State description:** A person words a request their own way and what they meant is already on the short list the system considers. When a new way of asking is missed, one added example teaches it, and the owner watches a number rise.

**Hints of measurement:** The share of fresh labelled requests whose label is among the first candidates, and how well the best score separates requests that have a label from requests that have none.

**Problem ids:**
- [hprob-request-matched-to-examples-unmeasured](#hprob-request-matched-to-examples-unmeasured) (A request is matched to examples with nothing measured)

**Solution ids:**
- [match-requests-to-labeled-examples](#match-requests-to-labeled-examples) (Match requests to labeled examples)

**Parent ideal ids:**
- [HI4](../../SPECS.md#hi4) (Swappable parts)

## Solutions

### match-requests-to-labeled-examples

<!-- esoi-base: name=49d315bc approach=79a27dd0 purpose=dcd0919a description=80e5937f out_of_scope=c07ab22f measures_of_success=8a139f8f milestones=6a2398bc knowledge=3170dd88 parameters=85f7e68c inputs=5dbf7081 outputs=d5bc163a effects=d350c234 usage_notes=cd9f3b6c application_question=ca2a8fe7 problem_ids=a52973b7 ideal_ids=92b94c68 metric_ids=2700be96 implementations=4718a81e interface_name=f9b8704d selected=7681fe06 authoritative_metric_id=2700be96 milestones_sentence=1e0c561b -->

> Chosen now: [Vote of the Nearest Three](#match-requests-to-labeled-examplesvoted_examples) (it is the one selected and the metric determines it best, 94 of 96 cases).

**Name:** Match requests to labeled examples

**Approach:** Embed a request the same way as the labeled examples, rank each label by its nearest examples, return the few best labels as candidates, and hold the example set to a measured share of fresh requests whose label is among them.

**Purpose:** Give a system the few labels a request most likely asks for, from how people have really worded such requests.

**Description:** A person's request finds the few labels it most likely asks for by nearness in meaning to labeled example requests. The examples are built from requests a product has already logged, and their quality is held to a number, so a product gains dependable candidates without writing its own matching or its own measure.

**Out of scope:** Deciding whether a request asks for any label at all (nearness cannot tell, so whoever uses the candidates decides), what a label does once chosen, and hosting the vectors.

**Measures of success:** The share of fresh labelled requests whose label is among the candidates returned, and the share whose label is ranked first; how well the best score separates requests that have a label from requests that have none; no test request copied from an example; seconds per search.

**Milestones:**
- candidates-on-invented-requests [metric=metric-example-matching@tier-3]
  - **Sentence:** On invented requests over three catalogs of eight labels, none copied from an example, the right label is among the three candidates returned for at least nine in ten, with a real embedder.
- one-product-real-wordings [metric=metric-example-matching@tier-3]
  - **Sentence:** One product records the number on its own labelled requests with its own embedder and store, and its examples are built from requests it had already logged.
- rival-ranking-measured [metric=metric-example-matching@tier-3]
  - **Sentence:** Ranking by one nearest example and ranking by a vote of the nearest three are recorded on the same requests, and the selected one follows the number.

**Knowledge:** A request and a labeled example are the same kind of text, so both are embedded with one role: with an embedder that has document and query roles, examples embedded as documents separated supported from unsupported requests at 0.77 and embedded as queries at 0.88 (one product, 73 requests, 2026-12-14). Nearness cannot reject: an unsupported request scored 0.75 against its nearest example, above most supported ones. Growing examples from misses plateaus: one product went from 85 to 94 percent on its development requests but only from 88 to 90 percent on held-out ones, after tripling its examples (2026-12-15). Masking content (names, titles, quoted text, dates, amounts) before embedding gains a few points on real wordings; what remains is mostly pairs of labels that serve the same request, which no ranking can separate and the label set must settle.

**Parameters:** candidate_limit (how many candidates are returned, 5 when none is given)

**Inputs:**
- request (the request to label)
- labeled_examples (example requests, each with its label)
- vector_search (the system's vector search, used instead of the embedder)
- embedder (the system's embedder, used instead of the vector search)
- test_requests (for the report, labelled requests that are not examples)
- logged_requests (for building examples, requests the system has already logged)
- label_purposes (for building examples, what each label is for)

**Outputs:**
- candidates (for a request, candidates best first, one per label, each with its nearest example and score)
- report (for a set of test requests, the measured shares)
- misses (for a set of test requests, the requests that were missed)
- confused_label_pairs (the pairs of labels most often confused)
- thin_labels (the labels with too few examples)
- labeled_logged_requests (for logged requests, each one given its label or marked as having none)
- reworded_requests (reworded copies of a real request with its names and figures replaced)

**Effects:**
- embedding_calls (one embedding of the request per search)
- model_calls (building examples makes one small model call per logged request)

**Usage notes:** To build this for a product: (1) list the labels and what each is for; (2) have a model give each request already logged its label, or none, where the requests are kept privately; (3) see which labels have fewer than eight examples and which requests have no label; (4) add examples, as reworded copies with names and figures replaced where the declaration is public; (5) keep labelled requests that are not examples as test requests and run the report with the product's own embedder and store; (6) hand the candidates to whatever decides, since nearness cannot say whether a request has a label at all.

**Application question:** What do people ask your system for, and where are the requests they have already made?

**Problem ids:**
- [hprob-request-matched-to-examples-unmeasured](#hprob-request-matched-to-examples-unmeasured) (A request is matched to examples with nothing measured)

**Ideal ids:**
- [hideal-dependable-candidates](#hideal-dependable-candidates) (Dependable candidates)

**Metric ids:**
- [metric-example-matching](#metric-for-match-requests-to-labeled-examples)

**Implementations:**
- [nearest_example](#match-requests-to-labeled-examplesnearest_example) (One Nearest Example)
- [voted_examples](#match-requests-to-labeled-examplesvoted_examples) (Vote of the Nearest Three)
- [masked_examples](#match-requests-to-labeled-examplesmasked_examples) (Nearest Example over Masked Requests)
- [fused_masked_examples](#match-requests-to-labeled-examplesfused_masked_examples) (Plain and Masked Rankings Fused)

**Interface name:** Matching

**Selected:** [voted_examples](#match-requests-to-labeled-examplesvoted_examples) (Vote of the Nearest Three)

**Authoritative metric id:** [metric-example-matching](#metric-for-match-requests-to-labeled-examples)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Tags:** text` to fill one): Tags.

## Implementations

### match-requests-to-labeled-examples:nearest_example

<!-- esoi-base: name=974a947c description=d2e766a4 advantages=a6d81d21 disadvantages=781028c3 artifacts=0d21ced5 solution_id=b74f53c4 -->

**Name:** One Nearest Example

**Description:** A label is ranked by the single labeled example nearest the request, found through the system's own vector search or, without one, by comparing the request with every example in memory.

**Advantages:** One well chosen example is enough to teach a new way of asking, and each candidate names the example that brought it.

**Disadvantages:** One example labeled wrongly, or worded loosely, pulls in the wrong label by itself.

**Artifacts:**
- [hubofhubs/body/example_matching/nearest_example.py](nearest_example.py)

**Solution id:** [match-requests-to-labeled-examples](#match-requests-to-labeled-examples) (Match requests to labeled examples)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### match-requests-to-labeled-examples:voted_examples

<!-- esoi-base: name=0478cc62 description=590a6f7f advantages=e3f970d0 disadvantages=f5e4edcd artifacts=877f5f35 solution_id=b74f53c4 -->

**Name:** Vote of the Nearest Three

**Description:** A label is ranked by the mean nearness of its three nearest labeled examples, through the same search.

**Advantages:** A single stray example cannot carry a label to the top.

**Disadvantages:** A label with few examples, or one whose requests come in very different forms, is ranked lower than it deserves.

**Artifacts:**
- [hubofhubs/body/example_matching/voted_examples.py](voted_examples.py)

**Solution id:** [match-requests-to-labeled-examples](#match-requests-to-labeled-examples) (Match requests to labeled examples)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### match-requests-to-labeled-examples:masked_examples

<!-- esoi-base: name=b85143b2 description=fc0a6157 advantages=d4639424 disadvantages=ce924ebe artifacts=2797d663 solution_id=b74f53c4 -->

**Name:** Nearest Example over Masked Requests

**Description:** A label is ranked by the single labeled example nearest the request after names, titles, quoted text, links, dates and amounts in both are replaced by neutral placeholders, so what is asked for outweighs what it is about.

**Advantages:** A request that names a person, a title or a date is matched on its form (what is being asked), not on the topic of its content.

**Disadvantages:** A request whose only clue is its content (a name that decides the label) loses it; capitalised words that are not names are masked too, and a product with no list of its own names masks only what its form shows.

**Artifacts:**
- [hubofhubs/body/example_matching/masked_examples.py](masked_examples.py)
- [hubofhubs/body/example_matching/masking.py](masking.py)

**Solution id:** [match-requests-to-labeled-examples](#match-requests-to-labeled-examples) (Match requests to labeled examples)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### match-requests-to-labeled-examples:fused_masked_examples

<!-- esoi-base: name=cbd1fca8 description=ba2dc793 advantages=3f930aa1 disadvantages=c689a875 artifacts=2797d663 solution_id=b74f53c4 -->

**Name:** Plain and Masked Rankings Fused

**Description:** A label is ranked by reciprocal rank fusion of two rankings, one over the plain texts and one over the masked texts, each by the single nearest example, with no tuned weight.

**Advantages:** A request is found by its form when its content misleads and by its content when the masking removed the clue.

**Disadvantages:** Two searches and two embeddings per request, and the score is a mean of cosines, not the fused rank.

**Artifacts:**
- [hubofhubs/body/example_matching/masked_examples.py](masked_examples.py)
- [hubofhubs/body/example_matching/masking.py](masking.py)

**Solution id:** [match-requests-to-labeled-examples](#match-requests-to-labeled-examples) (Match requests to labeled examples)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

## Metrics

### Metric for Match requests to labeled examples

<!-- esoi-base: purpose=521c5260 limitations=13fd8892 cascading_conditionals=831e54a9 formula=7da52a2f cascading_conditionals_when=29358811 solution_ids=b74f53c4 measuring_solution_ids=1adbea52 ideal_ids=92b94c68 command=33a5d616 parent_metric_ids=dc04f5fc -->

**Metric id:** metric-example-matching · **Measures:** [match-requests-to-labeled-examples](#match-requests-to-labeled-examples)

**Formula:** [(measurement-harness, 0.25), (reference-set-check, 0.25), (labelled-answer-check, 0.25), (resource-metering, 0.25)]

> **Measured by:**
>
> - **measurement-harness** ([measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness))
> - **reference-set-check** ([reference-set-check](../../self/integrity/measuring_methods/SPECS.md#reference-set-check))
> - **labelled-answer-check** ([labelled-answer-check](../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check))
> - **resource-metering** ([resource-metering](../../self/integrity/measuring_methods/SPECS.md#resource-metering))

**Purpose:** On labelled requests that are not examples: the share whose label is among the candidates returned, five unless set otherwise (this is the number compared). Also recorded: the share ranked first, how well the best score separates requests that have a label from requests that have none, the count of test requests copied from an example (the bar is none), and the median seconds per search. Requests with no label are run only for the separation and are left out of the shares. Cannot see: It cannot say whether a request should get a label at all. Invented requests differ from a product's own, so each product records its own number on its own requests.

**Limitations:** Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:**
- free [sample=full | real=no | gate=competitive | tier=2]
  - **When:** an implementation exists: the baseline that compares shared characters runs on every test request, with no model or embedder
- embedded [sample=full | real=yes | gate=competitive | tier=3]
  - **When:** the baseline is recorded: each implementation runs once on every test request with a real embedder, which costs under one cent

**Solution ids:**
- [match-requests-to-labeled-examples](#match-requests-to-labeled-examples) (Match requests to labeled examples)

**Measuring solution ids:**
- [measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [reference-set-check](../../self/integrity/measuring_methods/SPECS.md#reference-set-check)
- [labelled-answer-check](../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)
- [resource-metering](../../self/integrity/measuring_methods/SPECS.md#resource-metering)

**Ideal ids:**
- [hideal-dependable-candidates](#hideal-dependable-candidates) (Dependable candidates)

**Command:** esoi run example_matching --impl nearest_example

**Parent metric ids:**
- [metric-the-body](../../SPECS.md#metric-for-fit-the-hub-to-a-system)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters.
