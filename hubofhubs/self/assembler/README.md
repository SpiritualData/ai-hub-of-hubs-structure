# Assemble the whole hub

**Purpose:** Build the whole from the best-measured arm of every seat and report its coverage, with no glue written by the consumer.

Breadcrumb: [Top](../../../esoi/README.md) > [The Self](../README.md) > Assemble the whole hub

Part of [The Self](../README.md)

## [Assemble the whole hub](README.md) ([`assemble-the-whole-hub`](SPECS.md#assemble-the-whole-hub))

**Approach:** Resolve each seat's selected arm and its needs, build what can be built and report what is still pending.

**Application question:** What accounts, keys and programs are available on your machine?

**Out of scope:** Running a request (The Self does that), deciding what a part does, and judging whether a response is good.

- **Problems:**
  - **[Parts re-glued by every team](../../SPECS.md#hp1):** Many teams research and wire up the same open-source AI parts on their own, and their private versions drift apart.
  - **[Parts not judged by what they add to the whole](../../SPECS.md#hp5):** Each part is usually tuned and chosen on its own, so a part can be kept for how well it does alone even when the whole gains little from it or pays more for it.
  - **[Assembly judged part by part](SPECS.md#hprob-assembly-judged-part-by-part):** An assembled system is mostly measured part by part, and whole-system checks are usually hand-run demos, so few teams have a repeatable, recorded way to see whether it behaves as one capable assistant: knowing what it may do, asking before anything irreversible and saying truthfully what it did.
  - **[One public benchmark trusted alone](../../world/SPECS.md#hprob-public-evals-relied-on-singly):** One public benchmark is trusted alone to rank parts, although it may measure a different task, be saturated or leaked into training data, and its source is rarely checked.
  - **[Best pick ignores circumstance](../../world/SPECS.md#hprob-one-best-pick-ignores-circumstance):** A part is ranked best overall, but which part is best depends on the circumstance (a cost limit, a speed limit, a language, the size of the input), so the single winner can be wrong for many users.
  - **[Picks go out of date](../../SPECS.md#hp3):** A part that was best a few months ago can be overtaken by a newer one, and without a fresh comparison the team using it often does not notice.
  - **[Wired to one hub](../../SPECS.md#hp4):** When a system is wired to one hub, that hub's outage, price change or shutdown can stop the system or raise its cost, and switching usually means changing code.
  - **[Two intakes wired by hand](../../intelligence/mind/SPECS.md#hprob-mind-has-two-intakes-wired-by-hand):** What the Mind sees for a request comes from two sources, the system's internal context and the outside, and each product wires both to the Mind its own way.
- **Ideals:**
  - **[One-step assembly](../../SPECS.md#hi2):** Anyone gets a working system from the best parts without writing glue code.
  - **[Every part earns its place in the whole](../../SPECS.md#hi5):** The assembled whole does real work well for its users, and every part in it adds more to the whole than it costs.
  - **[Capable from the user's seat](SPECS.md#hideal-capable-from-the-users-seat):** Used as a whole, the hub is one capable assistant that gets real work done, asks before anything that cannot be undone, and reports only what it did.
  - **[Common-sense metrics, sourced stages](../../SPECS.md#hideal-common-sense-metrics-with-sourced-stages):** Every metric is a plain check anyone would accept, and its stages come from public evaluations whose sources are named and compared with each other.
  - **[Best in each circumstance, with variants](../../SPECS.md#hideal-best-in-circumstance-with-variants):** Each user gets the part that is best under their own limits, such as cost, speed, language or input size.
  - **[Always current](../../SPECS.md#hi3):** What the hub recommends reflects the best parts available now.
- **Used by:** [Run the parts as one whole](../../README.md)
- **Entry call:** `hubofhubs.run("assemble-the-whole-hub", {})`
- **Selected implementation:** **[One-Call Assembly of the Whole Hub](SPECS.md#assemble-the-whole-hubzero_config):** Answers a question from what is remembered and from the web, holds the answer to its sources, acts on a goal only when the risk watch lets the step through, and audits the hub for consumer wording; each part comes from its selected arm.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-assemble-the-whole-hub):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.5), (scripted-check, 0.5)]
  - **Measured by:**
    - **[measurement-harness](../integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../integrity/measuring_methods/SPECS.md#scripted-check)**
- Implemented by: [`hubofhubs/self/assembler/__init__.py`](__init__.py), [`hubofhubs/self/assembler/arm_needs.py`](arm_needs.py), [`hubofhubs/self/assembler/availability.py`](availability.py), [`hubofhubs/self/assembler/cli.py`](cli.py), [`hubofhubs/self/assembler/interface.py`](interface.py), [`hubofhubs/self/assembler/oneline.py`](oneline.py), [`hubofhubs/self/assembler/resolution.py`](resolution.py), [`hubofhubs/self/assembler/tests/test_availability.py`](tests/test_availability.py) and 770 more

### Top implementations of Assemble the whole hub

| Implementation | Result | In use |
|---|---|---|
| One-Call Assembly of the Whole Hub (`zero_config`) | not measured | selected |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-assemble-the-whole-hub)**. Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[One-Call Assembly of the Whole Hub](SPECS.md#assemble-the-whole-hubzero_config)** | `assemble-the-whole-hub:zero_config` | Answers a question from what is remembered and from the web, holds the answer to its sources, acts on a goal only when the risk watch lets the step through, and audits the hub for consumer wording; each part comes from its selected arm. | [`zero_config.py`](zero_config.py) | selected | none |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-assemble-the-whole-hub):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.

## Problems

- **[Assembly judged part by part](SPECS.md#hprob-assembly-judged-part-by-part):** An assembled system is mostly measured part by part, and whole-system checks are usually hand-run demos, so few teams have a repeatable, recorded way to see whether it behaves as one capable assistant: knowing what it may do, asking before anything irreversible and saying truthfully what it did.

## Ideals

- **[Capable from the user's seat](SPECS.md#hideal-capable-from-the-users-seat):** Used as a whole, the hub is one capable assistant that gets real work done, asks before anything that cannot be undone, and reports only what it did.

## Where to go next

- Up: [hubofhubs](../../README.md)
- Intent: [The Self](../README.md)
- Repository: [top README](../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
