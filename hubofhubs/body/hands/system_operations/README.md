# Carry out a system's operations

**Purpose:** Let the AI act in a system it did not build, with each promise and each report resting on what that system says.

Breadcrumb: [Top](../../../../esoi/README.md) > [The Body](../../README.md) > [Make integrations accessible to the AI](../README.md) > Carry out a system's operations

Part of [Make integrations accessible to the AI](../README.md)

## [Carry out a system's operations](README.md) ([`carry-out-a-systems-operations`](SPECS.md#carry-out-a-systems-operations))

**Approach:** State everything a system lets the AI read or change in one list, and answer every call with an account of what it did.

**Application question:** What may the AI do in your system, and what waits for a person's yes?

**Out of scope:** Choosing which operation a request needs, deciding whether a person should be asked first, and wording the reply.

- **Problems:**
  - **[An AI acts in a system it cannot see](../SPECS.md#hprob-an-ai-acts-in-a-system-it-cannot-see):** The AI does not know everything a system lets it do, and is not told plainly what became of what it tried.
- **Ideals:**
  - **[Words and acts agree](../SPECS.md#hideal-words-and-acts-agree):** What an AI says it did is what the system says was done.
- **Used by:** [Plan and respond to a request](../../../intelligence/SPECS.md#plan-and-respond-to-a-request), [Fit the hub to a system](../../../README.md)
- **Entry call:** `hubofhubs.run("carry-out-a-systems-operations", {'request': 'add a note to my trip'})`
- **Selected implementation:** None selected
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-carry-out-a-systems-operations):** Whether what the AI can do in a system, and what it is told of each call, are as they are. One number: over the calls, the share whose receipt has the right state, names what is now so or the true reason, and leaves the system changed exactly as the operation declares.
  - **Formula:** [(measurement-harness, 0.3333), (scripted-check, 0.3333), (resource-metering, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)**

### Top implementations of Carry out a system's operations

| Implementation | Result | In use |
|---|---|---|
| One List with Receipts (not built) (`one_list_with_receipts`) | not measured |  |
| One List to Read, One List to Act (`two_lists`) | not measured |  |
| Code Written for Each Change (`generated_code`) | not measured |  |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-carry-out-a-systems-operations)**. Whether what the AI can do in a system, and what it is told of each call, are as they are.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[One List with Receipts (not built)](SPECS.md#carry-out-a-systems-operationsone_list_with_receipts)** | `carry-out-a-systems-operations:one_list_with_receipts` | Would hold each operation with the function that carries it out, check a call's inputs before the function runs, and turn whatever the function returns or raises into a receipt. | no code yet |  | none |
| **[One List to Read, One List to Act](SPECS.md#carry-out-a-systems-operationstwo_lists)** | `carry-out-a-systems-operations:two_lists` | What can be read is described to the AI in one form and what can be changed in another, each with its own way to search and to call. | no code yet |  | none |
| **[Code Written for Each Change](SPECS.md#carry-out-a-systems-operationsgenerated_code)** | `carry-out-a-systems-operations:generated_code` | A model writes a short program over the system's functions for each change, which is reviewed and run. | no code yet |  | none |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-carry-out-a-systems-operations):** Whether what the AI can do in a system, and what it is told of each call, are as they are. One number: over the calls, the share whose receipt has the right state, names what is now so or the true reason, and leaves the system changed exactly as the operation declares.

## Where to go next

- Up: [hubofhubs/body/hands](../README.md)
- Intent: [The Body](../../README.md)
- Repository: [top README](../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
