# Make integrations accessible to the AI

**Purpose:** Make the integrations a system already depends on accessible to the AI and actually used.

Breadcrumb: [Top](../../../esoi/README.md) > [The Body](../README.md) > Make integrations accessible to the AI

Part of [The Body](../README.md)

## [Make integrations accessible to the AI](README.md) ([`make-integrations-accessible-to-the-ai`](SPECS.md#make-integrations-accessible-to-the-ai))

**Approach:** Read the system's declaration of its integrations, check that each is reachable by the AI, and report the ones that are declared but unused.

**Out of scope:** Calling a tool of the outside world (Use the best tool of each category does that), supplying the models and guardrails (World and Model Plumbing do that), and measuring how much code a connection needs (a metric of Tools).

- **Problems:**
  - **[App connections rebuilt by every product](SPECS.md#hp7):** Many products rebuild each app connection (calendar, drive, notes, chat) with their own screen, storage and tool code, so a new app costs code in every layer and often arrives months after hubs list it.
  - **[Enduring integrations unused](SPECS.md#hprob-enduring-integrations-unused):** A system often already has enduring integrations, such as its own AI tool registry, LLM platform and guardrails, and the AI cannot reach them or does not use them.
  - **[Parts not compared on the job at hand](../../SPECS.md#hp2):** Lists of hubs say what exists, not which works best for a given job or how well parts work together. Public benchmarks rank some parts, but rarely on the cases a team actually has, and rarely together.
  - **[One integration needs several hubs](SPECS.md#hprob-one-integration-needs-several-hubs):** An app connection (a calendar, a drive, a chat) is often served better by several hubs combined than by any one, but a product usually wires a single hub and hand-writes the rest.
- **Ideals:**
  - **[One-step assembly](../../SPECS.md#hi2):** Anyone gets a working system from the best parts without writing glue code.
  - **[Enduring integrations reach the AI](SPECS.md#hideal-enduring-integrations-reach-the-ai):** The integrations a system already governs are accessible to the AI and used by it.
  - **[Every connected app fully usable](SPECS.md#hideal-hubs-combined-per-integration):** Each app a user connects offers everything the AI may do with it, and a new app needs no new code.
- **Used by:** [Fit the hub to a system](../../README.md)
- **Entry call:** `hubofhubs.run("make-integrations-accessible-to-the-ai", '')`
- **Selected implementation:** **[Declared and Used](SPECS.md#make-integrations-accessible-to-the-aideclared_and_used):** Lists each declared integration of the system with ``reachable`` (it names a ``tool`` the AI can call and is not marked ``disabled``) and ``used`` (a recent run record lists it in ``used``), and marks the ones declared but never used so they are reported rather than forgotten.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-make-integrations-accessible-to-the-ai):** Eight written cases (evaluation/hands/build_cases.py): a declaration and the run records of a period with the expected list: integrations that are used, declared but idle, cut off (no tool named or disabled), two systems in one declaration, a system that declares nothing and a run that names an integration nobody declared. One number: the share of cases whose list equals the expected list. A real system's own declaration and runs are not in this set. Cannot see: The declarations and run records are written, not a real system's.
  - **Formula:** [(measurement-harness, 0.3333), (scripted-check, 0.3333), (resource-metering, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[resource-metering](../../self/integrity/measuring_methods/SPECS.md#resource-metering)**
- Implemented by: [`hubofhubs/body/hands/integrations.py`](integrations.py), [`docs/explanation/compared.md`](../../../docs/explanation/compared.md), [`docs/explanation/glossary.md`](../../../docs/explanation/glossary.md), [`docs/explanation/how-each-part-relates-to-esoi.md`](../../../docs/explanation/how-each-part-relates-to-esoi.md), [`docs/explanation/how-we-measure.md`](../../../docs/explanation/how-we-measure.md), [`docs/explanation/layout-of-the-hub.md`](../../../docs/explanation/layout-of-the-hub.md), [`docs/explanation/muscle-memory-and-its-analogy.md`](../../../docs/explanation/muscle-memory-and-its-analogy.md), [`docs/explanation/neural-pathways-and-its-analogy.md`](../../../docs/explanation/neural-pathways-and-its-analogy.md) and 67 more

### Top implementations of Make integrations accessible to the AI

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Declared and Used (`declared_and_used`) | 100% (8 of 8 cases) | free | selected |
| 2 | Declaration Only (`declaration_only`) | 50% (4 of 8 cases) | free |  |

How sure: not yet. The lead of `declared_and_used` over `declaration_only` isn't enough to expect the same on other cases, and more would settle it.

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-make-integrations-accessible-to-the-ai)**. Eight written cases (evaluation/hands/build_cases.py): a declaration and the run records of a period with the expected list: integrations that are used, declared but idle, cut off (no tool named or disabled), two systems in one declaration, a system that declares nothing and a run that names an integration nobody declared.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## One level below

- **[Carry out a system's operations](system_operations/README.md)** (solution with implementations): Let the AI act in a system it did not build, with each promise and each report resting on what that system says.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Declaration Only](SPECS.md#make-integrations-accessible-to-the-aideclaration_only)** | `make-integrations-accessible-to-the-ai:declaration_only` | Lists the declared integrations as the declaration gives them and checks neither reach nor use: a list a registry can print, which cannot say that a declared integration is idle or cut off. | [`integrations.py`](integrations.py) |  | none |
| **[Declared and Used](SPECS.md#make-integrations-accessible-to-the-aideclared_and_used)** | `make-integrations-accessible-to-the-ai:declared_and_used` | Lists each declared integration of the system with ``reachable`` (it names a ``tool`` the AI can call and is not marked ``disabled``) and ``used`` (a recent run record lists it in ``used``), and marks the ones declared but never used so they are reported rather than forgotten. | [`integrations.py`](integrations.py) | selected | none |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-make-integrations-accessible-to-the-ai):** Eight written cases (evaluation/hands/build_cases.py): a declaration and the run records of a period with the expected list: integrations that are used, declared but idle, cut off (no tool named or disabled), two systems in one declaration, a system that declares nothing and a run that names an integration nobody declared. One number: the share of cases whose list equals the expected list. A real system's own declaration and runs are not in this set. Cannot see: The declarations and run records are written, not a real system's. (leader `declared_and_used`, 8 of 8 cases)

## Problems

- **[App connections rebuilt by every product](SPECS.md#hp7):** Many products rebuild each app connection (calendar, drive, notes, chat) with their own screen, storage and tool code, so a new app costs code in every layer and often arrives months after hubs list it.
- **[One integration needs several hubs](SPECS.md#hprob-one-integration-needs-several-hubs):** An app connection (a calendar, a drive, a chat) is often served better by several hubs combined than by any one, but a product usually wires a single hub and hand-writes the rest.
- **[Enduring integrations unused](SPECS.md#hprob-enduring-integrations-unused):** A system often already has enduring integrations, such as its own AI tool registry, LLM platform and guardrails, and the AI cannot reach them or does not use them.
- **[An AI acts in a system it cannot see](SPECS.md#hprob-an-ai-acts-in-a-system-it-cannot-see):** The AI does not know everything a system lets it do, and is not told plainly what became of what it tried.

## Ideals

- **[Every connected app fully usable](SPECS.md#hideal-hubs-combined-per-integration):** Each app a user connects offers everything the AI may do with it, and a new app needs no new code.
- **[Enduring integrations reach the AI](SPECS.md#hideal-enduring-integrations-reach-the-ai):** The integrations a system already governs are accessible to the AI and used by it.
- **[Words and acts agree](SPECS.md#hideal-words-and-acts-agree):** What an AI says it did is what the system says was done.

## Where to go next

- Up: [hubofhubs](../../README.md)
- Intent: [The Body](../README.md)
- Repository: [top README](../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
