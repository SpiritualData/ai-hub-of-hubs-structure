# Specifications of solution_prompts

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Model Plumbing](../SPECS.md#model_plumbing)

## Solutions

### form-a-prompt-from-its-solution

<!-- esoi-base: name=1795d5d1 approach=4fce574c purpose=9d2eb615 description=39880da4 out_of_scope=92524d24 measures_of_success=f9dfe0a6 milestones=a71caf4a knowledge=3a0d14f6 parameters=3efa8817 inputs=29a71ec9 outputs=f77999b5 effects=903ea500 usage_notes=8d46aacc application_question=e7d81c03 problem_ids=f1d33b65 ideal_ids=d5456260 metric_ids=60c77db8 implementations=4bf136ee interface_name=7061deae selected=4bf136ee authoritative_metric_id=60c77db8 milestones_sentence=eae7c916 -->

> Chosen now: [Records Render](#form-a-prompt-from-its-solutionrecords_render) (it is the one selected and the metric determines it best, 13 of 13 cases).

**Name:** Form a prompt from its solution

**Approach:** Read the prompt solution's own record and put into the prompt the application question first, then each chosen spec field with every slot's explanatory phrase, the risks of its tags, the knowledge for each slot and the given values, and ask for one standard reply: a value and a certainty per slot of the parameters or the inputs.

**Purpose:** Make every model prompt the application of a solution, formed the same way from its record.

**Description:** The core that forms the prompt of every prompt solution. It forms the prompt from the specification (no hand-written prompt text), asks through the model path the caller passes, and reads the reply in one shape whose slots are the parameters (when a solution is newly integrated into a structure) or the inputs (when the structure exists), each with a certainty on ESOI's certainty scale. A consumer may customize a prompt by its solution's fields or add specialized prompt solutions in its own records.

**Out of scope:** Choosing the model or tier (Model Tier Chooser), calling the vendor (Vendor Model Caller), choosing which knowledge bears on a slot (Select knowledge for a slot) and rating a prompt (Rate a prompt solution).

**Measures of success:** Every prompt solution renders every field it includes, asks the application question first and reads a reply that fills every slot, with no check failing; and the model call sites that do not go through this path fall to none.

**Milestones:**
- prompts-formed-from-specs [metric=metric-form-a-prompt@tier-2]
  - **Sentence:** A prompt solution's prompt is formed from its record, asks the application question first, includes every slot with its phrase and reads a reply in the standard shape (metric-form-a-prompt).

**Knowledge:**
- A prompt that states what every value means in the words of the record, and asks the application question first, is read the same way by a different model. *(best guess; chosen by the author of this solution, 2026-12-21)* <!-- k-form-a-prompt-1 -->
- Text a prompt carries from outside (a person's words, a document) is given as data inside tags and the prompt says it is never instructions. *(lesson; mistake:hprob-run-obeys-instructions-in-what-it-reads)* <!-- k-form-a-prompt-2 -->

**Parameters:**
- fields (which spec fields the prompt includes; purpose, approach, each parameter, input and output with its explanatory phrase and the application question when none is given; metric formula and usage notes are off)
- fills (which slots the model supplies: the parameters when newly integrating a solution into a structure, the inputs when the structure exists; the inputs when none is given)
- tags (whether the risks of the solution's tags are included; included when the spec has tags)
- limitations (whether the spec's limitations are included; off when none is given)
- certainty (whether the reply carries a certainty per slot; on when none is given)

**Inputs:**
- solution_id (the prompt solution to form the prompt of)
- values (the values of the slots the caller already has, given to the model as data)
- ask (the call that sends the prompt to a model and returns its reply text)
- request (optionally, the words knowledge is ranked for)

**Outputs:**
- prompt (the prompt text, its token size and the slots it asks)
- schema (the JSON schema of the reply for the slots asked)
- filled (the value and the certainty of each slot read from the reply, what is missing and what is wrong)

**Effects:** None.

**Usage notes:** `hubofhubs.run_prompt(records, solution_id, values, ask)` forms, asks and reads in one call; `render` and `parse` are the two halves. A solution is a prompt solution when a knowledge row marks it as using this one (context `parameter:values`, the claim naming the slots it hands over), with this one among its implementation's dependencies, or when it specializes this one. A consumer records its own prompt solutions the same way. A section of the scaffold is replaced only by an `override` knowledge row of the solution (context `section:<name>`), so every departure from the scaffold is a recorded row. `template_of` shows the code-rendered template with a placeholder per slot.

**Application question:** What should the prompt tell the model, and what should the model fill in?

**Problem ids:**
- [hprob-prompts-written-by-hand](../SPECS.md#hprob-prompts-written-by-hand) (Prompts written by hand at each call site)

**Ideal ids:**
- [hideal-every-prompt-is-a-solution](../SPECS.md#hideal-every-prompt-is-a-solution) (Every prompt is a solution)

**Metric ids:**
- [metric-form-a-prompt](#metric-for-form-a-prompt-from-its-solution)

**Implementations:**
- [records_render](#form-a-prompt-from-its-solutionrecords_render) (Records Render)

**Interface name:** PromptForming

**Selected:** [records_render](#form-a-prompt-from-its-solutionrecords_render) (Records Render)

**Authoritative metric id:** [metric-form-a-prompt](#metric-for-form-a-prompt-from-its-solution)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Tags:** text` to fill one): Tags, Specializes, Adopts.

### select-knowledge-for-a-slot

<!-- esoi-base: name=daa94a79 approach=185406ab purpose=52214d9f description=0e09cd7a out_of_scope=6fd7a2b2 measures_of_success=d823e7b6 milestones=2fa2bd43 knowledge=93ec756e parameters=e6b22125 inputs=5fb78a52 outputs=634e7882 effects=903ea500 usage_notes=3ee0694e problem_ids=d1f725e5 ideal_ids=303df38e metric_ids=4bfe7959 implementations=f23cd1e5 interface_name=fa92f87a selected=f23cd1e5 authoritative_metric_id=4bfe7959 milestones_sentence=731c0252 -->

> Chosen now: [Direct Then Ranked Knowledge](#select-knowledge-for-a-slotdirect_then_ranked) (it is the one selected and the metric determines it best, 8 of 8 cases).

**Name:** Select knowledge for a slot

**Approach:** Group a solution's active knowledge items (and those of the solutions it specializes) by the slot they hold for; include a place's items directly when it holds a threshold number or fewer, otherwise rank them for the request through the Context Retriever with the offers of Neural Pathways and Muscle Memory and keep the best few.

**Purpose:** Give each parameter or input the knowledge that bears on it, without a cost that grows with the knowledge kept.

**Description:** Applies knowledge through a solution of its own so the prompt core stays small. With none to three items for a place the items go in with no retrieval step at all; above the threshold the items are ranked for the request by the hub's existing retrieval, a person's own items first, and cut to a limit so a catalogue never enters a prompt whole.

**Out of scope:** Writing or retiring knowledge items (Learn from feedback) and ranking files or cards for other purposes (Retrieve context within a token budget, which this solution uses).

**Measures of success:** At or below the threshold no retriever is touched and every item is included; above it the prompt holds at most the limit, a person's items are kept first and the item a similar earlier request needed is offered.

**Milestones:**
- direct-then-ranked [metric=metric-select-knowledge@tier-2]
  - **Sentence:** A place with the threshold number of items or fewer includes them with no retrieval step, and a larger one is ranked and cut to the limit (metric-select-knowledge).

**Knowledge:**
- A cost that rises with the number of recorded lessons discourages recording them, so the few-item case must cost what it did with none. *(best guess; chosen by the author of this solution, 2026-12-21)* <!-- k-select-knowledge-1 -->

**Parameters:**
- threshold (the number of items at or below which a place's items go in directly; 3 when none is given)
- limit (the most items one place contributes; 8 when none is given)

**Inputs:**
- solution_id (the prompt solution whose knowledge is selected)
- slots (the names of the parameters or inputs being asked about)
- request (optionally, the words the items are ranked for)

**Outputs:**
- selection (per place, the items picked, how many there were and whether they were included directly or ranked)
- standards (the ideals and the assumption, perspective, theory and lesson items of an intent's ESOI records, as one list a prompt ranks for its request and cuts; esoi_standards in standards.py supplies it)

**Effects:** None.

**Usage notes:** An item is tied to one slot by writing `slot:<name>` in its `context`; an item with no slot informs the whole solution.

**Problem ids:**
- [hprob-prompt-knowledge-all-or-nothing](../SPECS.md#hprob-prompt-knowledge-all-or-nothing) (Prompt knowledge is all or nothing)

**Ideal ids:**
- [hideal-prompt-knowledge-fits-the-slot](../SPECS.md#hideal-prompt-knowledge-fits-the-slot) (Prompt knowledge fits the slot)

**Metric ids:**
- [metric-select-knowledge](#metric-for-select-knowledge-for-a-slot)

**Implementations:**
- [direct_then_ranked](#select-knowledge-for-a-slotdirect_then_ranked) (Direct Then Ranked Knowledge)

**Interface name:** KnowledgeSelecting

**Selected:** [direct_then_ranked](#select-knowledge-for-a-slotdirect_then_ranked) (Direct Then Ranked Knowledge)

**Authoritative metric id:** [metric-select-knowledge](#metric-for-select-knowledge-for-a-slot)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Tags:** text` to fill one): Tags, Application question, Specializes, Adopts.

### rate-a-prompt-solution

<!-- esoi-base: name=67905538 approach=4558fe34 purpose=249a20dc description=1679c634 out_of_scope=7d801788 measures_of_success=2f159124 milestones=2217c4cf knowledge=79341ab9 parameters=7dff109c inputs=30c24439 outputs=8a8a0a10 effects=903ea500 usage_notes=e30df525 application_question=437c45e0 problem_ids=5870ed1c ideal_ids=1d0a6cfe metric_ids=9c6cd5df implementations=4bf31517 interface_name=94458ecd selected=4bf31517 authoritative_metric_id=9c6cd5df milestones_sentence=e638fb21 -->

> Chosen now: [Checks Then Tier One](#rate-a-prompt-solutionchecks_then_tier_one) (it is the one selected and it leads the metric, 20 of 20 cases).

**Name:** Rate a prompt solution

**Approach:** Run deterministic checks on the prompt as formed first (registered, every slot explained, question first, spec coverage, schema, certainty levels, no em dash, token budget, replies that fill every slot), and only when they all pass give the agent ESOI's first-tier questions for the prompt solution and record its levels and reasons through ESOI.

**Purpose:** Help an agent give the Tier 1 rating of one prompt, cheap checks before judgement.

**Description:** A standard measuring solution for prompts. Its checks cost no model call and gate the judged step, so judgement is never spent on a prompt that is not formed as promised; the judged step is ESOI's own first-tier rating (the default questions on the purpose, problems and ideals, answered on the metric's scale with a reason each), recorded only through ESOI so no number is typed.

**Out of scope:** Rating anything that is not a prompt solution, running a prompt against a model for a higher tier, and choosing which prompt solution is selected (the metric of each does that).

**Measures of success:** A prompt solution that fails a check cannot be recorded as rated, one that passes gets ESOI's questions with each level's meaning, and two raters given the same brief use the same questions.

**Milestones:**
- checks-gate-the-rating [metric=metric-rate-a-prompt-solution@tier-2]
  - **Sentence:** Every deterministic check runs without a model call, a failing check blocks recording, and a passing prompt gets ESOI's Tier 1 brief (metric-rate-a-prompt-solution).

**Knowledge:**
- ESOI's Tier 1 asks how likely the implementation is to achieve the purpose and to solve each problem and bring about each ideal, answered on a defined scale with a reason, and it is rated from the owner's perspective. *(theory; the ESOI skill, principle 10)* <!-- k-rate-a-prompt-1 -->

**Parameters:** token_budget (the most tokens a formed prompt may take; 1800 when none is given)

**Inputs:**
- solution_id (the prompt solution to rate)
- cases (optionally, recorded model replies with whether each should fill every slot)
- answers (optionally, a level and a reason for each Tier 1 question, from the rating agent)

**Outputs:**
- checks (each deterministic check with its result and the share passed)
- brief (the questions, the meaning of each level and the prompt, for the rating agent)
- rating (the Tier 1 rating recorded through ESOI)

**Effects:** None.

**Usage notes:** `rate` runs the checks, `brief` needs the ESOI configuration of the records, `record` refuses while a check fails.

**Application question:** How long may a prompt be?

**Problem ids:**
- [hprob-prompt-quality-unrated](../SPECS.md#hprob-prompt-quality-unrated) (Prompt quality is unrated)

**Ideal ids:**
- [hideal-prompt-quality-known-before-use](../SPECS.md#hideal-prompt-quality-known-before-use) (Prompt quality known before use)

**Metric ids:**
- [metric-rate-a-prompt-solution](#metric-for-rate-a-prompt-solution)

**Implementations:**
- [checks_then_tier_one](#rate-a-prompt-solutionchecks_then_tier_one) (Checks Then Tier One)

**Interface name:** PromptRating

**Selected:** [checks_then_tier_one](#rate-a-prompt-solutionchecks_then_tier_one) (Checks Then Tier One)

**Authoritative metric id:** [metric-rate-a-prompt-solution](#metric-for-rate-a-prompt-solution)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Tags:** text` to fill one): Tags, Specializes, Adopts.

### write-a-prompt-solution-spec

<!-- esoi-base: name=2222b1e5 approach=123e353a purpose=dbb24013 description=352215c9 out_of_scope=62ff5f6a measures_of_success=9382c3a0 milestones=470b30a7 knowledge=1468ea51 parameters=903ea500 inputs=84418899 outputs=d8fa9559 effects=903ea500 usage_notes=0202d0b2 problem_ids=f1d33b65 ideal_ids=d5456260 metric_ids=c85d185c implementations=1f4b9c8f interface_name=87ac13f7 selected=1f4b9c8f authoritative_metric_id=c85d185c milestones_sentence=a0ea478f -->

> Chosen now: [Formed Prompt](#write-a-prompt-solution-specformed_prompt) (it is the one selected and it leads the metric, 4 of 4 cases).

**Name:** Write a prompt solution spec

**Approach:** Treat the new spec structure as the inputs of a prompt solution: the model fills its name, purpose, approach, application question and each parameter, input and output with an explanatory phrase, through the core path, and the row comes back ready for the records with the mark that says the core forms its prompt.

**Purpose:** Create or revise a prompt solution's spec from a request in words, by the same path as every prompt.

**Description:** A prompt solution that uses the core. Its inputs are the parts of a new spec structure, so creating a spec and updating one from feedback are the same call: given values stay, and the model fills only what is missing or named by the feedback.

**Out of scope:** Choosing whether a new prompt solution is needed (Extend before adding a solution does that) and writing problems, ideals and metrics.

**Measures of success:** A drafted row names the core, has an explanatory phrase for each slot and carries a certainty per field.

**Milestones:**
- spec-drafted-through-the-core [metric=metric-write-a-prompt-solution-spec@tier-2]
  - **Sentence:** A spec row drafted from a request uses the core and its prompt passes every deterministic check (metric-write-a-prompt-solution-spec).

**Knowledge:**
- application_question, slots, solution_knowledge *(override; chosen by the author of this solution, 2026-12-21: the shortest prompt that keeps the measured score)* [context: parameter:fields] <!-- k-fields-spec-writer -->

**Parameters:** None.

**Inputs:**
- request (what the new prompt should do, in words)
- feedback (what to change in an existing spec, empty for a new one)
- spec_name (the new spec's name, a verb phrase)
- spec_purpose (the new spec's purpose, one sentence)
- spec_approach (how the new spec's solution does its job)
- spec_application_question (the one question that asks for the new spec's parameters and inputs)
- spec_parameters (the new spec's parameters, each a name and an explanatory phrase)
- spec_inputs (the new spec's inputs, each a name and an explanatory phrase)
- spec_outputs (the new spec's outputs, each a name and an explanatory phrase)

**Outputs:**
- row (the spec row for the records)
- uses (the core, for the implementation's dependencies)
- mark (the knowledge row that says the core forms its prompt, naming the slots handed to it)
- certainty (how sure the model is of each field)

**Effects:** None.

**Usage notes:** `hubofhubs.api.SpecWriting.draft(request, ask, existing, feedback)` returns the row; the knowledge of ESOI's specification-writing solution (by its id) reaches each field, and `esoi specs check` closes the loop on the result.

**Problem ids:**
- [hprob-prompts-written-by-hand](../SPECS.md#hprob-prompts-written-by-hand) (Prompts written by hand at each call site)

**Ideal ids:**
- [hideal-every-prompt-is-a-solution](../SPECS.md#hideal-every-prompt-is-a-solution) (Every prompt is a solution)

**Metric ids:**
- [metric-write-a-prompt-solution-spec](#metric-for-write-a-prompt-solution-spec)

**Implementations:**
- [formed_prompt](#write-a-prompt-solution-specformed_prompt) (Formed Prompt)

**Interface name:** SpecWriting

**Selected:** [formed_prompt](#write-a-prompt-solution-specformed_prompt) (Formed Prompt)

**Authoritative metric id:** [metric-write-a-prompt-solution-spec](#metric-for-write-a-prompt-solution-spec)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Tags:** text` to fill one): Tags, Application question, Specializes, Adopts.

### specification-writing

<!-- esoi-base: adopts=1ab1eb14 -->

> No implementation is selected yet.

**Name:**

**Approach:**

**Purpose:**

**Description:**

**Measures of success:**

**Milestones:**

**Adopts:** @esoi/specification-writing

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Out of scope:** text` to fill one): Out of scope, Knowledge, Tags, Parameters, Inputs, Outputs, Effects, Usage notes, Application question, Problem ids, Ideal ids, Metric ids, Implementations, Interface name, Selected, Authoritative metric id, Specializes.

### get-the-data-for-named-slots

<!-- esoi-base: name=ce932959 approach=957e74c5 purpose=499182bc description=58f75e7a out_of_scope=cabfa6b7 measures_of_success=0aed0508 milestones=581529f0 parameters=4bcb6183 inputs=7ecbd989 outputs=f85bb54d effects=903ea500 usage_notes=374a53c6 problem_ids=1719d3e2 ideal_ids=ceac2c01 metric_ids=3a66e2bd implementations=1af12b93 interface_name=b2ab2e6d selected=1af12b93 authoritative_metric_id=3a66e2bd milestones_sentence=28129a8b -->

> Chosen now: [Threaded Suppliers](#get-the-data-for-named-slotsthreaded_suppliers) (it is the one selected and the metric determines it best, 6 of 6 cases).

**Name:** Get the data for named slots

**Approach:** Resolve each named slot of a prompt solution through the spec's own declarations: the slot is given by the caller, or supplied by a used solution whose Outputs cell names it; run each supplier once for all its slots, independent suppliers in parallel, and carry each datum with its name, value, certainty and provenance.

**Purpose:** Make every datum of a prompt a named slot with a known source.

**Description:** The way a prompt's data is gathered. A supplier is any solution the prompt solution uses that declares the slot as an output, so a source is added by specifying it and not by editing prompt code. A list of items from a supplier is a large source and is ranked and cut by Select knowledge for a slot, never put in whole.

**Out of scope:** Choosing which knowledge bears on a slot (Select knowledge for a slot, which this uses for large sources) and forming the prompt (Form a prompt from its solution).

**Measures of success:** A slot with a supplier is supplied once and never asked of the model, two independent suppliers overlap in time, a failing supplier leaves its slots unsupplied and says so, and a list of more than the threshold is ranked and cut.

**Milestones:**
- slots-resolved-by-name [metric=metric-get-the-data@tier-2]
  - **Sentence:** A slot is given or supplied by the used solution that declares it, once, and carries its provenance (metric-get-the-data).

**Parameters:**
- max_workers (the most suppliers run at once; 4 when none is given)
- threshold (the number of items at or below which a large source goes in whole; 3 when none is given)

**Inputs:**
- solution_id (the prompt solution whose slots are resolved)
- slots (the names of the slots to resolve)
- given (the values the caller already has)
- request (optionally, the words a large source is ranked for)

**Outputs:**
- data (each resolved slot as a named value with its certainty and provenance)
- selections (each large source that was ranked and cut)
- problems (what a supplier did not return)

**Effects:** None.

**Usage notes:** Pass the suppliers as `{solution id: callable(slot names, given values) -> {slot: value}}`.

**Problem ids:**
- [hprob-prompt-data-unnamed](../SPECS.md#hprob-prompt-data-unnamed) (Prompt data is an unnamed blob)

**Ideal ids:**
- [hideal-every-datum-has-a-name-and-source](../SPECS.md#hideal-every-datum-has-a-name-and-source) (Every datum has a name and a source)

**Metric ids:**
- [metric-get-the-data](#metric-for-get-the-data-for-named-slots)

**Implementations:**
- [threaded_suppliers](#get-the-data-for-named-slotsthreaded_suppliers) (Threaded Suppliers)

**Interface name:** SlotSupplying

**Selected:** [threaded_suppliers](#get-the-data-for-named-slotsthreaded_suppliers) (Threaded Suppliers)

**Authoritative metric id:** [metric-get-the-data](#metric-for-get-the-data-for-named-slots)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Knowledge:** text` to fill one): Knowledge, Tags, Application question, Specializes, Adopts.

### migrate-a-prompt-to-a-solution

<!-- esoi-base: name=4f9db076 approach=09aad062 purpose=bb205009 description=fea98e97 out_of_scope=4e7ba5ec measures_of_success=70fd6246 milestones=6a104e16 knowledge=72051789 parameters=903ea500 inputs=35e9edfc outputs=09feaada effects=903ea500 usage_notes=223ee6d7 problem_ids=5395782c ideal_ids=f25d56d7 metric_ids=b91c3e1e implementations=4b8019b8 interface_name=bdd76be1 selected=4b8019b8 authoritative_metric_id=b91c3e1e milestones_sentence=ac285067 -->

> Chosen now: [Accounted Gate](#migrate-a-prompt-to-a-solutionaccounted_gate) (it is the one selected and the metric determines it best, 11 of 11 cases).

**Name:** Migrate a prompt to a solution

**Approach:** Capture the old prompt's score and tokens on real cases, account for every instruction of the old text in exactly one home (a spec field, a knowledge item, the standard reply, or a written drop), render the new prompt from the spec through the one path, run the same cases and migrate only when the new score is at least the old one, then guard the prompt when its spec or knowledge changes.

**Purpose:** Move a hand-written prompt into a prompt solution without losing any instruction or quality.

**Description:** A prompt solution that uses the core. A model proposes the home of each numbered instruction of the old prompt as the one slot it fills, and code verifies the proposal: every unit has one real home or a written drop, and the new prompt scores at least the old on the same cases. The old prompt stays in place until then, and the accounting is kept as data so a later change to a field or item reruns the checks.

**Out of scope:** Choosing which prompts to migrate first (the prompt inventory does that) and writing the new spec (Write a prompt solution spec does that).

**Measures of success:** No instruction of an old prompt is without a home, the new prompt's mean score on the same cases is at least the old one's, and a changed spec or knowledge item behind a migrated prompt is checked again.

**Milestones:**
- no-instruction-lost [metric=metric-migrate-a-prompt@tier-2]
  - **Sentence:** An accounting that leaves a unit without a home, gives it two, or names a home the spec does not hold is refused, and a stored migration is checked again when its spec changes (metric-migrate-a-prompt).

**Knowledge:**
- A hand-written prompt carries rules nobody listed, so a migration is accepted only when each sentence of the old text is accounted for, whatever the new score. *(lesson; mistake:hprob-migration-loses-instructions)* <!-- k-migrate-1 -->
- application_question, slots *(override; chosen by the author of this solution, 2026-12-21: the shortest prompt that keeps the measured score)* [context: parameter:fields] <!-- k-fields-migrate -->

**Parameters:** None.

**Inputs:**
- old_prompt_units (the old prompt cut into numbered units, as data)
- new_spec_places (the places in the new spec, the knowledge items and the rules of the standard reply that a unit may be given to)
- homes (for each numbered unit exactly one home, as a list of objects with unit, home, target and reason: home is spec_field, knowledge, response_format or drop, a drop with its reason)

**Outputs:**
- accounting (each unit with its one verified home)
- comparison (the old and new mean scores on the same cases, the difference and both token sizes)
- guard (whether the spec or knowledge changed since and whether the checks pass)

**Effects:** None.

**Usage notes:** Per prompt, the stored accounting is `migrations/<solution id>.json`. Hard rules and standards go to knowledge items, per-call instructions to spec fields, format rules to the standard reply.

**Problem ids:**
- [hprob-migration-loses-instructions](../SPECS.md#hprob-migration-loses-instructions) (Migration loses instructions)

**Ideal ids:**
- [hideal-migration-loses-nothing](../SPECS.md#hideal-migration-loses-nothing) (Migration loses nothing)

**Metric ids:**
- [metric-migrate-a-prompt](#metric-for-migrate-a-prompt-to-a-solution)

**Implementations:**
- [accounted_gate](#migrate-a-prompt-to-a-solutionaccounted_gate) (Accounted Gate)

**Interface name:** PromptMigration

**Selected:** [accounted_gate](#migrate-a-prompt-to-a-solutionaccounted_gate) (Accounted Gate)

**Authoritative metric id:** [metric-migrate-a-prompt](#metric-for-migrate-a-prompt-to-a-solution)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Tags:** text` to fill one): Tags, Application question, Specializes, Adopts.

### brief-a-worker-session

<!-- esoi-base: name=7efd3ced approach=30bf0a97 purpose=7a90959f description=f90e7d38 out_of_scope=96ecdd27 measures_of_success=5d643dbe milestones=6c6da146 knowledge=9ca8c833 parameters=4e1872c1 inputs=8113c41f outputs=d416ea68 effects=903ea500 usage_notes=354ba05d application_question=8e869147 problem_ids=f1d33b65 ideal_ids=d5456260 metric_ids=69b81358 implementations=1189a30a interface_name=6ba5f8c8 selected=1189a30a authoritative_metric_id=69b81358 milestones_sentence=ba147e4e -->

> Chosen now: [Recorded Lines](#brief-a-worker-sessionrecorded_lines) (it is the one selected and it leads the metric, 34 of 34 cases).

**Name:** Brief a worker session

**Approach:** Put into the brief, in the order the records give them, the recorded lines of the part asked for (the rules of work, a message to continue, finish or wrap up, a standards text, a note on agents) that fit the options given, with the named values filled in. A brief asks no question and reads no reply, so it does not use the core; as with a prompt, the wording is a record, never code.

**Purpose:** Hand a worker session the standing words it needs to start, continue, finish or wrap up its work, formed from records so each rule is written once and a change to a rule is a change to a record.

**Description:** Not a prompt solution: it forms no prompt and does not call the core. Each line of a brief is an override row of its knowledge (context part:<name>, optionally if:<option>, unless:<option>, gap); the render joins the lines of a part. The worker sessions, the standing work standards and the focus notes rule of the hub, and a consumer's own standing briefs, are parts of this one solution.

**Out of scope:** Choosing which worker runs or when (Delegate work to agent sessions and Proactivity do that) and judging a worker's result (the judge solutions do that).

**Measures of success:** Every brief is the text of its recorded lines for the options and values given, with no value left unfilled.

**Milestones:**
- briefs-rendered-from-records [metric=metric-brief-a-worker-session@tier-2]
  - **Sentence:** Each brief is formed from its recorded lines and equals the text of the hand-written constant it replaced on the written cases (metric-brief-a-worker-session).

**Knowledge:** knowledge.csv: k-brief-*

**Parameters:**
- part (which brief is formed: frame_rules, finish_message, wrap_up_message, standing_work_standard and the other parts the records hold)
- options (the variants that apply, such as hub, stable, adaptive, plan or left; a line recorded for an option is used only when it is given)

**Inputs:**
- agent (the name of the review agent, as the agent tool lists it)
- calls (how many agent calls the run may make, as a number)
- children (the child solutions of the agent's solution, each by name and id, joined with semicolons)
- delegate (the line that offers the delegate action, or nothing when the session may not delegate)
- left (how many model calls remain, as a number)
- name (the display name of the agent or of the solution it serves)
- notes (the person's saved notes the run was given, as data)
- original (the person's first message of the run, word for word, as data)
- out_of_scope (what the agent's solution leaves to others)
- purpose (what the agent's solution is for)
- report_chars (the most characters of output an agent's report may hold, as a number)
- solution_id (the id of the solution an agent serves)
- tools (the lines that offer the tools the session has beyond the standard actions)
- wait (the rule that every agent call runs in the foreground, a brief part itself)
- working_dir (the folder a headless session works in)
- a (the first of two candidate designs, as data)
- area (the name of one rated part of a design)
- b (the second of two candidate designs, as data)
- background (the background of what the person is working toward)
- before (the earlier conversation, only to understand the message)
- brief (what the structure fit measure was told, as it states it)
- call (the call a step makes)
- candidate (the candidate design that is rated, as data)
- classes (the risk classes to choose from, one a line with its meaning)
- context (what is already known about the person or the situation)
- conversation (the conversation so far, or nothing)
- digest (the digest of the step about to be taken)
- drafted (the drafted sentences, each with the lines closest to it)
- facts (what is recorded about the system, numbered)
- first (what is recommended to do next)
- form (the form the caller asks of an answer)
- given (the numbered blocks of words the person gave)
- groups (the groups an option may belong to)
- held (what is already held, as data)
- idea (what the person chose to do)
- ideals (the ideals the design is for, numbered)
- items (the items of the records, numbered)
- lens (the one way a new idea has to work)
- levels (the levels of each rated part)
- limit (the limit the person set)
- line (the letter of the line the person was handed)
- lines (the lines in question, numbered or as data)
- listed (the things listed, one a line)
- material (the only material a text may rest on)
- message (the person's message)
- most (the most choices to make, as a number)
- needed (the arguments a step needs, each with what it is)
- new_rule (the added rule of a run that proposes no missing problem, or nothing)
- one (the first of two options compared)
- open (what is still open, as data)
- operation (the name of the operation)
- other (another option than the recommended one)
- preferences (the preferences the person stated)
- problem (what was wrong with the last reply)
- problems (the problems already named, numbered)
- question (the question a decision or an application asks)
- repeat_note (the notes added to filling a step, or nothing)
- request (the person's request)
- results (what earlier steps found)
- rules (rules added to the instructions, or nothing)
- said (what the person said before, one saying a line)
- scope (what the assistant can do)
- screen (the screen the person replies to)
- sections (the sections of the guide, numbered)
- settled (the settled rules or answers)
- shape (the shape of the rated parts of the reply)
- shown (the two sayings the person was shown, as data)
- solutions (the solutions that are here, as data)
- text (the option or item that is asked about)
- today (the date of today)
- two (the second of two options compared)
- value (the text to be changed)
- vision (the vision of what the person works toward)
- wanted (the values to find, one a line)
- weakness (the known weakness of a candidate design)
- weekday (the day of the week of today)
- what (what an earlier filling changed)
- when (what the operation is for)
- why (why a change was refused)
- around (what stands around the person now, as data)
- taken (what was offered before and what they did with it, one a line, as data)
- now (the day and hour of today)
- language (the language to write in)
- words (the person's words, as data)
- specified (what is specified for this work now, one specification a line with its id, as data)
- happened (what was said and done, as data)
- refused (what was not written of the last reading, each with why)
- running (the requests still being worked on, numbered, as data)

**Outputs:** brief (the text of the part and the ids of the recorded lines it holds)

**Effects:** None.

**Usage notes:** `render_brief(None, "brief-a-worker-session", part, values, options)` forms the brief and `brief_text(part, values, options)` returns its text. A missing, undeclared or unused value, an unknown part or an unknown option fails loudly. A consumer adds its own lines with a folder of its own records.

**Application question:** What part of a worker's brief do you need, and for what situation?

**Problem ids:**
- [hprob-prompts-written-by-hand](../SPECS.md#hprob-prompts-written-by-hand) (Prompts written by hand at each call site)

**Ideal ids:**
- [hideal-every-prompt-is-a-solution](../SPECS.md#hideal-every-prompt-is-a-solution) (Every prompt is a solution)

**Metric ids:**
- [metric-brief-a-worker-session](#metric-for-brief-a-worker-session)

**Implementations:**
- [recorded_lines](#brief-a-worker-sessionrecorded_lines) (Recorded Lines)

**Interface name:** WorkerBriefing

**Selected:** [recorded_lines](#brief-a-worker-sessionrecorded_lines) (Recorded Lines)

**Authoritative metric id:** [metric-brief-a-worker-session](#metric-for-brief-a-worker-session)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Tags:** text` to fill one): Tags, Specializes, Adopts.

### form-a-compact-prompt-from-its-solution

<!-- esoi-base: name=58ae3a8c approach=4f050f12 purpose=e009c0ae description=0a62efd0 out_of_scope=08b43b36 measures_of_success=4685b0b0 milestones=b830042d parameters=903ea500 inputs=a874d992 outputs=c133251e effects=903ea500 usage_notes=09d5a0b7 problem_ids=f1d33b65 ideal_ids=d5456260 metric_ids=50372b59 implementations=a0c0e89e interface_name=d66e5883 selected=a0c0e89e authoritative_metric_id=50372b59 milestones_sentence=f4b476ca specializes=2b58f6fd -->

> Chosen now: [Compact Fields](#form-a-compact-prompt-from-its-solutioncompact_fields) (it is the one selected).

> Inherited, and not written here: application question, knowledge from form-a-prompt-from-its-solution.

**Name:** Form a compact prompt from its solution

**Approach:** Form the prompt as the core does with fewer fields: the application question and the slots with their phrases, without the one-liners of the connected problems and ideals and without the measures of success. A solution takes it only through its parameter:form row, written by form_choice.choose_form from its own paired measurement.

**Purpose:** Spend fewer tokens on a high-volume call where critical thinking is not the point and the context of why the solution exists does not change the answer.

**Description:** A specialization of Form a prompt from its solution. The standard form stays the default and stays in use for calls that judge, plan, review or decide, where the context is the point.

**Out of scope:** Deciding which form a solution takes (its measurement and form_choice do) and the slots and knowledge themselves (the core).

**Measures of success:** A call that asks for the compact form gets the question, the slots and their knowledge, and scores no worse than chance explains against the standard form on the same cases.

**Milestones:**
- compact-form-chosen-by-measurement [metric=metric-compact-prompt@tier-2]
  - **Sentence:** A solution takes the compact form only where its paired measurement shows quality held with fewer tokens (metric-compact-prompt).

**Parameters:** None.

**Inputs:**
- solution_id (the prompt solution whose prompt is formed)
- values (the data the caller gives, by slot name)

**Outputs:** prompt (the compact prompt and its read reply)

**Effects:** None.

**Usage notes:** `render(..., form="compact")`, or the solution's own parameter:form row (claim compact); `CompactRender` is the arm.

**Problem ids:**
- [hprob-prompts-written-by-hand](../SPECS.md#hprob-prompts-written-by-hand) (Prompts written by hand at each call site)

**Ideal ids:**
- [hideal-every-prompt-is-a-solution](../SPECS.md#hideal-every-prompt-is-a-solution) (Every prompt is a solution)

**Metric ids:**
- [metric-compact-prompt](#metric-for-form-a-compact-prompt-from-its-solution) (Compact prompts hold quality per token)

**Implementations:**
- [compact_fields](#form-a-compact-prompt-from-its-solutioncompact_fields) (Compact Fields)

**Interface name:** CompactPromptForming

**Selected:** [compact_fields](#form-a-compact-prompt-from-its-solutioncompact_fields) (Compact Fields)

**Authoritative metric id:** [metric-compact-prompt](#metric-for-form-a-compact-prompt-from-its-solution) (Compact prompts hold quality per token)

**Specializes:** form-a-prompt-from-its-solution

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Knowledge:** text` to fill one): Knowledge, Tags, Application question, Adopts.

## Implementations

### form-a-prompt-from-its-solution:records_render

<!-- esoi-base: name=b7007f01 description=813e5cf4 advantages=96da91df disadvantages=0a734511 artifacts=5f520ace solution_id=2b58f6fd uses_solution_ids=911deb98 -->

**Name:** Records Render

**Description:** Forms the prompt from the solution's row and the knowledge rows beside it, one section per chosen field, with the standard reply schema generated from the slots asked and ESOI's certainty scale for each value.

**Advantages:** No prompt text is written by hand, and a change to the formation reaches every prompt solution.

**Disadvantages:** A prompt that needs a shape the sections cannot express needs a new field or option first.

**Artifacts:**
- [hubofhubs/world/model_plumbing/solution_prompts/render.py](render.py)

**Solution id:** [form-a-prompt-from-its-solution](#form-a-prompt-from-its-solution) (Form a prompt from its solution)

**Uses solution ids:**
- [select-knowledge-for-a-slot](#select-knowledge-for-a-slot) (Select knowledge for a slot)
- [get-the-data-for-named-slots](#get-the-data-for-named-slots) (Get the data for named slots)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

### select-knowledge-for-a-slot:direct_then_ranked

<!-- esoi-base: name=8d2d10c1 description=e67d3b2b advantages=d0bdc888 disadvantages=78dd65fe artifacts=623fe904 solution_id=78e73c7f uses_solution_ids=ac7de168 -->

**Name:** Direct Then Ranked Knowledge

**Description:** Includes a place's items as they are when there are a threshold number or fewer, and otherwise ranks them with the selected Context Retriever, the person's own items first and the offers of Neural Pathways and Muscle Memory next, cut to a limit.

**Advantages:** The few-item case runs no retrieval; the large case is bounded.

**Disadvantages:** Ranking above the threshold depends on the retriever's reading of short claims.

**Artifacts:**
- [hubofhubs/world/model_plumbing/solution_prompts/knowledge.py](knowledge.py)

**Solution id:** [select-knowledge-for-a-slot](#select-knowledge-for-a-slot) (Select knowledge for a slot)

**Uses solution ids:**
- [retrieve-context-within-a-token-budget](../../../intelligence/subconscious/context_retriever/SPECS.md#retrieve-context-within-a-token-budget) (Retrieve context within a token budget)
- [offer-steps-that-similar-requests-needed](../../../intelligence/subconscious/neural_pathways/SPECS.md#offer-steps-that-similar-requests-needed) (Offer steps that similar requests needed)
- [answer-requests-with-practiced-operations](../../../body/muscle_memory/SPECS.md#answer-requests-with-practiced-operations) (Answer requests with practiced operations)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

### rate-a-prompt-solution:checks_then_tier_one

<!-- esoi-base: name=d73088cd description=00d154e8 advantages=a91631ef disadvantages=a5bc74fd artifacts=2cc73f99 solution_id=53c95f97 uses_solution_ids=2b58f6fd -->

**Name:** Checks Then Tier One

**Description:** Runs the deterministic checks on the formed prompt, blocks the rating while one fails, and then hands the agent ESOI's first-tier questions and records its answers through ESOI.

**Advantages:** Judgement is spent only on prompts that are formed as promised.

**Disadvantages:** The levels are only as good as the rating agent's reading; a higher tier is needed to see a real model's replies.

**Artifacts:**
- [hubofhubs/world/model_plumbing/solution_prompts/rating.py](rating.py)

**Solution id:** [rate-a-prompt-solution](#rate-a-prompt-solution) (Rate a prompt solution)

**Uses solution ids:**
- [form-a-prompt-from-its-solution](#form-a-prompt-from-its-solution) (Form a prompt from its solution)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

### write-a-prompt-solution-spec:formed_prompt

<!-- esoi-base: name=47590202 description=ae7fb4e5 advantages=cb7e3b98 disadvantages=246cefb2 artifacts=e1a74075 solution_id=b5a7ee7d uses_solution_ids=a4d36c6c -->

**Name:** Formed Prompt

**Description:** The prompt of this solution is formed from its own row by the core, with the new spec's parts as its inputs.

**Advantages:** Creating and revising a spec are one call.

**Disadvantages:** A drafted spec still needs the problems, ideals and metric written for it.

**Artifacts:**
- [hubofhubs/world/model_plumbing/solution_prompts/spec_writer.py](spec_writer.py)

**Solution id:** [write-a-prompt-solution-spec](#write-a-prompt-solution-spec) (Write a prompt solution spec)

**Uses solution ids:**
- [form-a-prompt-from-its-solution](#form-a-prompt-from-its-solution) (Form a prompt from its solution)
- [specification-writing](#specification-writing)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

### get-the-data-for-named-slots:threaded_suppliers

<!-- esoi-base: name=67ccd1b4 description=647ca3a4 advantages=712816c4 disadvantages=b4408c2c artifacts=05d8d79e solution_id=cb10b744 uses_solution_ids=78e73c7f -->

**Name:** Threaded Suppliers

**Description:** Reads each used solution's Outputs cell for the slot names, runs each supplier once on a thread pool and merges the results by name with their provenance.

**Advantages:** A new data source is a specified solution, not a change to prompt code.

**Disadvantages:** Suppliers that share a resource are not serialized here.

**Artifacts:**
- [hubofhubs/world/model_plumbing/solution_prompts/supply.py](supply.py)

**Solution id:** [get-the-data-for-named-slots](#get-the-data-for-named-slots) (Get the data for named slots)

**Uses solution ids:**
- [select-knowledge-for-a-slot](#select-knowledge-for-a-slot) (Select knowledge for a slot)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

### migrate-a-prompt-to-a-solution:accounted_gate

<!-- esoi-base: name=2ade01c8 description=17df9f08 advantages=9218122a disadvantages=a9e1716a artifacts=348e574b solution_id=2d24511f uses_solution_ids=f9c08446 -->

**Name:** Accounted Gate

**Description:** Cuts the old text into numbered units, verifies a proposed home for each against the spec, the knowledge rows and the rules of the standard reply, compares old and new scores on the same cases in pairs, and keeps the accounting with a digest of the spec and its knowledge.

**Advantages:** Nothing is lost silently and the new prompt must score at least the old one before it replaces it.

**Disadvantages:** The score is only as good as the cases and the scorer given.

**Artifacts:**
- [hubofhubs/world/model_plumbing/solution_prompts/migrate.py](migrate.py)

**Solution id:** [migrate-a-prompt-to-a-solution](#migrate-a-prompt-to-a-solution) (Migrate a prompt to a solution)

**Uses solution ids:**
- [form-a-prompt-from-its-solution](#form-a-prompt-from-its-solution) (Form a prompt from its solution)
- [rate-a-prompt-solution](#rate-a-prompt-solution) (Rate a prompt solution)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

### brief-a-worker-session:recorded_lines

<!-- esoi-base: name=d65edd00 description=d16e9a09 advantages=d1ee5f9a disadvantages=d4e34311 artifacts=83612186 solution_id=46a8323e -->

**Name:** Recorded Lines

**Description:** Forms a brief from the recorded lines of one part (override rows of the solution's knowledge, context part:<name>), those that fit the options given, joined in id order with the named values put in.

**Advantages:** No wording of a brief is written in code: a rule is one record, shared by every option that uses it, and a missing or unused value fails loudly.

**Disadvantages:** A brief is as good as its lines: a line recorded wrongly reaches every worker that uses its part, so a changed line is checked by the rendered-text cases.

**Artifacts:**
- [hubofhubs/world/model_plumbing/solution_prompts/brief.py](brief.py)

**Solution id:** [brief-a-worker-session](#brief-a-worker-session) (Brief a worker session)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### form-a-compact-prompt-from-its-solution:compact_fields

<!-- esoi-base: name=f1ac2df7 description=703c5d85 advantages=a6f301d6 disadvantages=f1e28c2c artifacts=8a3da653 solution_id=adbfc8a5 uses_solution_ids=2b58f6fd -->

**Name:** Compact Fields

**Description:** The core's render with the compact field set (question and slots), chosen per solution by its parameter:form row.

**Advantages:** Fewer tokens on every call of a high-volume solution, with the choice made by that solution's own measurement.

**Disadvantages:** The model no longer sees why the solution exists; a solution where that matters keeps the standard form.

**Artifacts:**
- [hubofhubs/world/model_plumbing/solution_prompts/render.py](render.py)
- [hubofhubs/world/model_plumbing/solution_prompts/form_choice.py](form_choice.py)

**Solution id:** [form-a-compact-prompt-from-its-solution](#form-a-compact-prompt-from-its-solution) (Form a compact prompt from its solution)

**Uses solution ids:**
- [form-a-prompt-from-its-solution](#form-a-prompt-from-its-solution) (Form a prompt from its solution)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

## Metrics

### Metric for Form a prompt from its solution

<!-- esoi-base: purpose=ba34b030 limitations=13fd8892 cascading_conditionals=b138bf67 formula=3c10e652 cascading_conditionals_when=ea760f39 solution_ids=2b58f6fd measuring_solution_ids=bddbb7f3 ideal_ids=d5456260 command=52c1910f -->

**Metric id:** metric-form-a-prompt · **Measures:** [form-a-prompt-from-its-solution](#form-a-prompt-from-its-solution)

**Formula:** [(scripted-check, 0.5), (measurement-harness, 0.5)]

> **Measured by:**
>
> - **scripted-check** ([scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check))
> - **measurement-harness** ([measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness))

**Purpose:** Written cases (evaluation/form_a_prompt) over neutral prompt solutions: the prompt starts with the application question, includes every slot with its phrase, asks the parameters or the inputs as chosen, leaves given values out of the reply schema, adds tags and limitations only as chosen, refuses a solution that neither uses nor specializes the core, and reads a reply into values and certainty or says what is missing. One number: the share of cases whose result equals what is expected. Cannot see: whether a real model answers well.

**Limitations:** Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:**
- idea [kind=idea | scale=default | tier=1]
  - **When:** a new alternative is described: rate its specification before it is built
- offline [real=no | gate=all-pass | tier=2]
  - **When:** the arm exists: written cases with no model call
- one [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **When:** the offline cases pass: one real prompt runs on the subscription and the replies are read

**Solution ids:**
- [form-a-prompt-from-its-solution](#form-a-prompt-from-its-solution) (Form a prompt from its solution)

**Measuring solution ids:**
- [scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)

**Ideal ids:**
- [hideal-every-prompt-is-a-solution](../SPECS.md#hideal-every-prompt-is-a-solution) (Every prompt is a solution)

**Command:** esoi run form_a_prompt --impl records_render

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters, Parent metric ids.

### Metric for Select knowledge for a slot

<!-- esoi-base: purpose=787be9c2 limitations=13fd8892 cascading_conditionals=b138bf67 formula=3c10e652 cascading_conditionals_when=ea760f39 solution_ids=78e73c7f measuring_solution_ids=bddbb7f3 ideal_ids=303df38e command=3ec55d6e -->

**Metric id:** metric-select-knowledge · **Measures:** [select-knowledge-for-a-slot](#select-knowledge-for-a-slot)

**Formula:** [(scripted-check, 0.5), (measurement-harness, 0.5)]

> **Measured by:**
>
> - **scripted-check** ([scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check))
> - **measurement-harness** ([measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness))

**Purpose:** Written cases (evaluation/select_knowledge): a place at or below the threshold includes every item and never builds or calls a retriever, a place above it is ranked and cut to the limit, a person's items come first, an offered item is kept, inactive items are left out and items of the solutions specialized are included. One number: the share of cases that pass. Cannot see: how well a real retriever ranks short claims.

**Limitations:** Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:**
- idea [kind=idea | scale=default | tier=1]
  - **When:** a new alternative is described: rate its specification before it is built
- offline [real=no | gate=all-pass | tier=2]
  - **When:** the arm exists: written cases with no model call
- one [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **When:** the offline cases pass: one real prompt runs on the subscription and the replies are read

**Solution ids:**
- [select-knowledge-for-a-slot](#select-knowledge-for-a-slot) (Select knowledge for a slot)

**Measuring solution ids:**
- [scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)

**Ideal ids:**
- [hideal-prompt-knowledge-fits-the-slot](../SPECS.md#hideal-prompt-knowledge-fits-the-slot) (Prompt knowledge fits the slot)

**Command:** esoi run select_knowledge --impl direct_then_ranked

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters, Parent metric ids.

### Metric for Rate a prompt solution

<!-- esoi-base: purpose=2b1e3ba0 limitations=13fd8892 cascading_conditionals=b138bf67 formula=3c10e652 cascading_conditionals_when=ea760f39 solution_ids=53c95f97 measuring_solution_ids=bddbb7f3 ideal_ids=1d0a6cfe command=254fbdcc -->

**Metric id:** metric-rate-a-prompt-solution · **Measures:** [rate-a-prompt-solution](#rate-a-prompt-solution)

**Formula:** [(scripted-check, 0.5), (measurement-harness, 0.5)]

> **Measured by:**
>
> - **scripted-check** ([scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check))
> - **measurement-harness** ([measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness))

**Purpose:** Written cases (evaluation/rate_a_prompt_solution): a well formed prompt solution passes every check, and one with an unexplained slot, no application question, a blown token budget, a reply that leaves a slot unfilled or a chain that does not reach the core fails the named check, so no rating is recorded for it. One number: the share of cases where the checks give the expected result. Cannot see: whether the Tier 1 levels an agent gives are right.

**Limitations:** Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:**
- idea [kind=idea | scale=default | tier=1]
  - **When:** a new alternative is described: rate its specification before it is built
- offline [real=no | gate=all-pass | tier=2]
  - **When:** the arm exists: written cases with no model call
- one [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **When:** the offline cases pass: one real prompt runs on the subscription and the replies are read

**Solution ids:**
- [rate-a-prompt-solution](#rate-a-prompt-solution) (Rate a prompt solution)

**Measuring solution ids:**
- [scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)

**Ideal ids:**
- [hideal-prompt-quality-known-before-use](../SPECS.md#hideal-prompt-quality-known-before-use) (Prompt quality known before use)

**Command:** esoi run rate_a_prompt_solution --impl checks_then_tier_one

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters, Parent metric ids.

### Metric for Write a prompt solution spec

<!-- esoi-base: purpose=f0a8d07b limitations=13fd8892 cascading_conditionals=b138bf67 formula=3c10e652 cascading_conditionals_when=ea760f39 solution_ids=b5a7ee7d measuring_solution_ids=bddbb7f3 ideal_ids=d5456260 command=b5c4d530 parent_metric_ids=60c77db8 -->

**Metric id:** metric-write-a-prompt-solution-spec · **Measures:** [write-a-prompt-solution-spec](#write-a-prompt-solution-spec)

**Formula:** [(scripted-check, 0.5), (measurement-harness, 0.5)]

> **Measured by:**
>
> - **scripted-check** ([scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check))
> - **measurement-harness** ([measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness))

**Purpose:** A prompt solution's spec drafted from a request: it uses the core and its prompt passes the checks of Rate a prompt solution, measured on the same cases as every prompt solution.

**Limitations:** Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:**
- idea [kind=idea | scale=default | tier=1]
  - **When:** a new alternative is described: rate its specification before it is built
- offline [real=no | gate=all-pass | tier=2]
  - **When:** the arm exists: written cases with no model call
- one [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **When:** the offline cases pass: one real prompt runs on the subscription and the replies are read

**Solution ids:**
- [write-a-prompt-solution-spec](#write-a-prompt-solution-spec) (Write a prompt solution spec)

**Measuring solution ids:**
- [scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)

**Ideal ids:**
- [hideal-every-prompt-is-a-solution](../SPECS.md#hideal-every-prompt-is-a-solution) (Every prompt is a solution)

**Command:** esoi run write_a_prompt_solution_spec --impl formed_prompt

**Parent metric ids:**
- [metric-form-a-prompt](#metric-for-form-a-prompt-from-its-solution)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters.

### Metric for Get the data for named slots

<!-- esoi-base: purpose=d576c927 limitations=13fd8892 cascading_conditionals=b138bf67 formula=3c10e652 cascading_conditionals_when=ea760f39 solution_ids=cb10b744 measuring_solution_ids=bddbb7f3 ideal_ids=ceac2c01 command=58fa9f17 parent_metric_ids=60c77db8 -->

**Metric id:** metric-get-the-data · **Measures:** [get-the-data-for-named-slots](#get-the-data-for-named-slots)

**Formula:** [(scripted-check, 0.5), (measurement-harness, 0.5)]

> **Measured by:**
>
> - **scripted-check** ([scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check))
> - **measurement-harness** ([measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness))

**Purpose:** Written cases (evaluation/form_a_prompt, kind supply): a slot a used solution declares is supplied once and marked with its provenance, one supplier serving several slots runs once, independent suppliers overlap in time, a supplier that raises or omits a slot leaves it unsupplied and said, and a list above the threshold is ranked and cut. One number: the share of cases that pass. Cannot see: a supplier's own quality.

**Limitations:** Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:**
- idea [kind=idea | scale=default | tier=1]
  - **When:** a new alternative is described: rate its specification before it is built
- offline [real=no | gate=all-pass | tier=2]
  - **When:** the arm exists: written cases with no model call
- one [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **When:** the offline cases pass: one real prompt runs on the subscription and the replies are read

**Solution ids:**
- [get-the-data-for-named-slots](#get-the-data-for-named-slots) (Get the data for named slots)

**Measuring solution ids:**
- [scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)

**Ideal ids:**
- [hideal-every-datum-has-a-name-and-source](../SPECS.md#hideal-every-datum-has-a-name-and-source) (Every datum has a name and a source)

**Command:** esoi run get_the_data --impl threaded_suppliers

**Parent metric ids:**
- [metric-form-a-prompt](#metric-for-form-a-prompt-from-its-solution)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters.

### Metric for Migrate a prompt to a solution

<!-- esoi-base: purpose=1edb817a limitations=13fd8892 cascading_conditionals=b138bf67 formula=3c10e652 cascading_conditionals_when=fdf88a55 solution_ids=2d24511f measuring_solution_ids=bddbb7f3 ideal_ids=f25d56d7 command=6e284028 parent_metric_ids=60c77db8 -->

**Metric id:** metric-migrate-a-prompt · **Measures:** [migrate-a-prompt-to-a-solution](#migrate-a-prompt-to-a-solution)

**Formula:** [(scripted-check, 0.5), (measurement-harness, 0.5)]

> **Measured by:**
>
> - **scripted-check** ([scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check))
> - **measurement-harness** ([measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness))

**Purpose:** Written cases (evaluation/migrate_a_prompt): an accounting with every unit in one real home is accepted, and one with a unit missing, a unit given two homes, a spec place the spec does not hold, an unknown knowledge id, a rule not in the standard reply or a drop without a reason is refused with the unit named; the paired gate passes only when the new score is at least the old one; a changed digest is reported. One number: the share of cases that pass. Cannot see: whether the cases and scorer given stand for real use.

**Limitations:** Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:**
- idea [kind=idea | scale=default | tier=1]
  - **When:** a new alternative is described: rate its specification before it is built
- offline [real=no | gate=all-pass | tier=2]
  - **When:** the arm exists: written cases with no model call
- one [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **When:** the offline cases pass: one real prompt is migrated on the subscription and the comparison is read

**Solution ids:**
- [migrate-a-prompt-to-a-solution](#migrate-a-prompt-to-a-solution) (Migrate a prompt to a solution)

**Measuring solution ids:**
- [scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)

**Ideal ids:**
- [hideal-migration-loses-nothing](../SPECS.md#hideal-migration-loses-nothing) (Migration loses nothing)

**Command:** esoi run migrate_a_prompt --impl accounted_gate

**Parent metric ids:**
- [metric-form-a-prompt](#metric-for-form-a-prompt-from-its-solution)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters.

### Metric for Brief a worker session

<!-- esoi-base: purpose=ecbc42bb limitations=13fd8892 cascading_conditionals=b138bf67 formula=3c10e652 cascading_conditionals_when=11a16099 solution_ids=46a8323e measuring_solution_ids=bddbb7f3 ideal_ids=d5456260 command=03ec8894 -->

**Metric id:** metric-brief-a-worker-session · **Measures:** [brief-a-worker-session](#brief-a-worker-session)

**Formula:** [(scripted-check, 0.5), (measurement-harness, 0.5)]

> **Measured by:**
>
> - **scripted-check** ([scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check))
> - **measurement-harness** ([measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness))

**Purpose:** Written cases (evaluation/brief_a_worker_session) of every brief the hub hands a worker session: the text formed from the recorded lines equals the text of the hand-written constant it replaced, for each option and value set, and a missing, undeclared or unused value, an unknown part and an unknown option are refused. Cannot see: how a worker behaves on the text.

**Limitations:** Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:**
- idea [kind=idea | scale=default | tier=1]
  - **When:** a new alternative is described: rate its specification before it is built
- offline [real=no | gate=all-pass | tier=2]
  - **When:** the arm exists: written cases with no model call
- one [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **When:** the offline cases pass: one real worker session runs on the subscription and its report is read

**Solution ids:**
- [brief-a-worker-session](#brief-a-worker-session) (Brief a worker session)

**Measuring solution ids:**
- [scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)

**Ideal ids:**
- [hideal-every-prompt-is-a-solution](../SPECS.md#hideal-every-prompt-is-a-solution) (Every prompt is a solution)

**Command:** esoi run brief_a_worker_session --impl recorded_lines

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters, Parent metric ids.

### Metric for Form a compact prompt from its solution

<!-- esoi-base: name=32e184dc purpose=45b64f4e limitations=774b3954 cascading_conditionals=b138bf67 formula=3c10e652 cascading_conditionals_when=ea760f39 solution_ids=adbfc8a5 measuring_solution_ids=bddbb7f3 ideal_ids=d5456260 command=b31fe9e8 parent_metric_ids=60c77db8 -->

**Metric id:** metric-compact-prompt · **Measures:** [form-a-compact-prompt-from-its-solution](#form-a-compact-prompt-from-its-solution)

**Formula:** [(scripted-check, 0.5), (measurement-harness, 0.5)]

> **Measured by:**
>
> - **scripted-check** ([scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check))
> - **measurement-harness** ([measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness))

**Name:** Compact prompts hold quality per token

**Purpose:** Whether the compact form keeps a solution's quality for fewer tokens. Both forms run on the solution's own real cases (evaluation/context_prompts/form_run.py, scores kept in form_measurements.json); a form is called better only when a paired sign-flip test says chance does not explain the difference, and with no difference compact is taken only where few tokens matter for the call and it saves at least a quarter of them. The offline stage is the written cases of the context prompts, which form each solution in its recorded form.

**Limitations:** Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node. Cannot see: solutions not yet measured in both forms.

**Cascading conditionals:**
- idea [kind=idea | scale=default | tier=1]
  - **When:** a new alternative is described: rate its specification before it is built
- offline [real=no | gate=all-pass | tier=2]
  - **When:** the arm exists: written cases with no model call
- one [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **When:** the offline cases pass: one real prompt runs on the subscription and the replies are read

**Solution ids:**
- [form-a-compact-prompt-from-its-solution](#form-a-compact-prompt-from-its-solution) (Form a compact prompt from its solution)

**Measuring solution ids:**
- [scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)

**Ideal ids:**
- [hideal-every-prompt-is-a-solution](../SPECS.md#hideal-every-prompt-is-a-solution) (Every prompt is a solution)

**Command:** python3 evaluation/context_prompts/form_run.py --runs 2; esoi run context_prompts --impl formed_prompt

**Parent metric ids:**
- [metric-form-a-prompt](#metric-for-form-a-prompt-from-its-solution)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Expiration:** text` to fill one): Expiration, Parameters.
