# Act as a representative

**Purpose:** Let each representative act as itself over time: as the person it stands for would want, within the authority that person gave, or as the character it is when no person stands behind it.

Breadcrumb: [Top](../../../esoi/README.md) > [Consciousness](../README.md) > Act as a representative

Part of [Consciousness](../README.md)

## [Act as a representative](README.md) ([`act-as-a-representative`](SPECS.md#act-as-a-representative))

**Approach:** Resolve who the representative is and what it may do before work starts, and pass that identity to every part that remembers, recalls, asks or learns for it.

**Out of scope:** Keeping and recalling its history, choosing which part a request needs, deciding when to ask, learning from feedback and translating implied priorities.

- **Problems:**
  - **[Every person treated alike](../../SPECS.md#hprob-ai-treats-every-person-alike):** Most AI assistants use the same rule for every person, so they ask a person who wanted them to go ahead and act without asking a person who wanted to be asked.
  - **[Asking by one fixed rule](../SPECS.md#hprob-ai-asks-on-one-fixed-rule):** Most AI assistants decide when to ask by one fixed rule, so one person is interrupted for steps they would have allowed and another is surprised by steps they would have wanted to approve.
  - **[Feedback forgotten](../SPECS.md#hprob-feedback-is-forgotten):** In many assistants a correction changes the next reply but is not kept, so the person has to give it again.
  - **[A representative forgets its own past](../SPECS.md#hprob-a-representative-forgets-its-own-past):** An AI representative that works for several people across many projects keeps no history of its own (what it was asked, what it produced, which sources it used, how it was corrected), so each request meets a stranger; and what it does keep can reach an asker who may not see the project it came from.
  - **[Judgement built into each method and product](../../SPECS.md#hprob-judgement-built-into-each-method-and-product):** A method or a product that needs an AI's judgement (a rating against criteria, a person simulated, a correction recognised) builds its own model calls for it, so the same judgement is made differently in each place and improves in none.
- **Ideals:**
  - **[Asked only when wanted](../SPECS.md#hideal-asked-only-when-the-person-would-want-it):** An AI representative asks a person when that person would want to be asked, and otherwise proceeds or declines.
  - **[One continuous representative](../SPECS.md#hideal-a-representative-is-one-continuous-self):** A representative remembers its own work, sources and corrections across requests and askers, and shows each asker only what that asker may see.
  - **[Shared, measured judgement](../../SPECS.md#hideal-shared-measured-judgement):** A judgement is most trustworthy when its question belongs to whoever asks and its answer comes from the best measured way of answering that anyone knows.
- **Uses:** `@esoi/interpret-philosophy`, `@esoi/evolve-python-code`
- **Used by:** [Align with the people served](../../README.md)
- **Entry call:** `hubofhubs.run("act-as-a-representative", '')`
- **Selected implementation:** **[Declared Authority](SPECS.md#act-as-a-representativedeclared_authority):** Each representative is what was declared for it, a person's or a character's; one with no declaration gets the least authority over the asker's own data only, and its data scope never reaches past what the asker may open.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-act-as-a-representative):** Conformance cases written here (hubofhubs/consciousness/tests/test_consciousness.py): a declared person, an undeclared person, an unnamed one, another person's data scope, a character with no person, and a representative asked by someone else. Cannot see: Checks the declaration is carried, not that it matches what the person would want.
  - **Formula:** [(measurement-harness, 0.5), (scripted-check, 0.5)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
- Implemented by: [`hubofhubs/consciousness/representatives/__init__.py`](__init__.py), [`hubofhubs/consciousness/representatives/interface.py`](interface.py), [`hubofhubs/consciousness/representatives/quality.py`](quality.py), [`hubofhubs/consciousness/representatives/representatives.py`](representatives.py), [`hubofhubs/consciousness/representatives/stop_limits.py`](stop_limits.py), [`hubofhubs/consciousness/representatives/tests/test_background_and_feedback.py`](tests/test_background_and_feedback.py), [`hubofhubs/consciousness/representatives/tests/test_stated_philosophy.py`](tests/test_stated_philosophy.py), [`docs/reference/work-trace-event.schema.json`](../../../docs/reference/work-trace-event.schema.json) and 246 more

### Top implementations of Act as a representative

| Implementation | Result | In use |
|---|---|---|
| Declared Authority (`declared_authority`) | not measured | selected |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-act-as-a-representative)**. Conformance cases written here (hubofhubs/consciousness/tests/test_consciousness.py): a declared person, an undeclared person, an unnamed one, another person's data scope, a character with no person, and a representative asked by someone else.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Declared Authority](SPECS.md#act-as-a-representativedeclared_authority)** | `act-as-a-representative:declared_authority` | Each representative is what was declared for it, a person's or a character's; one with no declaration gets the least authority over the asker's own data only, and its data scope never reaches past what the asker may open. | [`representatives.py`](representatives.py) | selected | `@esoi/interpret-philosophy`, `@esoi/evolve-python-code` |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-act-as-a-representative):** Conformance cases written here (hubofhubs/consciousness/tests/test_consciousness.py): a declared person, an undeclared person, an unnamed one, another person's data scope, a character with no person, and a representative asked by someone else. Cannot see: Checks the declaration is carried, not that it matches what the person would want.

## Where to go next

- Up: [hubofhubs](../../README.md)
- Intent: [Consciousness](../README.md)
- Repository: [top README](../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
