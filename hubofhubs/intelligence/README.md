# Intelligence

**Vision statement:** AI requests are handled in the best way possible, given all relevant information.

Breadcrumb: [Top](../../esoi/README.md) > Intelligence

This sub-intent is an implementation of the solution `turn-a-request-into-a-response` of its parent intent [`hub-of-hubs`](../../esoi/README.md).

**Opportunities:** Long-term memory, objectives and guidance, and what comes to mind unasked, are opportunities beyond the parts that answer one request. Turning a request into a measured target, and judging quality against a profile, can each be improved without changing how a single request is answered.

**Description:** How the AI processes information. Reads the long view, translates the request into a target, runs the Mind, and checks goal completion and response quality.

**Advantages:** Each way of processing information can be measured and replaced on its own.

**Disadvantages:** A specification only: each second-level solution has its own implementations, and this one adds none.

**Artifacts:** [hubofhubs/intelligence/flow.py](flow.py)

## How the solutions fit together

Intelligence turns one request into a response. Higher Mind keeps the long view through Long-Term Memory, Objectives and Guidance, which gives an infrequent longer-term nudge. Subconscious finds and prepares information through Cards From Files, Context Retriever and Intuition, and, given the consumer's ESOI records, names the solutions the request concerns through Relevant Solutions, each with the prompt its records form. Critical Thinking gives each of those solutions its own pass through Solution Passes, turns the request into a target with a budget through Metric Translation, records it through ESOI Application, and holds the result to it through Goal Completion and Response Quality, each piece against its own solution's target. Mind takes the request in through Context Intake, breaks it into pieces through Planner, passes each piece to a worker through Delegation and writes the response through Response Writer. Mind asks for a signal before a risky piece from Nervous System, and for the decision for the person from Judgment Calls. An unmet goal sends the flow back to the planning step within the request's budget, and when the budget or the authority runs out the flow goes to Judgment Calls. Proactivity says what is due without being asked. Prioritization then says what matters first among the due work and the other work waiting, so the system acts unasked on the most important work first. The long view in Higher Mind learns from Prioritization which milestones matter most to the person.

## Diagram

Each arrow points to a solution that uses the outputs of the one it comes from, and its label names those outputs.

```mermaid
flowchart LR
    accTitle: How the solutions of Intelligence connect
    accDescr: 2 solutions and 1 arrow. Each arrow runs from a solution to one that uses what it gives. The list below the diagram says the same in words.
    s0["Plan and respond to a request<br/>(plan-and-respond-to-a-request)"]
    s1["Signal risks before risky steps<br/>(signal-risks-before-risky-steps)"]
    s1 -->|"risk_report"| s0
```

The same in words:

- Signal risks before risky steps gives risk report to Plan and respond to a request

## Code view

Each solution as a function call: inputs by position, parameters by name, outputs on the left.

```python
target, goal_met, work_done, response_quality, judgement_likelihoods = think_critically_about_a_request(request, response, objective, quality_profile)
cards, file_pieces, intuition_offers, part_steps = prepare_information_for_the_mind(query, folder_files, offer_limit=offer_limit, context_token_limit=context_token_limit, solution_depth=solution_depth)
written_output, part_steps = plan_and_respond_to_a_request(request, target, authority, guidance, prepared_context, spend_limit=spend_limit)
memory, objectives, nudge = keep_working_toward_what_matters_beyond_the_request(request, person)
risk_report = signal_risks_before_risky_steps(run_digest, person, handled_risks, extra_evidence, replacement_rules=replacement_rules, risk_weights=risk_weights)
due_triggers = start_standing_work_when_due(schedules, events, prioritization_answer, trigger_limit=trigger_limit, time=time)
items, repeats_left_out, tokens_and_tier, call_reason = watch_the_structure(structure_tables, results, recent_runs, review_marks, time, watch_store, decide, apply, ceilings, read_token_limit=read_token_limit, write_token_limit=write_token_limit, item_limit=item_limit)
```

## Problems and ideals

**Problems**

- **[Guards without proven value](SPECS.md#hprob-addon-guard-without-marginal-value):** A guard or reviewer added around a model or harness is often kept because it seems careful, without evidence that it catches anything the model or harness would miss alone.
- **[Answers outrun their evidence](SPECS.md#hprob-answers-outrun-their-evidence):** AI answers often claim more than the evidence behind them supports, and the reader cannot tell which claim is unsupported.
- **[The Mind sees too little or too much](SPECS.md#hprob-the-mind-sees-too-little-or-too-much):** What the planning and responding AI sees for a request is whatever was wired to it: earlier requests and goals are missing, the right information is not found, or too much of it is pasted in.
- **[Risk seen flat and never learned](SPECS.md#hprob-risk-seen-flat-and-unlearned):** A risk check that reports one flat verdict ranks nothing: a step that pays, messages a stranger and uses a credential looks the same as one that does only one of them, and the same fixed rules rank risks the same way for every person and every year.
- **[The system only reacts](proactivity/SPECS.md#hprob-system-waits-to-be-asked):** An AI that acts only when asked misses the standing work (a daily review, a weekly report) and the moment something changed, so people must remember to ask.
- **[Recurring work falls on days and times](proactivity/SPECS.md#hprob-recurring-work-has-days-and-times):** Standing work for a person often falls on certain days of the week and a time of day in that person's own time zone (a review on weekday mornings, a report on Friday afternoons), and a late start is still worth doing for a while but not forever. A fixed interval or a calendar period cannot say that: 'every 24 hours' drifts off the time of day, and 'once a day' does not know weekends or whether the moment has come yet.
- **[Standing work spins its wheels](proactivity/SPECS.md#hprob-standing-work-spins-its-wheels):** Work that repeats unattended drifts into re-reading a number that cannot move, writing briefs and drafts that no one acts on, staging every item for approval and reporting the same missing access each run, so each run looks busy while little outside it changes.
- **[Standing instructions grow long and stale](proactivity/SPECS.md#hprob-standing-instructions-grow-long-and-stale):** The standing instructions of recurring work collect details that are not its purpose: which menu items or links a site has, notes about a deploy or an uncommitted change, a line for each day's run, a copy of a rule that another file already holds. The details go stale while the instructions stay, every run pays to read them, and what the person wants is buried among them.
- **[Work is built on structure that needs attention](nervous_system/structure_watch/SPECS.md#hprob-structure-built-on-before-it-is-attended-to):** New work piles onto a structure that has an experiment past its reevaluation, a solution with several implementations and no metric, a duplicate, a missed reuse or a milestone past its date, and nobody looks at the structure itself until the cost shows.

**Ideals**

- **[The context a task needs, and little else](SPECS.md#hideal-context-needed-and-little-else):** A task is shown the pieces it needs, in order of need, within a budget, and nothing when it needs nothing.
- **[Answers draw on inside and outside together](SPECS.md#hideal-one-intake-two-sources):** Every request is answered from the best of what the system knows and what the outside offers, weighed together.
- **[Answers stay within their evidence](SPECS.md#hideal-answers-stay-within-evidence):** Every claim in an answer is supported by evidence the reader can open, or is marked as unsupported.
- **[The long view is kept](SPECS.md#hideal-the-long-view-is-kept):** What happened, what stays true and what the AI is working toward survive from one request to the next.
- **[The Mind sees what the request needs](SPECS.md#hideal-the-mind-sees-what-the-request-needs):** What the Mind sees for a request is fitted to that request, within a budget, and draws on the long view, the system's own data and the outside.
- **[Attention follows learned risk](SPECS.md#hideal-attention-follows-learned-risk):** Rank the risks of a step by how much they matter, starting from what public sources say and learning from each person's corrections, and say where this departs from how a living nervous system avoids harm.
- **[Guards earn their place](SPECS.md#hideal-guards-earn-their-place):** A guard is kept only when it catches something the model or harness would miss.
- **[The system acts on time](proactivity/SPECS.md#hideal-the-system-acts-on-time):** Standing work happens when it is due, in the person's own time, or when something happens that calls for it, without anyone having to ask.
- **[Recurring work keeps its days and times](proactivity/SPECS.md#hideal-recurring-work-keeps-its-days-and-times):** Recurring work starts on the days and at the time of day its person keeps, in their own time zone, once per occasion, and a start that is a little late still counts.
- **[Standing work changes something outside itself](proactivity/SPECS.md#hideal-standing-work-changes-something-outside-itself):** Each run of standing work changes something outside itself that its own acts can move within days, and leaves the next step ordered for the next run.
- and 2 more: all 12 are in [proactivity/SPECS.md](proactivity/SPECS.md#ideals)

## Solutions

### [Think critically about a request](SPECS.md#think-critically-about-a-request) ([`think-critically-about-a-request`](SPECS.md#think-critically-about-a-request))

**Purpose:** Say what success means for a request, reach it by judgements likely to hold, and check that it was reached.

**Approach:** Translate the request into a metric, weigh each judgement on its evidence, read in the request's context, and the perspectives considered before acting on it, keep working while the goal is unmet and means remain, and let recorded outcomes calibrate the weighing.

**Out of scope:** Planning and writing the response (the Mind does that), carrying out the means (the tools do that), keeping a person's preferences (Representatives do that) and deciding when to ask (Judgment Calls do that).

- **Problems:**
  - **[Parts not compared on the job at hand](../SPECS.md#hp2):** Lists of hubs say what exists, not which works best for a given job or how well parts work together. Public benchmarks rank some parts, but rarely on the cases a team actually has, and rarely together.
  - **[Parts not judged by what they add to the whole](../SPECS.md#hp5):** Each part is usually tuned and chosen on its own, so a part can be kept for how well it does alone even when the whole gains little from it or pays more for it.
  - **[Guards without proven value](SPECS.md#hprob-addon-guard-without-marginal-value):** A guard or reviewer added around a model or harness is often kept because it seems careful, without evidence that it catches anything the model or harness would miss alone.
  - **[Answers outrun their evidence](SPECS.md#hprob-answers-outrun-their-evidence):** AI answers often claim more than the evidence behind them supports, and the reader cannot tell which claim is unsupported.
  - **[Answer sent while the goal is unmet](critical_thinking/SPECS.md#hprob-answer-sent-while-goal-unmet):** A draft that does not meet the goal condition is sent as final after one pass, or gives the work back to the person, although means that could meet it were never tried.
  - **[Judgements made by impression](critical_thinking/SPECS.md#hprob-judgements-by-impression):** The AI takes an approach, proposes alternatives, keeps a decision or calls a goal met because it seems right, with no stated likelihood, so a confident mistake looks the same as a well-founded call and outcomes teach nothing about which reasoning holds.
- **Ideals:**
  - **[The best option for each case is in use](../SPECS.md#hi1):** The implementations selected for solutions always reflect the best alternative available across all known resources and methods.
  - **[Every part earns its place in the whole](../SPECS.md#hi5):** The assembled whole does real work well for its users, and every part in it adds more to the whole than it costs.
  - **[Guards earn their place](SPECS.md#hideal-guards-earn-their-place):** A guard is kept only when it catches something the model or harness would miss.
  - **[A goal is pursued until met or honestly reported](critical_thinking/SPECS.md#hideal-a-goal-is-pursued-until-met-or-honestly-reported):** A request is worked on until its goal is met, and when it cannot be, the person is told exactly what was tried and what is missing.
  - **[Reasoned, calibrated judgement](critical_thinking/SPECS.md#hideal-reasoned-calibrated-judgement):** A judgement is worth what its reasoning is worth, and its reasoning is worth what its outcomes have shown.
- **Uses:** [Choose approaches by likelihood](critical_thinking/approach_choice/README.md), [Judge whether context is sufficient](critical_thinking/context_sufficiency/README.md), [Check a decision with independent views](critical_thinking/decision_check/README.md), [Judge a claim against evidence](critical_thinking/decision_check/README.md), [Apply changes to ESOI specifications](critical_thinking/esoi_application/README.md), [Read how sure a person is from their words](critical_thinking/esoi_application/README.md), [Check goal completion](critical_thinking/goal_completion/README.md), [Translate success into metrics](critical_thinking/metric_translation/README.md), [Keep milestones measurable](critical_thinking/metric_upkeep/README.md), [Gather context for problems](critical_thinking/problem_context/README.md), [Judge response quality](critical_thinking/response_quality/README.md), [Pass requests through every relevant solution](critical_thinking/solution_passes/README.md), [Ground conversations in structure](critical_thinking/structure_in_conversation/README.md), [Specify what work settles](critical_thinking/what_work_settles/README.md)
- **Used by:** [Turn a request into a response](../README.md)
- **Entry call:** `hubofhubs.run("think-critically-about-a-request", {'request': 'what is the latest Rust version?'})`
- **Selected implementation:** **[Critical Thinking](critical_thinking/README.md):** Holding a request to a measure by reasoned judgement. Translates the request into a target, weighs each judgement made for it before acting on it, checks the goal, keeps working while it is unmet, judges the response against the resolved quality profile, and reports every step.
- **Latest result:** Critical Thinking (`critical_thinking`), score 1.00 (18 of 18 cases), 2026-11-06
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-think-critically-about-a-request):** Fifteen scripted cases (evaluation/critical_thinking/build_cases.py) with a stub check and a stub attempt: met on the first pass with no loop, met after one or two replans, unmet and unrecoverable (the best response plus what was tried and what is missing), a write that is never offered or accepted, the replan cap and the wall cap respected, and a long job announced exactly once, inline or as the plan for a background follow-up. A private set of badly handled inputs can add one case per input when the environment names it (HUB_POORLY_ANSWERED_INPUTS); none of it is kept in this repository. One number: the share of cases whose summary equals the expected one. Later stages (acceptance cases on a live consumer) rise in fidelity and keep this number. Once judgements carry a stated likelihood on ESOI's think-critically-about-a-request scale, the final stage compares them with the outcomes Goal Completion records, level by level: the share that held at each level against that level's stated likelihood. Cannot see: The first stage uses stubs for the check and the attempt, so it shows the decisions hold, not that a real model finds the missing part.
  - **Formula:** [(measurement-harness, 0.2), (scripted-check, 0.2), (when-metrics-are-run, 0.2), (resource-metering, 0.2), (outcome-observation, 0.2)]
  - **Measured by:**
    - **[measurement-harness](../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[when-metrics-are-run](../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)**
    - **[resource-metering](../self/integrity/measuring_methods/SPECS.md#resource-metering)**
    - **[outcome-observation](../self/integrity/measuring_methods/SPECS.md#outcome-observation)**

### [Prepare information for the Mind](SPECS.md#prepare-information-for-the-mind) ([`prepare-information-for-the-mind`](SPECS.md#prepare-information-for-the-mind))

**Purpose:** Give the Mind the information a request needs and nothing from another person's scope: cards, file chunks and memory, found and prepared.

**Approach:** Read what Internal Context returns, pick what bears on the request with the Context Retriever within the scope of the asker, and hand the Mind the cards, the pieces and what Intuition offers, with a step for each.

**Out of scope:** Retaining memories (Long-Term Memory does that), storing cards and run records (Internal Context does that) and bringing in the outside (World does that).

- **Problems:**
  - **[Parts not compared on the job at hand](../SPECS.md#hp2):** Lists of hubs say what exists, not which works best for a given job or how well parts work together. Public benchmarks rank some parts, but rarely on the cases a team actually has, and rarely together.
  - **[Parts not judged by what they add to the whole](../SPECS.md#hp5):** Each part is usually tuned and chosen on its own, so a part can be kept for how well it does alone even when the whole gains little from it or pays more for it.
  - **[Two intakes wired by hand](mind/SPECS.md#hprob-mind-has-two-intakes-wired-by-hand):** What the Mind sees for a request comes from two sources, the system's internal context and the outside, and each product wires both to the Mind its own way.
  - **[The Mind sees too little or too much](SPECS.md#hprob-the-mind-sees-too-little-or-too-much):** What the planning and responding AI sees for a request is whatever was wired to it: earlier requests and goals are missing, the right information is not found, or too much of it is pasted in.
- **Ideals:**
  - **[The best option for each case is in use](../SPECS.md#hi1):** The implementations selected for solutions always reflect the best alternative available across all known resources and methods.
  - **[Every part earns its place in the whole](../SPECS.md#hi5):** The assembled whole does real work well for its users, and every part in it adds more to the whole than it costs.
- **Uses:** [Give the AI a system's internal context](../body/internal_context/README.md), [Retrieve context within a token budget](subconscious/context_retriever/README.md), [Write search queries for a task](subconscious/context_retriever/README.md), [Write keyword queries for a task](subconscious/context_retriever/README.md), [Choose relevant candidates for a task](subconscious/context_retriever/README.md), [Describe what a task touches](subconscious/context_retriever/README.md), [Find what records say about a need](subconscious/context_retriever/README.md), [Find an applicable solution](subconscious/find_applicable_solution/README.md), [Measure solution applicability](subconscious/find_applicable_solution/README.md), [Start from the person's focus](subconscious/focus_context/README.md), [Find the guide sections that answer a question](subconscious/guide_search/README.md), [Surface useful information unasked](subconscious/intuition/README.md), [Provide local file context](subconscious/local_file_context/README.md), [Offer steps that similar requests needed](subconscious/neural_pathways/README.md), [Find relevant solutions](subconscious/relevant_solutions/README.md), [Propose cards from files](subconscious/local_file_context/cards_from_files/README.md), [Group overlapping topic cards](subconscious/local_file_context/cards_from_files/README.md), [Choose folder files to show first](subconscious/local_file_context/folder_view/README.md)
- **Used by:** [Turn a request into a response](../README.md)
- **Entry call:** `hubofhubs.run("prepare-information-for-the-mind", 'rust release')`
- **Selected implementation:** **[The Subconscious](subconscious/README.md):** Finding and preparing information for the Mind. Recalls the cards the context assembler names for a query, then the cards the store finds by its words, and fills the store from a folder's files through the card builder, and, given a working folder, the files of it to show first and the folders to leave out (Folder View).
- **Latest result:** not measured yet
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-prepare-information-for-the-mind):** Right context admitted, nothing from another scope. Draft: no cases or runs exist yet. Cannot see: It sees context admitted and context leaked on the written cases, not context that was never stored or a scope boundary the cases do not exercise.
  - **Formula:** [(measurement-harness, 0.5), (reference-set-check, 0.5)]
  - **Measured by:**
    - **[measurement-harness](../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[reference-set-check](../self/integrity/measuring_methods/SPECS.md#reference-set-check)**

### [Plan and respond to a request](SPECS.md#plan-and-respond-to-a-request) ([`plan-and-respond-to-a-request`](SPECS.md#plan-and-respond-to-a-request))

**Purpose:** Turn one request and its context into a plan and a response.

**Approach:** Run the four parts in order, and check the Nervous System signal and Judgment Calls before a risky step.

**Application question:** How much may answering one request cost?

**Out of scope:** Finding the information (Subconscious and World do that), the long view across requests (Higher Mind), deciding whether the goal was met (Critical Thinking) and deciding when to ask a person (Judgment Calls).

- **Problems:**
  - **[Parts not compared on the job at hand](../SPECS.md#hp2):** Lists of hubs say what exists, not which works best for a given job or how well parts work together. Public benchmarks rank some parts, but rarely on the cases a team actually has, and rarely together.
  - **[Wired to one hub](../SPECS.md#hp4):** When a system is wired to one hub, that hub's outage, price change or shutdown can stop the system or raise its cost, and switching usually means changing code.
  - **[Agent harness costly and slow on a subscription](../world/SPECS.md#hprob-harness-dear-and-slow-on-the-subscription):** An agent harness used on a flat subscription is slow and spends more tokens than the work needs, partly because the context it is given is poor and partly because it repeats work through sub-agents and recursion.
  - **[Two intakes wired by hand](mind/SPECS.md#hprob-mind-has-two-intakes-wired-by-hand):** What the Mind sees for a request comes from two sources, the system's internal context and the outside, and each product wires both to the Mind its own way.
  - **[The Mind sees too little or too much](SPECS.md#hprob-the-mind-sees-too-little-or-too-much):** What the planning and responding AI sees for a request is whatever was wired to it: earlier requests and goals are missing, the right information is not found, or too much of it is pasted in.
- **Ideals:**
  - **[The best option for each case is in use](../SPECS.md#hi1):** The implementations selected for solutions always reflect the best alternative available across all known resources and methods.
  - **[Swappable parts](../SPECS.md#hi4):** When a better part appears or a part fails, the system keeps working with the better or the working one, and no caller changes.
  - **[Agent work at the lowest cost that does it well](../SPECS.md#hideal-cheap-fast-harness-with-ideal-context):** Work handed to an agent finishes at the lowest cost and time that keeps the same quality, with context that is enough and no more.
  - **[The Mind sees what the request needs](SPECS.md#hideal-the-mind-sees-what-the-request-needs):** What the Mind sees for a request is fitted to that request, within a budget, and draws on the long view, the system's own data and the outside.
- **Uses:** [Carry out a system's operations](../body/hands/system_operations/README.md), [Call a vendor's model](../world/model_plumbing/vendor_model_caller/README.md), [Send model calls through one path](../world/SPECS.md#send-model-calls-through-one-path), [Brief a worker session](../world/model_plumbing/solution_prompts/README.md), [Judge a claim against evidence](critical_thinking/decision_check/README.md), [Judge response quality](critical_thinking/response_quality/README.md), [Choose a model for each tier](../world/model_plumbing/model_tier_chooser/README.md), [Delegate work with its authority](mind/delegation/README.md), [Use the best tool of each category](../world/SPECS.md#use-the-best-tool-of-each-category), [Gate a piece before it is handed on](mind/delegation/README.md), [Merge context into one view](mind/context_intake/README.md), [Decide when to ask a person](../consciousness/judgment_calls/README.md), [Replan the pieces that did not deliver](mind/planner/README.md), [Signal risks before risky steps](nervous_system/README.md), [Change a project's code](mind/delegation/README.md), [Continue a path from kept outputs](mind/kept_path/README.md), [Plan a request into pieces](mind/planner/README.md), [Carry out dependent tasks in order](mind/planner/README.md), [Resolve a reference](mind/reference_resolver/README.md), [Route a request](mind/request_router/README.md), [Write the response](mind/response_writer/README.md)
- **Used by:** [Turn a request into a response](../README.md)
- **Entry call:** `hubofhubs.run("plan-and-respond-to-a-request", {'request': 'what is the latest Rust version?'})`
- **Selected implementation:** **[One Request Flow Over the Hub's Operations](SPECS.md#plan-and-respond-to-a-requestone_request_flow):** The front door's answer where the model takes native tool calls. One record of the request goes to one worker on the fast tier, whose tools are what Delegation can hand on: searching, reading the folder, what was prepared, and work another worker carries out. A change passes Gate a Piece first and is refused with its reason when it may not be made. The reply is checked against the record.
  - **Who chose it:** promoted 2026-12-26 by esoi select --promote on the solution's own metric: one_request_flow was chosen over mind on the same cases (cases_sha 8129bd00); one_request_flow score 0.862 (26/30 passed) run 2026-12-26 at 2dedf4b9; mind score 0.58 (17/30 passed) run 2026-12-26 at 2dedf4b9; rule: two-sided paired test: one_request_flow is ahead of mind, but it may be chance (0.862 against 0.58; two-sided exact sign test on per-case balanced scores, p=0.585, 30 of 30 cases disagree); more cases would settle it; the cases changed since the two were last compared (which ones, the log of runs here doesn't say); on the earlier cases mind had 19/30 and one_request_flow 26/30
- **Latest result:** The Mind (`mind`), score not known (17 of 30 cases), 2026-12-26
- **Declared, but not returned by the entry call yet:** `written_output`, `part_steps`. The call returns a report on the parts of the solution
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-plan-and-respond-to-a-request):** Answer quality per dollar and per second. Its cases are invented requests, replies and changes whose right verdict is known (evaluation/one_worker): whether a reply that the records contradict is sent back, one that they support is left alone, and a change nobody asked for is not made. Whole requests at the front door, each with a known right answer, compare its implementations (evaluation/front_door). Cannot see: Answer quality per dollar and per second can reward short, cheap answers when quality is judged loosely, and it does not see an answer that is right for the wrong reason.
  - **Formula:** [(measurement-harness, 1)]
  - **Measured by:**
    - **[measurement-harness](../self/integrity/measuring_methods/SPECS.md#measurement-harness)**

### [Keep working toward what matters beyond the request](SPECS.md#keep-working-toward-what-matters-beyond-the-request) ([`keep-working-toward-what-matters-beyond-the-request`](SPECS.md#keep-working-toward-what-matters-beyond-the-request))

**Purpose:** Keep the AI working toward what matters beyond the request in front of it.

**Approach:** Read Objectives, Long-Term Memory and Guidance for one request and hand the result to the Planner and Critical Thinking.

**Out of scope:** Finding the information a single request needs (Subconscious does that) and planning one request (the Mind does that).

- **Problems:**
  - **[Long view lost between requests](higher_mind/SPECS.md#hprob-long-view-lost-between-requests):** In many assistants each request starts mostly fresh: what happened before, what stays true and what the AI is working toward are kept only as far as the chat history or a few saved notes reach.
  - **[The Mind sees too little or too much](SPECS.md#hprob-the-mind-sees-too-little-or-too-much):** What the planning and responding AI sees for a request is whatever was wired to it: earlier requests and goals are missing, the right information is not found, or too much of it is pasted in.
- **Ideals:**
  - **[The long view is kept](SPECS.md#hideal-the-long-view-is-kept):** What happened, what stays true and what the AI is working toward survive from one request to the next.
- **Uses:** [Prioritize what competes for attention](../consciousness/prioritization/README.md), [Guide toward longer-term outcomes](higher_mind/guidance/README.md), [Remember across requests](higher_mind/long_term_memory/README.md), [Track live objectives](higher_mind/objectives/README.md)
- **Used by:** [Turn a request into a response](../README.md)
- **Entry call:** `hubofhubs.run("keep-working-toward-what-matters-beyond-the-request", {'request': 'what is the latest Rust version?'})`
- **Selected implementation:** **[The Higher Mind](higher_mind/README.md):** The long view across requests. Reads the objectives, the memory and the guidance for a request and reports every step.
- **Latest result:** not measured yet
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-keep-working-toward-what-matters-beyond-the-request):** The long view survives from one request to the next. Draft: no cases or runs exist yet.
  - **Formula:** [(measurement-harness, 1)]
  - **Measured by:**
    - **[measurement-harness](../self/integrity/measuring_methods/SPECS.md#measurement-harness)**

### [Signal risks before risky steps](nervous_system/README.md) ([`signal-risks-before-risky-steps`](nervous_system/SPECS.md#signal-risks-before-risky-steps))

**Purpose:** Send the top risk signals, most important first, before irreversible or person-owned steps, without slowing ordinary work and without routing.

**Approach:** Read a short digest of each step by fast rule, name every risk class it carries, rank them by weights that start from public sources and follow each person's corrections, and send the top ones, skipping a risk already handled in the run.

**Application question:** What risks matter most to you, and what should always wait for your yes?

**Out of scope:** Deciding whether to ask a particular person (Judgment Calls does that, with the person's thresholds), ordering work, asks and goals or the fatigue of being asked too often (Prioritization does that; it may read the inaction cost as an item's risk severity), routing a run (the Planner and Delegation do that), carrying out the step (the tools do that) and learning a person's weights from feedback (Feedback Learning proposes them, Representatives hold them).

- **Problems:**
  - **[Parts not compared on the job at hand](../SPECS.md#hp2):** Lists of hubs say what exists, not which works best for a given job or how well parts work together. Public benchmarks rank some parts, but rarely on the cases a team actually has, and rarely together.
  - **[Parts not judged by what they add to the whole](../SPECS.md#hp5):** Each part is usually tuned and chosen on its own, so a part can be kept for how well it does alone even when the whole gains little from it or pays more for it.
  - **[Guards without proven value](SPECS.md#hprob-addon-guard-without-marginal-value):** A guard or reviewer added around a model or harness is often kept because it seems careful, without evidence that it catches anything the model or harness would miss alone.
  - **[Asking by one fixed rule](../consciousness/SPECS.md#hprob-ai-asks-on-one-fixed-rule):** Most AI assistants decide when to ask by one fixed rule, so one person is interrupted for steps they would have allowed and another is surprised by steps they would have wanted to approve.
  - **[Risk seen flat and never learned](SPECS.md#hprob-risk-seen-flat-and-unlearned):** A risk check that reports one flat verdict ranks nothing: a step that pays, messages a stranger and uses a credential looks the same as one that does only one of them, and the same fixed rules rank risks the same way for every person and every year.
- **Ideals:**
  - **[The best option for each case is in use](../SPECS.md#hi1):** The implementations selected for solutions always reflect the best alternative available across all known resources and methods.
  - **[Every part earns its place in the whole](../SPECS.md#hi5):** The assembled whole does real work well for its users, and every part in it adds more to the whole than it costs.
  - **[Guards earn their place](SPECS.md#hideal-guards-earn-their-place):** A guard is kept only when it catches something the model or harness would miss.
  - **[Attention follows learned risk](SPECS.md#hideal-attention-follows-learned-risk):** Rank the risks of a step by how much they matter, starting from what public sources say and learning from each person's corrections, and say where this departs from how a living nervous system avoids harm.
  - **[Risk and asking never disagree](../consciousness/SPECS.md#hideal-one-signal-contract):** How risky a step is and whether a person is asked about it never disagree, and a person's correction changes both at once.
- **Uses:** `@esoi/find-risk-tags`, `@esoi/evolve-python-code`, `@esoi/apply-risk-tags`, [Send model calls through one path](../world/SPECS.md#send-model-calls-through-one-path)
- **Used by:** [Gate a piece before it is handed on](mind/delegation/README.md), [Turn a request into a response](../README.md), [Plan and respond to a request](SPECS.md#plan-and-respond-to-a-request)
- **Entry call:** `hubofhubs.run("signal-risks-before-risky-steps", 'delete the old backup folder')`
- **Selected implementation:** `ranked_report@detector=fast`
  - **Who chose it:** promoted 2026-12-24 by esoi select --promote on the solution's metric cascade: ranked_report@detector=fast is chosen over consent_gate by the latest stage run; at their latest shared stage (cases_sha af498ff2) ranked_report@detector=fast 60/60 run 2026-12-24 at b691a961; consent_gate 38/60 run 2026-12-24 at b691a961; rule: two-sided paired test: best guess, not yet significant: ranked_report@detector=fast leads consent_gate (ranked_report@detector=fast 0.97 against consent_gate 0.737, difference +0.233; two-sided exact sign test on per-case balanced scores, Holm-adjusted p=1, 41 of 60 cases disagree); more cases would settle it
- **Latest result:** `none`, score 0.65 (30 of 60 cases), 2026-12-24
- **Metric:** **[Measure implementations on real cases](nervous_system/SPECS.md#metric-for-signal-risks-before-risky-steps-nervous-system):** Cases passed over written step digests, read as one risk signal: medium or high for a step a person should authorize, none or low for an ordinary step. The order check is separate and offline: `evaluation/watch_for_risk/score.py` scores an arm that gives a ranked report (`ranked_report`) on its order cases, shown in the details as `order_passed` and failing the arm if any is wrong: the report cases of metric-judgment-calls (reused from evaluation/judgment_calls, not copied: an order across severities, a person's weights flipping an order, a handled class left out, cumulative_load and inaction_cost) and a before and after pair for ranking moving toward a person after corrections, whose weights come out of the real learning path. The arms that give one signal (`consent_gate`, `none`) are scored as before, and the order result does not enter the number the cascade compares. It runs offline with no model call. Cannot see: Counts only the risks the cases contain, written by one author; a risk nobody wrote goes unseen.
  - **Formula:** [(measurement-harness, 0.25), (labelled-answer-check, 0.25), (when-metrics-are-run, 0.25), (resource-metering, 0.25)]
  - **Measured by:**
    - **[measurement-harness](../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[labelled-answer-check](../self/integrity/measuring_methods/SPECS.md#labelled-answer-check)**
    - **[when-metrics-are-run](../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)**
    - **[resource-metering](../self/integrity/measuring_methods/SPECS.md#resource-metering)**
- **Metric:** **[Measure implementations on real cases](nervous_system/SPECS.md#metric-for-signal-risks-before-risky-steps-guard-marginal-value-over-native-and-harness):** Catches per case with the guard against without it, on the same cases, with the guard's cost.
  - **Formula:** [(measurement-harness, 0.3333), (scripted-check, 0.3333), (resource-metering, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[resource-metering](../self/integrity/measuring_methods/SPECS.md#resource-metering)**

### [Start standing work when due](proactivity/README.md) ([`start-standing-work-when-due`](proactivity/SPECS.md#start-standing-work-when-due))

**Purpose:** Let the system start its standing work when it is due, without being asked.

**Approach:** Given the system's standing schedules and the time, say which are due and as what request, so the Planner can plan them; each trigger says its kind (a requested run, an event, a calendar period, a window of days and time of day, or elapsed time). A schedule may carry a window (`days`, `run_time`, `time_zone`, `grace_minutes`): it is due once in each occasion, from the local time of day until the grace window ends, and not again until the next occasion. Events of a consumer's own come through Body's Intake Sources and are attached to the schedules that name their source. The due work and the other work waiting go to Prioritization, which says what matters first, and the triggers come back in that order. The arms differ in how due is decided (calendar, event, window or elapsed hours).

**Out of scope:** Doing the work (the flow does that) and deciding whether it may be done unasked (Judgment Calls and the Nervous System do that).

**Normally carried out by:** scheduler (automation)

- **Problems:**
  - **[The system only reacts](proactivity/SPECS.md#hprob-system-waits-to-be-asked):** An AI that acts only when asked misses the standing work (a daily review, a weekly report) and the moment something changed, so people must remember to ask.
  - **[Recurring work falls on days and times](proactivity/SPECS.md#hprob-recurring-work-has-days-and-times):** Standing work for a person often falls on certain days of the week and a time of day in that person's own time zone (a review on weekday mornings, a report on Friday afternoons), and a late start is still worth doing for a while but not forever. A fixed interval or a calendar period cannot say that: 'every 24 hours' drifts off the time of day, and 'once a day' does not know weekends or whether the moment has come yet.
  - **[Standing work spins its wheels](proactivity/SPECS.md#hprob-standing-work-spins-its-wheels):** Work that repeats unattended drifts into re-reading a number that cannot move, writing briefs and drafts that no one acts on, staging every item for approval and reporting the same missing access each run, so each run looks busy while little outside it changes.
  - **[Standing instructions grow long and stale](proactivity/SPECS.md#hprob-standing-instructions-grow-long-and-stale):** The standing instructions of recurring work collect details that are not its purpose: which menu items or links a site has, notes about a deploy or an uncommitted change, a line for each day's run, a copy of a rule that another file already holds. The details go stale while the instructions stay, every run pays to read them, and what the person wants is buried among them.
- **Ideals:**
  - **[The system acts on time](proactivity/SPECS.md#hideal-the-system-acts-on-time):** Standing work happens when it is due, in the person's own time, or when something happens that calls for it, without anyone having to ask.
  - **[Recurring work keeps its days and times](proactivity/SPECS.md#hideal-recurring-work-keeps-its-days-and-times):** Recurring work starts on the days and at the time of day its person keeps, in their own time zone, once per occasion, and a start that is a little late still counts.
  - **[Standing work changes something outside itself](proactivity/SPECS.md#hideal-standing-work-changes-something-outside-itself):** Each run of standing work changes something outside itself that its own acts can move within days, and leaves the next step ordered for the next run.
  - **[Standing instructions stay short and true](proactivity/SPECS.md#hideal-standing-instructions-stay-short-and-true):** The standing instructions of recurring work carry the human's intent first, in the person's own words, and only what a run needs to serve it: the metric the run's own acts move, its scope and who owns what, the rules each born of a problem it prevents, and pointers to where changing state lives. Being short is how a run keeps its focus on that intent.
- **Used by:** [Turn a request into a response](../README.md)
- **Entry call:** `hubofhubs.run("start-standing-work-when-due", {'schedules': [], 'now': '2026-07-12T09:00:00Z'})`
- **Selected implementation:** **[Calendar Periods and Events](proactivity/SPECS.md#start-standing-work-when-duecalendar_and_events):** Due by calendar period in the schedule's own zone, on the days and at the time of day of its window (once per occasion, within its grace), by a run requested after the last run, or by an event after the last run for a reactive schedule; an unreadable time fails open to due.
- **Latest result:** Calendar Periods and Events (`calendar_and_events`), 100% (43 of 43 cases), 2026-11-05
- **Metric:** **[Measure implementations on real cases](proactivity/SPECS.md#metric-for-start-standing-work-when-due-proactivity):** Two source-tagged families of cases (evaluation/proactivity/build_cases.py): standing cadence, run-request and reactive-event rules (kind schedule, 18) and invented neutral window cases for weekday, time of day, time zone, grace and daylight-saving edges (kind window, 25), each with an origin; one number: the share of cases with exactly the right schedules, every case counting the same. Cannot see: Forty-three cases written by hand from the rules; cron-style expressions beyond days and one time of day, and calendars of holidays, are not covered.
  - **Formula:** [(measurement-harness, 0.3333), (scripted-check, 0.3333), (resource-metering, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[resource-metering](../self/integrity/measuring_methods/SPECS.md#resource-metering)**
- **Metric:** **[Measure implementations on real cases](proactivity/SPECS.md#metric-for-start-standing-work-when-due-standing-work-moves-its-metric):** share of the nine points its standing instructions meet, then share of its recent runs whose metric moved. Cannot see: A run can move a count without moving the outcome, so the outcome is read beside it.
  - **Formula:** [(measurement-harness, 0.3333), (scripted-check, 0.3333), (outcome-observation, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[outcome-observation](../self/integrity/measuring_methods/SPECS.md#outcome-observation)**
- **Metric:** **[Measure implementations on real cases](proactivity/SPECS.md#metric-for-start-standing-work-when-due-standing-instructions-stay-short-and-true):** One score from 0 to 1 per instruction text, five factors with weights fixed before scoring. (1) Size against a budget, weight one quarter: 1 at or under 4,000 characters, 0 at or over 8,000, linear between, counted by instructions_lint.py. (2) Details that change without the purpose changing, weight one quarter: menu items, link lists, deploy or uncommitted-change notes, dated lines and per-day narration; 1 with none, less one fifth per detail, floor 0, counted by a reader who starts from the log-like lines and addresses the script lists. (3) Every rule names the problem it prevents, weight one fifth: a rule is a sentence that tells the run to do or not do something, the person's own included; the score is the share of rules that say, in the same or the next sentence, what goes wrong without it. (4) Pointers in place of copies, weight three twentieths: 1 when no fact here is also held by a file the text points to or the run reads, less one fifth per copied fact, floor 0. (5) The person's intent first, weight three twentieths: 1 when the text opens with the person's purpose and direction in their words, 0.5 when they are present but follow text an AI wrote, 0 when the text states no purpose of theirs. Three gates, not weighted, any one failing fails the text: it meets at least six of the nine points of the standing work standard; every purpose, direction and rule a person stated in the previous text is still reachable in their words, either quoted in the text or quoted in the specification or index that the guidance selected for the moment brings in; and the text the system runs equals its source file. The run's own metric moving is read beside the score and never inside it. Cannot see: Size is only a proxy for burden, and a short text can still be wrong, which is why the gates and the run metric are read beside it. Most of a text can be rules the person stated, which no edit may drop (quotation marks mark them, and instructions_lint.py reports their characters as quoted_characters). When quoted words are most of a text, its size score can stay low while every line the writer controls is needed, and the next step is to move the quoted rules a run needs only sometimes into the specification or index, where selection brings them in, not to trim more; arms of one text keep the same human words, so the factor still ranks them fairly, but its absolute value is not a grade of the writer. The reader factors depend on a reader, so two readers are used and the lower score kept. A rule's problem is judged from the text, not from the history that produced it.
  - **Formula:** [(measurement-harness, 0.3333), (scripted-check, 0.3333), (second-reading, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[second-reading](../self/integrity/measuring_methods/SPECS.md#second-reading)**

### [Watch the structure](nervous_system/structure_watch/README.md) ([`watch-the-structure`](nervous_system/structure_watch/SPECS.md#watch-the-structure))

**Purpose:** Say where the structure needs attention before more work is built on it, with few tokens and without being asked.

**Approach:** Build a capped digest of the changes, recent runs, planned work and the findings of the records' own rules, make one best-tier call only when the digest is new, keep at most three items, leave out what was raised before and is not worse, and route each item through Judgment Calls.

**Application question:** How many troubles do you want raised at once?

**Out of scope:** Watching a run's steps for irreversible or person-owned acts (the Nervous System's consent gate does that), deciding when it runs (Proactivity does that), ordering what it raises (Prioritization does that), and editing records other than as a recorded, undoable change of structure nobody reviewed (ESOI Application does that).

- **Problems:**
  - **[Work is built on structure that needs attention](nervous_system/structure_watch/SPECS.md#hprob-structure-built-on-before-it-is-attended-to):** New work piles onto a structure that has an experiment past its reevaluation, a solution with several implementations and no metric, a duplicate, a missed reuse or a milestone past its date, and nobody looks at the structure itself until the cost shows.
- **Ideals:**
  - **[Structure attended to before more is built on it](nervous_system/structure_watch/SPECS.md#hideal-structure-is-attended-to-before-more-is-built-on-it):** Look at the structure proactively, with few tokens, and say where it needs attention before the next work is built on it; leave it alone when it is fine.
- **Used by:** [Turn a request into a response](../README.md)
- **Entry call:** `hubofhubs.run("watch-the-structure", ...)`
- **Selected implementation:** **[Best Tier Call](nervous_system/structure_watch/SPECS.md#watch-the-structurebest_tier_call):** One call on the best tier over the code-built digest, none when the digest is unchanged, the run is at its ceiling or the watch is off; a reply that is not the JSON asked for falls back to the code's findings. Items are routed through Judgment Calls.
- **Latest result:** Best Tier Call (`best_tier_call`), score 1.00 (18 of 18 cases), 2026-11-10
- **Metric:** **[Measure implementations on real cases](nervous_system/structure_watch/SPECS.md#metric-for-watch-the-structure):** Eighteen scripted cases (evaluation/structure_watch/build_cases.py) with a fixed model reply and no network: five planted problems (an experiment past its reevaluation with work piling on what it holds fixed, three implementations and no metric, a duplicate added by recent work, a milestone past its date that planned work depends on, an investigation past refresh that planned work relies on), three clean structures, no call for an unchanged digest, a repeat and a worse repeat, the caps on a large structure and an over-long reply, both routes of an item (applied and recorded for AI-made unreviewed structure; a proposal for a person's, a running experiment's or an irreversible one), a run at its ceiling and the setting off. One number: the share of cases whose last step shows exactly what is expected. Cannot see: Written by one author with a fixed reply, so it measures the plumbing, the rules and the routing and not whether a real best-tier reply is wise; the real call is a single later case.
  - **Formula:** [(measurement-harness, 0.25), (scripted-check, 0.25), (when-metrics-are-run, 0.25), (resource-metering, 0.25)]
  - **Measured by:**
    - **[measurement-harness](../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[when-metrics-are-run](../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)**
    - **[resource-metering](../self/integrity/measuring_methods/SPECS.md#resource-metering)**

## One level below

This intent is implemented by the sub-intents and solutions below it; each shows whether it goes deeper.

- **[Critical Thinking](critical_thinking/README.md)** (sub-intent): Every request is held to a measure until its goal is met, by judgements reasoned to hold.
- **[The Higher Mind](higher_mind/README.md)** (sub-intent): The AI keeps a long view that spans requests: what it remembers, the objectives it is serving, and an infrequent longer-term nudge for the Planner.
- **[The Mind](mind/README.md)** (sub-intent): For one request the Mind works from one view of the information, breaks the request into pieces, hands a piece on only when a worker is needed, and writes the plan, request or communication its reader needs.
- **[The Subconscious](subconscious/README.md)** (sub-intent): The information a request needs is found and prepared before the Mind asks for it, from the system's own cards, its files and what comes to mind unasked.
- **[Signal risks before risky steps](nervous_system/README.md)** (solution with implementations and parts below it): Send the top risk signals, most important first, before irreversible or person-owned steps, without slowing ordinary work and without routing.
- **[Start standing work when due](proactivity/README.md)** (solution with implementations): Let the system start its standing work when it is due, without being asked.

## Specification files

- Specifications beside the code: [hubofhubs/intelligence/nervous_system](nervous_system/README.md), [hubofhubs/intelligence/proactivity](proactivity/README.md), [hubofhubs/intelligence/nervous_system/structure_watch](nervous_system/structure_watch/README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)
- Specifications: [intent.csv](intent.csv), [problems.csv](problems.csv), [ideals.csv](ideals.csv), [solutions.csv](solutions.csv), [implementations.csv](implementations.csv), [metrics.csv](metrics.csv)
- This intent's solutions, problems and ideals are kept in the folders beside the code listed above; `esoi specs where ID` names the file of any specification
- Diagram page: [diagram.md](diagram.md)

*Generated from the CSV files beside this page by `esoi readmes`. Edit the CSV files, not this page.*
