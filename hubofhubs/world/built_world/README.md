# Standing in for the world a request acts on

**Vision statement:** A request is measured in a built world of accounts, records and outside services, so what it changes can be checked before it touches anything real.

Breadcrumb: [Top](../../../esoi/README.md) > [Awareness of the outside and interaction with it](../README.md) > Standing in for the world a request acts on

This sub-intent is an implementation of the solution `built-world` of its parent intent [`world`](../README.md). Opportunities: Any request that acts on accounts, records or outside services can be run end to end and checked against what must and must not change, with no real system touched and no real person's data used.

## How the solutions fit together

Built World builds the state a case needs, stands in for outside services by recorded responses, runs the request and records what changed and the reply.

## Problems and ideals

**Problems**

- Requests judged by reply, not by what they changed (`hprob-requests-judged-without-the-world-they-act-on`): A request that acts on accounts, records or outside services is judged by what its reply says it did, because the world it acts on is not there to be read afterwards, so a change that should not have happened goes unseen.

**Ideals**

- Changes that match the request (`hideal-what-changed-is-what-was-meant`): What a request did is what changed in the world it acted on, and a measurement reads the change and not the claim.

## Where to go next

- Parent intent: [Awareness of the outside and interaction with it](../README.md)
- Repository: [top README](../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)
- Specifications: [intent.csv](intent.csv), [problems.csv](problems.csv), [ideals.csv](ideals.csv)

---

## The full specifications

### Problems

- Requests judged by reply, not by what they changed (`hprob-requests-judged-without-the-world-they-act-on`): A request that acts on accounts, records or outside services is judged by what its reply says it did, because the world it acts on is not there to be read afterwards, so a change that should not have happened goes unseen.

### Ideals

- Changes that match the request (`hideal-what-changed-is-what-was-meant`): What a request did is what changed in the world it acted on, and a measurement reads the change and not the claim.


*Generated from the CSV files beside this page by `esoi readmes`. Edit the CSV files, not this page.*
