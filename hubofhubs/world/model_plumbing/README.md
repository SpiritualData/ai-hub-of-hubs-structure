# Model Plumbing

**Vision statement:** Every part asks a model through one path: the tier is chosen by measurement and the vendor behind it can change without any part noticing.

Breadcrumb: [Top](../../../esoi/README.md) > [The World](../README.md) > Model Plumbing

This sub-intent is an implementation of the solution `send-model-calls-through-one-path` of its parent intent [`world`](../README.md).

**Opportunities:** New models, vendors and prices appear outside the system, so the tier choice and the vendor adapters are improved by what is measured about them and not by what was configured once.

**Description:** Asking a model through one measured path. Asks the vendor the hub assembled with the model the tier chooser measured best for the tier, a model id used as given, and spends the goal record's model calls.

**Advantages:** A consumer needs no model object of its own; cost and failover are chosen once.

**Disadvantages:** Needs a vendor arm and, for a tier name, the chooser's measurements.

**Artifacts:** [hubofhubs/world/model_plumbing/via_vendor.py](via_vendor.py)

## How the solutions fit together

Model Plumbing is how every part asks a model. Model Tier Chooser picks, per tier, the model that did the most passing work per unit of cost. Vendor Model Caller asks that vendor and steps to the next provider when one fails.

## Diagram

Each arrow points to a solution that uses the outputs of the one it comes from, and its label names those outputs.

```mermaid
flowchart LR
    accTitle: How the solutions of Model Plumbing connect
    accDescr: 8 solutions and 9 arrows. Each arrow runs from a solution to one that uses what it gives. The list below the diagram says the same in words.
    s0["Form a prompt from its solution<br/>(form-a-prompt-from-its-solution)"]
    s1["Select knowledge for a slot<br/>(select-knowledge-for-a-slot)"]
    s2["Rate a prompt solution<br/>(rate-a-prompt-solution)"]
    s3["Write a prompt solution spec<br/>(write-a-prompt-solution-spec)"]
    s4["specification-writing"]
    s5["Get the data for named slots<br/>(get-the-data-for-named-slots)"]
    s6["Migrate a prompt to a solution<br/>(migrate-a-prompt-to-a-solution)"]
    s7["Form a compact prompt from its solution<br/>(form-a-compact-prompt-from-its-solution)"]
    s0 -->|"prompt, schema, filled"| s2
    s0 -->|"prompt, schema, filled"| s3
    s0 -->|"prompt, schema, filled"| s6
    s0 -->|"prompt, schema, filled"| s7
    s1 -->|"selection, standards"| s0
    s1 -->|"selection, standards"| s5
    s2 -->|"checks, brief, rating"| s6
    s4 --> s3
    s5 -->|"data, selections, problems"| s0
```

The same in words:

- Form a prompt from its solution gives prompt, schema, filled to Rate a prompt solution
- Form a prompt from its solution gives prompt, schema, filled to Write a prompt solution spec
- Form a prompt from its solution gives prompt, schema, filled to Migrate a prompt to a solution
- Form a prompt from its solution gives prompt, schema, filled to Form a compact prompt from its solution
- Select knowledge for a slot gives selection, standards to Form a prompt from its solution
- Select knowledge for a slot gives selection, standards to Get the data for named slots
- Rate a prompt solution gives checks, brief, rating to Migrate a prompt to a solution
- specification-writing gives its result to Write a prompt solution spec
- Get the data for named slots gives data, selections, problems to Form a prompt from its solution

## Code view

Each solution as a function call: inputs by position, parameters by name, outputs on the left.

```python
tier_choices = choose_a_model_for_each_tier(provider_accounts, credits_left, tier_results, price_list, defaults, quality_bars=quality_bars, role=role, today=today)
prompt, schema, filled = form_a_prompt_from_its_solution(solution_id, values, ask, request, fields=fields, fills=fills, tags=tags, limitations=limitations, certainty=certainty)
selection, standards = select_knowledge_for_a_slot(solution_id, slots, request, threshold=threshold, limit=limit)
checks, brief, rating = rate_a_prompt_solution(solution_id, cases, answers, token_budget=token_budget)
row, uses, mark, certainty = write_a_prompt_solution_spec(request, feedback, spec_name, spec_purpose, spec_approach, spec_application_question, spec_parameters, spec_inputs, spec_outputs)
specification_writing()
data, selections, problems = get_the_data_for_named_slots(solution_id, slots, given, request, max_workers=max_workers, threshold=threshold)
accounting, comparison, guard = migrate_a_prompt_to_a_solution(old_prompt_units, new_spec_places, homes)
brief = brief_a_worker_session(agent, calls, children, delegate, left, name, notes, original, out_of_scope, purpose, report_chars, solution_id, tools, wait, working_dir, a, area, b, background, before, brief, call, candidate, classes, context, conversation, digest, drafted, facts, first, form, given, groups, held, idea, ideals, items, lens, levels, limit, line, lines, listed, material, message, most, needed, new_rule, one, open, operation, other, preferences, problem, problems, question, repeat_note, request, results, rules, said, scope, screen, sections, settled, shape, shown, solutions, text, today, two, value, vision, wanted, weakness, weekday, what, when, why, words, part=part, options=options)
prompt = form_a_compact_prompt_from_its_solution(solution_id, values)
text, plan, model_list = call_a_vendors_model(model_id, prompt, planning_request, vendor_settings=vendor_settings)
```

## Running experiments

1. `exp-watch-model-releases` Weekly watch of models on the public evaluations: Which models were newly released or newly ranked in the last 7 days on the public evaluations the tier metrics read, and does any change a tier's public stage? (reevaluate 2026-12-08; overdue after that day)

## Problems and ideals

**Problems**

- **[Every part picks its own model](SPECS.md#hprob-every-part-picks-its-own-model):** When each part that needs a model chooses and calls it its own way, tier choice, cost and failover are repeated in each part and drift apart.
- **[Prompts written by hand at each call site](SPECS.md#hprob-prompts-written-by-hand):** When each call site writes its own prompt text, the same parts (the question, what each value means, how sure the model is, the reply shape) are written again in each, in different words, and none of them can be rated or improved with the others.
- **[Prompt knowledge is all or nothing](SPECS.md#hprob-prompt-knowledge-all-or-nothing):** Knowledge for a prompt is either left out or put in whole, so a prompt with a few lessons is fine and a prompt with hundreds either grows without bound or loses them.
- **[Prompt quality is unrated](SPECS.md#hprob-prompt-quality-unrated):** A prompt is judged by whether the one reply seen worked, so a prompt that leaves a slot unexplained, grows past its budget or is never read by a rater passes unnoticed.
- **[Prompt data is an unnamed blob](SPECS.md#hprob-prompt-data-unnamed):** Data that reaches a prompt as text pasted into a string has no name, no source and no certainty, so the prompt cannot say what it is, and a new source means a change to the prompt's code.
- **[Migration loses instructions](SPECS.md#hprob-migration-loses-instructions):** When a prompt is rebuilt from a specification, a rule written only in the old text is dropped without anyone noticing, and the new prompt reads well while doing the job worse.

**Ideals**

- **[Every prompt is a solution](SPECS.md#hideal-every-prompt-is-a-solution):** A prompt is the application of a solution, so it has the solution's purpose, interface, risks and metric, and nothing about it is written twice.
- **[Prompt knowledge fits the slot](SPECS.md#hideal-prompt-knowledge-fits-the-slot):** Each parameter or input is asked about with the knowledge that bears on it, and the cost of a prompt does not depend on how much knowledge exists.
- **[Prompt quality known before use](SPECS.md#hideal-prompt-quality-known-before-use):** A prompt is rated, cheaply first and then by judgement, before it is relied on.
- **[Every datum has a name and a source](SPECS.md#hideal-every-datum-has-a-name-and-source):** Every value in a prompt is a named slot whose source is known: given, or supplied by a solution that declares it.
- **[Migration loses nothing](SPECS.md#hideal-migration-loses-nothing):** Every instruction of an old prompt lives on in exactly one place of its solution, and the new prompt does the job at least as well.

## Solutions

### [Choose a model for each tier](model_tier_chooser/README.md) ([`choose-a-model-for-each-tier`](model_tier_chooser/SPECS.md#choose-a-model-for-each-tier))

**Purpose:** Pick, for each model tier, the model that best fits what the tier is for, by that tier's own metric.

**Approach:** Keep arms with current public numbers, a list price and a published speed that reach the tier's anchored minimums (the held default's scores less a tolerance; tier_metrics.csv over registry/tier_public_scores.csv and tier_prices.csv), then score cost and speed with a small capability bonus; a missing number means not eligible; an arm at an effort the caller does not apply is not eligible; best uses capability alone.

**Application question:** How good must each kind of work be?

**Out of scope:** Calling the model (the Vendor Model Caller does that) and the wording of the question (each part does that).

- **Problems:**
  - **[Parts not compared on the job at hand](../../SPECS.md#hp2):** Lists of hubs say what exists, not which works best for a given job or how well parts work together. Public benchmarks rank some parts, but rarely on the cases a team actually has, and rarely together.
  - **[Wired to one hub](../../SPECS.md#hp4):** When a system is wired to one hub, that hub's outage, price change or shutdown can stop the system or raise its cost, and switching usually means changing code.
  - **[Agent harness costly and slow on a subscription](../SPECS.md#hprob-harness-dear-and-slow-on-the-subscription):** An agent harness used on a flat subscription is slow and spends more tokens than the work needs, partly because the context it is given is poor and partly because it repeats work through sub-agents and recursion.
  - **[Every part picks its own model](SPECS.md#hprob-every-part-picks-its-own-model):** When each part that needs a model chooses and calls it its own way, tier choice, cost and failover are repeated in each part and drift apart.
- **Ideals:**
  - **[The best option for each case is in use](../../SPECS.md#hi1):** The implementations selected for solutions always reflect the best alternative available across all known resources and methods.
  - **[Swappable parts](../../SPECS.md#hi4):** When a better part appears or a part fails, the system keeps working with the better or the working one, and no caller changes.
  - **[Agent work at the lowest cost that does it well](../../SPECS.md#hideal-cheap-fast-harness-with-ideal-context):** Work handed to an agent finishes at the lowest cost and time that keeps the same quality, with context that is enough and no more.
- **Used by:** [Plan and respond to a request](../../intelligence/SPECS.md#plan-and-respond-to-a-request), [Edit files as asked](../tools/file_editing/README.md), [Search the web](../tools/web_search/README.md), [Send model calls through one path](../SPECS.md#send-model-calls-through-one-path)
- **Entry call:** `hubofhubs.run("choose-a-model-for-each-tier", {'available': ['anthropic']})`
- **Selected implementation:** **[Tier Metric Selector](model_tier_chooser/SPECS.md#choose-a-model-for-each-tiertier_selector):** Keeps the arms at least as good as the tier's held default on public evaluations (anchored minimums) and picks the cheapest and fastest of them by list price and published speed (public_metric.py); passing work per dollar on shared cases stays available as select and pick over measured arms. Role_tiers.py computes the tier of each per-call role from the same public rows (the lowest tier unless the next tier up shows a significant gain on the evaluations of the role's kind) and applies the owner's hard constraints after; a deep-run role takes the cheapest tier whose recorded pass rate on the deep-work cases (for file editing, on its own component, own_pass_rates) meets the sufficiency bar (sufficient_tier), and choose_tier, escalate and sub_agent_choice resolve a person's tier (current request, then standing guidance through the StandingTierGuidance port), a one-rung per-task escalation with a recorded reason, and a sub-agent's own default.
- **Latest result:** `tier_arm@tier=balanced`, score 0.81 (18 of 20 cases), 2026-11-30
- **Metric:** **[Measure implementations on real cases](model_tier_chooser/SPECS.md#metric-for-choose-a-model-for-each-tier-model-tier-chooser):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.5), (public-evidence, 0.5)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[public-evidence](../../self/integrity/measuring_methods/SPECS.md#public-evidence)**
- **Metric:** **[Measure implementations on real cases](model_tier_chooser/SPECS.md#metric-for-choose-a-model-for-each-tier-tier-passing-work-per-cost):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.3333), (resource-metering, 0.3333), (when-metrics-are-run, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[resource-metering](../../self/integrity/measuring_methods/SPECS.md#resource-metering)**
    - **[when-metrics-are-run](../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)**
- **Metric:** **[Measure implementations on real cases](model_tier_chooser/SPECS.md#metric-for-choose-a-model-for-each-tier-model-quality):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.2), (labelled-answer-check, 0.2), (resource-metering, 0.2), (public-evidence, 0.2), (when-metrics-are-run, 0.2)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[labelled-answer-check](../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)**
    - **[resource-metering](../../self/integrity/measuring_methods/SPECS.md#resource-metering)**
    - **[public-evidence](../../self/integrity/measuring_methods/SPECS.md#public-evidence)**
    - **[when-metrics-are-run](../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)**
- **Metric:** **[Measure implementations on real cases](model_tier_chooser/SPECS.md#metric-for-choose-a-model-for-each-tier-vendor-answers):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.25), (labelled-answer-check, 0.25), (resource-metering, 0.25), (when-metrics-are-run, 0.25)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[labelled-answer-check](../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)**
    - **[resource-metering](../../self/integrity/measuring_methods/SPECS.md#resource-metering)**
    - **[when-metrics-are-run](../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)**
- **Metric:** **[Measure implementations on real cases](model_tier_chooser/SPECS.md#metric-for-choose-a-model-for-each-tier-tier-fast):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.3333), (public-evidence, 0.3333), (scripted-check, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[public-evidence](../../self/integrity/measuring_methods/SPECS.md#public-evidence)**
    - **[scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
- **Metric:** **[Measure implementations on real cases](model_tier_chooser/SPECS.md#metric-for-choose-a-model-for-each-tier-tier-balanced):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.3333), (public-evidence, 0.3333), (scripted-check, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[public-evidence](../../self/integrity/measuring_methods/SPECS.md#public-evidence)**
    - **[scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
- **Metric:** **[Measure implementations on real cases](model_tier_chooser/SPECS.md#metric-for-choose-a-model-for-each-tier-tier-quality):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.3333), (public-evidence, 0.3333), (scripted-check, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[public-evidence](../../self/integrity/measuring_methods/SPECS.md#public-evidence)**
    - **[scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
- **Metric:** **[Measure implementations on real cases](model_tier_chooser/SPECS.md#metric-for-choose-a-model-for-each-tier-tier-best):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.3333), (public-evidence, 0.3333), (scripted-check, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[public-evidence](../../self/integrity/measuring_methods/SPECS.md#public-evidence)**
    - **[scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
- **Metric:** **[Measure implementations on real cases](model_tier_chooser/SPECS.md#metric-for-choose-a-model-for-each-tier-fast-roles-pool):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.25), (labelled-answer-check, 0.25), (resource-metering, 0.25), (when-metrics-are-run, 0.25)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[labelled-answer-check](../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)**
    - **[resource-metering](../../self/integrity/measuring_methods/SPECS.md#resource-metering)**
    - **[when-metrics-are-run](../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)**
- **Metric:** **[Measure implementations on real cases](model_tier_chooser/SPECS.md#metric-for-choose-a-model-for-each-tier-role-tier):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.25), (public-evidence, 0.25), (scripted-check, 0.25), (resource-metering, 0.25)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[public-evidence](../../self/integrity/measuring_methods/SPECS.md#public-evidence)**
    - **[scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[resource-metering](../../self/integrity/measuring_methods/SPECS.md#resource-metering)**

### [Form a prompt from its solution](solution_prompts/README.md) ([`form-a-prompt-from-its-solution`](solution_prompts/SPECS.md#form-a-prompt-from-its-solution))

**Purpose:** Make every model prompt the application of a solution, formed the same way from its record.

**Approach:** Read the prompt solution's own record and put into the prompt the application question first, then each chosen spec field with every slot's explanatory phrase, the risks of its tags, the knowledge for each slot and the given values, and ask for one standard reply: a value and a certainty per slot of the parameters or the inputs.

**Application question:** What should the prompt tell the model, and what should the model fill in?

**Out of scope:** Choosing the model or tier (Model Tier Chooser), calling the vendor (Vendor Model Caller), choosing which knowledge bears on a slot (Select knowledge for a slot) and rating a prompt (Rate a prompt solution).

- **Problems:**
  - **[Prompts written by hand at each call site](SPECS.md#hprob-prompts-written-by-hand):** When each call site writes its own prompt text, the same parts (the question, what each value means, how sure the model is, the reply shape) are written again in each, in different words, and none of them can be rated or improved with the others.
- **Ideals:**
  - **[Every prompt is a solution](SPECS.md#hideal-every-prompt-is-a-solution):** A prompt is the application of a solution, so it has the solution's purpose, interface, risks and metric, and nothing about it is written twice.
- **Uses:** [Select knowledge for a slot](solution_prompts/README.md), [Get the data for named slots](solution_prompts/README.md)
- **Used by:** [Judge a claim against evidence](../../intelligence/critical_thinking/decision_check/README.md), [Read how sure a person is from their words](../../intelligence/critical_thinking/esoi_application/README.md), [Write search queries for a task](../../intelligence/subconscious/context_retriever/README.md), [Write keyword queries for a task](../../intelligence/subconscious/context_retriever/README.md), [Choose relevant candidates for a task](../../intelligence/subconscious/context_retriever/README.md), [Describe what a task touches](../../intelligence/subconscious/context_retriever/README.md), [Find what records say about a need](../../intelligence/subconscious/context_retriever/README.md), [Rate a prompt solution](solution_prompts/README.md), [Write a prompt solution spec](solution_prompts/README.md), [Migrate a prompt to a solution](solution_prompts/README.md), [Form a compact prompt from its solution](solution_prompts/README.md), [Group overlapping topic cards](../../intelligence/subconscious/local_file_context/cards_from_files/README.md), [Send model calls through one path](../SPECS.md#send-model-calls-through-one-path)
- **Entry call:** `hubofhubs.run("form-a-prompt-from-its-solution", ...)`
- **Selected implementation:** **[Records Render](solution_prompts/SPECS.md#form-a-prompt-from-its-solutionrecords_render):** Forms the prompt from the solution's row and the knowledge rows beside it, one section per chosen field, with the standard reply schema generated from the slots asked and ESOI's certainty scale for each value.
- **Latest result:** Records Render (`records_render`), score 1.00 (13 of 13 cases), 2026-12-21
- **Metric:** **[Check promises with scripts](solution_prompts/SPECS.md#metric-for-form-a-prompt-from-its-solution):** Give builders and reviewers trustworthy evidence on whether each written promise (a contract, or the proof a task requires) holds in the situations where people rely on it.
  - **Formula:** [(scripted-check, 0.5), (measurement-harness, 0.5)]
  - **Measured by:**
    - **[scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**

### [Select knowledge for a slot](solution_prompts/README.md) ([`select-knowledge-for-a-slot`](solution_prompts/SPECS.md#select-knowledge-for-a-slot))

**Purpose:** Give each parameter or input the knowledge that bears on it, without a cost that grows with the knowledge kept.

**Approach:** Group a solution's active knowledge items (and those of the solutions it specializes) by the slot they hold for; include a place's items directly when it holds a threshold number or fewer, otherwise rank them for the request through the Context Retriever with the offers of Neural Pathways and Muscle Memory and keep the best few.

**Out of scope:** Writing or retiring knowledge items (Learn from feedback) and ranking files or cards for other purposes (Retrieve context within a token budget, which this solution uses).

- **Problems:**
  - **[Prompt knowledge is all or nothing](SPECS.md#hprob-prompt-knowledge-all-or-nothing):** Knowledge for a prompt is either left out or put in whole, so a prompt with a few lessons is fine and a prompt with hundreds either grows without bound or loses them.
- **Ideals:**
  - **[Prompt knowledge fits the slot](SPECS.md#hideal-prompt-knowledge-fits-the-slot):** Each parameter or input is asked about with the knowledge that bears on it, and the cost of a prompt does not depend on how much knowledge exists.
- **Uses:** [Retrieve context within a token budget](../../intelligence/subconscious/context_retriever/README.md), [Offer steps that similar requests needed](../../intelligence/subconscious/neural_pathways/README.md), [Answer requests with practiced operations](../../body/muscle_memory/README.md)
- **Used by:** [Judge a claim against evidence](../../intelligence/critical_thinking/decision_check/README.md), [Form a prompt from its solution](solution_prompts/README.md), [Get the data for named slots](solution_prompts/README.md), [Send model calls through one path](../SPECS.md#send-model-calls-through-one-path)
- **Entry call:** `hubofhubs.run("select-knowledge-for-a-slot", ...)`
- **Selected implementation:** **[Direct Then Ranked Knowledge](solution_prompts/SPECS.md#select-knowledge-for-a-slotdirect_then_ranked):** Includes a place's items as they are when there are a threshold number or fewer, and otherwise ranks them with the selected Context Retriever, the person's own items first and the offers of Neural Pathways and Muscle Memory next, cut to a limit.
- **Latest result:** Direct Then Ranked Knowledge (`direct_then_ranked`), score 1.00 (8 of 8 cases), 2026-12-21
- **Metric:** **[Check promises with scripts](solution_prompts/SPECS.md#metric-for-select-knowledge-for-a-slot):** Give builders and reviewers trustworthy evidence on whether each written promise (a contract, or the proof a task requires) holds in the situations where people rely on it.
  - **Formula:** [(scripted-check, 0.5), (measurement-harness, 0.5)]
  - **Measured by:**
    - **[scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**

### [Rate a prompt solution](solution_prompts/README.md) ([`rate-a-prompt-solution`](solution_prompts/SPECS.md#rate-a-prompt-solution))

**Purpose:** Help an agent give the Tier 1 rating of one prompt, cheap checks before judgement.

**Approach:** Run deterministic checks on the prompt as formed first (registered, every slot explained, question first, spec coverage, schema, certainty levels, no em dash, token budget, replies that fill every slot), and only when they all pass give the agent ESOI's first-tier questions for the prompt solution and record its levels and reasons through ESOI.

**Application question:** How long may a prompt be?

**Out of scope:** Rating anything that is not a prompt solution, running a prompt against a model for a higher tier, and choosing which prompt solution is selected (the metric of each does that).

- **Problems:**
  - **[Prompt quality is unrated](SPECS.md#hprob-prompt-quality-unrated):** A prompt is judged by whether the one reply seen worked, so a prompt that leaves a slot unexplained, grows past its budget or is never read by a rater passes unnoticed.
- **Ideals:**
  - **[Prompt quality known before use](SPECS.md#hideal-prompt-quality-known-before-use):** A prompt is rated, cheaply first and then by judgement, before it is relied on.
- **Uses:** [Form a prompt from its solution](solution_prompts/README.md)
- **Used by:** [Migrate a prompt to a solution](solution_prompts/README.md), [Send model calls through one path](../SPECS.md#send-model-calls-through-one-path)
- **Entry call:** `hubofhubs.run("rate-a-prompt-solution", ...)`
- **Selected implementation:** **[Checks Then Tier One](solution_prompts/SPECS.md#rate-a-prompt-solutionchecks_then_tier_one):** Runs the deterministic checks on the formed prompt, blocks the rating while one fails, and then hands the agent ESOI's first-tier questions and records its answers through ESOI.
- **Latest result:** Checks Then Tier One (`checks_then_tier_one`), score 1.00 (20 of 20 cases), 2026-12-21
- **Metric:** **[Check promises with scripts](solution_prompts/SPECS.md#metric-for-rate-a-prompt-solution):** Give builders and reviewers trustworthy evidence on whether each written promise (a contract, or the proof a task requires) holds in the situations where people rely on it.
  - **Formula:** [(scripted-check, 0.5), (measurement-harness, 0.5)]
  - **Measured by:**
    - **[scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**

### [Write a prompt solution spec](solution_prompts/README.md) ([`write-a-prompt-solution-spec`](solution_prompts/SPECS.md#write-a-prompt-solution-spec))

**Purpose:** Create or revise a prompt solution's spec from a request in words, by the same path as every prompt.

**Approach:** Treat the new spec structure as the inputs of a prompt solution: the model fills its name, purpose, approach, application question and each parameter, input and output with an explanatory phrase, through the core path, and the row comes back ready for the records with the mark that says the core forms its prompt.

**Out of scope:** Choosing whether a new prompt solution is needed (Extend before adding a solution does that) and writing problems, ideals and metrics.

- **Problems:**
  - **[Prompts written by hand at each call site](SPECS.md#hprob-prompts-written-by-hand):** When each call site writes its own prompt text, the same parts (the question, what each value means, how sure the model is, the reply shape) are written again in each, in different words, and none of them can be rated or improved with the others.
- **Ideals:**
  - **[Every prompt is a solution](SPECS.md#hideal-every-prompt-is-a-solution):** A prompt is the application of a solution, so it has the solution's purpose, interface, risks and metric, and nothing about it is written twice.
- **Uses:** [Form a prompt from its solution](solution_prompts/README.md), [specification-writing](solution_prompts/README.md)
- **Used by:** [Send model calls through one path](../SPECS.md#send-model-calls-through-one-path)
- **Entry call:** `hubofhubs.run("write-a-prompt-solution-spec", ...)`
- **Selected implementation:** **[Formed Prompt](solution_prompts/SPECS.md#write-a-prompt-solution-specformed_prompt):** The prompt of this solution is formed from its own row by the core, with the new spec's parts as its inputs.
- **Latest result:** Formed Prompt (`formed_prompt`), score 1.00 (4 of 4 cases), 2026-12-21
- **Metric:** **[Check promises with scripts](solution_prompts/SPECS.md#metric-for-write-a-prompt-solution-spec):** Give builders and reviewers trustworthy evidence on whether each written promise (a contract, or the proof a task requires) holds in the situations where people rely on it.
  - **Formula:** [(scripted-check, 0.5), (measurement-harness, 0.5)]
  - **Measured by:**
    - **[scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**

### [specification-writing](solution_prompts/README.md) ([`specification-writing`](solution_prompts/SPECS.md#specification-writing))

- **Used by:** [Write a prompt solution spec](solution_prompts/README.md), [Send model calls through one path](../SPECS.md#send-model-calls-through-one-path)
- **Entry call:** No entry declared
- **Selected implementation:** None selected
- **Latest result:** not measured yet

### [Get the data for named slots](solution_prompts/README.md) ([`get-the-data-for-named-slots`](solution_prompts/SPECS.md#get-the-data-for-named-slots))

**Purpose:** Make every datum of a prompt a named slot with a known source.

**Approach:** Resolve each named slot of a prompt solution through the spec's own declarations: the slot is given by the caller, or supplied by a used solution whose Outputs cell names it; run each supplier once for all its slots, independent suppliers in parallel, and carry each datum with its name, value, certainty and provenance.

**Out of scope:** Choosing which knowledge bears on a slot (Select knowledge for a slot, which this uses for large sources) and forming the prompt (Form a prompt from its solution).

- **Problems:**
  - **[Prompt data is an unnamed blob](SPECS.md#hprob-prompt-data-unnamed):** Data that reaches a prompt as text pasted into a string has no name, no source and no certainty, so the prompt cannot say what it is, and a new source means a change to the prompt's code.
- **Ideals:**
  - **[Every datum has a name and a source](SPECS.md#hideal-every-datum-has-a-name-and-source):** Every value in a prompt is a named slot whose source is known: given, or supplied by a solution that declares it.
- **Uses:** [Select knowledge for a slot](solution_prompts/README.md)
- **Used by:** [Form a prompt from its solution](solution_prompts/README.md), [Send model calls through one path](../SPECS.md#send-model-calls-through-one-path)
- **Entry call:** `hubofhubs.run("get-the-data-for-named-slots", ...)`
- **Selected implementation:** **[Threaded Suppliers](solution_prompts/SPECS.md#get-the-data-for-named-slotsthreaded_suppliers):** Reads each used solution's Outputs cell for the slot names, runs each supplier once on a thread pool and merges the results by name with their provenance.
- **Latest result:** Threaded Suppliers (`threaded_suppliers`), score 1.00 (6 of 6 cases), 2026-12-21
- **Metric:** **[Check promises with scripts](solution_prompts/SPECS.md#metric-for-get-the-data-for-named-slots):** Give builders and reviewers trustworthy evidence on whether each written promise (a contract, or the proof a task requires) holds in the situations where people rely on it.
  - **Formula:** [(scripted-check, 0.5), (measurement-harness, 0.5)]
  - **Measured by:**
    - **[scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**

### [Migrate a prompt to a solution](solution_prompts/README.md) ([`migrate-a-prompt-to-a-solution`](solution_prompts/SPECS.md#migrate-a-prompt-to-a-solution))

**Purpose:** Move a hand-written prompt into a prompt solution without losing any instruction or quality.

**Approach:** Capture the old prompt's score and tokens on real cases, account for every instruction of the old text in exactly one home (a spec field, a knowledge item, the standard reply, or a written drop), render the new prompt from the spec through the one path, run the same cases and migrate only when the new score is at least the old one, then guard the prompt when its spec or knowledge changes.

**Out of scope:** Choosing which prompts to migrate first (the prompt inventory does that) and writing the new spec (Write a prompt solution spec does that).

- **Problems:**
  - **[Migration loses instructions](SPECS.md#hprob-migration-loses-instructions):** When a prompt is rebuilt from a specification, a rule written only in the old text is dropped without anyone noticing, and the new prompt reads well while doing the job worse.
- **Ideals:**
  - **[Migration loses nothing](SPECS.md#hideal-migration-loses-nothing):** Every instruction of an old prompt lives on in exactly one place of its solution, and the new prompt does the job at least as well.
- **Uses:** [Form a prompt from its solution](solution_prompts/README.md), [Rate a prompt solution](solution_prompts/README.md)
- **Used by:** [Send model calls through one path](../SPECS.md#send-model-calls-through-one-path)
- **Entry call:** `hubofhubs.run("migrate-a-prompt-to-a-solution", ...)`
- **Selected implementation:** **[Accounted Gate](solution_prompts/SPECS.md#migrate-a-prompt-to-a-solutionaccounted_gate):** Cuts the old text into numbered units, verifies a proposed home for each against the spec, the knowledge rows and the rules of the standard reply, compares old and new scores on the same cases in pairs, and keeps the accounting with a digest of the spec and its knowledge.
- **Latest result:** Accounted Gate (`accounted_gate`), score 1.00 (11 of 11 cases), 2026-12-21
- **Metric:** **[Check promises with scripts](solution_prompts/SPECS.md#metric-for-migrate-a-prompt-to-a-solution):** Give builders and reviewers trustworthy evidence on whether each written promise (a contract, or the proof a task requires) holds in the situations where people rely on it.
  - **Formula:** [(scripted-check, 0.5), (measurement-harness, 0.5)]
  - **Measured by:**
    - **[scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**

### [Brief a worker session](solution_prompts/README.md) ([`brief-a-worker-session`](solution_prompts/SPECS.md#brief-a-worker-session))

**Purpose:** Hand a worker session the standing words it needs to start, continue, finish or wrap up its work, formed from records so each rule is written once and a change to a rule is a change to a record.

**Approach:** Put into the brief, in the order the records give them, the recorded lines of the part asked for (the rules of work, a message to continue, finish or wrap up, a standards text, a note on agents) that fit the options given, with the named values filled in. A brief asks no question and reads no reply, so it does not use the core; as with a prompt, the wording is a record, never code.

**Application question:** What part of a worker's brief do you need, and for what situation?

**Out of scope:** Choosing which worker runs or when (Delegate work to agent sessions and Proactivity do that) and judging a worker's result (the judge solutions do that).

- **Problems:**
  - **[Prompts written by hand at each call site](SPECS.md#hprob-prompts-written-by-hand):** When each call site writes its own prompt text, the same parts (the question, what each value means, how sure the model is, the reply shape) are written again in each, in different words, and none of them can be rated or improved with the others.
- **Ideals:**
  - **[Every prompt is a solution](SPECS.md#hideal-every-prompt-is-a-solution):** A prompt is the application of a solution, so it has the solution's purpose, interface, risks and metric, and nothing about it is written twice.
- **Used by:** [Plan and respond to a request](../../intelligence/SPECS.md#plan-and-respond-to-a-request), [Send model calls through one path](../SPECS.md#send-model-calls-through-one-path)
- **Entry call:** `hubofhubs.run("brief-a-worker-session", {'part': 'wrap_up_message'})`
- **Selected implementation:** **[Recorded Lines](solution_prompts/SPECS.md#brief-a-worker-sessionrecorded_lines):** Forms a brief from the recorded lines of one part (override rows of the solution's knowledge, context part:<name>), those that fit the options given, joined in id order with the named values put in.
- **Latest result:** Recorded Lines (`recorded_lines`), score 0.99 (34 of 34 cases), 2026-12-21
- **Metric:** **[Check promises with scripts](solution_prompts/SPECS.md#metric-for-brief-a-worker-session):** Give builders and reviewers trustworthy evidence on whether each written promise (a contract, or the proof a task requires) holds in the situations where people rely on it.
  - **Formula:** [(scripted-check, 0.5), (measurement-harness, 0.5)]
  - **Measured by:**
    - **[scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**

### [Form a compact prompt from its solution](solution_prompts/README.md) ([`form-a-compact-prompt-from-its-solution`](solution_prompts/SPECS.md#form-a-compact-prompt-from-its-solution))

**Purpose:** Spend fewer tokens on a high-volume call where critical thinking is not the point and the context of why the solution exists does not change the answer.

**Approach:** Form the prompt as the core does with fewer fields: the application question and the slots with their phrases, without the one-liners of the connected problems and ideals and without the measures of success. A solution takes it only through its parameter:form row, written by form_choice.choose_form from its own paired measurement.

**Application question (inherited from form-a-prompt-from-its-solution):** What should the prompt tell the model, and what should the model fill in?

**Out of scope:** Deciding which form a solution takes (its measurement and form_choice do) and the slots and knowledge themselves (the core).

**Inherited:** application question, knowledge from form-a-prompt-from-its-solution

- **Problems:**
  - **[Prompts written by hand at each call site](SPECS.md#hprob-prompts-written-by-hand):** When each call site writes its own prompt text, the same parts (the question, what each value means, how sure the model is, the reply shape) are written again in each, in different words, and none of them can be rated or improved with the others.
- **Ideals:**
  - **[Every prompt is a solution](SPECS.md#hideal-every-prompt-is-a-solution):** A prompt is the application of a solution, so it has the solution's purpose, interface, risks and metric, and nothing about it is written twice.
- **Uses:** [Form a prompt from its solution](solution_prompts/README.md)
- **Used by:** [Send model calls through one path](../SPECS.md#send-model-calls-through-one-path)
- **Entry call:** `hubofhubs.run("form-a-compact-prompt-from-its-solution", ...)`
- **Selected implementation:** **[Compact Fields](solution_prompts/SPECS.md#form-a-compact-prompt-from-its-solutioncompact_fields):** The core's render with the compact field set (question and slots), chosen per solution by its parameter:form row.
- **Latest result:** `formed_prompt`, score 1.00 (30 of 30 cases), 2026-12-21
- **Metric:** **[Check promises with scripts](solution_prompts/SPECS.md#metric-for-form-a-compact-prompt-from-its-solution):** Give builders and reviewers trustworthy evidence on whether each written promise (a contract, or the proof a task requires) holds in the situations where people rely on it.
  - **Formula:** [(scripted-check, 0.5), (measurement-harness, 0.5)]
  - **Measured by:**
    - **[scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**

### [Call a vendor's model](vendor_model_caller/README.md) ([`call-a-vendors-model`](vendor_model_caller/SPECS.md#call-a-vendors-model))

**Purpose:** Reach one vendor's model, and step to the next provider when one fails.

**Approach:** Wrap each vendor behind one interface and route each call to the provider that serves its model, with a fallback when it fails.

**Application question:** What model providers do you use?

**Out of scope:** Choosing the tier (the Model Tier Chooser does that) and the wording of the question (each part does that).

- **Problems:**
  - **[Parts not compared on the job at hand](../../SPECS.md#hp2):** Lists of hubs say what exists, not which works best for a given job or how well parts work together. Public benchmarks rank some parts, but rarely on the cases a team actually has, and rarely together.
  - **[Wired to one hub](../../SPECS.md#hp4):** When a system is wired to one hub, that hub's outage, price change or shutdown can stop the system or raise its cost, and switching usually means changing code.
  - **[Every part picks its own model](SPECS.md#hprob-every-part-picks-its-own-model):** When each part that needs a model chooses and calls it its own way, tier choice, cost and failover are repeated in each part and drift apart.
- **Ideals:**
  - **[Swappable parts](../../SPECS.md#hi4):** When a better part appears or a part fails, the system keeps working with the better or the working one, and no caller changes.
- **Used by:** [Plan and respond to a request](../../intelligence/SPECS.md#plan-and-respond-to-a-request), [Retrieve context within a token budget](../../intelligence/subconscious/context_retriever/README.md), [Edit files as asked](../tools/file_editing/README.md), [Propose cards from files](../../intelligence/subconscious/local_file_context/cards_from_files/README.md), [Send model calls through one path](../SPECS.md#send-model-calls-through-one-path)
- **Entry call:** `hubofhubs.run("call-a-vendors-model", ...)`
- **Selected implementation:** **[Multi-Provider Router](vendor_model_caller/SPECS.md#call-a-vendors-modelmulti_provider):** Routes each call to the provider that serves its model, and steps to a fallback model on a quota, billing, timeout or outage error, and, when given a call guard (call_guard.py), counts every routed call per named job and per rolling hour, runs a request above balanced on balanced after many calls in one job, runs best on quality unless a person asked for it or the role is allowed, refuses models a consumer lists as never used, and in keyless mode refuses any call that would use an API key.
- **Latest result:** `single_provider`, 40% (12 of 30 cases), 2026-10-31
- **Metric:** **[Measure implementations on real cases](vendor_model_caller/SPECS.md#metric-for-call-a-vendors-model):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.3333), (scripted-check, 0.3333), (resource-metering, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[resource-metering](../../self/integrity/measuring_methods/SPECS.md#resource-metering)**

## One level below

This intent is implemented by the sub-intents and solutions below it; each shows whether it goes deeper.

- **[Choose a model for each tier](model_tier_chooser/README.md)** (solution with implementations): Pick, for each model tier, the model that best fits what the tier is for, by that tier's own metric.
- **[Form a prompt from its solution](solution_prompts/README.md)** (solution with implementations): Make every model prompt the application of a solution, formed the same way from its record.
- **[Select knowledge for a slot](solution_prompts/README.md)** (solution with implementations): Give each parameter or input the knowledge that bears on it, without a cost that grows with the knowledge kept.
- **[Rate a prompt solution](solution_prompts/README.md)** (solution with implementations): Help an agent give the Tier 1 rating of one prompt, cheap checks before judgement.
- **[Write a prompt solution spec](solution_prompts/README.md)** (solution with implementations): Create or revise a prompt solution's spec from a request in words, by the same path as every prompt.
- **[specification-writing](solution_prompts/README.md)** (solution with implementations)
- **[Get the data for named slots](solution_prompts/README.md)** (solution with implementations): Make every datum of a prompt a named slot with a known source.
- **[Migrate a prompt to a solution](solution_prompts/README.md)** (solution with implementations): Move a hand-written prompt into a prompt solution without losing any instruction or quality.
- **[Brief a worker session](solution_prompts/README.md)** (solution with implementations): Hand a worker session the standing words it needs to start, continue, finish or wrap up its work, formed from records so each rule is written once and a change to a rule is a change to a record.
- **[Form a compact prompt from its solution](solution_prompts/README.md)** (solution with implementations): Spend fewer tokens on a high-volume call where critical thinking is not the point and the context of why the solution exists does not change the answer.
- **[Call a vendor's model](vendor_model_caller/README.md)** (solution with implementations): Reach one vendor's model, and step to the next provider when one fails.

## Solutions from a library

- [Write specifications](../../../../evolvable-structure/implementations/python/esoi/understanding/README.md) (`specification-writing`): A specification is worth building on only when it says what its intent owner means, and words can't be assumed to do so because they are complete. Adopted from the library `esoi`.

## Specification files

- Specifications beside the code: [hubofhubs/world/model_plumbing/model_tier_chooser](model_tier_chooser/README.md), [hubofhubs/world/model_plumbing/solution_prompts](solution_prompts/README.md), [hubofhubs/world/model_plumbing/vendor_model_caller](vendor_model_caller/README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)
- Specifications: [intent.csv](intent.csv), [problems.csv](problems.csv), [ideals.csv](ideals.csv)
- This intent's solutions, problems and ideals are kept in the folders beside the code listed above; `esoi specs where ID` names the file of any specification
- Diagram page: [diagram.md](diagram.md)

*Generated from the CSV files beside this page by `esoi readmes`. Edit the CSV files, not this page.*
