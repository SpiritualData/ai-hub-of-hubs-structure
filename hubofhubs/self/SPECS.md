# Specifications of self

**The Parts Working as One Whole**
*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Parent intent: [The Best Parts for AI Intelligence, Assembled and Proven](../../esoi/SPECS.md#hub-of-hubs)

**Sub-intents**:
- [measuring_methods](integrity/measuring_methods/SPECS.md#measuring_methods) (Measuring Solutions)

## Intent

### self

<!-- esoi-base: name=780242dc vision_statement=b796e0d2 opportunities=ac8d1b9a solution_coherence=c6ef6e9d implements=08cfa55d uses_solution_ids=4c32f0b0 artifacts=32f117ab description=0219052c advantages=aff5db7b disadvantages=abbb8ab9 -->

**Name:** The Parts Working as One Whole

**Vision statement:** The parts of the AI system work together as one whole.

**Opportunities:** An assembled system that checks itself, and parts that each state what they are for, are things a whole needs and rarely gets from its parts alone. Whoever builds on the hub gets them without writing the glue.

**Solution coherence:** The Self keeps the parts of the system working as one whole. To respond to a request, The Self asks Consciousness for the person's authority and priorities. The Self asks Body where the system's data lives. The Self passes the request on to Intelligence. The Self asks Role Understanding what that part is for, so that no part does another's work. Integrity then audits what the system says about itself and what it did against the run record, and checks that the hub stays generic, with claims that match evidence and records that match code. The Assembler builds the whole from configuration in one call and reports which seats are built and what the rest need. When asked for its health, The Self asks World how current the research is.

**Implements:** [the-self](../SPECS.md#the-self) (Run the parts as one whole)

**Uses solution ids:**
- [the-body](../SPECS.md#the-body) (Fit the hub to a system)
- [the-consciousness](../SPECS.md#the-consciousness) (Align with the people served)
- [the-intelligence](../SPECS.md#the-intelligence) (Turn a request into a response)
- [the-world](../SPECS.md#the-world) (Bring in the outside world)

**Artifacts:**
- [hubofhubs/self/respond.py](respond.py)

**Description:** Responds to a request through Consciousness, Intelligence and the Body and reaches the outside through World.

**Advantages:** One call answers for the whole; each container can improve without changing the call.

**Disadvantages:** It adds a level between the caller and the Assembler, and Body, Intelligence and Consciousness are specifications that no arm carries out yet.

> Not filled in (add a line such as `**Solution diagram:** text` to fill one): Solution diagram.

## Problems

### hprob-parts-forget-their-role

<!-- esoi-base: name=bf2026a2 description=d8a43756 who_has_it=dd630723 significance=64ea6443 impediment=1ae3026b workarounds=7ab90f10 solution_ids=5a3cd45d ideal_ids=2c65e75c parent_problem_ids=65c534e6 -->

**Name:** Parts forget their role

**Description:** Parts assembled together drift: one does another part's work, hides its own failure or claims more than its evidence shows, and no part is responsible for the coherence of the whole.

**Who has it:** Teams that assemble an AI from many parts.

**Significance:** A whole that passes every part's test can still contradict itself in use.

**Impediment:** A part cannot see the whole, and the whole is judged from the user's seat, not part by part.

**Workarounds:** Per-part tests and hand review of the whole.

**Solution ids:**
- [role-understanding](role_understanding/SPECS.md#role-understanding) (Define each part's role)
- [system-integrity](integrity/SPECS.md#system-integrity) (Verify system integrity)

**Ideal ids:**
- [hideal-every-part-knows-its-role](#hideal-every-part-knows-its-role) (Every part knows its role)

**Parent problem ids:**
- [HP5](../SPECS.md#hp5) (Parts not judged by what they add to the whole)

> Not filled in (add a line such as `**Constraints:** text` to fill one): Constraints.

## Ideals

### hideal-every-part-knows-its-role

<!-- esoi-base: name=001cd96e principle=65004c37 state_description=e719e36d hints_of_measurement=83817700 problem_ids=1a70e96e solution_ids=80b67de9 parent_ideal_ids=1293bc8f -->

**Name:** Every part knows its role

**Principle:** Each part knows what it is for, what it hands on and what it leaves to the others.

**State description:** The whole behaves as one assistant, and a part that fails says so instead of hiding it.

**Hints of measurement:** A part's behaviour is compared with its role, and a mismatch is reported.

**Problem ids:**
- [hprob-parts-forget-their-role](#hprob-parts-forget-their-role) (Parts forget their role)

**Solution ids:**
- [role-understanding](role_understanding/SPECS.md#role-understanding) (Define each part's role)

**Parent ideal ids:**
- [HI5](../SPECS.md#hi5) (Every part earns its place in the whole)
