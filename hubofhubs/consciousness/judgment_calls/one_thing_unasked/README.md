# Offer one thing unasked

**Purpose:** Give a person who has not asked yet what somebody who knows their whole life would tell them at that hour.

Breadcrumb: [Top](../../../../esoi/README.md) > [Consciousness](../../README.md) > [Decide when to ask a person](../README.md) > Offer one thing unasked

Part of [Decide when to ask a person](../README.md)

## [Offer one thing unasked](README.md) ([`offer-one-thing-unasked`](SPECS.md#offer-one-thing-unasked))

**Approach:** Look at everything around a person when they arrive, and say the one thing with most at stake now, or say nothing.

**Out of scope:** Reminding of everything that is due, asking for values that are missing, and answering a request.

**Normally carried out by:** judgment calls (automation)

- **Problems:**
  - **[The question that matters goes unasked](../../SPECS.md#hprob-the-question-that-matters-is-not-asked):** A person carries open questions about what they want and how they will do it, and most AI assistants leave them unraised, ask them all at once in a form, or ask whichever came first, so the one answer that would settle the most stays missing.
- **Ideals:**
  - **[Asked only when wanted](../../SPECS.md#hideal-asked-only-when-the-person-would-want-it):** An AI representative asks a person when that person would want to be asked, and otherwise proceeds or declines.
- **Used by:** [Align with the people served](../../../README.md)
- **Entry call:** `hubofhubs.run("offer-one-thing-unasked", ...)`
- **Selected implementation:** **[One Call Over Their Days](SPECS.md#offer-one-thing-unaskedone_call_over_their_days):** One model call reads everything at once and answers in a fixed form, which is checked: an offer that is not whole or too long becomes quiet.
- **Metric:** **[Check answers against labels](SPECS.md#metric-for-offer-one-thing-unasked):** Lives with days, habits, notes and aims, some of them with nothing worth raising. A judge who sees only the life, the hour and the offer decides whether it is the thing with most at stake, true to the records and whole enough to act on, or whether quiet was right.
  - **Formula:** [(labelled-answer-check, 0.7), (real-use-replay, 0.3)]
  - **Measured by:**
    - **[labelled-answer-check](../../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)**
    - **[real-use-replay](../../../self/integrity/measuring_methods/SPECS.md#real-use-replay)**
- Implemented by: [`hubofhubs/consciousness/judgment_calls/one_thing_unasked/choosing.py`](choosing.py)

### Top implementations of Offer one thing unasked

| Implementation | Result | In use |
|---|---|---|
| One Call Over Their Days (`one_call_over_their_days`) | not measured | selected |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Check answers against labels](SPECS.md#metric-for-offer-one-thing-unasked)**. Lives with days, habits, notes and aims, some of them with nothing worth raising.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[One Call Over Their Days](SPECS.md#offer-one-thing-unaskedone_call_over_their_days)** | `offer-one-thing-unasked:one_call_over_their_days` | One model call reads everything at once and answers in a fixed form, which is checked: an offer that is not whole or too long becomes quiet. | [`choosing.py`](choosing.py) | selected | none |

## Metrics

- **[Check answers against labels](SPECS.md#metric-for-offer-one-thing-unasked):** Lives with days, habits, notes and aims, some of them with nothing worth raising. A judge who sees only the life, the hour and the offer decides whether it is the thing with most at stake, true to the records and whole enough to act on, or whether quiet was right.

## Where to go next

- Up: [hubofhubs/consciousness/judgment_calls](../README.md)
- Intent: [Consciousness](../../README.md)
- Repository: [top README](../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
