# Critical Thinking

**Vision statement:** Every request is held to a measure until its goal is met, by judgements reasoned to hold.

Breadcrumb: [Top](../../../esoi/README.md) > [Intelligence](../README.md) > Critical Thinking

This sub-intent is an implementation of the solution `think-critically-about-a-request` of its parent intent [`intelligence`](../README.md).

**Opportunities:** Translating a request into a metric, creating and editing the specs and metrics, judging goal completion, replanning an unmet goal and judging response quality and checking a draft decision with independent views are six ML tasks, each improvable on its own accuracy. Judging a request separately for each solution it concerns is a seventh task, improvable on whether the record that decides a case reaches the right pass. Weighing a judgement before acting on it, and calibrating that weighing against recorded outcomes, is an eighth task, improvable on calibration.

**Description:** Holding a request to a measure by reasoned judgement. Translates the request into a target, weighs each judgement made for it before acting on it, checks the goal, keeps working while it is unmet, judges the response against the resolved quality profile, and reports every step.

**Advantages:** The flow is real code and reports what has no arm.

**Disadvantages:** Only the evidence check has an arm. No step weighs a judgement on the think-critically-about-a-request scale yet, and Approach Choice is adopted but not yet called.

**Artifacts:** [hubofhubs/intelligence/critical_thinking/flow.py](flow.py)

## How the solutions fit together

Critical Thinking is ESOI applied to a request as the work runs: it holds the request to a measure, and it weighs each judgement made for it by how likely it is to hold, on the two parts of ESOI's think-critically-about-a-request scale: the evidence for judgements of its kind (the records Solution Passes reads), read in this request's context (the target Metric Translation sets), and the perspectives considered (the independent checks of Decision Check); the outcomes Goal Completion records later test that weighing, level by level. Approach Choice, adopted from ESOI, forecasts each approach a reply proposes or a task tries before it runs, from its effectiveness, the perspectives considered and the skill of what carries it, so alternatives are compared by a stated likelihood rather than by impression. Metric Translation turns the request into a metric with a target value or improvement and a budget, adjustable while the work runs. ESOI Application records that metric as a spec and applies the principles, creating and editing specs and metrics. Before a problem is worked on, Gather context for problems looks in what a person's sources already hold for the signals that show it, names the problem that leftover signals show, and leaves both for the person to keep; ESOI Application writes what they keep. Judge whether context is sufficient says whether what a person gave or the system holds for an item of an interface is enough to act on, by the consumer's score for that item read at a line fixed from labelled cases; ESOI Application's Elicit takes it as its sufficiency check, so a value that is present but too thin is asked again and one that is enough is not. Specify what work settles stands at both ends of the work: before it, what is already specified and bears on the request is put before whoever does it, and after it, what the person settled or the work found out is written, through ESOI Application, for the sessions to come. Goal Completion says whether the goal's condition was met against its done-standard, and whether iteration the person did not ask for should go on (continue, stop when met, stop when good enough or not worth its cost, or ask the person), within what the person stated and the policy that bounds it. When it was not, the composition's pursue step uses the untried read-only means within a budget before the response is sent, says once that the rest is still being worked on when the work is long, and otherwise reports what was tried and what is missing. Response Quality judges the response against the quality profile resolved for the request. Decision Check tests a draft decision (a pick among options, or a reply) with small independent checks that each see only their own evidence and run in parallel: where they agree the draft stands, where they disagree one call decides from quoted evidence or the check abstains, and only a failing part of a reply is repaired; the mistakes it finds become known-mistake lines that the checks carry only while their metric says they pay. Metric Upkeep keeps a milestone's metrics able to show progress: it decides each metric's state from its fields and reads what it can. When the milestone's own metric moves only through a person, Metric Upkeep first has an intermediate metric the AI can move proposed, then relies on Decision Check to agree that this metric tracks the done test, and on ESOI Application to write it. The composition's progress step runs Metric Upkeep, picks the first rung of the increment ladder that applies, measures it before, does it, has pursue refuse a result that is bookkeeping alone, and measures it after with a check that is not the writer. Solution Passes gives each solution the request concerns its own cheap pass on the prompt its records form, then a narrower pass for each scope above until one finds no effect on how its children combine, and a narrow pass for each solution relying on it. The targets those passes read from each solution's own metric are what the goal is held to, piece by piece, and what the passes and the checks taught is recorded for the next request. Structure in Conversation decides what structure a reply to a person carries: from the move the turn calls for it shows the problem, ideal, solution, alternatives, metric and milestone the records already hold, proposes only what is missing, and makes at most one offer that ESOI Application later applies as ensure-one additions, so a plain turn stays plain and what a reply proposes is built on in the next conversation.

## Diagram

Each arrow points to a solution that uses the outputs of the one it comes from, and its label names those outputs.

```mermaid
flowchart LR
    accTitle: How the solutions of Critical Thinking connect
    accDescr: 6 solutions and 5 arrows. Each arrow runs from a solution to one that uses what it gives. The list below the diagram says the same in words.
    s0["Check a decision with independent views<br/>(check-a-decision-with-independent-views)"]
    s1["Judge a claim against evidence<br/>(judge-a-claim-against-evidence)"]
    s2["Apply changes to ESOI specifications<br/>(apply-changes-to-esoi-specifications)"]
    s3["Keep milestones measurable<br/>(keep-milestones-measurable)"]
    s4["Judge response quality<br/>(judge-response-quality)"]
    s5["Specify what work settles<br/>(specify-what-work-settles)"]
    s0 -->|"outcome, result, calls_used, agreement, findings"| s3
    s0 -->|"outcome, result, calls_used, agreement, findings"| s4
    s1 -->|"failing"| s0
    s2 -->|"change_made, pending_approval, refusal_reason"| s3
    s2 -->|"change_made, pending_approval, refusal_reason"| s5
```

The same in words:

- Check a decision with independent views gives outcome, result, calls used, agreement, findings to Keep milestones measurable
- Check a decision with independent views gives outcome, result, calls used, agreement, findings to Judge response quality
- Judge a claim against evidence gives failing to Check a decision with independent views
- Apply changes to ESOI specifications gives change made, pending approval, refusal reason to Keep milestones measurable
- Apply changes to ESOI specifications gives change made, pending approval, refusal reason to Specify what work settles

## Code view

Each solution as a function call: inputs by position, parameters by name, outputs on the left.

```python
choose_approaches_by_likelihood()
verdict = judge_whether_context_is_sufficient(item, value, scorers, line=line)
outcome, result, calls_used, agreement, findings = check_a_decision_with_independent_views(draft, draft_kind, options, views, call_cap=call_cap, parallelism=parallelism, mistake_tokens=mistake_tokens, model_call=model_call)
failing = judge_a_claim_against_evidence(task, claims, evidence, verdicts, standards=standards)
change_made, pending_approval, refusal_reason = apply_changes_to_esoi_specifications(proposed_change, subject)
level_number = read_how_sure_a_person_is_from_their_words(words, levels, level)
goal_met, stop_decision, facts_used, what_is_left = check_goal_completion(goal, done_standard, outcome, iteration_history)
metric = translate_success_into_metrics(request, parent_target)
metric_actions = keep_milestones_measurable(milestone, metric_records, readers, model_call, today=today)
result = gather_context_for_problems(intent, problems, items, for_person, decided, limit=limit, rank=rank)
criterion_levels, weighted_score, passes, judge, faults, mended_work, case_verdicts, rereading_difference, person_disagreement, confirmed_breaches = judge_response_quality(work, evidence, criteria, perspective_person, blind_judge=blind_judge, case_criteria=case_criteria, judge_model=judge_model, second_model=second_model)
solution_findings, parent_findings, dependent_findings, calls_made, passes_cut, climb_stop = pass_requests_through_every_relevant_solution(request, briefs, own_passes, model_call, tier=tier, depth_limit=depth_limit, call_limit=call_limit, width=width)
move, structure_block, offer = ground_conversations_in_structure(move, records, relevant_solution_ids, draft_pieces, declined_offers, own_solutions)
bearing, kept, refused = specify_what_work_settles(said, source, request)
```

## Problems and ideals

**Problems**

- **[Goal not turned into a metric](SPECS.md#hprob-goal-not-turned-into-a-metric):** Most requests are answered without a stated target, so it is hard to say whether the goal was met or whether a second try was better.
- **[Answer sent while the goal is unmet](SPECS.md#hprob-answer-sent-while-goal-unmet):** A draft that does not meet the goal condition is sent as final after one pass, or gives the work back to the person, although means that could meet it were never tried.
- **[Solution skipped or judged broadly](SPECS.md#hprob-solution-skipped-or-judged-broadly):** Work that touches several solutions is judged in one broad pass from general knowledge, or a relevant solution, a scope above it or a solution relying on it is never considered at all.
- **[Reply ignores the structure held](SPECS.md#hprob-reply-ignores-the-structure-held):** A reply to a person's question lists general options and ignores the structure the system already holds for what they are working toward: what stands in the way, what good looks like, which alternatives are being compared, how they would tell which works and the next milestone. The person gets no grounded clarity, the alternatives are never compared on a measure, and nothing said is kept for the next conversation.
- **[Judgements made by impression](SPECS.md#hprob-judgements-by-impression):** The AI takes an approach, proposes alternatives, keeps a decision or calls a goal met because it seems right, with no stated likelihood, so a confident mistake looks the same as a well-founded call and outcomes teach nothing about which reasoning holds.
- **[Thin context taken as enough](SPECS.md#hprob-thin-context-taken-as-enough):** A value is accepted because something was given, though it is too thin to act on ("get fit" for a vision), so the work that follows rests on a guess, or the person is asked about what they already answered well.
- **[Sureness lost in an answer](SPECS.md#hprob-sureness-lost-in-an-answer):** A person words an answer with how sure they are ('probably', 'no idea'), and what is stored is the value alone, so a guess is acted on like a decision.
- **[Problems named without looking](SPECS.md#hprob-problems-named-without-looking):** When an AI helps define what an intent has to solve, it usually writes plausible problems from the goal alone, although the person's own notes, logs and feedback already show what goes wrong.
- **[Settled things are said again](SPECS.md#hprob-settled-things-are-said-again):** A person tells an AI how they want something, why they do it or what they ruled out, and the next session knows none of it, so they say it again or get the old mistake back.
- **[Work starts without its priorities](SPECS.md#hprob-work-starts-without-its-priorities):** The next session can't tell what success is, what comes first or what was already found out, so it does the task as it is worded and misses what matters.
- and 3 more: all 13 are in [decision_check/SPECS.md](decision_check/SPECS.md#problems)

**Ideals**

- **[Every request has a target](SPECS.md#hideal-every-request-has-a-target):** For every request and sub-goal, the AI and the person can tell whether the goal was met and how close it came, in terms that roll up to the objective it serves.
- **[A goal is pursued until met or honestly reported](SPECS.md#hideal-a-goal-is-pursued-until-met-or-honestly-reported):** A request is worked on until its goal is met, and when it cannot be, the person is told exactly what was tried and what is missing.
- **[Each solution considered on its own records](SPECS.md#hideal-each-solution-considered-on-its-own-records):** Every relevant solution, every scope above it that the change affects and every solution relying on it gets its own consideration, reading its own records first.
- **[A reply builds on the structure held](SPECS.md#hideal-a-reply-builds-on-the-structure-held):** A reply that serves a person's intent uses the problem, ideal, solution, alternatives, metric and milestone the system already holds, in sentences that stand on their own, proposes only what is missing, offers at most one way to keep it, and stays plain where structure would only get in the way.
- **[Reasoned, calibrated judgement](SPECS.md#hideal-reasoned-calibrated-judgement):** A judgement is worth what its reasoning is worth, and its reasoning is worth what its outcomes have shown.
- **[Ask only what is still thin](SPECS.md#hideal-ask-only-what-is-still-thin):** A person is asked about an item only when what is held for it is missing or too thin to act on, and never about what is already enough.
- **[Sureness kept with the answer](SPECS.md#hideal-sureness-kept-with-the-answer):** An answer is kept with how sure the person is of it, on the one scale ESOI defines.
- **[Problems known from what happened](SPECS.md#hideal-problems-known-from-what-happened):** What stands in the way is known from what happened, and it is the person's to share.
- **[Settled understanding that lasts](SPECS.md#hideal-said-once-and-held):** What a person has settled once is part of the work from then on, whoever works on it.
- **[Decisions held by independent checks](decision_check/SPECS.md#hideal-decisions-held-by-independent-checks):** A decision is accepted when small checks that each saw only their own evidence agree, and is settled from quoted evidence or not at all when they do not.
- and 2 more: all 12 are in [decision_check/SPECS.md](decision_check/SPECS.md#ideals)

## Solutions

### [Choose approaches by likelihood](approach_choice/README.md) ([`choose-approaches-by-likelihood`](approach_choice/SPECS.md#choose-approaches-by-likelihood))

- **Used by:** [Think critically about a request](../SPECS.md#think-critically-about-a-request)
- **Entry call:** `hubofhubs.run("choose-approaches-by-likelihood", ...)`
- **Selected implementation:** **[Forecast Choice](approach_choice/SPECS.md#choose-approaches-by-likelihoodforecast_choice):** A candidate that breaks a settled rule is out, on its own quoted words and a second call asked only that. Each rater then reads one candidate at a time and gives three parts (effectiveness for the decision's ideals, the perspectives it answers, and whether what would carry it works here) a level with a reason. ESOI's forecast turns the levels into a likelihood, updated on recorded outcomes. Candidates are compared only on parts all of them could be rated on. The highest is chosen; when others reach the same level the best few are put head to head, an ideal counting only when every rater agrees in both orders, and otherwise the answer is a tie.
- **Latest result:** Forecast Choice (`forecast_choice`), score 1.00 (11 of 11 cases), 2026-12-21
- **Metric:** **[Measure likelihood calibration](approach_choice/SPECS.md#metric-for-choose-approaches-by-likelihood):** How often the design chosen before any candidate ran is the one that later proved best, how far two raters who did not see each other agree on each candidate, and how close the stated likelihoods come to what happened.
  - **Formula:** [(labelled-answer-check, 0.5), (second-reading, 0.25), (measure-likelihood-calibration, 0.25)]
  - **Measured by:**
    - **[labelled-answer-check](../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)**
    - **[second-reading](../../self/integrity/measuring_methods/SPECS.md#second-reading)**
    - **[Measure likelihood calibration](../../self/integrity/measuring_methods/SPECS.md#measure-likelihood-calibration)**

### [Judge whether context is sufficient](context_sufficiency/README.md) ([`judge-whether-context-is-sufficient`](context_sufficiency/SPECS.md#judge-whether-context-is-sufficient))

**Purpose:** Say whether a value is enough to act on, so a value that is present but too thin is asked about again and one that is enough is not.

**Approach:** Score what a person gave for one item against that item's own rules, from categorical answers weighted in code into a 0 to 100 score, and call it sufficient at a line fixed from labelled cases, never by hand.

**Application question:** How sure must you be before what is known counts as enough?

**Out of scope:** Asking the person (Elicit does that, using this verdict), deciding what the interface's items are (the solution's interface does that), writing the scorer's field rules (the consumer's), and judging whether a goal was met (Goal Completion does that).

- **Problems:**
  - **[Thin context taken as enough](SPECS.md#hprob-thin-context-taken-as-enough):** A value is accepted because something was given, though it is too thin to act on ("get fit" for a vision), so the work that follows rests on a guess, or the person is asked about what they already answered well.
- **Ideals:**
  - **[Ask only what is still thin](SPECS.md#hideal-ask-only-what-is-still-thin):** A person is asked about an item only when what is held for it is missing or too thin to act on, and never about what is already enough.
- **Used by:** [Think critically about a request](../SPECS.md#think-critically-about-a-request)
- **Entry call:** `hubofhubs.run("judge-whether-context-is-sufficient", ...)`
- **Selected implementation:** **[Scored Against a Line](context_sufficiency/SPECS.md#judge-whether-context-is-sufficientscored_against_a_line):** Takes the consumer's scorer for each item (a value in, a score from 0 to 100 out), calls a value sufficient at or above a line, and returns the score as a number from 0 to 1 to order what to ask first. The line is fixed from labelled cases by `line_from_cases`; a scorer that states its own verdict is believed over a line; with neither the arm raises.
- **Latest result:** not measured yet
- **Metric:** **[Measure implementations on real cases](context_sufficiency/SPECS.md#metric-for-judge-whether-context-is-sufficient):** The share of labelled values whose verdict equals the label, for a scorer and a line: the hub's written cases (evaluation/context_sufficiency/build_cases.py) check the line rule and the verdict on score and label pairs, and a consumer measures its own scorers the same way on its own labelled data (Quest's results are in its esoi/quest-ai/results.csv). One number: agreements over cases, with the line it was read at. Cannot see: A scorer that is wrong the same way on the data the line was read from; the line is read and judged on the same cases unless the consumer holds some out.
  - **Formula:** [(measurement-harness, 0.5), (labelled-answer-check, 0.5)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[labelled-answer-check](../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)**

### [Check a decision with independent views](decision_check/README.md) ([`check-a-decision-with-independent-views`](decision_check/SPECS.md#check-a-decision-with-independent-views))

**Purpose:** Give a draft decision to small independent checks that check each other's work, within a declared number of calls.

**Approach:** Run the checks in parallel, accept where they agree, decide a disagreement from quoted evidence or abstain, repair only the failing part, and learn the mistakes found.

**Application question:** How many independent checks is your decision worth?

**Out of scope:** Judging a reply against a person's quality profile (Response Quality does that), whether the goal was met (Goal Completion does that), producing the draft, and the consumer's evidence, prompts and records of mistakes (the consumer supplies them).

- **Problems:**
  - **[Cheap model decisions are unreliable](decision_check/SPECS.md#hprob-cheap-model-decisions-unreliable):** A cheap model asked for a decision in one prompt that mixes every kind of evidence (rules, past examples, descriptions, tool records) often picks wrongly, and the pick is seldom checked against the evidence it should rest on.
  - **[The same mistakes repeat](decision_check/SPECS.md#hprob-same-mistakes-repeat):** A check makes the same kind of mistake again and again, though each one was found (an eval failure, a person's correction, a disagreement that was settled), because the lesson stays in a log and does not reach the prompt.
- **Ideals:**
  - **[Decisions held by independent checks](decision_check/SPECS.md#hideal-decisions-held-by-independent-checks):** A decision is accepted when small checks that each saw only their own evidence agree, and is settled from quoted evidence or not at all when they do not.
  - **[Found mistakes not repeated](decision_check/SPECS.md#hideal-found-mistakes-not-repeated):** A mistake found once becomes a short lesson in the check that made it, kept only while the metric says it pays.
- **Uses:** [Send model calls through one path](../../world/SPECS.md#send-model-calls-through-one-path), [Judge a claim against evidence](decision_check/README.md)
- **Used by:** [Keep milestones measurable](metric_upkeep/README.md), [Judge response quality](response_quality/README.md), [Think critically about a request](../SPECS.md#think-critically-about-a-request), [Verify system integrity](../../self/integrity/README.md)
- **Entry call:** `hubofhubs.run("check-a-decision-with-independent-views")`
- **Selected implementation:** **[Independent Views, Adjudicated on Disagreement](decision_check/SPECS.md#check-a-decision-with-independent-viewsagreement_check):** Runs one short structured call per view in parallel, each shown only its slice of evidence, counts the draft and any vote the consumer holds, and reconciles by agreement; a disagreement goes to one call that sees only the disagreeing views and must quote evidence that code finds in them. For a reply, each span a view lists is confirmed by an independent call and only a confirmed span is rewritten or removed.
- **Latest result:** Independent Views, Adjudicated on Disagreement (`agreement_check`), 89% (33 of 37 cases), 2026-12-21
- **Metric:** **[Measure implementations on real cases](decision_check/SPECS.md#metric-for-check-a-decision-with-independent-views):** Twenty-one invented, neutral cases (evaluation/decision_check/build_cases.py): picks among options where the views hold the deciding evidence, the draft is right or wrong, the views split or agree on a wrong pick, and the evidence does not decide; and replies with a claim the executed actions or the reads contradict, with a clean reply, and with a statement that only looks wrong. One number: the share of decisions right; beside it the wrong decisions, the calls per decision and the share the views agreed on. The learning loop is judged here too: a known-mistake line is adopted only when this number rises on held-out cases, and retired when removing it does not lower it. Cannot see: Invented cases show the failure kinds, not their frequency; the model-free floor is the only arm recorded offline, and the model-calling arms are measured by the consumer on its own labelled decisions with a model of the cheap tier.
  - **Formula:** [(measurement-harness, 0.3333), (labelled-answer-check, 0.3333), (when-metrics-are-run, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[labelled-answer-check](../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)**
    - **[when-metrics-are-run](../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)**

### [Judge a claim against evidence](decision_check/README.md) ([`judge-a-claim-against-evidence`](decision_check/SPECS.md#judge-a-claim-against-evidence))

**Purpose:** Decide, for each claim, whether it fails the task on this evidence, so a check of a decision, a reply or a piece of work rests on quoted proof and on the standards of the intent it serves.

**Approach:** Give the model the task a claim is judged for, the numbered claims and the only evidence it may use as data, with the standards the claim is held to when the caller's intent has any (selected from ESOI records for the claim, never the whole set), and have it fill one input: a verdict per claim with the words of the evidence that show it.

**Out of scope:** Finding which claims to judge (the findings step of a check does that), repairing a claim that fails (the repair step does that) and deciding among options (Choose among options).

- **Problems:**
  - **[Cheap model decisions are unreliable](decision_check/SPECS.md#hprob-cheap-model-decisions-unreliable):** A cheap model asked for a decision in one prompt that mixes every kind of evidence (rules, past examples, descriptions, tool records) often picks wrongly, and the pick is seldom checked against the evidence it should rest on.
  - **[Prompts written by hand at each call site](../../world/model_plumbing/SPECS.md#hprob-prompts-written-by-hand):** When each call site writes its own prompt text, the same parts (the question, what each value means, how sure the model is, the reply shape) are written again in each, in different words, and none of them can be rated or improved with the others.
- **Ideals:**
  - **[Decisions held by independent checks](decision_check/SPECS.md#hideal-decisions-held-by-independent-checks):** A decision is accepted when small checks that each saw only their own evidence agree, and is settled from quoted evidence or not at all when they do not.
  - **[Every prompt is a solution](../../world/model_plumbing/SPECS.md#hideal-every-prompt-is-a-solution):** A prompt is the application of a solution, so it has the solution's purpose, interface, risks and metric, and nothing about it is written twice.
- **Uses:** [Form a prompt from its solution](../../world/model_plumbing/solution_prompts/README.md), [Select knowledge for a slot](../../world/model_plumbing/solution_prompts/README.md)
- **Used by:** [Plan and respond to a request](../SPECS.md#plan-and-respond-to-a-request), [Check a decision with independent views](decision_check/README.md), [Think critically about a request](../SPECS.md#think-critically-about-a-request)
- **Entry call:** `hubofhubs.run("judge-a-claim-against-evidence", ...)`
- **Selected implementation:** **[Formed Prompt](decision_check/SPECS.md#judge-a-claim-against-evidenceformed_prompt):** The prompt is formed from this solution's own row and knowledge by the core, with the task, claims and evidence given, the standards supplied from ESOI records when the caller names an intent, and the verdicts asked.
- **Latest result:** Formed Prompt (`formed_prompt`), score 1.00 (30 of 30 cases), 2026-12-21
- **Metric:** **[Claims are judged from the record](decision_check/SPECS.md#metric-for-judge-a-claim-against-evidence):** Whether a claim is judged as the evidence and the intent's standards say. The deciding stages are real calls on thirty-one distinct cases with hand-written verdicts (evaluation/judge_real_claims: contradictions, silence, sums, scope, causes, plans told as deeds, an order hidden in the evidence, and pairs only a standard decides); a case passes when every claim's verdict is right and every quote is in the evidence, and the false claims let through are counted apart. The offline stage (evaluation/judge_a_claim, scripted replies) only says whether a verdict is read right from a reply.
  - **Formula:** [(scripted-check, 0.5), (measurement-harness, 0.5)]
  - **Measured by:**
    - **[scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**

### [Apply changes to ESOI specifications](esoi_application/README.md) ([`apply-changes-to-esoi-specifications`](esoi_application/SPECS.md#apply-changes-to-esoi-specifications))

**Purpose:** Carry a proposed change into the system's own specifications exactly as proposed.

**Approach:** Find the specification and field a change names, write it through the structure's own writer as the author it came from, and say what changed or why it was refused.

**Out of scope:** Choosing the metric for a request (Metric Translation does that), proposing edits from feedback (Feedback Learning does that) and deciding whether anyone is asked first (Judgment Calls does that).

- **Problems:**
  - **[Goal not turned into a metric](SPECS.md#hprob-goal-not-turned-into-a-metric):** Most requests are answered without a stated target, so it is hard to say whether the goal was met or whether a second try was better.
- **Ideals:**
  - **[Every request has a target](SPECS.md#hideal-every-request-has-a-target):** For every request and sub-goal, the AI and the person can tell whether the goal was met and how close it came, in terms that roll up to the objective it serves.
  - **[Ask only what is still thin](SPECS.md#hideal-ask-only-what-is-still-thin):** A person is asked about an item only when what is held for it is missing or too thin to act on, and never about what is already enough.
- **Uses:** [Send model calls through one path](../../world/SPECS.md#send-model-calls-through-one-path)
- **Used by:** [Keep milestones measurable](metric_upkeep/README.md), [Specify what work settles](what_work_settles/README.md), [Align with the people served](../../README.md), [Think critically about a request](../SPECS.md#think-critically-about-a-request)
- **Entry call:** `hubofhubs.run("apply-changes-to-esoi-specifications", {'change': {}})`
- **Selected implementation:** **[Record Field Edit](esoi_application/SPECS.md#apply-changes-to-esoi-specificationsrecord_field_edit):** Sets the one field a change names on the one record it names, or adds one record or milestone once (ensure-one), in the table its kind belongs to (problems, ideals, solutions, implementations, metrics, quality profiles), at the records location it is given. It refuses a change whose target, field or kind does not exist, whose value is empty or carries an em dash, and says why; a refused change leaves every record as it was, and a change the location holds for a person's approval is reported as proposed, never as applied. Text an AI writes into a specification is first rated for structure fit by the cheapest model tier; a refused write has the part the refusal names mended once, else it is not made, and the rating is kept with the implementation it describes.
- **Latest result:** Record Field Edit (`record_field_edit`), 100% (10 of 10 cases), 2026-11-05
- **Metric:** **[Measure implementations on real cases](esoi_application/SPECS.md#metric-for-apply-changes-to-esoi-specifications-esoi-application):** Sixteen written cases (evaluation/esoi_application/build_cases.py) over a small set of records and records locations: four edits that must apply to the field named (a spec, a metric, a quality profile, and a second field of a spec), eight that must be refused with the reason and leave every record unchanged (unknown target, field or kind, an empty value, an em dash, no target, an addition with no key, a location that refuses a write), one record added once, a repeat of an addition and of a milestone that adds nothing, and one edit that a records location holds for a person's approval and that is reported as proposed with the records unchanged. One number: the share of cases whose result and resulting records both equal what is expected. Cannot see: The cases are written; an edit is checked for being the edit asked for, not yet for scoring no worse on the metric it touches.
  - **Formula:** [(measurement-harness, 0.3333), (scripted-check, 0.3333), (resource-metering, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[resource-metering](../../self/integrity/measuring_methods/SPECS.md#resource-metering)**
- **Metric:** **[Measure implementations on real cases](esoi_application/SPECS.md#metric-for-apply-changes-to-esoi-specifications-elicit):** Twenty-one written cases (evaluation/elicit/build_cases.py) of Elicit: 8 of behaviour it had before 2026-12-17 (stated values taken, a default is not missing, the question trimmed, an input the caller marks not the person's is not asked, an inferred value is a draft, an unreadable reply asks for everything) and 13 of the three additions (a sufficiency check asks a thin known, stated or drafted value again and never checks a default; an item with a prompt is asked in its words and one without is not; several interfaces are read in one call and asked together, drafts first). One number: the share of cases whose every expected key equals the run, with the old and new groups beside it. Before the change 8 of 21 (0 of 13 new); after 21 of 21. Cannot see: The model reply is written into each case, so how well a real model reads a request is not measured, nor whether people are asked fewer questions.
  - **Formula:** [(measurement-harness, 0.5), (labelled-answer-check, 0.5)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[labelled-answer-check](../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)**

### [Read how sure a person is from their words](esoi_application/README.md) ([`read-how-sure-a-person-is-from-their-words`](esoi_application/SPECS.md#read-how-sure-a-person-is-from-their-words))

**Purpose:** Decide how sure the person sounds about their answer.

**Approach:** Give the model the person's words as data and ESOI's certainty levels, and have it fill one input: the level that fits, or none when the words say nothing about sureness.

**Out of scope:** Deciding what the person's answer is (Elicit does that) and acting on a low certainty (the Application Question rules do that).

- **Problems:**
  - **[Sureness lost in an answer](SPECS.md#hprob-sureness-lost-in-an-answer):** A person words an answer with how sure they are ('probably', 'no idea'), and what is stored is the value alone, so a guess is acted on like a decision.
  - **[Prompts written by hand at each call site](../../world/model_plumbing/SPECS.md#hprob-prompts-written-by-hand):** When each call site writes its own prompt text, the same parts (the question, what each value means, how sure the model is, the reply shape) are written again in each, in different words, and none of them can be rated or improved with the others.
- **Ideals:**
  - **[Every prompt is a solution](../../world/model_plumbing/SPECS.md#hideal-every-prompt-is-a-solution):** A prompt is the application of a solution, so it has the solution's purpose, interface, risks and metric, and nothing about it is written twice.
  - **[Sureness kept with the answer](SPECS.md#hideal-sureness-kept-with-the-answer):** An answer is kept with how sure the person is of it, on the one scale ESOI defines.
- **Uses:** [Form a prompt from its solution](../../world/model_plumbing/solution_prompts/README.md)
- **Used by:** [Carry an ask to a person and the answer back](../../consciousness/asks_and_answers/README.md), [Think critically about a request](../SPECS.md#think-critically-about-a-request)
- **Entry call:** `hubofhubs.run("read-how-sure-a-person-is-from-their-words", {'words': 'probably Lisbon'})`
- **Selected implementation:** **[Formed Prompt](esoi_application/SPECS.md#read-how-sure-a-person-is-from-their-wordsformed_prompt):** The prompt is formed from this solution's own row by the core, with the words given and the level asked.
- **Latest result:** Formed Prompt (`formed_prompt`), score 1.00 (7 of 7 cases), 2026-12-21
- **Metric:** **[Check promises with scripts](esoi_application/SPECS.md#metric-for-read-how-sure-a-person-is-from-their-words):** The prompt of this solution, rated by Rate a prompt solution (every deterministic check, then ESOI's Tier 1), and the unchanged behaviour of reading a level in the written cases of elicit's tests. Cannot see: how a real model reads real words.
  - **Formula:** [(scripted-check, 0.5), (measurement-harness, 0.5)]
  - **Measured by:**
    - **[scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**

### [Check goal completion](goal_completion/README.md) ([`check-goal-completion`](goal_completion/SPECS.md#check-goal-completion))

**Purpose:** Check that the goal was met, and that unasked iteration stops when it should.

**Approach:** Compare the outcome of a goal with its done-standard, reading the outcome's own structured facts (its coverage, its errors, its refusals) before any prose, and say met or not with a reason; given the history of the iterations so far, say continue, stop (met), stop (good enough, with what is left), stop (not worth it) or ask, so that the hub iterates only while the expected gain toward the next milestone is worth its cost and always within what the person stated and the policy that bounds it.

**Out of scope:** Judging how good the response is (Response Quality does that) and making the change (the tools do that).

- **Problems:**
  - **[Goal not turned into a metric](SPECS.md#hprob-goal-not-turned-into-a-metric):** Most requests are answered without a stated target, so it is hard to say whether the goal was met or whether a second try was better.
- **Ideals:**
  - **[Every request has a target](SPECS.md#hideal-every-request-has-a-target):** For every request and sub-goal, the AI and the person can tell whether the goal was met and how close it came, in terms that roll up to the objective it serves.
- **Uses:** [Send model calls through one path](../../world/SPECS.md#send-model-calls-through-one-path)
- **Used by:** [Think critically about a request](../SPECS.md#think-critically-about-a-request)
- **Entry call:** `hubofhubs.run("check-goal-completion", ...)`
- **Selected implementation:** **[Independent Review, Then the Stop Rule](goal_completion/SPECS.md#check-goal-completionindependent_review):** A second pass that reads only the last outcome, never the worker's claim nor the verdict it was handed, re-derives whether the goal is met, and then applies the pragmatic stop rule on that reading. It is an arm and not a stage so that the metric can rank it against the rule that trusts the check.
- **Latest result:** Evidence Standard (`evidence_standard`), score 0.71 (54 of 92 cases), 2026-11-13
- **Metric:** **[Measure implementations on real cases](goal_completion/SPECS.md#metric-for-check-goal-completion):** Two stages in one score (evaluation/goal_completion/build_cases.py). Stage outcome: the coverage cases the done-evidence tests assert, an empty outcome, a refused one, two done-standards with requirements and seven cases of names the request holds (a name no source placed makes a guess, or a question about what it stands for, not met; a placed name, no names, a malformed field and a worker's own unresolved list). Stage stop: neutral scripted iteration histories, each with the right decision (continue, stop_met, stop_good_enough, stop_not_worth_it, ask): met early, real progress each round, plateau, oscillation, regress, near the ceiling, the person asked for one pass or to keep going, a human-only blocker, a policy bound, a milestone already reached, a tiny gain at high cost, a large gain at small cost, a misleading self-claim of success, a shallow check. Critical data: an outcome whose declared dependency (a source the answer depends on) was not consulted is not met whatever its prose says, an outcome the check found not to address the request is not met, and an unread source makes the stop decision continue by naming it (an unreadable one asks); a request that declares nothing is unchanged. Each case's credit is one minus a penalty fixed before any arm was scored: over-iteration (continue where a stop or an ask was right), premature stop (stop where continue was right) and wrong ask each cost a full credit, and the right action with the wrong kind of stop costs half. The headline is the balanced score (mean credit, with the cost and time of [balance.goal_completion]); details give each error as a rate of the cases where it can happen. Cannot see: Structural checks only: whether prose claims are true is Response Quality's job; a model judge for open goals has no arm yet. The stop cases are scripted by the hand that wrote the rule, so they show the rule does what it says and not that its thresholds are right for real work; only a few cases hold a misleading claim or a shallow check, so the reviewer's edge is measured on few cases. No real iteration histories yet. The fast-tier arm is not measured.
  - **Formula:** [(measurement-harness, 0.2), (scripted-check, 0.2), (labelled-answer-check, 0.2), (when-metrics-are-run, 0.2), (resource-metering, 0.2)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[labelled-answer-check](../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)**
    - **[when-metrics-are-run](../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)**
    - **[resource-metering](../../self/integrity/measuring_methods/SPECS.md#resource-metering)**

### [Translate success into metrics](metric_translation/README.md) ([`translate-success-into-metrics`](metric_translation/SPECS.md#translate-success-into-metrics))

**Purpose:** Make what success means explicit and measurable, for a request or for a milestone.

**Approach:** Turn a statement of success into what would show it: for a request, a goal record with a metric, a target and a budget under its parent's; for a milestone, the tier of the metric that would show it met and a target time its containing milestone allows.

**Out of scope:** Creating the specs (ESOI Application does that), keeping the objectives (Objectives does that) and checking the result (Goal Completion does that).

- **Problems:**
  - **[Goal not turned into a metric](SPECS.md#hprob-goal-not-turned-into-a-metric):** Most requests are answered without a stated target, so it is hard to say whether the goal was met or whether a second try was better.
  - **[Judgement built into each method and product](../../SPECS.md#hprob-judgement-built-into-each-method-and-product):** A method or a product that needs an AI's judgement (a rating against criteria, a person simulated, a correction recognised) builds its own model calls for it, so the same judgement is made differently in each place and improves in none.
- **Ideals:**
  - **[Every request has a target](SPECS.md#hideal-every-request-has-a-target):** For every request and sub-goal, the AI and the person can tell whether the goal was met and how close it came, in terms that roll up to the objective it serves.
  - **[Shared, measured judgement](../../SPECS.md#hideal-shared-measured-judgement):** A judgement is most trustworthy when its question belongs to whoever asks and its answer comes from the best measured way of answering that anyone knows.
- **Uses:** [Send model calls through one path](../../world/SPECS.md#send-model-calls-through-one-path)
- **Used by:** [Think critically about a request](../SPECS.md#think-critically-about-a-request)
- **Entry call:** `hubofhubs.run("translate-success-into-metrics", {'request': 'what is the latest Rust version?'})`
- **Selected implementation:** **[Goal Record with Default Budget](metric_translation/SPECS.md#translate-success-into-metricsgoal_record):** Turns a request into a goal record: met when the response addresses the request, within the default budget or what its parent has left.
- **Latest result:** not measured yet
- **Metric:** **[Measure implementations on real cases](metric_translation/SPECS.md#metric-for-translate-success-into-metrics):** Conformance cases written here (tests/test_orchestrate_parts.py): the default record, a child budget capped by its parent and a parent that has no limit. Cannot see: A rule-based translation; whether the target is the right one for a request needs reviewed requests with their intended targets.
  - **Formula:** [(measurement-harness, 0.5), (scripted-check, 0.5)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)**

### [Keep milestones measurable](metric_upkeep/README.md) ([`keep-milestones-measurable`](metric_upkeep/SPECS.md#keep-milestones-measurable))

**Purpose:** Keep every milestone measurable by the AI's own work, so a turn asked to make progress never has the excuse of waiting on a person.

**Approach:** Decide each metric's state from its record fields, read a stale or unmeasured metric through the reader its source names, and add one intermediate child metric, checked by independent views to track the parent's done test, when the parent moves only through a person.

**Out of scope:** Choosing a request's metric (Metric Translation does that), writing the records (ESOI Application does that), checking a decision (Decision Check does that) and doing the work the metric counts (the consumer's work step does that).

- **Problems:**
  - **[Goal not turned into a metric](SPECS.md#hprob-goal-not-turned-into-a-metric):** Most requests are answered without a stated target, so it is hard to say whether the goal was met or whether a second try was better.
- **Ideals:**
  - **[Every request has a target](SPECS.md#hideal-every-request-has-a-target):** For every request and sub-goal, the AI and the person can tell whether the goal was met and how close it came, in terms that roll up to the objective it serves.
- **Uses:** [Check a decision with independent views](decision_check/README.md), [Apply changes to ESOI specifications](esoi_application/README.md)
- **Used by:** [Think critically about a request](../SPECS.md#think-critically-about-a-request)
- **Entry call:** `hubofhubs.run("keep-milestones-measurable", ...)`
- **Selected implementation:** **[Record Fields](metric_upkeep/SPECS.md#keep-milestones-measurablerecord_fields):** Decides each metric's state from its record fields by code, reads a stale or unmeasured metric through the reader its source names, and adds one intermediate metric for a milestone whose metric moves only through a person, written through ESOI Application after Decision Check agrees the child tracks the parent's done test.
- **Latest result:** not measured yet
- **Metric:** **[Measure implementations on real cases](metric_upkeep/SPECS.md#metric-for-keep-milestones-measurable):** The share of the unit-test cases (hubofhubs/intelligence/critical_thinking/metric_upkeep/tests) whose actions equal what is expected: the four states, a read recorded, an intermediate added after agreement, refused on disagreement, reused on repeat. Cannot see: The cases are written and generic; whether an intermediate metric helps a real milestone is measured by the consumer's progress cases.
  - **Formula:** [(measurement-harness, 0.5), (scripted-check, 0.5)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)**

### [Gather context for problems](problem_context/README.md) ([`gather-context-for-problems`](problem_context/SPECS.md#gather-context-for-problems))

**Purpose:** Have the problems of an intent come from what happened to the people who have them.

**Approach:** Read what a person's own sources already hold before any problem is argued for, keep each real signal with its time and source, and name the problem that the leftover signals show.

**Out of scope:** Reaching into the sources (the consumer hands the items over, already limited to what the person may see), deciding the set of problems or their significance (the owner does), and writing a specification.

- **Problems:**
  - **[Problems named without looking](SPECS.md#hprob-problems-named-without-looking):** When an AI helps define what an intent has to solve, it usually writes plausible problems from the goal alone, although the person's own notes, logs and feedback already show what goes wrong.
- **Ideals:**
  - **[Problems known from what happened](SPECS.md#hideal-problems-known-from-what-happened):** What stands in the way is known from what happened, and it is the person's to share.
- **Used by:** [Think critically about a request](../SPECS.md#think-critically-about-a-request)
- **Entry call:** `hubofhubs.run("gather-context-for-problems", ...)`
- **Selected implementation:** **[Signals First](problem_context/SPECS.md#gather-context-for-problemssignals_first):** Leaves out what the person may not see and what they already decided on, takes the ranked items one source at a time up to a limit, and reads them in one call beside the named problems. Each item ends on a named problem, on a problem proposed for it, or nowhere.
- **Latest result:** Signals First (`signals_first`), score 1.00 (20 of 20 cases), 2026-12-22
- **Metric:** **[Check answers against labels](problem_context/SPECS.md#metric-for-gather-context-for-problems):** Whether what is proposed as a signal or as a missing problem is real, is kept by the person it concerns, and stays with them.
  - **Formula:** [(labelled-answer-check, 0.5), (outcome-observation, 0.5)]
  - **Measured by:**
    - **[labelled-answer-check](../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)**
    - **[outcome-observation](../../self/integrity/measuring_methods/SPECS.md#outcome-observation)**

### [Judge response quality](response_quality/README.md) ([`judge-response-quality`](response_quality/SPECS.md#judge-response-quality))

**Purpose:** Judge a piece of work against the criteria that apply to it.

**Approach:** Judge each criterion on its own stated scale with a reason, from the perspective asked for, and report one weighted score with who judged.

**Application question:** What must every answer meet, and should the judge know who wrote it?

**Out of scope:** Deciding what the criteria should be, and whether a goal was met.

- **Problems:**
  - **[Answers outrun their evidence](../SPECS.md#hprob-answers-outrun-their-evidence):** AI answers often claim more than the evidence behind them supports, and the reader cannot tell which claim is unsupported.
  - **[Quality judged by one fixed standard](response_quality/SPECS.md#hprob-one-quality-standard-for-everyone):** Response quality is usually judged by one fixed standard, though what counts as high quality depends on the person, the situation and the goals above the request.
  - **[Judgement built into each method and product](../../SPECS.md#hprob-judgement-built-into-each-method-and-product):** A method or a product that needs an AI's judgement (a rating against criteria, a person simulated, a correction recognised) builds its own model calls for it, so the same judgement is made differently in each place and improves in none.
- **Ideals:**
  - **[Answers stay within their evidence](../SPECS.md#hideal-answers-stay-within-evidence):** Every claim in an answer is supported by evidence the reader can open, or is marked as unsupported.
  - **[Quality is judged per profile](response_quality/SPECS.md#hideal-quality-is-per-profile):** A response is high quality by the standard of the person and situation it serves, and good by default for someone who has said nothing yet.
  - **[Shared, measured judgement](../../SPECS.md#hideal-shared-measured-judgement):** A judgement is most trustworthy when its question belongs to whoever asks and its answer comes from the best measured way of answering that anyone knows.
- **Uses:** [Send model calls through one path](../../world/SPECS.md#send-model-calls-through-one-path), [Check a decision with independent views](decision_check/README.md)
- **Used by:** [Plan and respond to a request](../SPECS.md#plan-and-respond-to-a-request), [Think critically about a request](../SPECS.md#think-critically-about-a-request), [Verify system integrity](../../self/integrity/README.md)
- **Entry call:** `hubofhubs.run("judge-response-quality", ...)`
- **Selected implementation:** **[Links Held to Their Evidence](response_quality/SPECS.md#judge-response-qualityevidence_check):** Finds every link in an answer and reports each one the evidence text does not contain.
- **Latest result:** Links Held to Their Evidence (`evidence_check`), score 1.00 (15 of 15 cases), 2026-11-07
- **Metric:** **[Measure implementations on real cases](response_quality/SPECS.md#metric-for-judge-response-quality):** A quality profile is a named set of criteria with weights and target values. A profile change is a new version of the metric, so scores under different profiles are never mixed. The leaderboard compares judge-response-quality methods under each profile, the default profile first. The default profile draws on public judge-response-quality recommendations and evaluations (see the Response Quality area of the registry). First stage: fifteen invented, neutral responses with the evidence text they are held to (evaluation/response_quality/build_cases.py), in four families (figure, dash, date, link) plus a clean one; each arm must report exactly the findings the rule of the case gives and nothing for the rules it does not judge. The weights and budgets are fixed in esoi.toml before any arm is scored. Cannot see: Few cases, all invented to exercise one rule each, and they cover the criteria that have an arm (faithfulness to evidence, tone fit); the other criteria of the default profile are not measured. The repair of an arm is covered by its own tests, not by this score.
  - **Formula:** [(measurement-harness, 0.3333), (labelled-answer-check, 0.3333), (resource-metering, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[labelled-answer-check](../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)**
    - **[resource-metering](../../self/integrity/measuring_methods/SPECS.md#resource-metering)**

### [Pass requests through every relevant solution](solution_passes/README.md) ([`pass-requests-through-every-relevant-solution`](solution_passes/SPECS.md#pass-requests-through-every-relevant-solution))

**Purpose:** Make every relevant solution judge a request against its own records, at every level of the hierarchy, so durable memory and expertise are never skipped.

**Approach:** Run one pass per relevant solution in parallel on its generated prompt, climb the scopes above one level at a time until a scope finds no effect on how its children combine, ask each dependent whether what it relies on still holds, and cap depth and calls without ever cutting a relevant solution's own pass.

**Out of scope:** Choosing which solutions are relevant and forming their prompts (Relevant Solutions and the Subconscious do that), turning findings into the goal's target (Metric Translation does that), checking the work (Goal Completion does that) and writing records (ESOI Application does that).

- **Problems:**
  - **[Solution skipped or judged broadly](SPECS.md#hprob-solution-skipped-or-judged-broadly):** Work that touches several solutions is judged in one broad pass from general knowledge, or a relevant solution, a scope above it or a solution relying on it is never considered at all.
- **Ideals:**
  - **[Each solution considered on its own records](SPECS.md#hideal-each-solution-considered-on-its-own-records):** Every relevant solution, every scope above it that the change affects and every solution relying on it gets its own consideration, reading its own records first.
- **Uses:** [Send model calls through one path](../../world/SPECS.md#send-model-calls-through-one-path)
- **Used by:** [Think critically about a request](../SPECS.md#think-critically-about-a-request)
- **Entry call:** `hubofhubs.run("pass-requests-through-every-relevant-solution", ...)`
- **Selected implementation:** **[Network Passes](solution_passes/SPECS.md#pass-requests-through-every-relevant-solutionnetwork_passes):** One cheap pass per relevant solution in parallel on its generated prompt, then parent passes one level at a time that stop at the first scope with no effect on its children's combination, and one narrow pass per dependent; a consumer's own pass replaces the model pass for a solution it names.
- **Latest result:** Network Passes (`network_passes`), 91% (10 of 11 cases), 2026-11-08
- **Metric:** **[Measure implementations on real cases](solution_passes/SPECS.md#metric-for-pass-requests-through-every-relevant-solution-solution-passes):** Per arm and knowledge mode (retrieved, all, none), the share of flow cases (evaluation/solution_passes) whose deciding record is in a considered solution's prompt (free) and whose pass cites it and reaches the expected verdict (real), with calls per case. Cannot see: The cases are written on the hub's own public records; a consumer's records may hold the deciding fact in a shape no case has.
  - **Formula:** [(measurement-harness, 0.3333), (reference-set-check, 0.3333), (when-metrics-are-run, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[reference-set-check](../../self/integrity/measuring_methods/SPECS.md#reference-set-check)**
    - **[when-metrics-are-run](../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)**
- **Metric:** **[Judge response quality](solution_passes/SPECS.md#metric-for-pass-requests-through-every-relevant-solution-solution-passes-work-outcome):** Judge a piece of work against the criteria that apply to it.
  - **Formula:** [(measurement-harness, 0.2), (judge-response-quality, 0.2), (check-a-decision-with-independent-views, 0.2), (resource-metering, 0.2), (when-metrics-are-run, 0.2)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[Judge response quality](response_quality/README.md):** Judge a piece of work against the criteria that apply to it.
    - **[Check a decision with independent views](decision_check/README.md):** Give a draft decision to small independent checks that check each other's work, within a declared number of calls.
    - **[resource-metering](../../self/integrity/measuring_methods/SPECS.md#resource-metering)**
    - **[when-metrics-are-run](../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)**

### [Ground conversations in structure](structure_in_conversation/README.md) ([`ground-conversations-in-structure`](structure_in_conversation/SPECS.md#ground-conversations-in-structure))

**Purpose:** Give a person grounded clarity in a conversation by building the reply on the structure of their intent, and stay out of the way when a turn needs none.

**Approach:** Take the move the turn calls for and the records held, show each part from the records first and from the caller's draft for what is missing, never state a metric value the records do not hold, and offer at most one batch of ensure-one additions for the missing pieces.

**Out of scope:** Classifying the turn into a move (the planner does that), writing the reply (the Response Writer does that), applying an accepted offer (ESOI Application does that) and finding which solutions a request concerns (Relevant Solutions does that).

- **Problems:**
  - **[Reply ignores the structure held](SPECS.md#hprob-reply-ignores-the-structure-held):** A reply to a person's question lists general options and ignores the structure the system already holds for what they are working toward: what stands in the way, what good looks like, which alternatives are being compared, how they would tell which works and the next milestone. The person gets no grounded clarity, the alternatives are never compared on a measure, and nothing said is kept for the next conversation.
- **Ideals:**
  - **[A reply builds on the structure held](SPECS.md#hideal-a-reply-builds-on-the-structure-held):** A reply that serves a person's intent uses the problem, ideal, solution, alternatives, metric and milestone the system already holds, in sentences that stand on their own, proposes only what is missing, offers at most one way to keep it, and stays plain where structure would only get in the way.
- **Used by:** [Think critically about a request](../SPECS.md#think-critically-about-a-request)
- **Entry call:** `hubofhubs.run("ground-conversations-in-structure", {'turn': {'move': 'none'}})`
- **Selected implementation:** **[Structure Move](structure_in_conversation/SPECS.md#ground-conversations-in-structurestructure_move):** Builds the block the move calls for from the records first and the caller's draft for what is missing, and at most one offer that keeps the missing pieces as ensure-one additions; a plain move leaves the reply plain.
- **Latest result:** No Structure (`none`), 17% (6 of 36 cases), 2026-11-11
- **Metric:** **[Judge response quality](structure_in_conversation/SPECS.md#metric-for-ground-conversations-in-structure):** Judge a piece of work against the criteria that apply to it.
  - **Formula:** [(measurement-harness, 0.2), (labelled-answer-check, 0.2), (judge-response-quality, 0.2), (real-use-replay, 0.2), (resource-metering, 0.2)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[labelled-answer-check](../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)**
    - **[Judge response quality](response_quality/README.md):** Judge a piece of work against the criteria that apply to it.
    - **[real-use-replay](../../self/integrity/measuring_methods/SPECS.md#real-use-replay)**
    - **[resource-metering](../../self/integrity/measuring_methods/SPECS.md#resource-metering)**

### [Specify what work settles](what_work_settles/README.md) ([`specify-what-work-settles`](what_work_settles/SPECS.md#specify-what-work-settles))

**Purpose:** Let people say a thing once, and let whoever works next start from everything the work has already taught.

**Approach:** Before any work, read what is specified that bears on it; after it, write into the specifications what was settled beyond the request, each thing resting on words that were said.

**Application question:** Where do the specifications of this work live?

**Out of scope:** Facts about a person that belong to no piece of work, the record of what was said, and choosing between ways to do the work.

- **Problems:**
  - **[Settled things are said again](SPECS.md#hprob-settled-things-are-said-again):** A person tells an AI how they want something, why they do it or what they ruled out, and the next session knows none of it, so they say it again or get the old mistake back.
  - **[Work starts without its priorities](SPECS.md#hprob-work-starts-without-its-priorities):** The next session can't tell what success is, what comes first or what was already found out, so it does the task as it is worded and misses what matters.
- **Ideals:**
  - **[Settled understanding that lasts](SPECS.md#hideal-said-once-and-held):** What a person has settled once is part of the work from then on, whoever works on it.
- **Uses:** [Send model calls through one path](../../world/SPECS.md#send-model-calls-through-one-path), [Apply changes to ESOI specifications](esoi_application/README.md), [Brief a worker session](../../world/model_plumbing/solution_prompts/README.md), [Find relevant solutions](../subconscious/relevant_solutions/README.md)
- **Used by:** [Think critically about a request](../SPECS.md#think-critically-about-a-request)
- **Entry call:** `hubofhubs.run("specify-what-work-settles", ...)`
- **Selected implementation:** **[One Reading, Then the Writer](what_work_settles/SPECS.md#specify-what-work-settlesone_reading_then_the_writer):** Before the work, no model is called: everything specified is shown while it is short, and otherwise the solutions that ESOI's search finds for the request, whole with their priorities and what success is, then what is known of them and what is newest, and of every further solution its next open milestone, so that what comes first is told also when the request doesn't mention it. After it, one call to a small model names what should hold, with the words each thing rests on; code checks the words and the places and writes through Apply changes to ESOI specifications, and gives back, at most twice, what it refused and what a plan still lacks, with why. A whole plan is read by a middle model instead, since its many texts have to agree with each other. At the front door the reading runs beside the reply.
- **Latest result:** One Reading, Then the Writer (`one_reading_then_the_writer`), score 0.87 (26 of 30 cases), 2026-12-26
- **Metric:** **[Measure implementations on real cases](what_work_settles/SPECS.md#metric-for-specify-what-work-settles):** Ensures that ESOI is applied in real work without being asked for: what deserves to last is specified well and in its place, what is specified guides later work, and nothing else is kept.
  - **Formula:** [(measurement-harness, 0.3333), (labelled-answer-check, 0.3333), (when-metrics-are-run, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[labelled-answer-check](../../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)**
    - **[when-metrics-are-run](../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)**

## One level below

This intent is implemented by the sub-intents and solutions below it; each shows whether it goes deeper.

- **[Choose approaches by likelihood](approach_choice/README.md)** (solution with implementations)
- **[Judge whether context is sufficient](context_sufficiency/README.md)** (solution with implementations): Say whether a value is enough to act on, so a value that is present but too thin is asked about again and one that is enough is not.
- **[Check a decision with independent views](decision_check/README.md)** (solution with implementations): Give a draft decision to small independent checks that check each other's work, within a declared number of calls.
- **[Judge a claim against evidence](decision_check/README.md)** (solution with implementations): Decide, for each claim, whether it fails the task on this evidence, so a check of a decision, a reply or a piece of work rests on quoted proof and on the standards of the intent it serves.
- **[Apply changes to ESOI specifications](esoi_application/README.md)** (solution with implementations): Carry a proposed change into the system's own specifications exactly as proposed.
- **[Read how sure a person is from their words](esoi_application/README.md)** (solution with implementations): Decide how sure the person sounds about their answer.
- **[Check goal completion](goal_completion/README.md)** (solution with implementations): Check that the goal was met, and that unasked iteration stops when it should.
- **[Translate success into metrics](metric_translation/README.md)** (solution with implementations): Make what success means explicit and measurable, for a request or for a milestone.
- **[Keep milestones measurable](metric_upkeep/README.md)** (solution with implementations): Keep every milestone measurable by the AI's own work, so a turn asked to make progress never has the excuse of waiting on a person.
- **[Gather context for problems](problem_context/README.md)** (solution with implementations): Have the problems of an intent come from what happened to the people who have them.
- **[Judge response quality](response_quality/README.md)** (solution with implementations): Judge a piece of work against the criteria that apply to it.
- **[Pass requests through every relevant solution](solution_passes/README.md)** (solution with implementations): Make every relevant solution judge a request against its own records, at every level of the hierarchy, so durable memory and expertise are never skipped.
- **[Ground conversations in structure](structure_in_conversation/README.md)** (solution with implementations): Give a person grounded clarity in a conversation by building the reply on the structure of their intent, and stay out of the way when a turn needs none.
- **[Specify what work settles](what_work_settles/README.md)** (solution with implementations): Let people say a thing once, and let whoever works next start from everything the work has already taught.

## Solutions from a library

- [Choose approaches by likelihood](../../../../evolvable-structure/implementations/python/esoi/understanding/README.md) (`choose-approaches-by-likelihood`): Critical thinking at the step of applying ESOI where problems and ideals become solutions. Adopted from the library `esoi`.

## Specification files

- Specifications beside the code: [hubofhubs/intelligence/critical_thinking/approach_choice](approach_choice/README.md), [hubofhubs/intelligence/critical_thinking/context_sufficiency](context_sufficiency/README.md), [hubofhubs/intelligence/critical_thinking/decision_check](decision_check/README.md), [hubofhubs/intelligence/critical_thinking/esoi_application](esoi_application/README.md), [hubofhubs/intelligence/critical_thinking/goal_completion](goal_completion/README.md), [hubofhubs/intelligence/critical_thinking/metric_translation](metric_translation/README.md), [hubofhubs/intelligence/critical_thinking/metric_upkeep](metric_upkeep/README.md), [hubofhubs/intelligence/critical_thinking/problem_context](problem_context/README.md), [hubofhubs/intelligence/critical_thinking/response_quality](response_quality/README.md), [hubofhubs/intelligence/critical_thinking/solution_passes](solution_passes/README.md), [hubofhubs/intelligence/critical_thinking/structure_in_conversation](structure_in_conversation/README.md), [hubofhubs/intelligence/critical_thinking/what_work_settles](what_work_settles/README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)
- Specifications: [intent.csv](intent.csv), [problems.csv](problems.csv), [ideals.csv](ideals.csv)
- This intent's solutions, problems and ideals are kept in the folders beside the code listed above; `esoi specs where ID` names the file of any specification
- Diagram page: [diagram.md](diagram.md)

*Generated from the CSV files beside this page by `esoi readmes`. Edit the CSV files, not this page.*
