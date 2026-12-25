# To place later

Sections 3 (the waiver) and 4 (the folder is in the `hub-evaluation` component) are done. Sections 1 and 2 are not placed: `esoi check` refuses the
solution of another library in `solution_ids` and `serves_solution_id`, and without it refuses both the metric row and the applied row (S26, S70). Open: which
solution of this hub stands for it (`run-the-parts-as-one-whole` is the nearest). Until then `esoi check` reports S21 for this folder.

## 1. The metric row

For `hubofhubs/metrics.csv`, after the move to template 16. These are the 18 columns of the example's table. The table here also has `name` and `ideal_ids`: keep what the move leaves, and use `Would they use it` as the name.

```csv
metric_id,formula,purpose,cascading_conditionals,expiration,solution_ids,measuring_solution_ids,parameters,command,parent_metric_ids,run_policy_ids,cascading_conditionals_instruction,cascading_conditionals_rating,cascading_conditionals_pass,cascading_conditionals_when,human_written_fields,limitations,switching_tier
metric-would-they-use-it,"[(ask-skeptics-to-try-it, 1)]","How likely it is that people of very different kinds, who doubt it and have looked with their own AI for reasons not to, would use AHOHS for a case of their own and be better off than with their usual way.",idea [kind=idea | scale=default | tier=1] > whole [sample=only:A-* | real=no | gate=all-pass | tier=2] > one-perspective [sample=sample:1 | real=yes | gate=all-pass | tier=3] > thirty-perspectives [sample=sample:30 | real=yes | min-pass-rate=0.9 | tier=4] > hundred-perspectives [sample=only:P-* | real=yes | min-pass-rate=0.9 | tier=5] > people [sample=only:H-* | real=yes | tier=final | by=human],Results expire when what a person meets in the repository changes in a way that could change their decision; a tier's result otherwise stands.,@life-design/assemble-the-measurably-best-in-each-area,ask-skeptics-to-try-it,"{""ask-skeptics-to-try-it"": ""Containing solution: AHOHS. Perspectives: the thirty, then the hundred, kept with the cases. Statements: half for using it and being better off than with the usual way, half shared by the five connected statements. Bar: 0.75, reached by 27 of 30 and by 90 of 100.""}",esoi run would_they_use_it --impl ahohs_as_published; esoi run would_they_use_it --impl their_usual_way,,,"{""idea"": ""Before it is built, the intent owner, or an AI acting as them, reads the specification and answers how likely it would lead someone to use it well, and how likely it would resolve each connected problem and bring about each connected ideal."", ""whole"": ""A check with no cost that the run in hand is whole (the one skeptic, or all thirty, every review complete) and on one version of the repository."", ""one-perspective"": ""A person with a case of their own, and with an AI that can read files and run commands, looks at a copy of the repository, doubts it, tests it in the way that suits them, reports what they found with where and how, and decides whether to use it."", ""thirty-perspectives"": ""Thirty perspectives do the same, each apart from the others: engineers with agents of their own, maintainers of competing tools, people in retrieval, security, law, statistics, support, product and money, founders without engineers, people to whom all of this is new, and the author."", ""hundred-perspectives"": ""A hundred perspectives of thirteen kinds, the thirty among them, on the same version as the thirty."", ""people"": ""Thirty or more real people, chosen as the perspectives were, get the link and a case of their own to use it on for twelve weeks. The value is the share who still use it at the end.""}","{""one-perspective"": ""Half for the purpose: I would use it for my case and be better off than with my usual way. Half shared equally: I can tell what it is and what to do first; what I tried works; I can replace a part or stop without effort or risk; its claims are backed and its limits said; it costs little beside what it gives. Each is a likelihood of 0, 0.25, 0.5, 0.75 or 1. The person's usual way, with the same AI, is rated on the same statements."", ""thirty-perspectives"": ""Half for the purpose: I would use it for my case and be better off than with my usual way. Half shared equally: I can tell what it is and what to do first; what I tried works; I can replace a part or stop without effort or risk; its claims are backed and its limits said; it costs little beside what it gives. Each is a likelihood of 0, 0.25, 0.5, 0.75 or 1. The person's usual way, with the same AI, is rated on the same statements."", ""hundred-perspectives"": ""Half for the purpose: I would use it for my case and be better off than with my usual way. Half shared equally: I can tell what it is and what to do first; what I tried works; I can replace a part or stop without effort or risk; its claims are backed and its limits said; it costs little beside what it gives. Each is a likelihood of 0, 0.25, 0.5, 0.75 or 1. The person's usual way, with the same AI, is rated on the same statements.""}","{""idea"": ""Every answer is Sound or Full."", ""whole"": ""It is whole and on one version."", ""one-perspective"": ""The likelihood is at least 0.75."", ""thirty-perspectives"": ""At least 27 of 30 reach 0.75, in one run on one version."", ""hundred-perspectives"": ""At least 90 of 100 reach 0.75."", ""people"": ""More than half still use it.""}","{""idea"": ""Before an implementation is built."", ""whole"": ""With every run."", ""one-perspective"": ""After what earlier reviewers found and what fits the intent is solved."", ""thirty-perspectives"": ""After a round with about a dozen of the later seventy finds nothing that stops many of them. Between two rounds what they found is checked, and solved where it serves what AHOHS is for."", ""hundred-perspectives"": ""After thirty pass."", ""people"": ""After a hundred pass.""}",,"The reviewers are AI taking a perspective, of one model family, so they share blind spots and are not thirty independent people. They spend minutes and decide what they would do, not what they did. Some perspectives have no use for such a structure at all, and count as not passing. What is found in a round is solved before the next, so later results are of a repository improved with their help: the perspectives not asked before are the fairer test. Where the reviewers cannot reach a model, what needs one is not tried.",
```

## 2. Apply `ask-skeptics-to-try-it`

For a new `hubofhubs/applied_solutions.csv`:

```csv
applied_id,intent_id,kind,origin,version_policy,implementation_id,parameters,sources,application_answer,certainty,by,serves_problem_ids,serves_ideal_ids,serves_solution_id,knowledge_ids
skeptics-try-the-hub,hub-of-hubs,measure,@esoi/ask-skeptics-to-try-it,latest,,"{""containing_solution"": ""AHOHS, the AI Hub of Hubs Structure"", ""perspectives"": ""evaluation/would_they_use_it/cases.json: a hundred, each with a case, a usual way, a doubt and a way of testing; the first thirty are tier 4"", ""statements"": ""Half for the purpose: I would use it for my case and be better off than with my usual way. Half shared equally: I can tell what it is and what to do first; what I tried works; I can replace a part or stop without effort or risk; its claims are backed and its limits said; it costs little beside what it gives. Each is a likelihood of 0, 0.25, 0.5, 0.75 or 1. The person's usual way, with the same AI, is rated on the same statements."", ""bar"": ""0.75 for one perspective; 27 of 30; 90 of 100; set before anyone looked""}",,"People who doubt it, with cases of their own, try AHOHS and say whether they would use it.",,ai draft,,,@life-design/assemble-the-measurably-best-in-each-area,
```

Check with `esoi apply ask-skeptics-to-try-it --to hub-of-hubs` (it shows the parameters the installed version asks for) and `esoi check`. Not tried here:

- `ask-skeptics-to-try-it` comes from the newer ESOI, not from the pinned `v0.19.4`.
- The measured solution is in another library (`@life-design/...`). If `esoi check` refuses it in `solution_ids` or `serves_solution_id`, ask which solution here stands for it (`run-the-parts-as-one-whole` is the nearest) before changing anything.
- If `esoi check` wants the metric to name the applied row, write `skeptics-try-the-hub` in `formula` and `measuring_solution_ids`.

## 3. The waiver that the hub's own test asks for

`tests/test_metric_cost_balance.py` fails as soon as `evaluation/would_they_use_it/score.py` exists, until `esoi/waivers.csv` has this row (or `esoi.toml` a balance):

```csv
B1,would_they_use_it,"The value is what people decide, and a run reads kept reviews: it has no cost or time of an implementation to weigh. Ends when the metric compares implementations that cost differently."
```

## 4. The component `esoi check` asks for

With the folder there and nothing else placed, `esoi check` reports five more problems than before: B1 (section 3), S21 for the folder (the metric row's `command` in section 1 is what names it) and S1 for files that belong to no component (`perspectives.csv`, `review_with_subagents.js`, and `rounds.jsonl` once a round is kept). For S1, add a component to `esoi/components.csv`:

```bash
esoi components set eval-would-they-use-it path "evaluation/would_they_use_it/**" --apply
```

## 5. Running a round

```bash
python evaluation/would_they_use_it/prepare.py DIR --allow-claude-cli --esoi ../evolvable-structure/implementations/python
# then run review_with_subagents.js with {"dir": DIR, "ids": [...], "start": true} and keep its result
python evaluation/would_they_use_it/keep_reviews.py "$(cat DIR/version.txt)" RESULT.json
```

Ask about a dozen of P-031 to P-100 first. P-001 alone is tier 3. P-001 to P-030 in one result file is tier 4.

`esoi run` stops at the first failing case, and tiers 4 and 5 allow some to fail. Add `--keep-going "the bar allows 3 of 30 to fail"` (or 10 of 100) to score them all.
