# Specifications of example_matching

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [The form and internal context of a system](../SPECS.md#body)

## Problems

### hprob-request-matched-to-examples-unmeasured

<!-- esoi-base: name=1dda31d2 description=5bb2ebb9 who_has_it=d806c084 significance=eeb2a52f impediment=2cdbc7bb constraints=1cfe2f18 workarounds=b3d4ecd9 solution_ids=4b4b49ed ideal_ids=92b94c68 parent_problem_ids=64e5f6f4 -->

**Name**: A request is matched to examples with nothing measured

**Description**: A product matches a person's request to labeled example requests by nearness in meaning, yet whether the right label is among the candidates stays unknown until a person is served wrongly.

**Who has it**: Teams whose AI chooses among the things a product supports (operations, routes, quick actions) from how a person worded a request.

**Significance**: A missing candidate sends an everyday request down the slow path, and a wrong one risks the wrong action. In one product the recorded result read as every request matched, while on wordings that were not copies of an example the right label was often not ranked first.

**Impediment**: Each product writes its own examples, its own search and its own test, so the same mistakes repeat unseen: test wordings copied from the examples, examples embedded in another way than requests, examples invented without looking at what people really asked.

**Constraints**: The hub hosts no vectors and names no embedding vendor: a product brings its own store or embedder.

**Workarounds**: A similarity threshold tuned by hand; a model shown the whole catalog on every request.

**Solution ids**:
- [example-matching](#example-matching) (Example Matching)

**Ideal ids**:
- [hideal-dependable-candidates](#hideal-dependable-candidates) (Dependable candidates)

**Parent problem ids**:
- [HP2](../../SPECS.md#hp2) (Parts not compared on the job at hand)

## Ideals

### hideal-dependable-candidates

<!-- esoi-base: name=7172d890 principle=43812d28 state_description=4a1e9dca hints_of_measurement=95640a58 problem_ids=a52973b7 solution_ids=4b4b49ed parent_ideal_ids=f52f1be1 -->

**Name**: Dependable candidates

**Principle**: The label a request asks for is among the few candidates nearest it in meaning.

**State description**: A person words a request their own way and what they meant is already on the short list the system considers. When a new way of asking is missed, one added example teaches it, and the owner watches a number rise.

**Hints of measurement**: The share of fresh labelled requests whose label is among the first candidates, and how well the best score separates requests that have a label from requests that have none.

**Problem ids**:
- [hprob-request-matched-to-examples-unmeasured](#hprob-request-matched-to-examples-unmeasured) (A request is matched to examples with nothing measured)

**Solution ids**:
- [example-matching](#example-matching) (Example Matching)

**Parent ideal ids**:
- [HI4](../../SPECS.md#hi4) (Swappable parts)

## Solutions

### example-matching

<!-- esoi-base: name=10406a51 description=80e5937f purpose=dcd0919a approach=d9f8c2b2 out_of_scope=c07ab22f measures_of_success=5a77f117 milestones=6a2398bc knowledge=f4af9dad parameters=290f73a9 inputs=513df35d outputs=0b10172f effects=7851bea7 usage_notes=d699c10d application_question=ca2a8fe7 problem_ids=a52973b7 ideal_ids=92b94c68 metric_ids=2700be96 implementations=bc2964a0 interface_name=f9b8704d selected=7681fe06 authoritative_metric_id=2700be96 milestones_sentence=b5054dc1 -->

> Chosen now: [Vote of the nearest three](#example-matchingvoted_examples) (it is the one selected and the metric determines it best, 94 of 96 cases).

**Name**: Example Matching

**Description**: A person's request finds the few labels it most likely asks for by nearness in meaning to labeled example requests. The examples are built from requests a product has already logged, and their quality is held to a number, so a product gains dependable candidates without writing its own matching or its own measure.

**Purpose**: Give a system the few labels a request most likely asks for, from how people have really worded such requests.

**Approach**: Embed a request the same way as the labeled examples, rank each label by its nearest examples, and hold the example set to a measured share of fresh requests whose label is among the candidates.

**Out of scope**: Deciding whether a request asks for any label at all (nearness cannot tell, so whoever uses the candidates decides), what a label does once chosen, and hosting the vectors.

**Measures of success**: The share of fresh labelled requests whose label is among the first candidates, and the share ranked first; how well best scores separate labelled from unlabelled requests; no test request copied from an example; seconds per search.

**Milestones**:
- candidates-on-invented-requests [metric=metric-example-matching@tier-3]
  - **Sentence**: On invented requests over three catalogs, none copied from an example, the right label is among the first three candidates for at least nine in ten, with a real embedder.
- one-product-real-wordings [metric=metric-example-matching@tier-3]
  - **Sentence**: One product records the number on its own labelled requests with its own embedder and store, and its examples are built from requests it had already logged.
- rival-ranking-measured [metric=metric-example-matching@tier-3]
  - **Sentence**: Ranking by one nearest example and ranking by a vote of the nearest three are recorded on the same requests, and the selected one follows the number.

**Knowledge**: A request and a labeled example are the same kind of text, so both are embedded with one role: with an embedder that has document and query roles, examples embedded as documents separated supported from unsupported requests at 0.77 and embedded as queries at 0.88 (one product, 73 requests, 2026-12-14). Nearness cannot reject: an unsupported request scored 0.75 against its nearest example, above most supported ones.

**Parameters**: How many candidates are returned (5 when none is given).

**Inputs**: A request, labeled example requests, and the system's vector search or its embedder. For the report, labelled requests that are not examples. For building examples, requests the system has already logged and what each label is for.

**Outputs**: Candidates best first, one per label, each with its nearest example and score. A report with the measured shares, the misses, the labels most confused and the labels with too few examples. Logged requests each labelled or marked as served by no label, and neutral wordings of a real request.

**Effects**: One embedding of the request per search. Building examples makes one small model call per logged request.

**Usage notes**: To build this for a product: (1) list the labels and what each is for; (2) run label_requests over requests already logged, where they are kept privately; (3) read example_plan for labels with fewer than eight examples and for requests no label serves; (4) add examples, through neutral_wordings where the declaration is public; (5) keep labelled requests that are not examples as test cases and run matching_report with the product's own embedder and store; (6) hand the candidates to whatever decides, such as Muscle Memory, where a model confirms one or none.

**Application question**: What do people ask your system for, and where are the requests they have already made?

**Problem ids**:
- [hprob-request-matched-to-examples-unmeasured](#hprob-request-matched-to-examples-unmeasured) (A request is matched to examples with nothing measured)

**Ideal ids**:
- [hideal-dependable-candidates](#hideal-dependable-candidates) (Dependable candidates)

**Metric ids**:
- [metric-example-matching](#metric-example-matching) (Right label among the candidates)

**Implementations**:
- [nearest_example](#example-matchingnearest_example) (One nearest example)
- [voted_examples](#example-matchingvoted_examples) (Vote of the nearest three)

**Interface name**: Matching

**Selected**: [voted_examples](#example-matchingvoted_examples) (Vote of the nearest three)

**Authoritative metric id**: [metric-example-matching](#metric-example-matching) (Right label among the candidates)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Research question**: text` to fill one): Research question, Tags, Application answer, Certainty, Change driver, Delegates to.

## Implementations

### example-matching:nearest_example

<!-- esoi-base: solution_id=4b4b49ed name=00868c3b description=d2e766a4 advantages=a6d81d21 disadvantages=781028c3 artifacts=0d21ced5 -->

**Solution id**: [example-matching](#example-matching) (Example Matching)

**Name**: One nearest example

**Description**: A label is ranked by the single labeled example nearest the request, found through the system's own vector search or, without one, by comparing the request with every example in memory.

**Advantages**: One well chosen example is enough to teach a new way of asking, and each candidate names the example that brought it.

**Disadvantages**: One example labeled wrongly, or worded loosely, pulls in the wrong label by itself.

**Artifacts**:
- [hubofhubs/body/example_matching/nearest_example.py](nearest_example.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

### example-matching:voted_examples

<!-- esoi-base: solution_id=4b4b49ed name=7b5eb636 description=590a6f7f advantages=e3f970d0 disadvantages=f5e4edcd artifacts=877f5f35 -->

**Solution id**: [example-matching](#example-matching) (Example Matching)

**Name**: Vote of the nearest three

**Description**: A label is ranked by the mean nearness of its three nearest labeled examples, through the same search.

**Advantages**: A single stray example cannot carry a label to the top.

**Disadvantages**: A label with few examples, or one whose requests come in very different forms, is ranked lower than it deserves.

**Artifacts**:
- [hubofhubs/body/example_matching/voted_examples.py](voted_examples.py)

> Not filled in (add a line such as `**Uses solution ids**: text` to fill one): Uses solution ids, Sub intent.

## Metrics

### metric-example-matching

<!-- esoi-base: name=431d8379 purpose=a8c319d2 record=09a22221 limitations=69076af9 cascading_conditionals=831e54a9 cascading_conditionals_when=fd211824 solution_ids=4b4b49ed ideal_ids=92b94c68 command=33a5d616 parent_metric_ids=dc04f5fc -->

**Name**: Right label among the candidates

**Purpose**: Ensures the label a request asks for is among the few candidates found by meaning, on requests that are not copies of any example, so whatever decides next chooses from the right short list.

**Record**: On labelled requests: the share whose label is among the first candidates (the number compared), the share ranked first, how well best scores separate labelled from unlabelled requests, the count of test requests copied from an example (none is the bar), and the median seconds per search. Unlabelled requests are run only for the separation and are left out of the shares.

**Limitations**: It cannot say whether a request should get a label at all. Invented requests differ from a product's own, so each product records its own number on its own requests.

**Cascading conditionals**:
- free [sample=full | real=no | gate=competitive | tier=2]
  - **When**: an arm exists: the baseline that compares shared characters runs on every case with no model or embedder
- embedded [sample=full | real=yes | gate=competitive | tier=3]
  - **When**: the baseline is recorded: each arm runs once on every case with a real embedder, which costs under one cent

**Solution ids**:
- [example-matching](#example-matching) (Example Matching)

**Ideal ids**:
- [hideal-dependable-candidates](#hideal-dependable-candidates) (Dependable candidates)

**Command**: esoi run example_matching --impl nearest_example

**Parent metric ids**:
- [metric-the-body](../../SPECS.md#metric-the-body) (A system fits by declaration)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration.
