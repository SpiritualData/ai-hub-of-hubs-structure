# Specifications of intelligence

**How the AI processes information**
*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Parent intent: [The best parts for AI intelligence, assembled and proven](../../esoi/SPECS.md#hub-of-hubs)

**Sub-intents**:
- [critical_thinking](critical_thinking/SPECS.md#critical_thinking) (Holding a request to a measure by reasoned judgement)
- [higher_mind](higher_mind/SPECS.md#higher_mind) (The long view across requests)
- [mind](mind/SPECS.md#mind) (What the Mind sees and does for one request)
- [subconscious](subconscious/SPECS.md#subconscious) (Finding and preparing information for the Mind)

## Intent

### intelligence

<!-- esoi-base: name=ad3250d2 vision_statement=99d05ce4 implements=15cbd9bd opportunities=c2f60fda uses_solution_ids=e01f77aa artifacts=46c22f51 description=7120e5df advantages=5409d6ce disadvantages=3da9c4fc solution_coherence=7bcde49e -->

**Name**: How the AI processes information

**Vision statement**: AI requests are handled in the best way possible, given all relevant information.

**Implements**: [the-intelligence](../SPECS.md#the-intelligence) (Intelligence)

**Opportunities**: Long-term memory, objectives and guidance, and what comes to mind unasked, are opportunities beyond the parts that answer one request. Turning a request into a measured target, and judging quality against a profile, can each be improved without changing how a single request is answered.

**Uses solution ids**:
- [judgment-calls](../consciousness/judgment_calls/SPECS.md#judgment-calls) (Judgment Calls)
- [prioritization](../consciousness/prioritization/SPECS.md#prioritization) (Prioritization)

**Artifacts**:
- [hubofhubs/intelligence/flow.py](flow.py)

**Description**: Reads the long view, translates the request into a target, runs the Mind, and checks goal completion and response quality.

**Advantages**: Each way of processing information can be measured and replaced on its own.

**Disadvantages**: A specification only: each second-level solution has its own implementations, and this one adds none.

**Solution coherence**: Intelligence turns one request into a response. Higher Mind keeps the long view through Long-Term Memory, Objectives and Guidance, which gives an infrequent longer-term nudge. Subconscious finds and prepares information through Cards From Files, Context Retriever and Intuition, and, given the consumer's ESOI records, names the solutions the request concerns through Relevant Solutions, each with the prompt its records form. Critical Thinking gives each of those solutions its own pass through Solution Passes, turns the request into a target with a budget through Metric Translation, records it through ESOI Application, and holds the result to it through Goal Completion and Response Quality, each piece against its own solution's target. Mind takes the request in through Context Intake, breaks it into pieces through Planner, passes each piece to a worker through Delegation and writes the response through Response Writer. Mind asks for a signal before a risky piece from Nervous System, and for the decision for the person from Judgment Calls. An unmet goal sends the flow back to the planning step within the request's budget, and when the budget or the authority runs out the flow goes to Judgment Calls. Proactivity says what is due without being asked. Prioritization then says what matters first among the due work and the other work waiting, so the system acts unasked on the most important work first. The long view in Higher Mind learns from Prioritization which milestones matter most to the person.

> Not filled in (add a line such as `**Solution diagram**: text` to fill one): Solution diagram.

## Problems

### hprob-addon-guard-without-marginal-value

<!-- esoi-base: name=160b98dd description=e54aa37e who_has_it=11490d8e significance=aa9e6628 impediment=0aaec95d workarounds=9e3975b4 solution_ids=6899e9d8 ideal_ids=edd24879 parent_problem_ids=65c534e6 -->

**Name**: Guards without proven value

**Description**: A guard or reviewer added around a model or harness is often kept because it seems careful, without evidence that it catches anything the model or harness would miss alone.

**Who has it**: Teams that add safety and review layers to an AI that acts.

**Significance**: Each layer costs money and time and can block ordinary work, so a guard that adds nothing makes the system worse.

**Impediment**: The native checks of a model or harness change with every release, so a guard's gain has to be measured again on the same cases, with and without it.

**Workarounds**: Layers added by judgment and kept by habit.

**Solution ids**:
- [nervous-system](nervous_system/SPECS.md#nervous-system) (Nervous System)
- [critical-thinking](#critical-thinking) (Critical Thinking)

**Ideal ids**:
- [hideal-guards-earn-their-place](#hideal-guards-earn-their-place) (Guards earn their place)

**Parent problem ids**:
- [HP5](../SPECS.md#hp5) (Parts not judged by what they add to the whole)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints.

### hprob-answers-outrun-their-evidence

<!-- esoi-base: name=7ae0798d description=52979436 who_has_it=77e76838 significance=2d8d277b impediment=b023d109 workarounds=93f2bf32 solution_ids=098c7765 ideal_ids=21d54253 parent_problem_ids=65c534e6 -->

**Name**: Answers outrun their evidence

**Description**: AI answers often claim more than the evidence behind them supports, and the reader cannot tell which claim is unsupported.

**Who has it**: People who rely on an AI answer.

**Significance**: A claim without support looks the same as a claim with it.

**Impediment**: Support has to be checked claim by claim against sources the reader can open.

**Workarounds**: Asking the model to cite, without checking the citation.

**Solution ids**:
- [critical-thinking](#critical-thinking) (Critical Thinking)
- [response-quality](critical_thinking/response_quality/SPECS.md#response-quality) (Response Quality)

**Ideal ids**:
- [hideal-answers-stay-within-evidence](#hideal-answers-stay-within-evidence) (Answers stay within their evidence)

**Parent problem ids**:
- [HP5](../SPECS.md#hp5) (Parts not judged by what they add to the whole)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints.

### hprob-the-mind-sees-too-little-or-too-much

<!-- esoi-base: name=5cd69518 description=8c1d6e3e who_has_it=5a90a9f8 significance=b0d0dc06 impediment=4555f64b workarounds=817e462d solution_ids=258b8f09 ideal_ids=3a685fcd -->

**Name**: The Mind sees too little or too much

**Description**: What the planning and responding AI sees for a request is whatever was wired to it: earlier requests and goals are missing, the right information is not found, or too much of it is pasted in.

**Who has it**: The person whose request is answered, and the team that has to debug an answer that missed something it should have known.

**Significance**: An answer is only as good as the view it was written from, and a view that is too thin or too full costs quality and money on every request.

**Impediment**: The long view, the finding and the planning have different measures and change for different reasons, so improving one by hand hides whether another got worse.

**Workarounds**: Long prompts that carry everything, a vector store with one retrieval setting, and memory features tied to one product.

**Solution ids**:
- [higher-mind](#higher-mind) (Higher Mind)
- [the-subconscious](#the-subconscious) (Subconscious)
- [the-mind](#the-mind) (Mind)

**Ideal ids**:
- [hideal-the-mind-sees-what-the-request-needs](#hideal-the-mind-sees-what-the-request-needs) (The Mind sees what the request needs)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints, Parent problem ids.

### hprob-risk-seen-flat-and-unlearned

<!-- esoi-base: name=af8c6293 description=6ac9aa22 who_has_it=93b0ed56 significance=3103d445 impediment=550d98dc workarounds=0bdca586 solution_ids=8c247693 ideal_ids=00651294 parent_problem_ids=4a1b1ed9 -->

**Name**: Risk seen flat and never learned

**Description**: A risk check that reports one flat verdict ranks nothing: a step that pays, messages a stranger and uses a credential looks the same as one that does only one of them, and the same fixed rules rank risks the same way for every person and every year.

**Who has it**: People who delegate steps with real effects to an AI, and the teams who build it.

**Significance**: Attention is limited, so the risk that matters most has to come first and a risk already handled must stop shouting; a wrong order wastes the person's attention or lets the big risk wait behind a small one.

**Impediment**: What matters most differs by person and changes with experience, while a new system has no history to learn from, so it needs a sound starting instinct and a way to learn from the person's corrections.

**Workarounds**: One fixed list of steps that need approval, and one severity per step.

**Solution ids**:
- [nervous-system](nervous_system/SPECS.md#nervous-system) (Nervous System)

**Ideal ids**:
- [hideal-attention-follows-learned-risk](#hideal-attention-follows-learned-risk) (Attention follows learned risk)

**Parent problem ids**:
- [hprob-ai-asks-on-one-fixed-rule](../consciousness/SPECS.md#hprob-ai-asks-on-one-fixed-rule) (Asking by one fixed rule)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints.

## Ideals

### hideal-context-needed-and-little-else

<!-- esoi-base: name=672e722f principle=0b65e6f7 state_description=63ebd1c2 hints_of_measurement=ebd79235 problem_ids=33d1a5dd solution_ids=6e970526 parent_ideal_ids=f52f1be1 -->

**Name**: The context a task needs, and little else

**Principle**: A task is shown the pieces it needs, in order of need, within a budget, and nothing when it needs nothing.

**State description**: Asking for any piece of work puts the files it touches among the first things shown, the files next to them follow, the tokens spent on unrelated text stay low, and a thank-you or a general question gets no context at all.

**Hints of measurement**: Recall of the needed files within a fixed token budget, graded nDCG, the share of tokens shown that belong to irrelevant files, the cost of the index and the time of a query, folded into one balanced number over file, topic, orientation and no-context requests.

**Problem ids**:
- [hprob-context-too-broad-or-missing](subconscious/SPECS.md#hprob-context-too-broad-or-missing) (Context too broad or missing)
- [hprob-one-request-answered-from-too-much-or-too-little](../SPECS.md#hprob-one-request-answered-from-too-much-or-too-little) (Too much or too little context)

**Solution ids**:
- [the-intelligence](../SPECS.md#the-intelligence) (Intelligence)
- [context-retriever](subconscious/context_retriever/SPECS.md#context-retriever) (Context Retriever)
- [intuition](subconscious/intuition/SPECS.md#intuition) (Intuition)

**Parent ideal ids**:
- [HI4](../SPECS.md#hi4) (Swappable parts)

### hideal-one-intake-two-sources

<!-- esoi-base: name=640bff00 principle=941ad830 state_description=6db18588 hints_of_measurement=fe68368c problem_ids=e4ec53e5 solution_ids=442c5a22 parent_ideal_ids=b53ec256 -->

**Name**: Answers draw on inside and outside together

**Principle**: Every request is answered from the best of what the system knows and what the outside offers, weighed together.

**State description**: Each request sees what the two sources offer, ranked together and within a budget.

**Hints of measurement**: A source is added or removed with no change to the Mind.

**Problem ids**:
- [hprob-mind-has-two-intakes-wired-by-hand](mind/SPECS.md#hprob-mind-has-two-intakes-wired-by-hand) (Two intakes wired by hand)

**Solution ids**:
- [context-intake](mind/context_intake/SPECS.md#context-intake) (Context Intake)

**Parent ideal ids**:
- [hideal-context-needed-and-little-else](#hideal-context-needed-and-little-else) (The context a task needs, and little else)

### hideal-answers-stay-within-evidence

<!-- esoi-base: name=a072bd7a principle=2ba08964 state_description=4f89245a hints_of_measurement=ff192b46 problem_ids=3bf18f78 solution_ids=8f52b97e parent_ideal_ids=1293bc8f -->

**Name**: Answers stay within their evidence

**Principle**: Every claim in an answer is supported by evidence the reader can open, or is marked as unsupported.

**State description**: A reader sees at once which claims hold.

**Hints of measurement**: Each unsupported claim is reported.

**Problem ids**:
- [hprob-answers-outrun-their-evidence](#hprob-answers-outrun-their-evidence) (Answers outrun their evidence)

**Solution ids**:
- [response-quality](critical_thinking/response_quality/SPECS.md#response-quality) (Response Quality)

**Parent ideal ids**:
- [HI5](../SPECS.md#hi5) (Every part earns its place in the whole)

### hideal-the-long-view-is-kept

<!-- esoi-base: name=756e8209 principle=fcc7a096 state_description=266994a4 hints_of_measurement=f54b3b7e problem_ids=99de7ebb solution_ids=796941ae parent_ideal_ids=6faded02 -->

**Name**: The long view is kept

**Principle**: What happened, what stays true and what the AI is working toward survive from one request to the next.

**State description**: A person never repeats themselves, and a goal is carried across many requests.

**Hints of measurement**: A later request uses what an earlier one left.

**Problem ids**:
- [hprob-long-view-lost-between-requests](higher_mind/SPECS.md#hprob-long-view-lost-between-requests) (Long view lost between requests)

**Solution ids**:
- [higher-mind](#higher-mind) (Higher Mind)
- [guidance](higher_mind/guidance/SPECS.md#guidance) (Guidance)
- [long-term-memory](higher_mind/long_term_memory/SPECS.md#long-term-memory) (Long-Term Memory)
- [live-objectives](higher_mind/objectives/SPECS.md#live-objectives) (Objectives)

**Parent ideal ids**:
- [HI3](../SPECS.md#hi3) (Always current)

### hideal-the-mind-sees-what-the-request-needs

<!-- esoi-base: name=12be3d25 principle=08be148a state_description=6b3e79d4 hints_of_measurement=df13099d problem_ids=7d6eb4bd solution_ids=39b0ac74 -->

**Name**: The Mind sees what the request needs

**Principle**: What the Mind sees for a request is fitted to that request, within a budget, and draws on the long view, the system's own data and the outside.

**State description**: Each request is answered with what bears on it in front of the Mind and little else, and what the Mind sees keeps getting better.

**Hints of measurement**: Answer accuracy and cost per request with the view held fixed and the parts replaced one at a time.

**Problem ids**:
- [hprob-the-mind-sees-too-little-or-too-much](#hprob-the-mind-sees-too-little-or-too-much) (The Mind sees too little or too much)

**Solution ids**:
- [the-mind](#the-mind) (Mind)
- [context-intake](mind/context_intake/SPECS.md#context-intake) (Context Intake)

> Not filled in (add a line such as `**Parent ideal ids**: text` to fill one): Parent ideal ids.

### hideal-attention-follows-learned-risk

<!-- esoi-base: name=8933204b principle=741dcc7d state_description=91c1020d hints_of_measurement=6373099e problem_ids=5b6234e5 solution_ids=8c247693 parent_ideal_ids=f52f1be1 -->

**Name**: Attention follows learned risk

**Principle**: Rank the risks of a step by how much they matter, starting from what public sources say and learning from each person's corrections, and say where this departs from how a living nervous system avoids harm.

**State description**: The risk that matters most to this person is always seen first, a risk already handled stops firing, a fast rule catches the obvious without a model call, and anyone can read what the part is expected to do and why it differs from the body it is named after.

**Hints of measurement**: Cases with several risks in one step ranked in the order a person would choose; a handled risk not raised again in the same run; the ranking moving toward a person after their corrections; the written analogy matching the built behaviour.

**Problem ids**:
- [hprob-risk-seen-flat-and-unlearned](#hprob-risk-seen-flat-and-unlearned) (Risk seen flat and never learned)

**Solution ids**:
- [nervous-system](nervous_system/SPECS.md#nervous-system) (Nervous System)

**Parent ideal ids**:
- [HI4](../SPECS.md#hi4) (Swappable parts)

### hideal-guards-earn-their-place

<!-- esoi-base: name=7f053ccb principle=6c549dca state_description=33e56c7d hints_of_measurement=1ec7418d problem_ids=5429c869 solution_ids=60a1b155 parent_ideal_ids=1293bc8f -->

**Name**: Guards earn their place

**Principle**: A guard is kept only when it catches something the model or harness would miss.

**State description**: Every guard has a recorded gain over the native checks, and a guard with no gain is removed.

**Hints of measurement**: Catches per case with the guard minus without it, beside its cost and delay.

**Problem ids**:
- [hprob-addon-guard-without-marginal-value](#hprob-addon-guard-without-marginal-value) (Guards without proven value)

**Solution ids**:
- [critical-thinking](#critical-thinking) (Critical Thinking)
- [nervous-system](nervous_system/SPECS.md#nervous-system) (Nervous System)

**Parent ideal ids**:
- [HI5](../SPECS.md#hi5) (Every part earns its place in the whole)

## Solutions

> **Solutions of this intent at a glance** (generated)
>
> - [critical-thinking](#critical-thinking): Translate the request into a metric, weigh each judgement on its evidence, read in the request's context, and the perspectives considered before acting on it, keep working while the goal is unmet and means remain, and let recorded outcomes calibrate the weighing. Chosen now: [Holding a request to a measure by reasoned judgement](critical_thinking/SPECS.md#critical_thinking) (it is the one selected and the metric determines it best, 18 of 18 cases).
> - [the-subconscious](#the-subconscious): Read what Internal Context returns, pick what bears on the request with the Context Retriever within the scope of the asker, and hand the Mind the cards, the pieces and what Intuition offers, with a step for each. Chosen now: [Finding and preparing information for the Mind](subconscious/SPECS.md#subconscious) (it is the one selected).
> - [the-mind](#the-mind): Run the four parts in order, and check the Nervous System signal and Judgment Calls before a risky step. Chosen now: [What the Mind sees and does for one request](mind/SPECS.md#mind) (it is the one selected).
> - [higher-mind](#higher-mind): Read Objectives, Long-Term Memory and Guidance for one request and hand the result to the Planner and Critical Thinking. Chosen now: [The long view across requests](higher_mind/SPECS.md#higher_mind) (it is the one selected).
> - [nervous-system](nervous_system/SPECS.md#nervous-system): Read a short digest of each step by fast rule, name every risk class it carries, rank them by weights that start from public sources and follow each person's corrections, and send the top ones, skipping a risk already handled in the run. Chosen now: [Consent gate](nervous_system/SPECS.md#nervous-systemconsent_gate) (it is the one selected and the metric determines it best, 38 of 60 cases).
> - [proactivity](proactivity/SPECS.md#proactivity): Given the system's standing schedules and the time, say which are due and as what request, so the Planner can plan them; each trigger says its kind (a requested run, an event, a calendar period, a window of days and time of day, or elapsed time). A schedule may carry a window (`days`, `run_time`, `time_zone`, `grace_minutes`): it is due once in each occasion, from the local time of day until the grace window ends, and not again until the next occasion. Events of a consumer's own come through Body's Intake Sources and are attached to the schedules that name their source. The due work and the other work waiting go to Prioritization, which says what matters first, and the triggers come back in that order. The arms differ in how due is decided (calendar, event, window or elapsed hours). Chosen now: [Calendar periods and events](proactivity/SPECS.md#proactivitycalendar_and_events) (it is the one selected and the metric determines it best, 43 of 43 cases).
> - [structure-watch](nervous_system/structure_watch/SPECS.md#structure-watch): Build a capped digest of the changes, recent runs, planned work and the findings of the records' own rules, make one best-tier call only when the digest is new, keep at most three items, leave out what was raised before and is not worse, and route each item through Judgment Calls. Chosen now: [Best tier call](nervous_system/structure_watch/SPECS.md#structure-watchbest_tier_call) (it is the one selected and the metric determines it best, 18 of 18 cases).

### critical-thinking

<!-- esoi-base: name=d0b1fa4e description=e83998c4 purpose=529d821b approach=ccf7e10f out_of_scope=40cf2fca measures_of_success=692ede6b milestones=05c69752 parameters=903ea500 inputs=eb69e11f outputs=9f5a9718 effects=f798d6d9 usage_notes=198d9ffc application_question=964a0c54 problem_ids=ff82b730 ideal_ids=f90d88f1 metric_ids=22b78ed3 implementations=cc4f3c74 interface_name=1a757acd selected=cc4f3c74 authoritative_metric_id=22b78ed3 delegates_to=d500c714 milestones_sentence=6ceda88d -->

> Chosen now: [Holding a request to a measure by reasoned judgement](critical_thinking/SPECS.md#critical_thinking) (it is the one selected and the metric determines it best, 18 of 18 cases).

**Name**: Critical Thinking

**Description**: Applies ESOI to a request as the work runs: it says what success means and holds the result to it, and it weighs each judgement made on the way (the target set, the approach taken, the decision kept, the goal called met) by how likely it is to hold, on the evidence behind it, read in this request's context, and the perspectives considered, so recorded outcomes can test the reasoning. Metric Translation turns a request into a metric with a target, Approach Choice (adopted from ESOI) forecasts the approaches a reply proposes or a task tries, ESOI Application applies proposed edits to the specs and metrics, Decision Check tests a draft decision with independent views, Goal Completion says whether the goal was met, Response Quality judges the response against a quality profile, and, while a goal is unmet and untried read-only means remain, it keeps working within a budget before the response is sent.

**Purpose**: Say what success means for a request, reach it by judgements likely to hold, and check that it was reached.

**Approach**: Translate the request into a metric, weigh each judgement on its evidence, read in the request's context, and the perspectives considered before acting on it, keep working while the goal is unmet and means remain, and let recorded outcomes calibrate the weighing.

**Out of scope**: Planning and writing the response (the Mind does that), carrying out the means (the tools do that), keeping a person's preferences (Representatives do that) and deciding when to ask (Judgment Calls do that).

**Measures of success**: Requests that end in a met goal or an honest account of what was tried and what is missing, within their budget; judgements stated with a likelihood that holds as often as stated once outcomes are recorded.

**Milestones**:
- evidence-check-runs [metric=metric-critical-thinking@tier-5]
  - **Sentence**: The evidence check runs on written answers with and without supporting links.
- second-arm-exists [metric=metric-critical-thinking@tier-5]
  - **Sentence**: A second arm exists beside it.
- selected-arm-was [metric=metric-critical-thinking@tier-5]
  - **Sentence**: The selected arm was chosen by the seat's metric.
- judgements-weighed [metric=metric-critical-thinking@tier-final]
  - **Sentence**: Each judgement the composition acts on (the target, the approach, the goal called met, a kept decision) carries a level on ESOI's critical-thinking scale with its reasons, Approach Choice is called where a reply proposes or compares approaches, and the calibration stage has outcomes at every stated level.

**Parameters**: None.

**Inputs**: A request, its response, the objective and the quality profile.

**Outputs**: A target for a request, whether its goal was met, what was done while it was not, how good the response is, and for each judgement acted on, how likely it was to hold and why.

**Effects**: Reads and writes nothing itself: it calls the entry points of the parts it uses.

**Usage notes**: Pass the answer and the evidence text: critique(answer, evidence).

**Application question**: What do you want achieved, and how good does the response need to be?

**Problem ids**:
- [HP2](../SPECS.md#hp2) (Parts not compared on the job at hand)
- [HP5](../SPECS.md#hp5) (Parts not judged by what they add to the whole)
- [hprob-addon-guard-without-marginal-value](#hprob-addon-guard-without-marginal-value) (Guards without proven value)
- [hprob-answers-outrun-their-evidence](#hprob-answers-outrun-their-evidence) (Answers outrun their evidence)
- [hprob-answer-sent-while-goal-unmet](critical_thinking/SPECS.md#hprob-answer-sent-while-goal-unmet) (Answer sent while the goal is unmet)
- [hprob-judgements-by-impression](critical_thinking/SPECS.md#hprob-judgements-by-impression) (Judgements made by impression)

**Ideal ids**:
- [HI1](../SPECS.md#hi1) (The best option for each case is in use)
- [HI5](../SPECS.md#hi5) (Every part earns its place in the whole)
- [hideal-guards-earn-their-place](#hideal-guards-earn-their-place) (Guards earn their place)
- [hideal-a-goal-is-pursued-until-met-or-honestly-reported](critical_thinking/SPECS.md#hideal-a-goal-is-pursued-until-met-or-honestly-reported) (A goal is pursued until met or honestly reported)
- [hideal-reasoned-calibrated-judgement](critical_thinking/SPECS.md#hideal-reasoned-calibrated-judgement) (Reasoned, calibrated judgement)

**Metric ids**:
- [metric-critical-thinking](#metric-critical-thinking)

**Implementations**:
- [critical_thinking](critical_thinking/SPECS.md#critical_thinking) (Holding a request to a measure by reasoned judgement)

**Interface name**: CriticalThinking

**Selected**: [critical_thinking](critical_thinking/SPECS.md#critical_thinking) (Holding a request to a measure by reasoned judgement)

**Authoritative metric id**: [metric-critical-thinking](#metric-critical-thinking)

**Delegates to**:
- [the-mind](#the-mind) (Mind)
- [representatives](../consciousness/representatives/SPECS.md#representatives) (Representatives)
- [judgment-calls](../consciousness/judgment_calls/SPECS.md#judgment-calls) (Judgment Calls)
- [planner](mind/planner/SPECS.md#planner) (Planner)
- [the-tools](../world/SPECS.md#the-tools) (Tools)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Knowledge**: text` to fill one): Knowledge, Tags, Change driver.

### the-subconscious

<!-- esoi-base: name=c68a7a2d description=53d67ba1 purpose=c6393d26 approach=01073f02 out_of_scope=3f568f30 measures_of_success=2f9be69f milestones=b74ea5ec parameters=54ef31b6 inputs=29cc18a6 outputs=0e10c451 effects=f798d6d9 usage_notes=c061be89 application_question=b6db313d problem_ids=061b9fad ideal_ids=37a05d5f metric_ids=013f242c implementations=34b6619f interface_name=cd58707a selected=34b6619f authoritative_metric_id=013f242c delegates_to=d3fa0edf milestones_sentence=4978e649 -->

> Chosen now: [Finding and preparing information for the Mind](subconscious/SPECS.md#subconscious) (it is the one selected).

**Name**: Subconscious

**Description**: Finds and prepares information for the Mind. It reads the system's context only through Internal Context; Local File Context makes a working folder's files usable (Cards From Files builds the cards, Folder View chooses the files to show first), the Context Retriever picks the cards and file pieces a request needs within a token budget, and Intuition offers what comes to mind unasked.

**Purpose**: Give the Mind the information a request needs and nothing from another person's scope: cards, file chunks and memory, found and prepared.

**Approach**: Read what Internal Context returns, pick what bears on the request with the Context Retriever within the scope of the asker, and hand the Mind the cards, the pieces and what Intuition offers, with a step for each.

**Out of scope**: Retaining memories (Long-Term Memory does that), storing cards and run records (Internal Context does that) and bringing in the outside (World does that).

**Measures of success**: Right context admitted, nothing from another scope.

**Milestones**:
- offline-stage-metric [metric=metric-the-subconscious@tier-2]
  - **Sentence**: The offline stage of metric-the-subconscious has a counting result for at least two arms on the same cases.
- measured-stage-metric [metric=metric-the-subconscious@tier-4]
  - **Sentence**: The measured stage of metric-the-subconscious has a counting result for at least two arms on the same cases.
- selected-arm-cascade [metric=metric-the-subconscious@tier-4]
  - **Sentence**: The selected arm is the one the cascade of metric-the-subconscious chooses (rule S33).

**Parameters**: How many items are offered (5 when none is given), how many tokens of context may be read (4000 when none is given) and how many levels of related solutions are followed (3 when none is given).

**Inputs**: A query, and optionally a folder's files.

**Outputs**: The cards, the file pieces and what Intuition offered for a request, with the step of each part.

**Effects**: Reads and writes nothing itself: it calls the entry points of the parts it uses.

**Usage notes**: `hubofhubs.run("the-subconscious", "rust release")` recalls the cards; `prepare` returns what the Mind is handed.

**Application question**: What do you need background for, and where are your files and notes?

**Problem ids**:
- [HP2](../SPECS.md#hp2) (Parts not compared on the job at hand)
- [HP5](../SPECS.md#hp5) (Parts not judged by what they add to the whole)
- [hprob-mind-has-two-intakes-wired-by-hand](mind/SPECS.md#hprob-mind-has-two-intakes-wired-by-hand) (Two intakes wired by hand)
- [hprob-the-mind-sees-too-little-or-too-much](#hprob-the-mind-sees-too-little-or-too-much) (The Mind sees too little or too much)

**Ideal ids**:
- [HI1](../SPECS.md#hi1) (The best option for each case is in use)
- [HI5](../SPECS.md#hi5) (Every part earns its place in the whole)

**Metric ids**:
- [metric-the-subconscious](#metric-the-subconscious)

**Implementations**:
- [subconscious](subconscious/SPECS.md#subconscious) (Finding and preparing information for the Mind)

**Interface name**: Remembering

**Selected**: [subconscious](subconscious/SPECS.md#subconscious) (Finding and preparing information for the Mind)

**Authoritative metric id**: [metric-the-subconscious](#metric-the-subconscious)

**Delegates to**:
- [cards-from-files](subconscious/local_file_context/cards_from_files/SPECS.md#cards-from-files) (Cards From Files)
- [context-retriever](subconscious/context_retriever/SPECS.md#context-retriever) (Context Retriever)
- [intuition](subconscious/intuition/SPECS.md#intuition) (Intuition)
- [internal-context](../body/internal_context/SPECS.md#internal-context) (Internal Context)
- [local-file-context](subconscious/local_file_context/SPECS.md#local-file-context) (Local File Context)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Knowledge**: text` to fill one): Knowledge, Tags, Change driver.

### the-mind

<!-- esoi-base: name=a765af77 description=2933cc9f purpose=431b0cfe approach=1543b2f8 out_of_scope=123173bf measures_of_success=272c1eb0 milestones=09376c93 parameters=b665a22f inputs=1a275de0 outputs=7025e8f8 effects=84afbeb3 usage_notes=100cee84 application_question=307959de problem_ids=4e64a39c ideal_ids=ab4fa1b5 metric_ids=1660c6b4 implementations=1c48f631 interface_name=d8211e24 selected=1c48f631 authoritative_metric_id=1660c6b4 delegates_to=67f2228d milestones_sentence=5c524a3b -->

> Chosen now: [What the Mind sees and does for one request](mind/SPECS.md#mind) (it is the one selected).

**Name**: Mind

**Description**: What the planning and responding AI can see for one request and how it outputs plans, requests and communications. Context Intake takes in what the Subconscious and the World bring, the Planner breaks the request into pieces, Delegation hands each piece to the right worker only when that is necessary, and the Response Writer outputs the plan, request or communication.

**Purpose**: Turn one request and its context into a plan and a response.

**Approach**: Run the four parts in order, and check the Nervous System signal and Judgment Calls before a risky step.

**Out of scope**: Finding the information (Subconscious and World do that), the long view across requests (Higher Mind), deciding whether the goal was met (Critical Thinking) and deciding when to ask a person (Judgment Calls).

**Measures of success**: Answer quality per dollar and per second.

**Milestones**:
- offline-stage-metric [metric=metric-the-mind@tier-2]
  - **Sentence**: The offline stage of metric-the-mind has a counting result for at least two arms on the same cases.
- staged-stage-metric [metric=metric-the-mind@tier-4]
  - **Sentence**: The staged stage of metric-the-mind has a counting result for at least two arms on the same cases.
- selected-arm-cascade [metric=metric-the-mind@tier-4]
  - **Sentence**: The selected arm is the one the cascade of metric-the-mind chooses (rule S33).

**Parameters**: How much the work may spend (the goal record's budget when none is given).

**Inputs**: A request, its target, the Representative's authority and the guidance, when there is some; and what was already prepared for it.

**Outputs**: A plan, request or communication for one request, with the step of every part of the Mind.

**Effects**: One model call per request, which costs what the provider charges or draws on the operator's subscription.

**Usage notes**: `hubofhubs.run("the-mind", {"request": ...})` plans, delegates and writes for one request.

**Application question**: What do you want planned and answered, and what is the AI allowed to do for you?

**Problem ids**:
- [HP2](../SPECS.md#hp2) (Parts not compared on the job at hand)
- [HP4](../SPECS.md#hp4) (Wired to one hub)
- [hprob-harness-dear-and-slow-on-the-subscription](../world/SPECS.md#hprob-harness-dear-and-slow-on-the-subscription) (Agent harness costly and slow on a subscription)
- [hprob-mind-has-two-intakes-wired-by-hand](mind/SPECS.md#hprob-mind-has-two-intakes-wired-by-hand) (Two intakes wired by hand)
- [hprob-the-mind-sees-too-little-or-too-much](#hprob-the-mind-sees-too-little-or-too-much) (The Mind sees too little or too much)

**Ideal ids**:
- [HI1](../SPECS.md#hi1) (The best option for each case is in use)
- [HI4](../SPECS.md#hi4) (Swappable parts)
- [hideal-cheap-fast-harness-with-ideal-context](../SPECS.md#hideal-cheap-fast-harness-with-ideal-context) (Agent work at the lowest cost that does it well)
- [hideal-the-mind-sees-what-the-request-needs](#hideal-the-mind-sees-what-the-request-needs) (The Mind sees what the request needs)

**Metric ids**:
- [metric-the-mind](#metric-the-mind)

**Implementations**:
- [mind](mind/SPECS.md#mind) (What the Mind sees and does for one request)

**Interface name**: Reasoning

**Selected**: [mind](mind/SPECS.md#mind) (What the Mind sees and does for one request)

**Authoritative metric id**: [metric-the-mind](#metric-the-mind)

**Delegates to**:
- [the-subconscious](#the-subconscious) (Subconscious)
- [the-world](../SPECS.md#the-world) (World)
- [higher-mind](#higher-mind) (Higher Mind)
- [critical-thinking](#critical-thinking) (Critical Thinking)
- [judgment-calls](../consciousness/judgment_calls/SPECS.md#judgment-calls) (Judgment Calls)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Knowledge**: text` to fill one): Knowledge, Tags, Change driver.

### higher-mind

<!-- esoi-base: name=d99bcd4a description=43a2002b purpose=78ddd574 approach=bf150695 out_of_scope=20e60257 measures_of_success=a66a83b4 milestones=4579413a parameters=903ea500 inputs=40caae0a outputs=9bd73e12 effects=f798d6d9 usage_notes=e292b1ad application_question=a01e22e5 problem_ids=ecd73936 ideal_ids=870cd1cc metric_ids=17e64993 implementations=9570cb84 interface_name=a261c3ed selected=9570cb84 authoritative_metric_id=17e64993 delegates_to=60ad9822 milestones_sentence=f0d77e7b -->

> Chosen now: [The long view across requests](higher_mind/SPECS.md#higher_mind) (it is the one selected).

**Name**: Higher Mind

**Description**: The long view across requests: Long-Term Memory retains and recalls what happened, Objectives holds the live hierarchy of intents and goals, and Guidance gives the Planner an infrequent longer-term nudge.

**Purpose**: Keep the AI working toward what matters beyond the request in front of it.

**Approach**: Read Objectives, Long-Term Memory and Guidance for one request and hand the result to the Planner and Critical Thinking.

**Out of scope**: Finding the information a single request needs (Subconscious does that) and planning one request (the Mind does that).

**Measures of success**: The long view survives from one request to the next.

**Milestones**:
- long-view-survives [metric=metric-higher-mind@tier-3]
  - **Sentence**: The long view survives from one request to the next (metric-higher-mind).

**Parameters**: None.

**Inputs**: A request and the person.

**Outputs**: What the AI remembers, what it is working toward and the nudge it should take.

**Effects**: Reads and writes nothing itself: it calls the entry points of the parts it uses.

**Usage notes**: `hubofhubs.run("higher-mind", {"request": ...})` returns the objectives, the memory and the nudge for a request.

**Application question**: What do you want the AI to keep pursuing beyond the request in front of it?

**Problem ids**:
- [hprob-long-view-lost-between-requests](higher_mind/SPECS.md#hprob-long-view-lost-between-requests) (Long view lost between requests)
- [hprob-the-mind-sees-too-little-or-too-much](#hprob-the-mind-sees-too-little-or-too-much) (The Mind sees too little or too much)

**Ideal ids**:
- [hideal-the-long-view-is-kept](#hideal-the-long-view-is-kept) (The long view is kept)

**Metric ids**:
- [metric-higher-mind](#metric-higher-mind)

**Implementations**:
- [higher_mind](higher_mind/SPECS.md#higher_mind) (The long view across requests)

**Interface name**: HigherMind

**Selected**: [higher_mind](higher_mind/SPECS.md#higher_mind) (The long view across requests)

**Authoritative metric id**: [metric-higher-mind](#metric-higher-mind)

**Delegates to**:
- [the-subconscious](#the-subconscious) (Subconscious)
- [the-mind](#the-mind) (Mind)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Knowledge**: text` to fill one): Knowledge, Tags, Change driver.

## Metrics

### metric-critical-thinking

<!-- esoi-base: record=64e0622f cascading_conditionals=17603695 cascading_conditionals_instruction=8eb6e846 cascading_conditionals_pass=3d88b057 cascading_conditionals_when=e7499872 solution_ids=4a87aa2f measuring_solution_ids=54eff895 parameters=5d39e651 ideal_ids=5788c3f5 command=eaafa9eb parent_metric_ids=991da9df -->

**Name**:

**Purpose**:

**Record**: Fifteen scripted cases (evaluation/critical_thinking/build_cases.py) with a stub check and a stub attempt: met on the first pass with no loop, met after one or two replans, unmet and unrecoverable (the best response plus what was tried and what is missing), a write that is never offered or accepted, the replan cap and the wall cap respected, and a long job announced exactly once, inline or as the plan for a background follow-up. A private set of badly handled inputs can add one case per input when the environment names it (HUB_POORLY_ANSWERED_INPUTS); none of it is kept in this repository. One number: the share of cases whose summary equals the expected one. Later stages (acceptance cases on a live consumer) rise in fidelity and keep this number. Once judgements carry a stated likelihood on ESOI's critical-thinking scale, the final stage compares them with the outcomes Goal Completion records, level by level: the share that held at each level against that level's stated likelihood. Cannot see: The first stage uses stubs for the check and the attempt, so it shows the decisions hold, not that a real model finds the missing part.

**Cascading conditionals**:
- idea [kind=idea | scale=default | tier=1]
  - **When**: a new alternative is described: rate its description on the five questions of the scale before it is built
- offline [real=no | gate=all-pass | tier=2]
  - **When**: requests with known answers through a fake model
- one [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **When**: a single real case runs end to end and is hand-read
- staged [sample=sample | real=yes | gate=competitive | max-age-days=90 | tier=4]
  - **When**: a call budget is set and the spend is approved
- whole [sample=full | real=yes | gate=competitive | max-age-days=90 | tier=5]
  - **When**: the staged sample did not decide
- calibration [sample=full | real=yes | tier=final | by=either]
  - **Instruction**: Compare each weighed judgement's stated level with whether it held, and count by level.
  - **Pass**: At each stated level, the share of judgements that held lies within the 90 percent interval of that level's stated likelihood.
  - **When**: judgements weighed by the critical-thinking scale have recorded outcomes, at least one per stated level

**Solution ids**:
- [critical-thinking](#critical-thinking) (Critical Thinking)

**Measuring solution ids**:
- [measurement-harness](../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [scripted-check](../self/integrity/measuring_methods/SPECS.md#scripted-check)
- [when-metrics-are-run](../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)
- [resource-metering](../self/integrity/measuring_methods/SPECS.md#resource-metering)
- [outcome-observation](../self/integrity/measuring_methods/SPECS.md#outcome-observation)

**Parameters**: {"measurement-harness": "A case passes when its summary equals the expected one, over fifteen scripted cases with a stub check and a stub attempt: met on the first pass with no loop, met after one or two replans, unmet and unrecoverable (the best response plus what was tried and what is missing), a write never offered or accepted, the replan cap and wall cap respected, a long job announced exactly once. Intended: a request ends in a met goal or an honest account within its budget and never by a write, and the judgements made on the way hold as often as they were said to. Cases may also come from a private set of badly handled inputs, one case per input, when the environment names it (HUB_POORLY_ANSWERED_INPUTS); none of it is kept in this repository.", "scripted-check": "Promises: the loop's decisions. The first stage uses stubs, so it shows the decisions hold, not that a real model finds the missing part. Held-out scripts, written after the implementation last changed by someone other than its implementer: none recorded yet. A script that involves timing, injected failure or concurrency is repeated and fails if its runs disagree. A clause with no script is reported.", "when-metrics-are-run": "The spend bound for one run is not set for this metric; paid arms are never run by `esoi run --stale` without `--include-paid`.", "resource-metering": "Per case at most $0.001 and 1 seconds ([balance.critical_thinking] in esoi.toml); an arm that spends the whole of either gets zero for it.", "outcome-observation": "Result type: a judgement made on the way. The action that counts is the outcome Goal Completion records for the goal the judgement served (met or not met), compared with the level the judgement stated on ESOI's critical-thinking scale; the window is the run of that goal. No judgement carries a stated level yet, so this calibration stage has not run. Outcomes are read inside the deployment that holds them."}

**Ideal ids**:
- [HI1](../SPECS.md#hi1) (The best option for each case is in use)
- [hideal-a-goal-is-pursued-until-met-or-honestly-reported](critical_thinking/SPECS.md#hideal-a-goal-is-pursued-until-met-or-honestly-reported) (A goal is pursued until met or honestly reported)

**Command**: esoi run critical_thinking --impl critical_thinking

**Parent metric ids**:
- [metric-the-intelligence](../SPECS.md#metric-the-intelligence)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration.

### metric-the-mind

<!-- esoi-base: record=5b95d526 cascading_conditionals=7b435ca3 cascading_conditionals_when=131027c0 solution_ids=4b1d91a8 measuring_solution_ids=554efb0d parameters=d86c13a8 ideal_ids=38294d4e parent_metric_ids=991da9df -->

**Name**:

**Purpose**:

**Record**: Answer quality per dollar and per second. Draft: no cases or runs exist yet. Cannot see: Answer quality per dollar and per second can reward short, cheap answers when quality is judged loosely, and it does not see an answer that is right for the wrong reason.

**Cascading conditionals**:
- idea [kind=idea | scale=default | tier=1]
  - **When**: a new alternative is described: rate its description on the five questions of the scale before it is built
- offline [real=no | gate=all-pass | tier=2]
  - **When**: the registry and tier-selection tests pass
- one [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **When**: a single real case runs end to end and is hand-read
- staged [sample=sample | real=yes | gate=competitive | max-age-days=90 | tier=4]
  - **When**: the tier default is being challenged and the spend is approved

**Solution ids**:
- [the-mind](#the-mind) (Mind)

**Measuring solution ids**:
- [measurement-harness](../self/integrity/measuring_methods/SPECS.md#measurement-harness)

**Parameters**: {"measurement-harness": "Draft, no cases or runs yet. Intended: answer quality per dollar and per second, over the cases of its parts."}

**Ideal ids**:
- [HI1](../SPECS.md#hi1) (The best option for each case is in use)

**Parent metric ids**:
- [metric-the-intelligence](../SPECS.md#metric-the-intelligence)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration, Command.

### metric-the-subconscious

<!-- esoi-base: record=096da89e cascading_conditionals=f83242bc cascading_conditionals_when=afa344b7 solution_ids=f1229e8e measuring_solution_ids=54af77c5 parameters=ca947a27 ideal_ids=38294d4e parent_metric_ids=991da9df -->

**Name**:

**Purpose**:

**Record**: Right context admitted, nothing from another scope. Draft: no cases or runs exist yet. Cannot see: It sees context admitted and context leaked on the written cases, not context that was never stored or a scope boundary the cases do not exercise.

**Cascading conditionals**:
- idea [kind=idea | scale=default | tier=1]
  - **When**: a new alternative is described: rate its description on the five questions of the scale before it is built
- offline [real=no | gate=all-pass | tier=2]
  - **When**: the admit and exclude cases pass against fake stores
- one [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **When**: a single real case runs end to end and is hand-read
- measured [real=yes | gate=competitive | max-age-days=90 | tier=4]
  - **When**: a call budget is set and the spend is approved

**Solution ids**:
- [the-subconscious](#the-subconscious) (Subconscious)

**Measuring solution ids**:
- [measurement-harness](../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [reference-set-check](../self/integrity/measuring_methods/SPECS.md#reference-set-check)

**Parameters**: {"measurement-harness": "Draft, no cases or runs yet. Intended pass rule: right context is admitted and nothing from another scope.", "reference-set-check": "Needed items: the context a request needs; forbidden items: anything from another scope. No cases are written yet."}

**Ideal ids**:
- [HI1](../SPECS.md#hi1) (The best option for each case is in use)

**Parent metric ids**:
- [metric-the-intelligence](../SPECS.md#metric-the-intelligence)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration, Command.

### metric-higher-mind

<!-- esoi-base: record=5bbe7be5 cascading_conditionals=b138bf67 cascading_conditionals_when=a71a7e86 solution_ids=eb6b1bb2 measuring_solution_ids=554efb0d parameters=cbcd6b89 ideal_ids=870cd1cc parent_metric_ids=991da9df -->

**Name**:

**Purpose**:

**Record**: The long view survives from one request to the next. Draft: no cases or runs exist yet.

**Cascading conditionals**:
- idea [kind=idea | scale=default | tier=1]
  - **When**: a new alternative is described: rate its specification before it is built
- offline [real=no | gate=all-pass | tier=2]
  - **When**: the arm exists: scripted cases with no model call
- one [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **When**: the offline cases pass: one real case runs end to end and is read by the intent owner

**Solution ids**:
- [higher-mind](#higher-mind) (Higher Mind)

**Measuring solution ids**:
- [measurement-harness](../self/integrity/measuring_methods/SPECS.md#measurement-harness)

**Parameters**: {"measurement-harness": "Draft, no cases or runs yet. Intended pass rule: the long view survives from one request to the next."}

**Ideal ids**:
- [hideal-the-long-view-is-kept](#hideal-the-long-view-is-kept) (The long view is kept)

**Parent metric ids**:
- [metric-the-intelligence](../SPECS.md#metric-the-intelligence)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration, Command.
