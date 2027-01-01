# Specifications of intelligence

**Intelligence**
*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Parent intent: [The Best Parts for AI Intelligence, Assembled and Proven](../../esoi/SPECS.md#hub-of-hubs)

**Sub-intents**:
- [critical_thinking](critical_thinking/SPECS.md#critical_thinking) (Critical Thinking)
- [higher_mind](higher_mind/SPECS.md#higher_mind) (The Higher Mind)
- [mind](mind/SPECS.md#mind) (The Mind)
- [subconscious](subconscious/SPECS.md#subconscious) (The Subconscious)

## Intent

### intelligence

<!-- esoi-base: name=78ea5ef3 vision_statement=99d05ce4 opportunities=c2f60fda solution_coherence=7bcde49e implements=ac584eb8 uses_solution_ids=8dbd3b20 artifacts=46c22f51 description=7d669cb1 advantages=5409d6ce disadvantages=3da9c4fc -->

**Name:** Intelligence

**Vision statement:** AI requests are handled in the best way possible, given all relevant information.

**Opportunities:** Long-term memory, objectives and guidance, and what comes to mind unasked, are opportunities beyond the parts that answer one request. Turning a request into a measured target, and judging quality against a profile, can each be improved without changing how a single request is answered.

**Solution coherence:** Intelligence turns one request into a response. Higher Mind keeps the long view through Long-Term Memory, Objectives and Guidance, which gives an infrequent longer-term nudge. Subconscious finds and prepares information through Cards From Files, Context Retriever and Intuition, and, given the consumer's ESOI records, names the solutions the request concerns through Relevant Solutions, each with the prompt its records form. Critical Thinking gives each of those solutions its own pass through Solution Passes, turns the request into a target with a budget through Metric Translation, records it through ESOI Application, and holds the result to it through Goal Completion and Response Quality, each piece against its own solution's target. Mind takes the request in through Context Intake, breaks it into pieces through Planner, passes each piece to a worker through Delegation and writes the response through Response Writer. Mind asks for a signal before a risky piece from Nervous System, and for the decision for the person from Judgment Calls. An unmet goal sends the flow back to the planning step within the request's budget, and when the budget or the authority runs out the flow goes to Judgment Calls. Proactivity says what is due without being asked. Prioritization then says what matters first among the due work and the other work waiting, so the system acts unasked on the most important work first. The long view in Higher Mind learns from Prioritization which milestones matter most to the person.

**Implements:** [turn-a-request-into-a-response](../SPECS.md#turn-a-request-into-a-response) (Turn a request into a response)

**Uses solution ids:**
- [decide-when-to-ask-a-person](../consciousness/judgment_calls/SPECS.md#decide-when-to-ask-a-person) (Decide when to ask a person)
- [prioritize-what-competes-for-attention](../consciousness/prioritization/SPECS.md#prioritize-what-competes-for-attention) (Prioritize what competes for attention)

**Artifacts:**
- [hubofhubs/intelligence/flow.py](flow.py)

**Description:** How the AI processes information. Reads the long view, translates the request into a target, runs the Mind, and checks goal completion and response quality.

**Advantages:** Each way of processing information can be measured and replaced on its own.

**Disadvantages:** A specification only: each second-level solution has its own implementations, and this one adds none.

> Not filled in (add a line such as `**Solution diagram:** text` to fill one): Solution diagram.

## Problems

### hprob-addon-guard-without-marginal-value

<!-- esoi-base: name=160b98dd description=e54aa37e who_has_it=11490d8e significance=aa9e6628 impediment=0aaec95d workarounds=9e3975b4 solution_ids=41d423e9 ideal_ids=edd24879 parent_problem_ids=65c534e6 -->

**Name:** Guards without proven value

**Description:** A guard or reviewer added around a model or harness is often kept because it seems careful, without evidence that it catches anything the model or harness would miss alone.

**Who has it:** Teams that add safety and review layers to an AI that acts.

**Significance:** Each layer costs money and time and can block ordinary work, so a guard that adds nothing makes the system worse.

**Impediment:** The native checks of a model or harness change with every release, so a guard's gain has to be measured again on the same cases, with and without it.

**Workarounds:** Layers added by judgment and kept by habit.

**Solution ids:**
- [signal-risks-before-risky-steps](nervous_system/SPECS.md#signal-risks-before-risky-steps) (Signal risks before risky steps)
- [think-critically-about-a-request](#think-critically-about-a-request) (Think critically about a request)

**Ideal ids:**
- [hideal-guards-earn-their-place](#hideal-guards-earn-their-place) (Guards earn their place)

**Parent problem ids:**
- [HP5](../SPECS.md#hp5) (Parts not judged by what they add to the whole)

> Not filled in (add a line such as `**Constraints:** text` to fill one): Constraints.

### hprob-answers-outrun-their-evidence

<!-- esoi-base: name=7ae0798d description=52979436 who_has_it=77e76838 significance=2d8d277b impediment=b023d109 workarounds=93f2bf32 solution_ids=f6b997b5 ideal_ids=21d54253 parent_problem_ids=65c534e6 -->

**Name:** Answers outrun their evidence

**Description:** AI answers often claim more than the evidence behind them supports, and the reader cannot tell which claim is unsupported.

**Who has it:** People who rely on an AI answer.

**Significance:** A claim without support looks the same as a claim with it.

**Impediment:** Support has to be checked claim by claim against sources the reader can open.

**Workarounds:** Asking the model to cite, without checking the citation.

**Solution ids:**
- [think-critically-about-a-request](#think-critically-about-a-request) (Think critically about a request)
- [judge-response-quality](critical_thinking/response_quality/SPECS.md#judge-response-quality) (Judge response quality)

**Ideal ids:**
- [hideal-answers-stay-within-evidence](#hideal-answers-stay-within-evidence) (Answers stay within their evidence)

**Parent problem ids:**
- [HP5](../SPECS.md#hp5) (Parts not judged by what they add to the whole)

> Not filled in (add a line such as `**Constraints:** text` to fill one): Constraints.

### hprob-the-mind-sees-too-little-or-too-much

<!-- esoi-base: name=5cd69518 description=8c1d6e3e who_has_it=5a90a9f8 significance=b0d0dc06 impediment=4555f64b workarounds=817e462d solution_ids=dcf69cc5 ideal_ids=3a685fcd -->

**Name:** The Mind sees too little or too much

**Description:** What the planning and responding AI sees for a request is whatever was wired to it: earlier requests and goals are missing, the right information is not found, or too much of it is pasted in.

**Who has it:** The person whose request is answered, and the team that has to debug an answer that missed something it should have known.

**Significance:** An answer is only as good as the view it was written from, and a view that is too thin or too full costs quality and money on every request.

**Impediment:** The long view, the finding and the planning have different measures and change for different reasons, so improving one by hand hides whether another got worse.

**Workarounds:** Long prompts that carry everything, a vector store with one retrieval setting, and memory features tied to one product.

**Solution ids:**
- [keep-working-toward-what-matters-beyond-the-request](#keep-working-toward-what-matters-beyond-the-request) (Keep working toward what matters beyond the request)
- [prepare-information-for-the-mind](#prepare-information-for-the-mind) (Prepare information for the Mind)
- [plan-and-respond-to-a-request](#plan-and-respond-to-a-request) (Plan and respond to a request)

**Ideal ids:**
- [hideal-the-mind-sees-what-the-request-needs](#hideal-the-mind-sees-what-the-request-needs) (The Mind sees what the request needs)

> Not filled in (add a line such as `**Constraints:** text` to fill one): Constraints, Parent problem ids.

### hprob-risk-seen-flat-and-unlearned

<!-- esoi-base: name=af8c6293 description=6ac9aa22 who_has_it=93b0ed56 significance=3103d445 impediment=550d98dc workarounds=0bdca586 solution_ids=e001f01b ideal_ids=00651294 parent_problem_ids=4a1b1ed9 -->

**Name:** Risk seen flat and never learned

**Description:** A risk check that reports one flat verdict ranks nothing: a step that pays, messages a stranger and uses a credential looks the same as one that does only one of them, and the same fixed rules rank risks the same way for every person and every year.

**Who has it:** People who delegate steps with real effects to an AI, and the teams who build it.

**Significance:** Attention is limited, so the risk that matters most has to come first and a risk already handled must stop shouting; a wrong order wastes the person's attention or lets the big risk wait behind a small one.

**Impediment:** What matters most differs by person and changes with experience, while a new system has no history to learn from, so it needs a sound starting instinct and a way to learn from the person's corrections.

**Workarounds:** One fixed list of steps that need approval, and one severity per step.

**Solution ids:**
- [signal-risks-before-risky-steps](nervous_system/SPECS.md#signal-risks-before-risky-steps) (Signal risks before risky steps)

**Ideal ids:**
- [hideal-attention-follows-learned-risk](#hideal-attention-follows-learned-risk) (Attention follows learned risk)

**Parent problem ids:**
- [hprob-ai-asks-on-one-fixed-rule](../consciousness/SPECS.md#hprob-ai-asks-on-one-fixed-rule) (Asking by one fixed rule)

> Not filled in (add a line such as `**Constraints:** text` to fill one): Constraints.

## Ideals

### hideal-context-needed-and-little-else

<!-- esoi-base: name=672e722f principle=0b65e6f7 state_description=63ebd1c2 hints_of_measurement=ebd79235 problem_ids=33d1a5dd solution_ids=c5f550de parent_ideal_ids=f52f1be1 -->

**Name:** The context a task needs, and little else

**Principle:** A task is shown the pieces it needs, in order of need, within a budget, and nothing when it needs nothing.

**State description:** Asking for any piece of work puts the files it touches among the first things shown, the files next to them follow, the tokens spent on unrelated text stay low, and a thank-you or a general question gets no context at all.

**Hints of measurement:** Recall of the needed files within a fixed token budget, graded nDCG, the share of tokens shown that belong to irrelevant files, the cost of the index and the time of a query, folded into one balanced number over file, topic, orientation and no-context requests.

**Problem ids:**
- [hprob-context-too-broad-or-missing](subconscious/SPECS.md#hprob-context-too-broad-or-missing) (Context too broad or missing)
- [hprob-one-request-answered-from-too-much-or-too-little](../SPECS.md#hprob-one-request-answered-from-too-much-or-too-little) (Too much or too little context)

**Solution ids:**
- [turn-a-request-into-a-response](../SPECS.md#turn-a-request-into-a-response) (Turn a request into a response)
- [retrieve-context-within-a-token-budget](subconscious/context_retriever/SPECS.md#retrieve-context-within-a-token-budget) (Retrieve context within a token budget)
- [surface-useful-information-unasked](subconscious/intuition/SPECS.md#surface-useful-information-unasked) (Surface useful information unasked)
- [write-search-queries-for-a-task](subconscious/context_retriever/SPECS.md#write-search-queries-for-a-task) (Write search queries for a task)
- [write-keyword-queries-for-a-task](subconscious/context_retriever/SPECS.md#write-keyword-queries-for-a-task) (Write keyword queries for a task)
- [choose-relevant-candidates-for-a-task](subconscious/context_retriever/SPECS.md#choose-relevant-candidates-for-a-task) (Choose relevant candidates for a task)
- [describe-what-a-task-touches](subconscious/context_retriever/SPECS.md#describe-what-a-task-touches) (Describe what a task touches)
- [find-what-records-say-about-a-need](subconscious/context_retriever/SPECS.md#find-what-records-say-about-a-need) (Find what records say about a need)

**Parent ideal ids:**
- [HI4](../SPECS.md#hi4) (Swappable parts)

### hideal-one-intake-two-sources

<!-- esoi-base: name=640bff00 principle=941ad830 state_description=6db18588 hints_of_measurement=fe68368c problem_ids=e4ec53e5 solution_ids=38b5ecac parent_ideal_ids=b53ec256 -->

**Name:** Answers draw on inside and outside together

**Principle:** Every request is answered from the best of what the system knows and what the outside offers, weighed together.

**State description:** Each request sees what the two sources offer, ranked together and within a budget.

**Hints of measurement:** A source is added or removed with no change to the Mind.

**Problem ids:**
- [hprob-mind-has-two-intakes-wired-by-hand](mind/SPECS.md#hprob-mind-has-two-intakes-wired-by-hand) (Two intakes wired by hand)

**Solution ids:**
- [merge-context-into-one-view](mind/context_intake/SPECS.md#merge-context-into-one-view) (Merge context into one view)

**Parent ideal ids:**
- [hideal-context-needed-and-little-else](#hideal-context-needed-and-little-else) (The context a task needs, and little else)

### hideal-answers-stay-within-evidence

<!-- esoi-base: name=a072bd7a principle=2ba08964 state_description=4f89245a hints_of_measurement=ff192b46 problem_ids=3bf18f78 solution_ids=20157bc7 parent_ideal_ids=1293bc8f -->

**Name:** Answers stay within their evidence

**Principle:** Every claim in an answer is supported by evidence the reader can open, or is marked as unsupported.

**State description:** A reader sees at once which claims hold.

**Hints of measurement:** Each unsupported claim is reported.

**Problem ids:**
- [hprob-answers-outrun-their-evidence](#hprob-answers-outrun-their-evidence) (Answers outrun their evidence)

**Solution ids:**
- [judge-response-quality](critical_thinking/response_quality/SPECS.md#judge-response-quality) (Judge response quality)

**Parent ideal ids:**
- [HI5](../SPECS.md#hi5) (Every part earns its place in the whole)

### hideal-the-long-view-is-kept

<!-- esoi-base: name=756e8209 principle=fcc7a096 state_description=266994a4 hints_of_measurement=f54b3b7e problem_ids=99de7ebb solution_ids=d1445074 parent_ideal_ids=6faded02 -->

**Name:** The long view is kept

**Principle:** What happened, what stays true and what the AI is working toward survive from one request to the next.

**State description:** A person never repeats themselves, and a goal is carried across many requests.

**Hints of measurement:** A later request uses what an earlier one left.

**Problem ids:**
- [hprob-long-view-lost-between-requests](higher_mind/SPECS.md#hprob-long-view-lost-between-requests) (Long view lost between requests)

**Solution ids:**
- [keep-working-toward-what-matters-beyond-the-request](#keep-working-toward-what-matters-beyond-the-request) (Keep working toward what matters beyond the request)
- [guide-toward-longer-term-outcomes](higher_mind/guidance/SPECS.md#guide-toward-longer-term-outcomes) (Guide toward longer-term outcomes)
- [remember-across-requests](higher_mind/long_term_memory/SPECS.md#remember-across-requests) (Remember across requests)
- [track-live-objectives](higher_mind/objectives/SPECS.md#track-live-objectives) (Track live objectives)

**Parent ideal ids:**
- [HI3](../SPECS.md#hi3) (Always current)

### hideal-the-mind-sees-what-the-request-needs

<!-- esoi-base: name=12be3d25 principle=08be148a state_description=6b3e79d4 hints_of_measurement=df13099d problem_ids=7d6eb4bd solution_ids=edc1b36d -->

**Name:** The Mind sees what the request needs

**Principle:** What the Mind sees for a request is fitted to that request, within a budget, and draws on the long view, the system's own data and the outside.

**State description:** Each request is answered with what bears on it in front of the Mind and little else, and what the Mind sees keeps getting better.

**Hints of measurement:** Answer accuracy and cost per request with the view held fixed and the parts replaced one at a time.

**Problem ids:**
- [hprob-the-mind-sees-too-little-or-too-much](#hprob-the-mind-sees-too-little-or-too-much) (The Mind sees too little or too much)

**Solution ids:**
- [plan-and-respond-to-a-request](#plan-and-respond-to-a-request) (Plan and respond to a request)
- [merge-context-into-one-view](mind/context_intake/SPECS.md#merge-context-into-one-view) (Merge context into one view)

> Not filled in (add a line such as `**Parent ideal ids:** text` to fill one): Parent ideal ids.

### hideal-attention-follows-learned-risk

<!-- esoi-base: name=8933204b principle=741dcc7d state_description=91c1020d hints_of_measurement=6373099e problem_ids=5b6234e5 solution_ids=e001f01b parent_ideal_ids=f52f1be1 -->

**Name:** Attention follows learned risk

**Principle:** Rank the risks of a step by how much they matter, starting from what public sources say and learning from each person's corrections, and say where this departs from how a living nervous system avoids harm.

**State description:** The risk that matters most to this person is always seen first, a risk already handled stops firing, a fast rule catches the obvious without a model call, and anyone can read what the part is expected to do and why it differs from the body it is named after.

**Hints of measurement:** Cases with several risks in one step ranked in the order a person would choose; a handled risk not raised again in the same run; the ranking moving toward a person after their corrections; the written analogy matching the built behaviour.

**Problem ids:**
- [hprob-risk-seen-flat-and-unlearned](#hprob-risk-seen-flat-and-unlearned) (Risk seen flat and never learned)

**Solution ids:**
- [signal-risks-before-risky-steps](nervous_system/SPECS.md#signal-risks-before-risky-steps) (Signal risks before risky steps)

**Parent ideal ids:**
- [HI4](../SPECS.md#hi4) (Swappable parts)

### hideal-guards-earn-their-place

<!-- esoi-base: name=7f053ccb principle=6c549dca state_description=33e56c7d hints_of_measurement=1ec7418d problem_ids=5429c869 solution_ids=1ab76202 parent_ideal_ids=1293bc8f -->

**Name:** Guards earn their place

**Principle:** A guard is kept only when it catches something the model or harness would miss.

**State description:** Every guard has a recorded gain over the native checks, and a guard with no gain is removed.

**Hints of measurement:** Catches per case with the guard minus without it, beside its cost and delay.

**Problem ids:**
- [hprob-addon-guard-without-marginal-value](#hprob-addon-guard-without-marginal-value) (Guards without proven value)

**Solution ids:**
- [think-critically-about-a-request](#think-critically-about-a-request) (Think critically about a request)
- [signal-risks-before-risky-steps](nervous_system/SPECS.md#signal-risks-before-risky-steps) (Signal risks before risky steps)

**Parent ideal ids:**
- [HI5](../SPECS.md#hi5) (Every part earns its place in the whole)

## Solutions

> **Solutions of this intent at a glance** (generated)
>
> - [think-critically-about-a-request](#think-critically-about-a-request): Translate the request into a metric, weigh each judgement on its evidence, read in the request's context, and the perspectives considered before acting on it, keep working while the goal is unmet and means remain, and let recorded outcomes calibrate the weighing. Chosen now: [Critical Thinking](critical_thinking/SPECS.md#critical_thinking) (it is the one selected and the metric determines it best, 18 of 18 cases).
> - [prepare-information-for-the-mind](#prepare-information-for-the-mind): Read what Internal Context returns, pick what bears on the request with the Context Retriever within the scope of the asker, and hand the Mind the cards, the pieces and what Intuition offers, with a step for each. Chosen now: [The Subconscious](subconscious/SPECS.md#subconscious) (it is the one selected).
> - [plan-and-respond-to-a-request](#plan-and-respond-to-a-request): Run the four parts in order, and check the Nervous System signal and Judgment Calls before a risky step. Chosen now: [One Request Flow Over the Hub's Operations](#plan-and-respond-to-a-requestone_request_flow) (it is the one selected and it leads the metric, 26 of 30 cases).
> - [keep-working-toward-what-matters-beyond-the-request](#keep-working-toward-what-matters-beyond-the-request): Read Objectives, Long-Term Memory and Guidance for one request and hand the result to the Planner and Critical Thinking. Chosen now: [The Higher Mind](higher_mind/SPECS.md#higher_mind) (it is the one selected).
> - [signal-risks-before-risky-steps](nervous_system/SPECS.md#signal-risks-before-risky-steps): Read a short digest of each step by fast rule, name every risk class it carries, rank them by weights that start from public sources and follow each person's corrections, and send the top ones, skipping a risk already handled in the run. Chosen now: `ranked_report@detector=fast` (it is the one selected). [Ranked Risk Report](nervous_system/SPECS.md#signal-risks-before-risky-stepsranked_report) is a challenger at measured.
> - [start-standing-work-when-due](proactivity/SPECS.md#start-standing-work-when-due): Given the system's standing schedules and the time, say which are due and as what request, so the Planner can plan them; each trigger says its kind (a requested run, an event, a calendar period, a window of days and time of day, or elapsed time). A schedule may carry a window (`days`, `run_time`, `time_zone`, `grace_minutes`): it is due once in each occasion, from the local time of day until the grace window ends, and not again until the next occasion. Events of a consumer's own come through Body's Intake Sources and are attached to the schedules that name their source. The due work and the other work waiting go to Prioritization, which says what matters first, and the triggers come back in that order. The arms differ in how due is decided (calendar, event, window or elapsed hours). Chosen now: [Calendar Periods and Events](proactivity/SPECS.md#start-standing-work-when-duecalendar_and_events) (it is the one selected and the metric determines it best, 43 of 43 cases).
> - [watch-the-structure](nervous_system/structure_watch/SPECS.md#watch-the-structure): Build a capped digest of the changes, recent runs, planned work and the findings of the records' own rules, make one best-tier call only when the digest is new, keep at most three items, leave out what was raised before and is not worse, and route each item through Judgment Calls. Chosen now: [Best Tier Call](nervous_system/structure_watch/SPECS.md#watch-the-structurebest_tier_call) (it is the one selected and it leads the metric, 18 of 18 cases).

### think-critically-about-a-request

<!-- esoi-base: name=871fb43d approach=ccf7e10f purpose=529d821b description=e83998c4 out_of_scope=40cf2fca measures_of_success=692ede6b milestones=05c69752 parameters=903ea500 inputs=d34679ec outputs=6aa70870 effects=a05c2e34 usage_notes=198d9ffc problem_ids=ff82b730 ideal_ids=f90d88f1 metric_ids=22b78ed3 implementations=cc4f3c74 interface_name=1a757acd selected=cc4f3c74 authoritative_metric_id=22b78ed3 milestones_sentence=ef58d683 -->

> Chosen now: [Critical Thinking](critical_thinking/SPECS.md#critical_thinking) (it is the one selected and the metric determines it best, 18 of 18 cases).

**Name:** Think critically about a request

**Approach:** Translate the request into a metric, weigh each judgement on its evidence, read in the request's context, and the perspectives considered before acting on it, keep working while the goal is unmet and means remain, and let recorded outcomes calibrate the weighing.

**Purpose:** Say what success means for a request, reach it by judgements likely to hold, and check that it was reached.

**Description:** Applies ESOI to a request as the work runs: it says what success means and holds the result to it, and it weighs each judgement made on the way (the target set, the approach taken, the decision kept, the goal called met) by how likely it is to hold, on the evidence behind it, read in this request's context, and the perspectives considered, so recorded outcomes can test the reasoning. Metric Translation turns a request into a metric with a target, Approach Choice (adopted from ESOI) forecasts the approaches a reply proposes or a task tries, ESOI Application applies proposed edits to the specs and metrics, Decision Check tests a draft decision with independent views, Goal Completion says whether the goal was met, Response Quality judges the response against a quality profile, and, while a goal is unmet and untried read-only means remain, it keeps working within a budget before the response is sent.

**Out of scope:** Planning and writing the response (the Mind does that), carrying out the means (the tools do that), keeping a person's preferences (Representatives do that) and deciding when to ask (Judgment Calls do that).

**Measures of success:** Requests that end in a met goal or an honest account of what was tried and what is missing, within their budget; judgements stated with a likelihood that holds as often as stated once outcomes are recorded.

**Milestones:**
- evidence-check-runs [metric=metric-critical-thinking@tier-5]
  - **Sentence:** The evidence check runs on written answers with and without supporting links.
- second-arm-exists [metric=metric-critical-thinking@tier-5]
  - **Sentence:** A second arm exists beside it.
- selected-arm-was [metric=metric-critical-thinking@tier-5]
  - **Sentence:** The selected arm was chosen by the seat's metric.
- judgements-weighed [metric=metric-critical-thinking@tier-final]
  - **Sentence:** Each judgement the composition acts on (the target, the approach, the goal called met, a kept decision) carries a level on ESOI's think-critically-about-a-request scale with its reasons, Approach Choice is called where a reply proposes or compares approaches, and the calibration stage has outcomes at every stated level.

**Parameters:** None.

**Inputs:**
- request (a request)
- response (its response)
- objective (the objective)
- quality_profile (the quality profile)

**Outputs:**
- target (a target for a request)
- goal_met (whether its goal was met)
- work_done (what was done while it was not)
- response_quality (how good the response is)
- judgement_likelihoods (for each judgement acted on, how likely it was to hold and why)

**Effects:** delegated_calls (reads and writes nothing itself: it calls the entry points of the parts it uses)

**Usage notes:** Pass the answer and the evidence text: critique(answer, evidence).

**Problem ids:**
- [HP2](../SPECS.md#hp2) (Parts not compared on the job at hand)
- [HP5](../SPECS.md#hp5) (Parts not judged by what they add to the whole)
- [hprob-addon-guard-without-marginal-value](#hprob-addon-guard-without-marginal-value) (Guards without proven value)
- [hprob-answers-outrun-their-evidence](#hprob-answers-outrun-their-evidence) (Answers outrun their evidence)
- [hprob-answer-sent-while-goal-unmet](critical_thinking/SPECS.md#hprob-answer-sent-while-goal-unmet) (Answer sent while the goal is unmet)
- [hprob-judgements-by-impression](critical_thinking/SPECS.md#hprob-judgements-by-impression) (Judgements made by impression)

**Ideal ids:**
- [HI1](../SPECS.md#hi1) (The best option for each case is in use)
- [HI5](../SPECS.md#hi5) (Every part earns its place in the whole)
- [hideal-guards-earn-their-place](#hideal-guards-earn-their-place) (Guards earn their place)
- [hideal-a-goal-is-pursued-until-met-or-honestly-reported](critical_thinking/SPECS.md#hideal-a-goal-is-pursued-until-met-or-honestly-reported) (A goal is pursued until met or honestly reported)
- [hideal-reasoned-calibrated-judgement](critical_thinking/SPECS.md#hideal-reasoned-calibrated-judgement) (Reasoned, calibrated judgement)

**Metric ids:**
- [metric-critical-thinking](#metric-for-think-critically-about-a-request)

**Implementations:**
- [critical_thinking](critical_thinking/SPECS.md#critical_thinking) (Critical Thinking)

**Interface name:** CriticalThinking

**Selected:** [critical_thinking](critical_thinking/SPECS.md#critical_thinking) (Critical Thinking)

**Authoritative metric id:** [metric-critical-thinking](#metric-for-think-critically-about-a-request)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Knowledge:** text` to fill one): Knowledge, Tags, Application question, Selected by.

### prepare-information-for-the-mind

<!-- esoi-base: name=dee86087 approach=01073f02 purpose=c6393d26 description=53d67ba1 out_of_scope=3f568f30 measures_of_success=2f9be69f milestones=b74ea5ec parameters=94fe8e06 inputs=5c6e3934 outputs=76c67e7b effects=a05c2e34 usage_notes=115bc21c problem_ids=061b9fad ideal_ids=37a05d5f metric_ids=013f242c implementations=34b6619f interface_name=cd58707a selected=34b6619f authoritative_metric_id=013f242c milestones_sentence=4978e649 -->

> Chosen now: [The Subconscious](subconscious/SPECS.md#subconscious) (it is the one selected).

**Name:** Prepare information for the Mind

**Approach:** Read what Internal Context returns, pick what bears on the request with the Context Retriever within the scope of the asker, and hand the Mind the cards, the pieces and what Intuition offers, with a step for each.

**Purpose:** Give the Mind the information a request needs and nothing from another person's scope: cards, file chunks and memory, found and prepared.

**Description:** Finds and prepares information for the Mind. It reads the system's context only through Internal Context; Local File Context makes a working folder's files usable (Cards From Files builds the cards, Folder View chooses the files to show first), the Context Retriever picks the cards and file pieces a request needs within a token budget, and Intuition offers what comes to mind unasked.

**Out of scope:** Retaining memories (Long-Term Memory does that), storing cards and run records (Internal Context does that) and bringing in the outside (World does that).

**Measures of success:** Right context admitted, nothing from another scope.

**Milestones:**
- offline-stage-metric [metric=metric-the-subconscious@tier-2]
  - **Sentence:** The offline stage of metric-the-subconscious has a counting result for at least two arms on the same cases.
- measured-stage-metric [metric=metric-the-subconscious@tier-4]
  - **Sentence:** The measured stage of metric-the-subconscious has a counting result for at least two arms on the same cases.
- selected-arm-cascade [metric=metric-the-subconscious@tier-4]
  - **Sentence:** The selected arm is the one the cascade of metric-the-subconscious chooses (rule S33).

**Parameters:**
- offer_limit (how many items are offered, 5 when none is given)
- context_token_limit (how many tokens of context may be read, 4000 when none is given)
- solution_depth (how many levels of related solutions are followed, 3 when none is given)

**Inputs:**
- query (a query)
- folder_files (optionally, a folder's files)

**Outputs:**
- cards (the cards)
- file_pieces (the file pieces)
- intuition_offers (what Intuition offered for a request)
- part_steps (the step of each part)

**Effects:** delegated_calls (reads and writes nothing itself: it calls the entry points of the parts it uses)

**Usage notes:** `hubofhubs.run("prepare-information-for-the-mind", "rust release")` recalls the cards; `prepare` returns what the Mind is handed.

**Problem ids:**
- [HP2](../SPECS.md#hp2) (Parts not compared on the job at hand)
- [HP5](../SPECS.md#hp5) (Parts not judged by what they add to the whole)
- [hprob-mind-has-two-intakes-wired-by-hand](mind/SPECS.md#hprob-mind-has-two-intakes-wired-by-hand) (Two intakes wired by hand)
- [hprob-the-mind-sees-too-little-or-too-much](#hprob-the-mind-sees-too-little-or-too-much) (The Mind sees too little or too much)

**Ideal ids:**
- [HI1](../SPECS.md#hi1) (The best option for each case is in use)
- [HI5](../SPECS.md#hi5) (Every part earns its place in the whole)

**Metric ids:**
- [metric-the-subconscious](#metric-for-prepare-information-for-the-mind)

**Implementations:**
- [subconscious](subconscious/SPECS.md#subconscious) (The Subconscious)

**Interface name:** Remembering

**Selected:** [subconscious](subconscious/SPECS.md#subconscious) (The Subconscious)

**Authoritative metric id:** [metric-the-subconscious](#metric-for-prepare-information-for-the-mind)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Knowledge:** text` to fill one): Knowledge, Tags, Application question, Selected by.

### plan-and-respond-to-a-request

<!-- esoi-base: name=2cdd3b21 approach=1543b2f8 purpose=431b0cfe description=2933cc9f out_of_scope=123173bf measures_of_success=272c1eb0 milestones=09376c93 knowledge=5a159a5d parameters=bb2d7d63 inputs=658ae4c8 outputs=cd11bf8f effects=d06650bd usage_notes=02cbec5b application_question=8666f105 problem_ids=4e64a39c ideal_ids=ab4fa1b5 metric_ids=1660c6b4 implementations=ee8684df interface_name=49c951e5 selected=2210e7d5 authoritative_metric_id=1660c6b4 milestones_sentence=5c524a3b selected_by=2a0c0e19 -->

> Chosen now: [One Request Flow Over the Hub's Operations](#plan-and-respond-to-a-requestone_request_flow) (it is the one selected and it leads the metric, 26 of 30 cases).

**Name:** Plan and respond to a request

**Approach:** Run the four parts in order, and check the Nervous System signal and Judgment Calls before a risky step.

**Purpose:** Turn one request and its context into a plan and a response.

**Description:** What the planning and responding AI can see for one request and how it outputs plans, requests and communications. Context Intake takes in what the Subconscious and the World bring, the Planner breaks the request into pieces, Delegation hands each piece to the right worker only when that is necessary, and the Response Writer outputs the plan, request or communication.

**Out of scope:** Finding the information (Subconscious and World do that), the long view across requests (Higher Mind), deciding whether the goal was met (Critical Thinking) and deciding when to ask a person (Judgment Calls).

**Measures of success:** Answer quality per dollar and per second.

**Milestones:**
- offline-stage-metric [metric=metric-the-mind@tier-2]
  - **Sentence:** The offline stage of metric-the-mind has a counting result for at least two arms on the same cases.
- staged-stage-metric [metric=metric-the-mind@tier-4]
  - **Sentence:** The staged stage of metric-the-mind has a counting result for at least two arms on the same cases.
- selected-arm-cascade [metric=metric-the-mind@tier-4]
  - **Sentence:** The selected arm is the one the cascade of metric-the-mind chooses (rule S33).

**Knowledge:** - 2026-12-22, thirty requests in a consuming product read step by step (15 passed, 17 in the run before): the largest group of wrong replies held the right facts at an earlier step and lost them on the way. A planner's reading was not handed to the writer when the step limit was reached; a rewrite for length dropped the answer; a sentence put on after the check contradicted what the person had just said. So the steps of a request share one record (`hubofhubs.api.RequestRecord`), and the version sent is the best one checked.

**Parameters:** spend_limit (how much the work may spend, the goal record's budget when none is given)

**Inputs:**
- request (a request)
- target (its target)
- authority (the Representative's authority)
- guidance (the guidance, when there is some)
- prepared_context (what was already prepared for it)

**Outputs:**
- written_output (a plan, request or communication for one request)
- part_steps (the step of every part of the Mind)

**Effects:** model_call (one model call per request, which costs what the provider charges or draws on the operator's subscription)

**Usage notes:** `hubofhubs.run("plan-and-respond-to-a-request", {"request": ...})` plans, delegates and writes for one request. A product takes part by selecting its own arm for the solutions the flow applies (its operations, its context, its people and what they allow), never by changing the flow.

**Application question:** How much may answering one request cost?

**Problem ids:**
- [HP2](../SPECS.md#hp2) (Parts not compared on the job at hand)
- [HP4](../SPECS.md#hp4) (Wired to one hub)
- [hprob-harness-dear-and-slow-on-the-subscription](../world/SPECS.md#hprob-harness-dear-and-slow-on-the-subscription) (Agent harness costly and slow on a subscription)
- [hprob-mind-has-two-intakes-wired-by-hand](mind/SPECS.md#hprob-mind-has-two-intakes-wired-by-hand) (Two intakes wired by hand)
- [hprob-the-mind-sees-too-little-or-too-much](#hprob-the-mind-sees-too-little-or-too-much) (The Mind sees too little or too much)

**Ideal ids:**
- [HI1](../SPECS.md#hi1) (The best option for each case is in use)
- [HI4](../SPECS.md#hi4) (Swappable parts)
- [hideal-cheap-fast-harness-with-ideal-context](../SPECS.md#hideal-cheap-fast-harness-with-ideal-context) (Agent work at the lowest cost that does it well)
- [hideal-the-mind-sees-what-the-request-needs](#hideal-the-mind-sees-what-the-request-needs) (The Mind sees what the request needs)

**Metric ids:**
- [metric-the-mind](#metric-for-plan-and-respond-to-a-request)

**Implementations:**
- [mind](mind/SPECS.md#mind) (The Mind)
- [one_record](#plan-and-respond-to-a-requestone_record) (One Record, Read and Written by One Worker)
- [one_request_flow](#plan-and-respond-to-a-requestone_request_flow) (One Request Flow Over the Hub's Operations)

**Interface name:** Reasoning;Host

**Selected:** [one_request_flow](#plan-and-respond-to-a-requestone_request_flow) (One Request Flow Over the Hub's Operations)

**Authoritative metric id:** [metric-the-mind](#metric-for-plan-and-respond-to-a-request)

**Selected by:** promoted 2026-12-26 by esoi select --promote on the solution's own metric: one_request_flow was chosen over mind on the same cases (cases_sha 8129bd00); one_request_flow score 0.862 (26/30 passed) run 2026-12-26 at 2dedf4b9; mind score 0.58 (17/30 passed) run 2026-12-26 at 2dedf4b9; rule: two-sided paired test: one_request_flow is ahead of mind, but it may be chance (0.862 against 0.58; two-sided exact sign test on per-case balanced scores, p=0.585, 30 of 30 cases disagree); more cases would settle it; the cases changed since the two were last compared (which ones, the log of runs here doesn't say); on the earlier cases mind had 19/30 and one_request_flow 26/30

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Tags:** text` to fill one): Tags.

### keep-working-toward-what-matters-beyond-the-request

<!-- esoi-base: name=3a38d5fa approach=bf150695 purpose=78ddd574 description=43a2002b out_of_scope=20e60257 measures_of_success=a66a83b4 milestones=4579413a parameters=903ea500 inputs=72dff8df outputs=673a920d effects=a05c2e34 usage_notes=f636b5a5 problem_ids=ecd73936 ideal_ids=870cd1cc metric_ids=17e64993 implementations=9570cb84 interface_name=a261c3ed selected=9570cb84 authoritative_metric_id=17e64993 milestones_sentence=f0d77e7b -->

> Chosen now: [The Higher Mind](higher_mind/SPECS.md#higher_mind) (it is the one selected).

**Name:** Keep working toward what matters beyond the request

**Approach:** Read Objectives, Long-Term Memory and Guidance for one request and hand the result to the Planner and Critical Thinking.

**Purpose:** Keep the AI working toward what matters beyond the request in front of it.

**Description:** The long view across requests: Long-Term Memory retains and recalls what happened, Objectives holds the live hierarchy of intents and goals, and Guidance gives the Planner an infrequent longer-term nudge.

**Out of scope:** Finding the information a single request needs (Subconscious does that) and planning one request (the Mind does that).

**Measures of success:** The long view survives from one request to the next.

**Milestones:**
- long-view-survives [metric=metric-higher-mind@tier-3]
  - **Sentence:** The long view survives from one request to the next (metric-higher-mind).

**Parameters:** None.

**Inputs:**
- request (a request)
- person (the person)

**Outputs:**
- memory (what the AI remembers)
- objectives (what it is working toward)
- nudge (the nudge it should take)

**Effects:** delegated_calls (reads and writes nothing itself: it calls the entry points of the parts it uses)

**Usage notes:** `hubofhubs.run("keep-working-toward-what-matters-beyond-the-request", {"request": ...})` returns the objectives, the memory and the nudge for a request.

**Problem ids:**
- [hprob-long-view-lost-between-requests](higher_mind/SPECS.md#hprob-long-view-lost-between-requests) (Long view lost between requests)
- [hprob-the-mind-sees-too-little-or-too-much](#hprob-the-mind-sees-too-little-or-too-much) (The Mind sees too little or too much)

**Ideal ids:**
- [hideal-the-long-view-is-kept](#hideal-the-long-view-is-kept) (The long view is kept)

**Metric ids:**
- [metric-higher-mind](#metric-for-keep-working-toward-what-matters-beyond-the-request)

**Implementations:**
- [higher_mind](higher_mind/SPECS.md#higher_mind) (The Higher Mind)

**Interface name:** HigherMind

**Selected:** [higher_mind](higher_mind/SPECS.md#higher_mind) (The Higher Mind)

**Authoritative metric id:** [metric-higher-mind](#metric-for-keep-working-toward-what-matters-beyond-the-request)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Knowledge:** text` to fill one): Knowledge, Tags, Application question, Selected by.

## Implementations

### plan-and-respond-to-a-request:one_record

<!-- esoi-base: name=3a219207 description=5a0b84b0 advantages=f3334c07 disadvantages=c68c04ab artifacts=ca2d24ea solution_id=1796ac8f uses_solution_ids=e9e9bdb7 -->

**Name:** One Record, Read and Written by One Worker

**Description:** Answers a request in one conversation with one model that has the provider's native tool calls. It is given the record of the request; the operations the system offers are its tools, and a closed one is named with why. It calls them until it can answer and writes the reply itself; a change carries the person's own words, and a plain change is answered by its receipt. Code checks the reply for links, DOIs, figures, dates and form, then one model call judges each sentence against the same record and whether part of the request was left out. What is found goes back into the same conversation, and the best version checked is sent. Where a product asks for help with a whole life, a short call first says which kind of message it is (thanks, an order, a plain question); such a message gets its own short brief and few checks. Every other one gets one brief of a few principles, and a second reader, who did not write the reply, says once what would help this person more.

**Advantages:** What was read reaches the reply because the same worker holds both, and the conversation only grows, so the model's prompt cache holds. A plain change costs one model call, a question about records about three (call, reply, check). A product plugs in by offering its operations. Runs on a subscription login or a vendor key.

**Disadvantages:** The record grows with every read. One model has to be good at acting and at writing, so a small one may need a stronger one for either. Not selected and not measured on the metric yet. Attached pictures are not shown to the model. On a subscription login one tool result above 500,000 characters is not passed whole, and a transcript whose process ended is retold as text.

**Artifacts:**
- [hubofhubs/intelligence/mind/one_worker/parts.py](mind/one_worker/parts.py)
- [hubofhubs/intelligence/mind/one_worker/conversation.py](mind/one_worker/conversation.py)
- [hubofhubs/intelligence/mind/one_worker/kind.py](mind/one_worker/kind.py)
- [hubofhubs/intelligence/mind/one_worker/tools.py](mind/one_worker/tools.py)
- [hubofhubs/intelligence/mind/one_worker/check.py](mind/one_worker/check.py)
- [hubofhubs/world/model_plumbing/vendor_model_caller/claude_cli_turns.py](../world/model_plumbing/vendor_model_caller/claude_cli_turns.py)

**Solution id:** [plan-and-respond-to-a-request](#plan-and-respond-to-a-request) (Plan and respond to a request)

**Uses solution ids:**
- [carry-out-a-systems-operations](../body/hands/system_operations/SPECS.md#carry-out-a-systems-operations) (Carry out a system's operations)
- [call-a-vendors-model](../world/model_plumbing/vendor_model_caller/SPECS.md#call-a-vendors-model) (Call a vendor's model)
- [send-model-calls-through-one-path](../world/SPECS.md#send-model-calls-through-one-path) (Send model calls through one path)
- [brief-a-worker-session](../world/model_plumbing/solution_prompts/SPECS.md#brief-a-worker-session) (Brief a worker session)
- [judge-a-claim-against-evidence](critical_thinking/decision_check/SPECS.md#judge-a-claim-against-evidence) (Judge a claim against evidence)
- [judge-response-quality](critical_thinking/response_quality/SPECS.md#judge-response-quality) (Judge response quality)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

### plan-and-respond-to-a-request:one_request_flow

<!-- esoi-base: name=f8dc602c description=6a1db97c advantages=b004b64b disadvantages=1b7faa59 artifacts=73d7367d solution_id=1796ac8f uses_solution_ids=42832533 -->

**Name:** One Request Flow Over the Hub's Operations

**Description:** The front door's answer where the model takes native tool calls. One record of the request goes to one worker on the fast tier, whose tools are what Delegation can hand on: searching, reading the folder, what was prepared, and work another worker carries out. A change passes Gate a Piece first and is refused with its reason when it may not be made. The reply is checked against the record.

**Advantages:** The same request flow a consuming product uses, so a fix to it reaches both. A plain question costs no tool call. What was read reaches the reply because one worker holds both.

**Disadvantages:** Needs a model with native tool calls; without one plan-and-respond-to-a-request:mind answers. No change can be kept for a later yes. Intelligence's standard to meet, guidance and what fell short on an earlier attempt do not reach the worker, since the record of a request has no field for them.

**Artifacts:**
- [hubofhubs/intelligence/mind/one_request_flow.py](mind/one_request_flow.py)
- [hubofhubs/body/hands/system_operations/hub_operations.py](../body/hands/system_operations/hub_operations.py)

**Solution id:** [plan-and-respond-to-a-request](#plan-and-respond-to-a-request) (Plan and respond to a request)

**Uses solution ids:**
- [carry-out-a-systems-operations](../body/hands/system_operations/SPECS.md#carry-out-a-systems-operations) (Carry out a system's operations)
- [call-a-vendors-model](../world/model_plumbing/vendor_model_caller/SPECS.md#call-a-vendors-model) (Call a vendor's model)
- [choose-a-model-for-each-tier](../world/model_plumbing/model_tier_chooser/SPECS.md#choose-a-model-for-each-tier) (Choose a model for each tier)
- [delegate-work-with-its-authority](mind/delegation/SPECS.md#delegate-work-with-its-authority) (Delegate work with its authority)
- [use-the-best-tool-of-each-category](../world/SPECS.md#use-the-best-tool-of-each-category) (Use the best tool of each category)
- [gate-a-piece-before-it-is-handed-on](mind/delegation/SPECS.md#gate-a-piece-before-it-is-handed-on) (Gate a piece before it is handed on)
- [merge-context-into-one-view](mind/context_intake/SPECS.md#merge-context-into-one-view) (Merge context into one view)
- [brief-a-worker-session](../world/model_plumbing/solution_prompts/SPECS.md#brief-a-worker-session) (Brief a worker session)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

## Metrics

### Metric for Think critically about a request

<!-- esoi-base: purpose=15650dfd limitations=13fd8892 cascading_conditionals=17603695 formula=feb34cfb cascading_conditionals_instruction=8eb6e846 cascading_conditionals_pass=3d88b057 cascading_conditionals_when=5ada61f0 solution_ids=86cc1503 measuring_solution_ids=54eff895 ideal_ids=5788c3f5 command=eaafa9eb parent_metric_ids=991da9df -->

**Metric id:** metric-critical-thinking · **Measures:** [think-critically-about-a-request](#think-critically-about-a-request)

**Formula:** [(measurement-harness, 0.2), (scripted-check, 0.2), (when-metrics-are-run, 0.2), (resource-metering, 0.2), (outcome-observation, 0.2)]

> **Measured by:**
>
> - **measurement-harness** ([measurement-harness](../self/integrity/measuring_methods/SPECS.md#measurement-harness))
> - **scripted-check** ([scripted-check](../self/integrity/measuring_methods/SPECS.md#scripted-check))
> - **when-metrics-are-run** ([when-metrics-are-run](../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run))
> - **resource-metering** ([resource-metering](../self/integrity/measuring_methods/SPECS.md#resource-metering))
> - **outcome-observation** ([outcome-observation](../self/integrity/measuring_methods/SPECS.md#outcome-observation))

**Purpose:** Fifteen scripted cases (evaluation/critical_thinking/build_cases.py) with a stub check and a stub attempt: met on the first pass with no loop, met after one or two replans, unmet and unrecoverable (the best response plus what was tried and what is missing), a write that is never offered or accepted, the replan cap and the wall cap respected, and a long job announced exactly once, inline or as the plan for a background follow-up. A private set of badly handled inputs can add one case per input when the environment names it (HUB_POORLY_ANSWERED_INPUTS); none of it is kept in this repository. One number: the share of cases whose summary equals the expected one. Later stages (acceptance cases on a live consumer) rise in fidelity and keep this number. Once judgements carry a stated likelihood on ESOI's think-critically-about-a-request scale, the final stage compares them with the outcomes Goal Completion records, level by level: the share that held at each level against that level's stated likelihood. Cannot see: The first stage uses stubs for the check and the attempt, so it shows the decisions hold, not that a real model finds the missing part.

**Limitations:** Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:**
- idea [kind=idea | scale=default | tier=1]
  - **When:** a new alternative is described: rate its description on the five questions of the scale before it is built
- offline [real=no | gate=all-pass | tier=2]
  - **When:** requests with known answers through a fake model
- one [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **When:** a single real case runs end to end and is hand-read
- staged [sample=sample | real=yes | gate=competitive | max-age-days=90 | tier=4]
  - **When:** a call budget is set and the spend is approved
- whole [sample=full | real=yes | gate=competitive | max-age-days=90 | tier=5]
  - **When:** the staged sample did not decide
- calibration [sample=full | real=yes | tier=final | by=either]
  - **Instruction:** Compare each weighed judgement's stated level with whether it held, and count by level.
  - **Pass:** At each stated level, the share of judgements that held lies within the 90 percent interval of that level's stated likelihood.
  - **When:** judgements weighed by the think-critically-about-a-request scale have recorded outcomes, at least one per stated level

**Solution ids:**
- [think-critically-about-a-request](#think-critically-about-a-request) (Think critically about a request)

**Measuring solution ids:**
- [measurement-harness](../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [scripted-check](../self/integrity/measuring_methods/SPECS.md#scripted-check)
- [when-metrics-are-run](../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)
- [resource-metering](../self/integrity/measuring_methods/SPECS.md#resource-metering)
- [outcome-observation](../self/integrity/measuring_methods/SPECS.md#outcome-observation)

**Ideal ids:**
- [HI1](../SPECS.md#hi1) (The best option for each case is in use)
- [hideal-a-goal-is-pursued-until-met-or-honestly-reported](critical_thinking/SPECS.md#hideal-a-goal-is-pursued-until-met-or-honestly-reported) (A goal is pursued until met or honestly reported)

**Command:** esoi run critical_thinking --impl critical_thinking

**Parent metric ids:**
- [metric-the-intelligence](../SPECS.md#metric-for-turn-a-request-into-a-response)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters.

### Metric for Plan and respond to a request

<!-- esoi-base: purpose=c0523934 limitations=13fd8892 cascading_conditionals=75e1a1ea formula=0099c5fa cascading_conditionals_when=131027c0 solution_ids=1796ac8f measuring_solution_ids=554efb0d ideal_ids=38294d4e command=958925a7 parent_metric_ids=991da9df -->

**Metric id:** metric-the-mind · **Measures:** [plan-and-respond-to-a-request](#plan-and-respond-to-a-request)

**Formula:** [(measurement-harness, 1)]

> **Measured by:**
>
> - **measurement-harness** ([measurement-harness](../self/integrity/measuring_methods/SPECS.md#measurement-harness))

**Purpose:** Answer quality per dollar and per second. Its cases are invented requests, replies and changes whose right verdict is known (evaluation/one_worker): whether a reply that the records contradict is sent back, one that they support is left alone, and a change nobody asked for is not made. Whole requests at the front door, each with a known right answer, compare its implementations (evaluation/front_door). Cannot see: Answer quality per dollar and per second can reward short, cheap answers when quality is judged loosely, and it does not see an answer that is right for the wrong reason.

**Limitations:** Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:**
- idea [kind=idea | scale=default | tier=1]
  - **When:** a new alternative is described: rate its description on the five questions of the scale before it is built
- offline [real=no | gate=all-pass | tier=2]
  - **When:** the registry and tier-selection tests pass
- one [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **When:** a single real case runs end to end and is hand-read
- staged [sample=sample:30 | real=yes | gate=competitive | max-age-days=90 | tier=4]
  - **When:** the tier default is being challenged and the spend is approved

**Solution ids:**
- [plan-and-respond-to-a-request](#plan-and-respond-to-a-request) (Plan and respond to a request)

**Measuring solution ids:**
- [measurement-harness](../self/integrity/measuring_methods/SPECS.md#measurement-harness)

**Ideal ids:**
- [HI1](../SPECS.md#hi1) (The best option for each case is in use)

**Command:** esoi run front_door --impl one_request_flow; PYTHONPATH=. python evaluation/one_worker/try_it.py; PYTHONPATH=. python evaluation/one_worker/reply_cases.py 3; PYTHONPATH=. python evaluation/one_worker/asked_for_cases.py 5; PYTHONPATH=. python evaluation/one_worker/grounded_cases.py 5

**Parent metric ids:**
- [metric-the-intelligence](../SPECS.md#metric-for-turn-a-request-into-a-response)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters.

### Metric for Prepare information for the Mind

<!-- esoi-base: purpose=096da89e limitations=13fd8892 cascading_conditionals=f83242bc formula=898aec96 cascading_conditionals_when=afa344b7 solution_ids=430c9acd measuring_solution_ids=54af77c5 ideal_ids=38294d4e parent_metric_ids=991da9df -->

**Metric id:** metric-the-subconscious · **Measures:** [prepare-information-for-the-mind](#prepare-information-for-the-mind)

**Formula:** [(measurement-harness, 0.5), (reference-set-check, 0.5)]

> **Measured by:**
>
> - **measurement-harness** ([measurement-harness](../self/integrity/measuring_methods/SPECS.md#measurement-harness))
> - **reference-set-check** ([reference-set-check](../self/integrity/measuring_methods/SPECS.md#reference-set-check))

**Purpose:** Right context admitted, nothing from another scope. Draft: no cases or runs exist yet. Cannot see: It sees context admitted and context leaked on the written cases, not context that was never stored or a scope boundary the cases do not exercise.

**Limitations:** Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:**
- idea [kind=idea | scale=default | tier=1]
  - **When:** a new alternative is described: rate its description on the five questions of the scale before it is built
- offline [real=no | gate=all-pass | tier=2]
  - **When:** the admit and exclude cases pass against fake stores
- one [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **When:** a single real case runs end to end and is hand-read
- measured [real=yes | gate=competitive | max-age-days=90 | tier=4]
  - **When:** a call budget is set and the spend is approved

**Solution ids:**
- [prepare-information-for-the-mind](#prepare-information-for-the-mind) (Prepare information for the Mind)

**Measuring solution ids:**
- [measurement-harness](../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [reference-set-check](../self/integrity/measuring_methods/SPECS.md#reference-set-check)

**Ideal ids:**
- [HI1](../SPECS.md#hi1) (The best option for each case is in use)

**Parent metric ids:**
- [metric-the-intelligence](../SPECS.md#metric-for-turn-a-request-into-a-response)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters, Command.

### Metric for Keep working toward what matters beyond the request

<!-- esoi-base: purpose=5bbe7be5 limitations=13fd8892 cascading_conditionals=b138bf67 formula=0099c5fa cascading_conditionals_when=a71a7e86 solution_ids=17d2302d measuring_solution_ids=554efb0d ideal_ids=870cd1cc parent_metric_ids=991da9df -->

**Metric id:** metric-higher-mind · **Measures:** [keep-working-toward-what-matters-beyond-the-request](#keep-working-toward-what-matters-beyond-the-request)

**Formula:** [(measurement-harness, 1)]

> **Measured by:**
>
> - **measurement-harness** ([measurement-harness](../self/integrity/measuring_methods/SPECS.md#measurement-harness))

**Purpose:** The long view survives from one request to the next. Draft: no cases or runs exist yet.

**Limitations:** Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:**
- idea [kind=idea | scale=default | tier=1]
  - **When:** a new alternative is described: rate its specification before it is built
- offline [real=no | gate=all-pass | tier=2]
  - **When:** the arm exists: scripted cases with no model call
- one [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **When:** the offline cases pass: one real case runs end to end and is read by the intent owner

**Solution ids:**
- [keep-working-toward-what-matters-beyond-the-request](#keep-working-toward-what-matters-beyond-the-request) (Keep working toward what matters beyond the request)

**Measuring solution ids:**
- [measurement-harness](../self/integrity/measuring_methods/SPECS.md#measurement-harness)

**Ideal ids:**
- [hideal-the-long-view-is-kept](#hideal-the-long-view-is-kept) (The long view is kept)

**Parent metric ids:**
- [metric-the-intelligence](../SPECS.md#metric-for-turn-a-request-into-a-response)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters, Command.
