# Specifications of one_thing_unasked

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Consciousness](../../SPECS.md#consciousness)

## Solutions

### offer-one-thing-unasked

<!-- esoi-base: name=7913c5f0 approach=ddf86252 purpose=20e067f8 description=ef4dcc4c out_of_scope=f3bd390d measures_of_success=3d37b287 milestones=53507caf parameters=903ea500 inputs=4b5b46cf outputs=89d99ca6 effects=872eaad1 usage_notes=aec44422 operator=207acaf8 problem_ids=7b3557c9 ideal_ids=3ae861cb metric_ids=96a23f3c implementations=9382d3a8 interface_name=e756430d selected=9382d3a8 authoritative_metric_id=96a23f3c milestones_sentence=a7ee628f -->

> Chosen now: [One Call Over Their Days](#offer-one-thing-unaskedone_call_over_their_days) (it is the one selected).

**Name:** Offer one thing unasked

**Approach:** Look at everything around a person when they arrive, and say the one thing with most at stake now, or say nothing.

**Purpose:** Give a person who has not asked yet what somebody who knows their whole life would tell them at that hour.

**Description:** Recommends an act and not a question: what can't be done later, what somebody waits for, two aims that meet on one hour, a little preparation that makes a moment much better, or that enough is done and rest is right. It reads the days, habits, notes and aims together, writes what to do, why now and what the AI does with it, and learns from which offers were taken up and which were put aside. It guesses nothing about what the person will ask.

**Out of scope:** Reminding of everything that is due, asking for values that are missing, and answering a request.

**Measures of success:** How often the offer is the thing with most at stake at that hour, true to the records and whole enough to act on, how often it stays quiet when nothing is, and how often people take it up.

**Milestones:**
- right-thing-at-the-right-hour [metric=metric-one-thing-unasked@tier-4]
  - **Sentence:** On thirty lives the offer is the thing with most at stake, true to the records, or rightly none, in at least nine of ten (metric-one-thing-unasked).

**Parameters:** None.

**Inputs:**
- around (what stands around the person's days, as text)
- now (the day and hour where they are)
- ask (a model call)
- earlier (what was offered before and what they did with it)
- language (the language to write in)

**Outputs:**
- say (what to do and when)
- why (why this and why now)
- offer (the words of a button: the part the AI does)
- ask (the same as the person would say it to the AI)
- quiet (why nothing is offered, else empty)
- noticed (what the person has likely not seen in all of it, for any talk that follows)

**Effects:** None: the caller shows it, keeps it and keeps what was done with it.

**Usage notes:** `hubofhubs.run("offer-one-thing-unasked", {"around": "...", "now": "Monday 2026-01-05, 08:10", "ask": ask})`. Work it out before the person waits for it, and keep it until what it rests on changes.

**Operator:** judgment calls (automation)

**Problem ids:**
- [hprob-the-question-that-matters-is-not-asked](../../SPECS.md#hprob-the-question-that-matters-is-not-asked) (The question that matters goes unasked)

**Ideal ids:**
- [hideal-asked-only-when-the-person-would-want-it](../../SPECS.md#hideal-asked-only-when-the-person-would-want-it) (Asked only when wanted)

**Metric ids:**
- [metric-one-thing-unasked](#metric-for-offer-one-thing-unasked)

**Implementations:**
- [one_call_over_their_days](#offer-one-thing-unaskedone_call_over_their_days) (One Call Over Their Days)

**Interface name:** OfferingUnasked

**Selected:** [one_call_over_their_days](#offer-one-thing-unaskedone_call_over_their_days) (One Call Over Their Days)

**Authoritative metric id:** [metric-one-thing-unasked](#metric-for-offer-one-thing-unasked)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Knowledge:** text` to fill one): Knowledge, Tags, Application question, Specializes.

## Implementations

### offer-one-thing-unasked:one_call_over_their_days

<!-- esoi-base: name=1aaeaba2 description=d30ea0dd advantages=2ad247d9 disadvantages=92e29765 artifacts=bebc0ed1 solution_id=7ca90597 -->

**Name:** One Call Over Their Days

**Description:** One model call reads everything at once and answers in a fixed form, which is checked: an offer that is not whole or too long becomes quiet.

**Advantages:** Sees what only shows when all is read together, as two aims on one hour. Costs one call for each change of the day.

**Disadvantages:** Rests on one judgement of one model, with no second reading, and knows only what the records hold.

**Artifacts:**
- [hubofhubs/consciousness/judgment_calls/one_thing_unasked/choosing.py](choosing.py)

**Solution id:** [offer-one-thing-unasked](#offer-one-thing-unasked) (Offer one thing unasked)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent, Baseline.

## Metrics

### Metric for Offer one thing unasked

<!-- esoi-base: purpose=db14c691 limitations=c6f62c97 cascading_conditionals=fb9d2d94 formula=78a7b588 cascading_conditionals_instruction=d275e295 cascading_conditionals_pass=a663db5a cascading_conditionals_when=1fcaa31f solution_ids=7ca90597 measuring_solution_ids=02ff5511 ideal_ids=3ae861cb parent_metric_ids=4e170151 -->

**Metric id:** metric-one-thing-unasked · **Measures:** [offer-one-thing-unasked](#offer-one-thing-unasked)

**Formula:** [(labelled-answer-check, 0.7), (real-use-replay, 0.3)]

> **Measured by:**
>
> - **labelled-answer-check** ([labelled-answer-check](../../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check))
> - **real-use-replay** ([real-use-replay](../../../self/integrity/measuring_methods/SPECS.md#real-use-replay))

**Purpose:** Lives with days, habits, notes and aims, some of them with nothing worth raising. A judge who sees only the life, the hour and the offer decides whether it is the thing with most at stake, true to the records and whole enough to act on, or whether quiet was right.

**Limitations:** Cannot see whether the person was glad of it; the lives are written and not real, and the judge is a model.

**Cascading conditionals:**
- offered [sample=sample:3 | real=yes | gate=all-pass | tier=3]
  - **Instruction:** Three lives in the running product: one with a moment that cannot be done later, one with two aims on one hour, one with nothing to raise.
  - **Pass:** All three are right.
  - **When:** The offer shows in the product.
- lives [sample=sample:30 | real=yes | min-pass-rate=0.9 | tier=4]
  - **Instruction:** Thirty lives over all hours of the day.
  - **Pass:** At least 0.9 are right.
  - **When:** The three are right.
- lived [sample=sample:100 | real=yes | tier=5]
  - **Instruction:** A hundred real offers: taken up, put aside or passed by.
  - **Pass:** At least three in ten are taken up, and fewer are put aside than taken up.
  - **When:** A hundred offers have been shown.

**Solution ids:**
- [offer-one-thing-unasked](#offer-one-thing-unasked) (Offer one thing unasked)

**Measuring solution ids:**
- [labelled-answer-check](../../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)
- [real-use-replay](../../../self/integrity/measuring_methods/SPECS.md#real-use-replay)

**Ideal ids:**
- [hideal-asked-only-when-the-person-would-want-it](../../SPECS.md#hideal-asked-only-when-the-person-would-want-it) (Asked only when wanted)

**Parent metric ids:**
- [metric-judgment-calls](../SPECS.md#metric-for-decide-when-to-ask-a-person)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters, Command.
