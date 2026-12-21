# Specifications of model_plumbing

**Model Plumbing**
*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Parent intent: [The World](../SPECS.md#world)

## Intent

### model_plumbing

<!-- esoi-base: name=84f7f436 vision_statement=bf15636e opportunities=cb74ef90 solution_coherence=283ffeca implements=b6c95c58 artifacts=af493b85 disadvantages=40c72582 advantages=d4ee7b40 description=017f5c91 -->

**Name:** Model Plumbing

**Vision statement:** Every part asks a model through one path: the tier is chosen by measurement and the vendor behind it can change without any part noticing.

**Opportunities:** New models, vendors and prices appear outside the system, so the tier choice and the vendor adapters are improved by what is measured about them and not by what was configured once.

**Solution coherence:** Model Plumbing is how every part asks a model. Model Tier Chooser picks, per tier, the model that did the most passing work per unit of cost. Vendor Model Caller asks that vendor and steps to the next provider when one fails.

**Implements:** [send-model-calls-through-one-path](../SPECS.md#send-model-calls-through-one-path) (Send model calls through one path)

**Artifacts:**
- [hubofhubs/world/model_plumbing/via_vendor.py](via_vendor.py)

**Disadvantages:** Needs a vendor arm and, for a tier name, the chooser's measurements.

**Advantages:** A consumer needs no model object of its own; cost and failover are chosen once.

**Description:** Asking a model through one measured path. Asks the vendor the hub assembled with the model the tier chooser measured best for the tier, a model id used as given, and spends the goal record's model calls.

> Not filled in (add a line such as `**Solution diagram:** text` to fill one): Solution diagram.

## Problems

### hprob-every-part-picks-its-own-model

<!-- esoi-base: name=8ac095ba description=c94d7fb2 who_has_it=ad2197d4 significance=bc9f5aac impediment=803a54e7 workarounds=4d078b75 solution_ids=91f65627 ideal_ids=7eb5f03d parent_problem_ids=bc98d611 -->

**Name:** Every part picks its own model

**Description:** When each part that needs a model chooses and calls it its own way, tier choice, cost and failover are repeated in each part and drift apart.

**Who has it:** Teams whose parts all call models.

**Significance:** A price or vendor change then needs a change in every part.

**Impediment:** Models, prices and failures change weekly, and each part sees only its own calls.

**Workarounds:** A model name written into each part.

**Solution ids:**
- [send-model-calls-through-one-path](../SPECS.md#send-model-calls-through-one-path) (Send model calls through one path)
- [choose-a-model-for-each-tier](model_tier_chooser/SPECS.md#choose-a-model-for-each-tier) (Choose a model for each tier)
- [call-a-vendors-model](vendor_model_caller/SPECS.md#call-a-vendors-model) (Call a vendor's model)

**Ideal ids:**
- [HI4](../../SPECS.md#hi4) (Swappable parts)
- [HI1](../../SPECS.md#hi1) (The best option for each case is in use)

**Parent problem ids:**
- [HP4](../../SPECS.md#hp4) (Wired to one hub)

> Not filled in (add a line such as `**Constraints:** text` to fill one): Constraints.
