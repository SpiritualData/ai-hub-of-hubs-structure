# solution_prompts

Breadcrumb: [Top](../../../../esoi/README.md) > [The World](../../README.md) > [Model Plumbing](../README.md) > solution_prompts

Part of [Model Plumbing](../README.md)

## [Form a prompt from its solution](README.md) ([`form-a-prompt-from-its-solution`](SPECS.md#form-a-prompt-from-its-solution))

**Purpose:** Make every model prompt the application of a solution, formed the same way from its record.

**Approach:** Read the prompt solution's own record and put into the prompt the application question first, then each chosen spec field with every slot's explanatory phrase, the risks of its tags, the knowledge for each slot and the given values, and ask for one standard reply: a value and a certainty per slot of the parameters or the inputs.

**Application question:** What should the prompt tell the model, and what should the model fill in?

**Out of scope:** Choosing the model or tier (Model Tier Chooser), calling the vendor (Vendor Model Caller), choosing which knowledge bears on a slot (Select knowledge for a slot) and rating a prompt (Rate a prompt solution).

- **Problems:**
  - **[Prompts written by hand at each call site](../SPECS.md#hprob-prompts-written-by-hand):** When each call site writes its own prompt text, the same parts (the question, what each value means, how sure the model is, the reply shape) are written again in each, in different words, and none of them can be rated or improved with the others.
- **Ideals:**
  - **[Every prompt is a solution](../SPECS.md#hideal-every-prompt-is-a-solution):** A prompt is the application of a solution, so it has the solution's purpose, interface, risks and metric, and nothing about it is written twice.
- **Uses:** [Select knowledge for a slot](README.md), [Get the data for named slots](README.md)
- **Used by:** [Judge a claim against evidence](../../../intelligence/critical_thinking/decision_check/README.md), [Read how sure a person is from their words](../../../intelligence/critical_thinking/esoi_application/README.md), [Write search queries for a task](../../../intelligence/subconscious/context_retriever/README.md), [Write keyword queries for a task](../../../intelligence/subconscious/context_retriever/README.md), [Choose relevant candidates for a task](../../../intelligence/subconscious/context_retriever/README.md), [Describe what a task touches](../../../intelligence/subconscious/context_retriever/README.md), [Find what records say about a need](../../../intelligence/subconscious/context_retriever/README.md), [Rate a prompt solution](README.md), [Write a prompt solution spec](README.md), [Migrate a prompt to a solution](README.md), [Form a compact prompt from its solution](README.md), [Group overlapping topic cards](../../../intelligence/subconscious/local_file_context/cards_from_files/README.md), [Send model calls through one path](../../SPECS.md#send-model-calls-through-one-path)
- **Entry call:** `hubofhubs.run("form-a-prompt-from-its-solution", ...)`
- **Selected implementation:** **[Records Render](SPECS.md#form-a-prompt-from-its-solutionrecords_render):** Forms the prompt from the solution's row and the knowledge rows beside it, one section per chosen field, with the standard reply schema generated from the slots asked and ESOI's certainty scale for each value.
- **Metric:** **[Check promises with scripts](SPECS.md#metric-for-form-a-prompt-from-its-solution):** Written cases (evaluation/form_a_prompt) over neutral prompt solutions: the prompt starts with the application question, includes every slot with its phrase, asks the parameters or the inputs as chosen, leaves given values out of the reply schema, adds tags and limitations only as chosen, refuses a solution that neither uses nor specializes the core, and reads a reply into values and certainty or says what is missing. One number: the share of cases whose result equals what is expected. Cannot see: whether a real model answers well.
  - **Formula:** [(scripted-check, 0.5), (measurement-harness, 0.5)]
  - **Measured by:**
    - **[scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
- Implemented by: [`hubofhubs/world/model_plumbing/solution_prompts/__init__.py`](__init__.py), [`hubofhubs/world/model_plumbing/solution_prompts/brief.py`](brief.py), [`hubofhubs/world/model_plumbing/solution_prompts/call_site_baseline.csv`](call_site_baseline.csv), [`hubofhubs/world/model_plumbing/solution_prompts/call_sites.py`](call_sites.py), [`hubofhubs/world/model_plumbing/solution_prompts/form_choice.py`](form_choice.py), [`hubofhubs/world/model_plumbing/solution_prompts/interface.py`](interface.py), [`hubofhubs/world/model_plumbing/solution_prompts/knowledge.py`](knowledge.py), [`hubofhubs/world/model_plumbing/solution_prompts/migrate.py`](migrate.py) and 289 more

### Top implementations of Form a prompt from its solution

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Records Render (`records_render`) | score 1.00 (13 of 13 cases) | free | selected |

**How it is scored:** **[Check promises with scripts](SPECS.md#metric-for-form-a-prompt-from-its-solution)**. Written cases (evaluation/form_a_prompt) over neutral prompt solutions: the prompt starts with the application question, includes every slot with its phrase, asks the parameters or the inputs as chosen, leaves given values out of the reply schema, adds tags and limitations only as chosen, refuses a solution that neither uses nor specializes the core, and reads a reply into values and certainty or says what is missing.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## [Select knowledge for a slot](README.md) ([`select-knowledge-for-a-slot`](SPECS.md#select-knowledge-for-a-slot))

**Purpose:** Give each parameter or input the knowledge that bears on it, without a cost that grows with the knowledge kept.

**Approach:** Group a solution's active knowledge items (and those of the solutions it specializes) by the slot they hold for; include a place's items directly when it holds a threshold number or fewer, otherwise rank them for the request through the Context Retriever with the offers of Neural Pathways and Muscle Memory and keep the best few.

**Out of scope:** Writing or retiring knowledge items (Learn from feedback) and ranking files or cards for other purposes (Retrieve context within a token budget, which this solution uses).

- **Problems:**
  - **[Prompt knowledge is all or nothing](../SPECS.md#hprob-prompt-knowledge-all-or-nothing):** Knowledge for a prompt is either left out or put in whole, so a prompt with a few lessons is fine and a prompt with hundreds either grows without bound or loses them.
- **Ideals:**
  - **[Prompt knowledge fits the slot](../SPECS.md#hideal-prompt-knowledge-fits-the-slot):** Each parameter or input is asked about with the knowledge that bears on it, and the cost of a prompt does not depend on how much knowledge exists.
- **Uses:** [Retrieve context within a token budget](../../../intelligence/subconscious/context_retriever/README.md), [Offer steps that similar requests needed](../../../intelligence/subconscious/neural_pathways/README.md), [Answer requests with practiced operations](../../../body/muscle_memory/README.md)
- **Used by:** [Judge a claim against evidence](../../../intelligence/critical_thinking/decision_check/README.md), [Form a prompt from its solution](README.md), [Get the data for named slots](README.md), [Send model calls through one path](../../SPECS.md#send-model-calls-through-one-path)
- **Entry call:** `hubofhubs.run("select-knowledge-for-a-slot", ...)`
- **Selected implementation:** **[Direct Then Ranked Knowledge](SPECS.md#select-knowledge-for-a-slotdirect_then_ranked):** Includes a place's items as they are when there are a threshold number or fewer, and otherwise ranks them with the selected Context Retriever, the person's own items first and the offers of Neural Pathways and Muscle Memory next, cut to a limit.
- **Metric:** **[Check promises with scripts](SPECS.md#metric-for-select-knowledge-for-a-slot):** Written cases (evaluation/select_knowledge): a place at or below the threshold includes every item and never builds or calls a retriever, a place above it is ranked and cut to the limit, a person's items come first, an offered item is kept, inactive items are left out and items of the solutions specialized are included. One number: the share of cases that pass. Cannot see: how well a real retriever ranks short claims.
  - **Formula:** [(scripted-check, 0.5), (measurement-harness, 0.5)]
  - **Measured by:**
    - **[scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
- Implemented by: [`hubofhubs/world/model_plumbing/solution_prompts/__init__.py`](__init__.py), [`hubofhubs/world/model_plumbing/solution_prompts/brief.py`](brief.py), [`hubofhubs/world/model_plumbing/solution_prompts/call_site_baseline.csv`](call_site_baseline.csv), [`hubofhubs/world/model_plumbing/solution_prompts/call_sites.py`](call_sites.py), [`hubofhubs/world/model_plumbing/solution_prompts/form_choice.py`](form_choice.py), [`hubofhubs/world/model_plumbing/solution_prompts/interface.py`](interface.py), [`hubofhubs/world/model_plumbing/solution_prompts/knowledge.py`](knowledge.py), [`hubofhubs/world/model_plumbing/solution_prompts/migrate.py`](migrate.py) and 289 more

### Top implementations of Select knowledge for a slot

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Direct Then Ranked Knowledge (`direct_then_ranked`) | score 1.00 (8 of 8 cases) | free | selected |

**How it is scored:** **[Check promises with scripts](SPECS.md#metric-for-select-knowledge-for-a-slot)**. Written cases (evaluation/select_knowledge): a place at or below the threshold includes every item and never builds or calls a retriever, a place above it is ranked and cut to the limit, a person's items come first, an offered item is kept, inactive items are left out and items of the solutions specialized are included.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## [Rate a prompt solution](README.md) ([`rate-a-prompt-solution`](SPECS.md#rate-a-prompt-solution))

**Purpose:** Help an agent give the Tier 1 rating of one prompt, cheap checks before judgement.

**Approach:** Run deterministic checks on the prompt as formed first (registered, every slot explained, question first, spec coverage, schema, certainty levels, no em dash, token budget, replies that fill every slot), and only when they all pass give the agent ESOI's first-tier questions for the prompt solution and record its levels and reasons through ESOI.

**Application question:** How long may a prompt be?

**Out of scope:** Rating anything that is not a prompt solution, running a prompt against a model for a higher tier, and choosing which prompt solution is selected (the metric of each does that).

- **Problems:**
  - **[Prompt quality is unrated](../SPECS.md#hprob-prompt-quality-unrated):** A prompt is judged by whether the one reply seen worked, so a prompt that leaves a slot unexplained, grows past its budget or is never read by a rater passes unnoticed.
- **Ideals:**
  - **[Prompt quality known before use](../SPECS.md#hideal-prompt-quality-known-before-use):** A prompt is rated, cheaply first and then by judgement, before it is relied on.
- **Uses:** [Form a prompt from its solution](README.md)
- **Used by:** [Migrate a prompt to a solution](README.md), [Send model calls through one path](../../SPECS.md#send-model-calls-through-one-path)
- **Entry call:** `hubofhubs.run("rate-a-prompt-solution", ...)`
- **Selected implementation:** **[Checks Then Tier One](SPECS.md#rate-a-prompt-solutionchecks_then_tier_one):** Runs the deterministic checks on the formed prompt, blocks the rating while one fails, and then hands the agent ESOI's first-tier questions and records its answers through ESOI.
- **Metric:** **[Check promises with scripts](SPECS.md#metric-for-rate-a-prompt-solution):** Written cases (evaluation/rate_a_prompt_solution): a well formed prompt solution passes every check, and one with an unexplained slot, no application question, a blown token budget, a reply that leaves a slot unfilled or a chain that does not reach the core fails the named check, so no rating is recorded for it. One number: the share of cases where the checks give the expected result. Cannot see: whether the Tier 1 levels an agent gives are right.
  - **Formula:** [(scripted-check, 0.5), (measurement-harness, 0.5)]
  - **Measured by:**
    - **[scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
- Implemented by: [`hubofhubs/world/model_plumbing/solution_prompts/__init__.py`](__init__.py), [`hubofhubs/world/model_plumbing/solution_prompts/brief.py`](brief.py), [`hubofhubs/world/model_plumbing/solution_prompts/call_site_baseline.csv`](call_site_baseline.csv), [`hubofhubs/world/model_plumbing/solution_prompts/call_sites.py`](call_sites.py), [`hubofhubs/world/model_plumbing/solution_prompts/form_choice.py`](form_choice.py), [`hubofhubs/world/model_plumbing/solution_prompts/interface.py`](interface.py), [`hubofhubs/world/model_plumbing/solution_prompts/knowledge.py`](knowledge.py), [`hubofhubs/world/model_plumbing/solution_prompts/migrate.py`](migrate.py) and 289 more

### Top implementations of Rate a prompt solution

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Checks Then Tier One (`checks_then_tier_one`) | score 1.00 (20 of 20 cases) | free | selected |

**How it is scored:** **[Check promises with scripts](SPECS.md#metric-for-rate-a-prompt-solution)**. Written cases (evaluation/rate_a_prompt_solution): a well formed prompt solution passes every check, and one with an unexplained slot, no application question, a blown token budget, a reply that leaves a slot unfilled or a chain that does not reach the core fails the named check, so no rating is recorded for it.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## [Write a prompt solution spec](README.md) ([`write-a-prompt-solution-spec`](SPECS.md#write-a-prompt-solution-spec))

**Purpose:** Create or revise a prompt solution's spec from a request in words, by the same path as every prompt.

**Approach:** Treat the new spec structure as the inputs of a prompt solution: the model fills its name, purpose, approach, application question and each parameter, input and output with an explanatory phrase, through the core path, and the row comes back ready for the records with the mark that says the core forms its prompt.

**Out of scope:** Choosing whether a new prompt solution is needed (Extend before adding a solution does that) and writing problems, ideals and metrics.

- **Problems:**
  - **[Prompts written by hand at each call site](../SPECS.md#hprob-prompts-written-by-hand):** When each call site writes its own prompt text, the same parts (the question, what each value means, how sure the model is, the reply shape) are written again in each, in different words, and none of them can be rated or improved with the others.
- **Ideals:**
  - **[Every prompt is a solution](../SPECS.md#hideal-every-prompt-is-a-solution):** A prompt is the application of a solution, so it has the solution's purpose, interface, risks and metric, and nothing about it is written twice.
- **Uses:** [Form a prompt from its solution](README.md), [specification-writing](README.md)
- **Used by:** [Send model calls through one path](../../SPECS.md#send-model-calls-through-one-path)
- **Entry call:** `hubofhubs.run("write-a-prompt-solution-spec", ...)`
- **Selected implementation:** **[Formed Prompt](SPECS.md#write-a-prompt-solution-specformed_prompt):** The prompt of this solution is formed from its own row by the core, with the new spec's parts as its inputs.
- **Metric:** **[Check promises with scripts](SPECS.md#metric-for-write-a-prompt-solution-spec):** A prompt solution's spec drafted from a request: it uses the core and its prompt passes the checks of Rate a prompt solution, measured on the same cases as every prompt solution.
  - **Formula:** [(scripted-check, 0.5), (measurement-harness, 0.5)]
  - **Measured by:**
    - **[scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
- Implemented by: [`hubofhubs/world/model_plumbing/solution_prompts/__init__.py`](__init__.py), [`hubofhubs/world/model_plumbing/solution_prompts/brief.py`](brief.py), [`hubofhubs/world/model_plumbing/solution_prompts/call_site_baseline.csv`](call_site_baseline.csv), [`hubofhubs/world/model_plumbing/solution_prompts/call_sites.py`](call_sites.py), [`hubofhubs/world/model_plumbing/solution_prompts/form_choice.py`](form_choice.py), [`hubofhubs/world/model_plumbing/solution_prompts/interface.py`](interface.py), [`hubofhubs/world/model_plumbing/solution_prompts/knowledge.py`](knowledge.py), [`hubofhubs/world/model_plumbing/solution_prompts/migrate.py`](migrate.py) and 289 more

### Top implementations of Write a prompt solution spec

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Formed Prompt (`formed_prompt`) | score 1.00 (4 of 4 cases) | free | selected |

**How it is scored:** **[Check promises with scripts](SPECS.md#metric-for-write-a-prompt-solution-spec)**. A prompt solution's spec drafted from a request: it uses the core and its prompt passes the checks of Rate a prompt solution, measured on the same cases as every prompt solution.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## [specification-writing](README.md) ([`specification-writing`](SPECS.md#specification-writing))

- **Used by:** [Write a prompt solution spec](README.md), [Send model calls through one path](../../SPECS.md#send-model-calls-through-one-path)
- **Entry call:** No entry declared
- **Selected implementation:** None selected

## [Get the data for named slots](README.md) ([`get-the-data-for-named-slots`](SPECS.md#get-the-data-for-named-slots))

**Purpose:** Make every datum of a prompt a named slot with a known source.

**Approach:** Resolve each named slot of a prompt solution through the spec's own declarations: the slot is given by the caller, or supplied by a used solution whose Outputs cell names it; run each supplier once for all its slots, independent suppliers in parallel, and carry each datum with its name, value, certainty and provenance.

**Out of scope:** Choosing which knowledge bears on a slot (Select knowledge for a slot, which this uses for large sources) and forming the prompt (Form a prompt from its solution).

- **Problems:**
  - **[Prompt data is an unnamed blob](../SPECS.md#hprob-prompt-data-unnamed):** Data that reaches a prompt as text pasted into a string has no name, no source and no certainty, so the prompt cannot say what it is, and a new source means a change to the prompt's code.
- **Ideals:**
  - **[Every datum has a name and a source](../SPECS.md#hideal-every-datum-has-a-name-and-source):** Every value in a prompt is a named slot whose source is known: given, or supplied by a solution that declares it.
- **Uses:** [Select knowledge for a slot](README.md)
- **Used by:** [Form a prompt from its solution](README.md), [Send model calls through one path](../../SPECS.md#send-model-calls-through-one-path)
- **Entry call:** `hubofhubs.run("get-the-data-for-named-slots", ...)`
- **Selected implementation:** **[Threaded Suppliers](SPECS.md#get-the-data-for-named-slotsthreaded_suppliers):** Reads each used solution's Outputs cell for the slot names, runs each supplier once on a thread pool and merges the results by name with their provenance.
- **Metric:** **[Check promises with scripts](SPECS.md#metric-for-get-the-data-for-named-slots):** Written cases (evaluation/form_a_prompt, kind supply): a slot a used solution declares is supplied once and marked with its provenance, one supplier serving several slots runs once, independent suppliers overlap in time, a supplier that raises or omits a slot leaves it unsupplied and said, and a list above the threshold is ranked and cut. One number: the share of cases that pass. Cannot see: a supplier's own quality.
  - **Formula:** [(scripted-check, 0.5), (measurement-harness, 0.5)]
  - **Measured by:**
    - **[scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
- Implemented by: [`hubofhubs/world/model_plumbing/solution_prompts/__init__.py`](__init__.py), [`hubofhubs/world/model_plumbing/solution_prompts/brief.py`](brief.py), [`hubofhubs/world/model_plumbing/solution_prompts/call_site_baseline.csv`](call_site_baseline.csv), [`hubofhubs/world/model_plumbing/solution_prompts/call_sites.py`](call_sites.py), [`hubofhubs/world/model_plumbing/solution_prompts/form_choice.py`](form_choice.py), [`hubofhubs/world/model_plumbing/solution_prompts/interface.py`](interface.py), [`hubofhubs/world/model_plumbing/solution_prompts/knowledge.py`](knowledge.py), [`hubofhubs/world/model_plumbing/solution_prompts/migrate.py`](migrate.py) and 289 more

### Top implementations of Get the data for named slots

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Threaded Suppliers (`threaded_suppliers`) | score 1.00 (6 of 6 cases) | free | selected |

**How it is scored:** **[Check promises with scripts](SPECS.md#metric-for-get-the-data-for-named-slots)**. Written cases (evaluation/form_a_prompt, kind supply): a slot a used solution declares is supplied once and marked with its provenance, one supplier serving several slots runs once, independent suppliers overlap in time, a supplier that raises or omits a slot leaves it unsupplied and said, and a list above the threshold is ranked and cut.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## [Migrate a prompt to a solution](README.md) ([`migrate-a-prompt-to-a-solution`](SPECS.md#migrate-a-prompt-to-a-solution))

**Purpose:** Move a hand-written prompt into a prompt solution without losing any instruction or quality.

**Approach:** Capture the old prompt's score and tokens on real cases, account for every instruction of the old text in exactly one home (a spec field, a knowledge item, the standard reply, or a written drop), render the new prompt from the spec through the one path, run the same cases and migrate only when the new score is at least the old one, then guard the prompt when its spec or knowledge changes.

**Out of scope:** Choosing which prompts to migrate first (the prompt inventory does that) and writing the new spec (Write a prompt solution spec does that).

- **Problems:**
  - **[Migration loses instructions](../SPECS.md#hprob-migration-loses-instructions):** When a prompt is rebuilt from a specification, a rule written only in the old text is dropped without anyone noticing, and the new prompt reads well while doing the job worse.
- **Ideals:**
  - **[Migration loses nothing](../SPECS.md#hideal-migration-loses-nothing):** Every instruction of an old prompt lives on in exactly one place of its solution, and the new prompt does the job at least as well.
- **Uses:** [Form a prompt from its solution](README.md), [Rate a prompt solution](README.md)
- **Used by:** [Send model calls through one path](../../SPECS.md#send-model-calls-through-one-path)
- **Entry call:** `hubofhubs.run("migrate-a-prompt-to-a-solution", ...)`
- **Selected implementation:** **[Accounted Gate](SPECS.md#migrate-a-prompt-to-a-solutionaccounted_gate):** Cuts the old text into numbered units, verifies a proposed home for each against the spec, the knowledge rows and the rules of the standard reply, compares old and new scores on the same cases in pairs, and keeps the accounting with a digest of the spec and its knowledge.
- **Metric:** **[Check promises with scripts](SPECS.md#metric-for-migrate-a-prompt-to-a-solution):** Written cases (evaluation/migrate_a_prompt): an accounting with every unit in one real home is accepted, and one with a unit missing, a unit given two homes, a spec place the spec does not hold, an unknown knowledge id, a rule not in the standard reply or a drop without a reason is refused with the unit named; the paired gate passes only when the new score is at least the old one; a changed digest is reported. One number: the share of cases that pass. Cannot see: whether the cases and scorer given stand for real use.
  - **Formula:** [(scripted-check, 0.5), (measurement-harness, 0.5)]
  - **Measured by:**
    - **[scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
- Implemented by: [`hubofhubs/world/model_plumbing/solution_prompts/__init__.py`](__init__.py), [`hubofhubs/world/model_plumbing/solution_prompts/brief.py`](brief.py), [`hubofhubs/world/model_plumbing/solution_prompts/call_site_baseline.csv`](call_site_baseline.csv), [`hubofhubs/world/model_plumbing/solution_prompts/call_sites.py`](call_sites.py), [`hubofhubs/world/model_plumbing/solution_prompts/form_choice.py`](form_choice.py), [`hubofhubs/world/model_plumbing/solution_prompts/interface.py`](interface.py), [`hubofhubs/world/model_plumbing/solution_prompts/knowledge.py`](knowledge.py), [`hubofhubs/world/model_plumbing/solution_prompts/migrate.py`](migrate.py) and 295 more

### Top implementations of Migrate a prompt to a solution

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Accounted Gate (`accounted_gate`) | score 1.00 (11 of 11 cases) | free | selected |

**How it is scored:** **[Check promises with scripts](SPECS.md#metric-for-migrate-a-prompt-to-a-solution)**. Written cases (evaluation/migrate_a_prompt): an accounting with every unit in one real home is accepted, and one with a unit missing, a unit given two homes, a spec place the spec does not hold, an unknown knowledge id, a rule not in the standard reply or a drop without a reason is refused with the unit named; the paired gate passes only when the new score is at least the old one; a changed digest is reported.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## [Brief a worker session](README.md) ([`brief-a-worker-session`](SPECS.md#brief-a-worker-session))

**Purpose:** Hand a worker session the standing words it needs to start, continue, finish or wrap up its work, formed from records so each rule is written once and a change to a rule is a change to a record.

**Approach:** Put into the brief, in the order the records give them, the recorded lines of the part asked for (the rules of work, a message to continue, finish or wrap up, a standards text, a note on agents) that fit the options given, with the named values filled in. A brief asks no question and reads no reply, so it does not use the core; as with a prompt, the wording is a record, never code.

**Application question:** What part of a worker's brief do you need, and for what situation?

**Out of scope:** Choosing which worker runs or when (Delegate work to agent sessions and Proactivity do that) and judging a worker's result (the judge solutions do that).

- **Problems:**
  - **[Prompts written by hand at each call site](../SPECS.md#hprob-prompts-written-by-hand):** When each call site writes its own prompt text, the same parts (the question, what each value means, how sure the model is, the reply shape) are written again in each, in different words, and none of them can be rated or improved with the others.
- **Ideals:**
  - **[Every prompt is a solution](../SPECS.md#hideal-every-prompt-is-a-solution):** A prompt is the application of a solution, so it has the solution's purpose, interface, risks and metric, and nothing about it is written twice.
- **Used by:** [Plan and respond to a request](../../../intelligence/SPECS.md#plan-and-respond-to-a-request), [Specify what work settles](../../../intelligence/critical_thinking/what_work_settles/README.md), [Send model calls through one path](../../SPECS.md#send-model-calls-through-one-path)
- **Entry call:** `hubofhubs.run("brief-a-worker-session", {'part': 'wrap_up_message'})`
- **Selected implementation:** **[Recorded Lines](SPECS.md#brief-a-worker-sessionrecorded_lines):** Forms a brief from the recorded lines of one part (override rows of the solution's knowledge, context part:<name>), those that fit the options given, joined in id order with the named values put in.
- **Metric:** **[Check promises with scripts](SPECS.md#metric-for-brief-a-worker-session):** Written cases (evaluation/brief_a_worker_session) of every brief the hub hands a worker session: the text formed from the recorded lines equals the text of the hand-written constant it replaced, for each option and value set, and a missing, undeclared or unused value, an unknown part and an unknown option are refused. Cannot see: how a worker behaves on the text.
  - **Formula:** [(scripted-check, 0.5), (measurement-harness, 0.5)]
  - **Measured by:**
    - **[scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
- Implemented by: [`hubofhubs/world/model_plumbing/solution_prompts/__init__.py`](__init__.py), [`hubofhubs/world/model_plumbing/solution_prompts/brief.py`](brief.py), [`hubofhubs/world/model_plumbing/solution_prompts/call_site_baseline.csv`](call_site_baseline.csv), [`hubofhubs/world/model_plumbing/solution_prompts/call_sites.py`](call_sites.py), [`hubofhubs/world/model_plumbing/solution_prompts/form_choice.py`](form_choice.py), [`hubofhubs/world/model_plumbing/solution_prompts/interface.py`](interface.py), [`hubofhubs/world/model_plumbing/solution_prompts/knowledge.py`](knowledge.py), [`hubofhubs/world/model_plumbing/solution_prompts/migrate.py`](migrate.py) and 289 more

### Top implementations of Brief a worker session

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Recorded Lines (`recorded_lines`) | score not known (34 of 34 cases) | free | selected |

**How it is scored:** **[Check promises with scripts](SPECS.md#metric-for-brief-a-worker-session)**. Written cases (evaluation/brief_a_worker_session) of every brief the hub hands a worker session: the text formed from the recorded lines equals the text of the hand-written constant it replaced, for each option and value set, and a missing, undeclared or unused value, an unknown part and an unknown option are refused.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## [Form a compact prompt from its solution](README.md) ([`form-a-compact-prompt-from-its-solution`](SPECS.md#form-a-compact-prompt-from-its-solution))

**Purpose:** Spend fewer tokens on a high-volume call where critical thinking is not the point and the context of why the solution exists does not change the answer.

**Approach:** Form the prompt as the core does with fewer fields: the application question and the slots with their phrases, without the one-liners of the connected problems and ideals and without the measures of success. A solution takes it only through its parameter:form row, written by form_choice.choose_form from its own paired measurement.

**Application question (inherited from form-a-prompt-from-its-solution):** What should the prompt tell the model, and what should the model fill in?

**Out of scope:** Deciding which form a solution takes (its measurement and form_choice do) and the slots and knowledge themselves (the core).

**Inherited:** application question, knowledge from form-a-prompt-from-its-solution

- **Problems:**
  - **[Prompts written by hand at each call site](../SPECS.md#hprob-prompts-written-by-hand):** When each call site writes its own prompt text, the same parts (the question, what each value means, how sure the model is, the reply shape) are written again in each, in different words, and none of them can be rated or improved with the others.
- **Ideals:**
  - **[Every prompt is a solution](../SPECS.md#hideal-every-prompt-is-a-solution):** A prompt is the application of a solution, so it has the solution's purpose, interface, risks and metric, and nothing about it is written twice.
- **Uses:** [Form a prompt from its solution](README.md)
- **Used by:** [Send model calls through one path](../../SPECS.md#send-model-calls-through-one-path)
- **Entry call:** `hubofhubs.run("form-a-compact-prompt-from-its-solution", ...)`
- **Selected implementation:** **[Compact Fields](SPECS.md#form-a-compact-prompt-from-its-solutioncompact_fields):** The core's render with the compact field set (question and slots), chosen per solution by its parameter:form row.
- **Metric:** **[Compact prompts hold quality per token](SPECS.md#metric-for-form-a-compact-prompt-from-its-solution):** Whether the compact form keeps a solution's quality for fewer tokens. Both forms run on the solution's own real cases (evaluation/context_prompts/form_run.py, scores kept in form_measurements.json); a form is called better only when a paired sign-flip test says chance does not explain the difference, and with no difference compact is taken only where few tokens matter for the call and it saves at least a quarter of them. The offline stage is the written cases of the context prompts, which form each solution in its recorded form.
  - **Formula:** [(scripted-check, 0.5), (measurement-harness, 0.5)]
  - **Measured by:**
    - **[scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
- Implemented by: [`hubofhubs/world/model_plumbing/solution_prompts/__init__.py`](__init__.py), [`hubofhubs/world/model_plumbing/solution_prompts/brief.py`](brief.py), [`hubofhubs/world/model_plumbing/solution_prompts/call_site_baseline.csv`](call_site_baseline.csv), [`hubofhubs/world/model_plumbing/solution_prompts/call_sites.py`](call_sites.py), [`hubofhubs/world/model_plumbing/solution_prompts/form_choice.py`](form_choice.py), [`hubofhubs/world/model_plumbing/solution_prompts/interface.py`](interface.py), [`hubofhubs/world/model_plumbing/solution_prompts/knowledge.py`](knowledge.py), [`hubofhubs/world/model_plumbing/solution_prompts/migrate.py`](migrate.py) and 289 more

### Top implementations of Form a compact prompt from its solution

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | `formed_prompt` | score 1.00 (30 of 30 cases) | free |  |

**How it is scored:** **[Compact prompts hold quality per token](SPECS.md#metric-for-form-a-compact-prompt-from-its-solution)**. Whether the compact form keeps a solution's quality for fewer tokens.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Diagram

Each arrow points to a solution that uses the outputs of the one it comes from, and its label names those outputs.

```mermaid
flowchart LR
    accTitle: How the solutions of model_plumbing connect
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

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Records Render](SPECS.md#form-a-prompt-from-its-solutionrecords_render)** | `form-a-prompt-from-its-solution:records_render` | Forms the prompt from the solution's row and the knowledge rows beside it, one section per chosen field, with the standard reply schema generated from the slots asked and ESOI's certainty scale for each value. | [`render.py`](render.py) | selected | [Select knowledge for a slot](README.md), [Get the data for named slots](README.md) |
| **[Direct Then Ranked Knowledge](SPECS.md#select-knowledge-for-a-slotdirect_then_ranked)** | `select-knowledge-for-a-slot:direct_then_ranked` | Includes a place's items as they are when there are a threshold number or fewer, and otherwise ranks them with the selected Context Retriever, the person's own items first and the offers of Neural Pathways and Muscle Memory next, cut to a limit. | [`knowledge.py`](knowledge.py) | selected | [Retrieve context within a token budget](../../../intelligence/subconscious/context_retriever/README.md), [Offer steps that similar requests needed](../../../intelligence/subconscious/neural_pathways/README.md), [Answer requests with practiced operations](../../../body/muscle_memory/README.md) |
| **[Checks Then Tier One](SPECS.md#rate-a-prompt-solutionchecks_then_tier_one)** | `rate-a-prompt-solution:checks_then_tier_one` | Runs the deterministic checks on the formed prompt, blocks the rating while one fails, and then hands the agent ESOI's first-tier questions and records its answers through ESOI. | [`rating.py`](rating.py) | selected | [Form a prompt from its solution](README.md) |
| **[Formed Prompt](SPECS.md#write-a-prompt-solution-specformed_prompt)** | `write-a-prompt-solution-spec:formed_prompt` | The prompt of this solution is formed from its own row by the core, with the new spec's parts as its inputs. | [`spec_writer.py`](spec_writer.py) | selected | [Form a prompt from its solution](README.md), [specification-writing](README.md) |
| **[Threaded Suppliers](SPECS.md#get-the-data-for-named-slotsthreaded_suppliers)** | `get-the-data-for-named-slots:threaded_suppliers` | Reads each used solution's Outputs cell for the slot names, runs each supplier once on a thread pool and merges the results by name with their provenance. | [`supply.py`](supply.py) | selected | [Select knowledge for a slot](README.md) |
| **[Accounted Gate](SPECS.md#migrate-a-prompt-to-a-solutionaccounted_gate)** | `migrate-a-prompt-to-a-solution:accounted_gate` | Cuts the old text into numbered units, verifies a proposed home for each against the spec, the knowledge rows and the rules of the standard reply, compares old and new scores on the same cases in pairs, and keeps the accounting with a digest of the spec and its knowledge. | [`migrate.py`](migrate.py) | selected | [Form a prompt from its solution](README.md), [Rate a prompt solution](README.md) |
| **[Recorded Lines](SPECS.md#brief-a-worker-sessionrecorded_lines)** | `brief-a-worker-session:recorded_lines` | Forms a brief from the recorded lines of one part (override rows of the solution's knowledge, context part:<name>), those that fit the options given, joined in id order with the named values put in. | [`brief.py`](brief.py) | selected | none |
| **[Compact Fields](SPECS.md#form-a-compact-prompt-from-its-solutioncompact_fields)** | `form-a-compact-prompt-from-its-solution:compact_fields` | The core's render with the compact field set (question and slots), chosen per solution by its parameter:form row. | [`render.py`](render.py) | selected | [Form a prompt from its solution](README.md) |

## Metrics

- **[Check promises with scripts](SPECS.md#metric-for-form-a-prompt-from-its-solution):** Written cases (evaluation/form_a_prompt) over neutral prompt solutions: the prompt starts with the application question, includes every slot with its phrase, asks the parameters or the inputs as chosen, leaves given values out of the reply schema, adds tags and limitations only as chosen, refuses a solution that neither uses nor specializes the core, and reads a reply into values and certainty or says what is missing. One number: the share of cases whose result equals what is expected. Cannot see: whether a real model answers well. (leader `records_render`, 13 of 13 cases)
- **[Check promises with scripts](SPECS.md#metric-for-select-knowledge-for-a-slot):** Written cases (evaluation/select_knowledge): a place at or below the threshold includes every item and never builds or calls a retriever, a place above it is ranked and cut to the limit, a person's items come first, an offered item is kept, inactive items are left out and items of the solutions specialized are included. One number: the share of cases that pass. Cannot see: how well a real retriever ranks short claims. (leader `direct_then_ranked`, 8 of 8 cases)
- **[Check promises with scripts](SPECS.md#metric-for-rate-a-prompt-solution):** Written cases (evaluation/rate_a_prompt_solution): a well formed prompt solution passes every check, and one with an unexplained slot, no application question, a blown token budget, a reply that leaves a slot unfilled or a chain that does not reach the core fails the named check, so no rating is recorded for it. One number: the share of cases where the checks give the expected result. Cannot see: whether the Tier 1 levels an agent gives are right. (leader `checks_then_tier_one`, 20 of 20 cases)
- **[Check promises with scripts](SPECS.md#metric-for-write-a-prompt-solution-spec):** A prompt solution's spec drafted from a request: it uses the core and its prompt passes the checks of Rate a prompt solution, measured on the same cases as every prompt solution. (leader `formed_prompt`, 4 of 4 cases)
- **[Check promises with scripts](SPECS.md#metric-for-get-the-data-for-named-slots):** Written cases (evaluation/form_a_prompt, kind supply): a slot a used solution declares is supplied once and marked with its provenance, one supplier serving several slots runs once, independent suppliers overlap in time, a supplier that raises or omits a slot leaves it unsupplied and said, and a list above the threshold is ranked and cut. One number: the share of cases that pass. Cannot see: a supplier's own quality. (leader `threaded_suppliers`, 6 of 6 cases)
- **[Check promises with scripts](SPECS.md#metric-for-migrate-a-prompt-to-a-solution):** Written cases (evaluation/migrate_a_prompt): an accounting with every unit in one real home is accepted, and one with a unit missing, a unit given two homes, a spec place the spec does not hold, an unknown knowledge id, a rule not in the standard reply or a drop without a reason is refused with the unit named; the paired gate passes only when the new score is at least the old one; a changed digest is reported. One number: the share of cases that pass. Cannot see: whether the cases and scorer given stand for real use. (leader `accounted_gate`, 11 of 11 cases)
- **[Check promises with scripts](SPECS.md#metric-for-brief-a-worker-session):** Written cases (evaluation/brief_a_worker_session) of every brief the hub hands a worker session: the text formed from the recorded lines equals the text of the hand-written constant it replaced, for each option and value set, and a missing, undeclared or unused value, an unknown part and an unknown option are refused. Cannot see: how a worker behaves on the text. (leader `recorded_lines`, 34 of 34 cases)
- **[Compact prompts hold quality per token](SPECS.md#metric-for-form-a-compact-prompt-from-its-solution):** Whether the compact form keeps a solution's quality for fewer tokens. Both forms run on the solution's own real cases (evaluation/context_prompts/form_run.py, scores kept in form_measurements.json); a form is called better only when a paired sign-flip test says chance does not explain the difference, and with no difference compact is taken only where few tokens matter for the call and it saves at least a quarter of them. The offline stage is the written cases of the context prompts, which form each solution in its recorded form. (leader `formed_prompt`, 30 of 30 cases)

## Where to go next

- Up: [hubofhubs](../../../README.md)
- Intent: [Model Plumbing](../README.md)
- Repository: [top README](../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
