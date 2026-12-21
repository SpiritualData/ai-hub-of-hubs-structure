# Make a prompt a solution

Every model prompt is the application of a solution. You write a record, and the hub forms the prompt from it, asks the model and reads the reply. Nothing about the
prompt's wording lives in code.

1. **Write the spec.** A prompt solution is a solution row whose `specializes` is `form-a-prompt-from-its-solution`. Its Application Question is the prompt's one question.
   Its Inputs and Parameters list each slot as `name (what it means)`. `write-a-prompt-solution-spec` drafts the row from a request and reaches ESOI's
   `specification-writing` knowledge by its id.
2. **Form and ask.** `run_prompt(records, "<solution id>", {"words": "..."}, ask)` forms the prompt, calls `ask(prompt)` and returns the value and certainty of each slot.
   The model fills the inputs when the structure exists, or the parameters with `fills="parameters"` when a solution is newly integrated.
3. **Choose the fields.** The default is lean: the question and each slot with its phrase. A longer prompt is a recorded choice, an `override` knowledge row with the
   context `parameter:fields` that lists the fields (for example `application_question, slots, certainty_levels`). `FULL_FIELDS` adds purpose, approach, measures of
   success and the one-liners of the problems and ideals. Keep the shortest prompt that holds its score.
4. **Add knowledge.** A lesson is a knowledge row of the solution. Write `slot:<name>` in its `context` to give it to one slot. Up to three items per slot go in directly; more are
   ranked and cut to eight. Only knowledge for a slot being asked reaches a lean prompt.
5. **Supply data by name.** A slot a used solution declares as an output is supplied by that solution (`suppliers=` maps its id to a callable) and never asked of the model.
6. **Migrate an existing prompt.** Run the old prompt on real cases and keep its score and size. Cut the old text with `segment`, give each unit exactly one home (a spec field, a
   knowledge item, a rule of the standard reply, or a written drop) and check it with `verify_accounting`. Compare old and new on the same cases with `compare`: migrate only when
   the new mean is at least the old one. Store the accounting in `migrations/<id>.json`; `guard` checks it again when the spec or its knowledge changes.
7. **Rate it.** `python -m hubofhubs.world.model_plumbing.solution_prompts.rating` runs the deterministic checks on every registered prompt solution. When they pass,
   `tier_one_brief` gives an agent ESOI's first-tier questions and `record_tier_one` records the answers.
8. **Keep call sites honest.** `python -m hubofhubs.world.model_plumbing.solution_prompts.call_sites` lists model calls that skip this path; a new one fails the ratchet test.
9. **A brief hands a worker session its words, and asks no question.** Its rules of work, its continue, finish and wrap-up messages and its standards texts are parts of the one prompt solution `brief-a-worker-session`: each line is an `override` row of its knowledge with the context `part:<name>` (add `;if:<option>`, `;unless:<option>` or `;gap`). `brief_text("<part>", values, options)` forms the text; a missing, undeclared or unused value, an unknown part or an unknown option fails loudly. To move a hand-written brief, record its lines, form it again and check that the text equals the old one (`compare_rendered` in the migrate tool: a brief asks no model, so the gate is rendered-text equality, not a paired score), then delete the constant.
