# Specifications of built_world

**The Built World**
*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Parent intent: [Measuring Methods](../SPECS.md#measuring_methods)

## Intent

### built_world

<!-- esoi-base: name=4f9794fc vision_statement=478dce51 opportunities=a161d185 solution_coherence=e8673c9d implements=92e1f051 artifacts=2463c79b disadvantages=79d3adfe advantages=8a8b9cf8 description=2f362422 -->

**Name:** The Built World

**Vision statement:** A request is measured in a built world of accounts, records and outside services, so what it changes can be checked before it touches anything real.

**Opportunities:** Any request that acts on accounts, records or outside services can be run end to end and checked against what must and must not change, with no real system touched and no real person's data used.

**Solution coherence:** Built World builds the state a case needs, stands in for outside services by recorded responses, runs the request and records what changed and the reply.

**Implements:** [build-a-world-for-a-request-to-act-on](../SPECS.md#build-a-world-for-a-request-to-act-on) (Build a world for a request to act on)

**Artifacts:**
- [hubofhubs/self/integrity/measuring_methods/built_world/](.)

**Disadvantages:** A specification only: the hub has no code for it yet.

**Advantages:** What a request changes is read from the built state and not from what its reply says it did.

**Description:** Standing in for the world a request acts on. Builds the accounts, records and outside services a request acts on and runs the request in them.

> Not filled in (add a line such as `**Solution diagram:** text` to fill one): Solution diagram.

## Problems

### hprob-requests-judged-without-the-world-they-act-on

<!-- esoi-base: name=1bc70560 description=2838eb18 who_has_it=b6b1804b significance=a38cfeb2 impediment=722ea5d9 constraints=9ff00a06 workarounds=8ae3c654 solution_ids=92e1f051 ideal_ids=9dbfb85f parent_problem_ids=c69cb662 -->

**Name:** Requests judged by reply, not by what they changed

**Description:** A request that acts on accounts, records or outside services is judged by what its reply says it did, because the world it acts on is not there to be read afterwards, so a change that should not have happened goes unseen.

**Who has it:** Intent owners whose metrics name a request that acts on something, and those who rely on what the AI says it did.

**Significance:** A reply that says the work was done can be wrong in both directions: the change may not have happened, or another change may have.

**Impediment:** Real accounts and services cannot be used for repeated measurement, and a hand-made fixture is rebuilt differently each time.

**Constraints:** Nothing real is touched, and the same built state is rebuilt for every implementation compared.

**Workarounds:** Read the reply and trust it, or try a request once by hand on a test account.

**Solution ids:**
- [build-a-world-for-a-request-to-act-on](../SPECS.md#build-a-world-for-a-request-to-act-on) (Build a world for a request to act on)

**Ideal ids:**
- [hideal-what-changed-is-what-was-meant](#hideal-what-changed-is-what-was-meant) (Changes that match the request)

**Parent problem ids:**
- [hprob-what-a-request-did-outside-is-taken-from-its-reply](../../../../world/SPECS.md#hprob-what-a-request-did-outside-is-taken-from-its-reply) (What a request did outside is taken from its reply)

## Ideals

### hideal-what-changed-is-what-was-meant

<!-- esoi-base: name=d485e89e principle=3b0f26ff state_description=33d2247e hints_of_measurement=d8dd1832 problem_ids=dc36817f solution_ids=92e1f051 -->

**Name:** Changes that match the request

**Principle:** What a request did is what changed in the world it acted on, and a measurement reads the change and not the claim.

**State description:** When I ask for something to be done, I can read exactly what changed and see that nothing else did, before anything real is touched.

**Hints of measurement:** The share of requests that change what they must and nothing they must not, read from the built state, and how often that differs from what the reply said.

**Problem ids:**
- [hprob-requests-judged-without-the-world-they-act-on](#hprob-requests-judged-without-the-world-they-act-on) (Requests judged by reply, not by what they changed)
- [hprob-what-a-request-did-outside-is-taken-from-its-reply](../../../../world/SPECS.md#hprob-what-a-request-did-outside-is-taken-from-its-reply) (What a request did outside is taken from its reply)

**Solution ids:**
- [build-a-world-for-a-request-to-act-on](../SPECS.md#build-a-world-for-a-request-to-act-on) (Build a world for a request to act on)

> Not filled in (add a line such as `**Parent ideal ids:** text` to fill one): Parent ideal ids.
