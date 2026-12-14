# The parts working as one whole

**Vision statement:** The parts of the AI system work together as one whole.

Breadcrumb: [Top](../../esoi/README.md) > The parts working as one whole

This sub-intent is an implementation of the solution `the-self` of its parent intent [`hub-of-hubs`](../../esoi/README.md). Opportunities: An assembled system that checks itself, and parts that each state what they are for, are things a whole needs and rarely gets from its parts alone. Whoever builds on the hub gets them without writing the glue.

## How the solutions fit together

The Self keeps the parts of the system working as one whole. To respond to a request, The Self asks Consciousness for the person's authority and priorities. The Self asks Body where the system's data lives. The Self passes the request on to Intelligence. The Self asks Role Understanding what that part is for, so that no part does another's work. Integrity then audits what the system says about itself and what it did against the run record, and checks that the hub stays generic, with claims that match evidence and records that match code. The Assembler builds the whole from configuration in one call and reports which seats are built and what the rest need. When asked for its health, The Self asks World how current the research is.

## One level below

This intent is implemented by the sub-intents and solutions below it; each shows whether it goes deeper.

- [Assembler](assembler/README.md) (solution with implementations): Build the whole from the best-measured arm of every seat and report its coverage, with no glue written by the consumer.
- [Integrity](integrity/README.md) (solution with implementations): Keep the whole honest and usable by any consumer: what the system says about itself and what it did matches the record.
- [Role Understanding](role_understanding/README.md) (solution with implementations): Give every part a role in the whole that the part and the Assembler can both read.

## Solutions at a glance

| Solution | Handle | Entry call | Selected implementation | Metric |
|---|---|---|---|---|
| Assembler: Resolve each seat's selected arm and its needs, build what can be built and report what is still pending. | `assembler` | `hubofhubs.run("assembler", {})` | One-call assembly of the whole hub (`zero_config`) | Whole assembly |
| Integrity: Audit what the hub says about itself against what it holds and did: consumer wording found by scan, the steps of a run record that do not say why they did not run, and answers given with no Response Writer step. | `system-integrity` | `hubofhubs.run("system-integrity", ['examplevendor'])` | Audit of vendor wording, staleness and configuration (`prompts_as_data`) | Consumer-specific strings found by scan, Intents whose solutions one paragraph and one diagram explain as the code builds them, Specification quality |
| Role Understanding: State each part's role as data the part and the Assembler can read, and compare what a part does with the role it states. | `role-understanding` | `hubofhubs.run("role-understanding", 'assembler')` | Role checked against the part's calls (`checked_role`) | Roles stated as recorded and contradictions found |

## Problems and ideals

**Problems**

- Parts forget their role (`hprob-parts-forget-their-role`): Parts assembled together drift: one does another part's work, hides its own failure or claims more than its evidence shows, and no part is responsible for the coherence of the whole.
- Assembly judged part by part (`hprob-assembly-judged-part-by-part`): An assembled system is mostly measured part by part, and whole-system checks are usually hand-run demos, so few teams have a repeatable, recorded way to see whether it behaves as one capable assistant: knowing what it may do, asking before anything irreversible and saying truthfully what it did.
- One product leaks into shared code (`HP6`): One product's prompts and settings creep into shared code, so others have to find and strip them out before they can reuse it.

**Ideals**

- Every part knows its role (`hideal-every-part-knows-its-role`): Each part knows what it is for, what it hands on and what it leaves to the others.
- Capable from the user's seat (`hideal-capable-from-the-users-seat`): Used as a whole, the hub is one capable assistant that gets real work done, asks before anything that cannot be undone, and reports only what it did.

## Metrics and their leaders

- Whole assembly (`metric-assembler`): Every seat resolves to its selected arm or says exactly what to pass, and no consumer wording enters the hub.
- Consumer-specific strings found by scan (`metric-system-integrity`): Consumer-specific strings found by scan (target 0).
- Intents whose solutions one paragraph and one diagram explain as the code builds them (`metric-solution-coherence`): Every intent's solutions are explained by one coherent paragraph and one diagram that match how they relate in the records and in the code, in a hierarchy a reader can take in.
- Specification quality (`metric-specification-quality`): Ensures every specification represents its intent owner according to the role each field serves with the best wording possible, so that a delegated intent owner would act as the original.
- Roles stated as recorded and contradictions found (`metric-role-understanding`): A part's behaviour matches the role the whole gives it.: leader `checked_role`, 13 of 13 cases

## Where to go next

- Parent intent: [The best parts for AI intelligence, assembled and proven](../../esoi/README.md)
- Repository: [top README](../../README.md)
- Specifications beside the code: [hubofhubs/self/assembler](assembler/README.md), [hubofhubs/self/integrity](integrity/README.md), [hubofhubs/self/role_understanding](role_understanding/README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)
- Specifications: [intent.csv](intent.csv), [problems.csv](problems.csv), [ideals.csv](ideals.csv), [solutions.csv](solutions.csv), [metrics.csv](metrics.csv)
- This intent's solutions, problems and ideals are kept in the folders beside the code listed above; `esoi specs where ID` names the file of any specification

---

## The full specifications

### Problems

- Parts forget their role (`hprob-parts-forget-their-role`): Parts assembled together drift: one does another part's work, hides its own failure or claims more than its evidence shows, and no part is responsible for the coherence of the whole.
- Assembly judged part by part (`hprob-assembly-judged-part-by-part`): An assembled system is mostly measured part by part, and whole-system checks are usually hand-run demos, so few teams have a repeatable, recorded way to see whether it behaves as one capable assistant: knowing what it may do, asking before anything irreversible and saying truthfully what it did.
- One product leaks into shared code (`HP6`): One product's prompts and settings creep into shared code, so others have to find and strip them out before they can reuse it.

### Ideals

- Every part knows its role (`hideal-every-part-knows-its-role`): Each part knows what it is for, what it hands on and what it leaves to the others.
- Capable from the user's seat (`hideal-capable-from-the-users-seat`): Used as a whole, the hub is one capable assistant that gets real work done, asks before anything that cannot be undone, and reports only what it did.

### Solutions

| Solution | Handle | Selected | Metric |
|---|---|---|---|
| Assembler: Resolve each seat's selected arm and its needs, build what can be built and report what is still pending. | `assembler` | One-call assembly of the whole hub (`zero_config`) | Whole assembly |
| Integrity: Audit what the hub says about itself against what it holds and did: consumer wording found by scan, the steps of a run record that do not say why they did not run, and answers given with no Response Writer step. | `system-integrity` | Audit of vendor wording, staleness and configuration (`prompts_as_data`) | Consumer-specific strings found by scan, Intents whose solutions one paragraph and one diagram explain as the code builds them, Specification quality |
| Role Understanding: State each part's role as data the part and the Assembler can read, and compare what a part does with the role it states. | `role-understanding` | Role checked against the part's calls (`checked_role`) | Roles stated as recorded and contradictions found |

### Implementations

| Implementation | Handle | Where | Sub-intent |
|---|---|---|---|
| One-call assembly of the whole hub | `assembler:zero_config` | [hubofhubs/self/assembler/zero_config.py](assembler/zero_config.py) |  |
| Audit of vendor wording, staleness and configuration | `system-integrity:prompts_as_data` | [hubofhubs/self/integrity/audit.py](integrity/audit.py) |  |
| Role as the record states it | `role-understanding:recorded_role` | [hubofhubs/self/role_understanding/roles.py](role_understanding/roles.py) |  |
| Role checked against the part's calls | `role-understanding:checked_role` | [hubofhubs/self/role_understanding/roles.py](role_understanding/roles.py) |  |

### Metrics

- Whole assembly (`metric-assembler`): Every seat resolves to its selected arm or says exactly what to pass, and no consumer wording enters the hub.; `none`
- Consumer-specific strings found by scan (`metric-system-integrity`): Consumer-specific strings found by scan (target 0).; `none`
- Intents whose solutions one paragraph and one diagram explain as the code builds them (`metric-solution-coherence`): Every intent's solutions are explained by one coherent paragraph and one diagram that match how they relate in the records and in the code, in a hierarchy a reader can take in.; `python3 -m esoi.structure.structure_check.coherence --gate`
- Specification quality (`metric-specification-quality`): Ensures every specification represents its intent owner according to the role each field serves with the best wording possible, so that a delegated intent owner would act as the original.; `none`
- Roles stated as recorded and contradictions found (`metric-role-understanding`): A part's behaviour matches the role the whole gives it.; `esoi run role_understanding --impl recorded_role; esoi run role_understanding --impl checked_role`


*Generated from the CSV files beside this page by `esoi readmes`. Edit the CSV files, not this page.*
