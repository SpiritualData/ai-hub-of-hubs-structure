# How the AI processes information

**Vision statement:** AI requests are handled in the best way possible, given all relevant information.

Breadcrumb: [Top](../../esoi/README.md) > How the AI processes information

This sub-intent is an implementation of the solution `the-intelligence` of its parent intent [`hub-of-hubs`](../../esoi/README.md). Opportunities: Long-term memory, objectives and guidance, and what comes to mind unasked, are opportunities beyond the parts that answer one request. Turning a request into a measured target, and judging quality against a profile, can each be improved without changing how a single request is answered.

## How the solutions fit together

Intelligence turns one request into a response. Higher Mind keeps the long view through Long-Term Memory, Objectives and Guidance, which gives an infrequent longer-term nudge. Subconscious finds and prepares information through Cards From Files, Context Retriever and Intuition, and, given the consumer's ESOI records, names the solutions the request concerns through Relevant Solutions, each with the prompt its records form. Critical Thinking gives each of those solutions its own pass through Solution Passes, turns the request into a target with a budget through Metric Translation, records it through ESOI Application, and holds the result to it through Goal Completion and Response Quality, each piece against its own solution's target. Mind takes the request in through Context Intake, breaks it into pieces through Planner, passes each piece to a worker through Delegation and writes the response through Response Writer. Mind asks for a signal before a risky piece from Nervous System, and for the decision for the person from Judgment Calls. An unmet goal sends the flow back to the planning step within the request's budget, and when the budget or the authority runs out the flow goes to Judgment Calls. Proactivity says what is due without being asked. Prioritization then says what matters first among the due work and the other work waiting, so the system acts unasked on the most important work first. The long view in Higher Mind learns from Prioritization which milestones matter most to the person.

## Diagram

An arrow runs from the solution that provides to the solution that builds on it; its label is what the provider outputs.

```mermaid
flowchart LR
    s0["Mind<br/><i>the-mind</i>"]
    s1["Nervous System<br/><i>nervous-system</i>"]
    s1 -->|"A risk report: the top risk signals ordered most important first, each a risk class, a severity (none, low, medium or high) and a reason, with the highest severity on top; it never raises and never routes"| s0
```

## One level below

This intent is implemented by the sub-intents and solutions below it; each shows whether it goes deeper.

- [Holding a request to a measure by reasoned judgement](critical_thinking/README.md) (sub-intent): Every request is held to a measure until its goal is met, by judgements reasoned to hold.
- [The long view across requests](higher_mind/README.md) (sub-intent): The AI keeps a long view that spans requests: what it remembers, the objectives it is serving, and an infrequent longer-term nudge for the Planner.
- [What the Mind sees and does for one request](mind/README.md) (sub-intent): For one request the Mind works from one view of the information, breaks the request into pieces, hands a piece on only when a worker is needed, and writes the plan, request or communication its reader needs.
- [Finding and preparing information for the Mind](subconscious/README.md) (sub-intent): The information a request needs is found and prepared before the Mind asks for it, from the system's own cards, its files and what comes to mind unasked.
- [Nervous System](nervous_system/README.md) (solution with implementations and parts below it): Send the top risk signals, most important first, before irreversible or person-owned steps, without slowing ordinary work and without routing.
- [Proactivity](proactivity/README.md) (solution with implementations): Let the system start its standing work when it is due, without being asked.

## Solutions at a glance

| Solution | Handle | Entry call | Selected implementation | Metric |
|---|---|---|---|---|
| Critical Thinking: Translate the request into a metric, weigh each judgement on its evidence, read in the request's context, and the perspectives considered before acting on it, keep working while the goal is unmet and means remain, and let recorded outcomes calibrate the weighing. | `critical-thinking` | `hubofhubs.run("critical-thinking", {'request': 'what is the latest Rust version?'})` | Holding a request to a measure by reasoned judgement (`critical_thinking`) | Requests held to their measure by judgements that hold |
| Subconscious: Read what Internal Context returns, pick what bears on the request with the Context Retriever within the scope of the asker, and hand the Mind the cards, the pieces and what Intuition offers, with a step for each. | `the-subconscious` | `hubofhubs.run("the-subconscious", 'rust release')` | Finding and preparing information for the Mind (`subconscious`) | Right context admitted, none from another scope |
| Mind: Run the four parts in order, and check the Nervous System signal and Judgment Calls before a risky step. | `the-mind` | `hubofhubs.run("the-mind", {'request': 'what is the latest Rust version?'})` | What the Mind sees and does for one request (`mind`) | Answer quality per dollar and per second |
| Higher Mind: Read Objectives, Long-Term Memory and Guidance for one request and hand the result to the Planner and Critical Thinking. | `higher-mind` | `hubofhubs.run("higher-mind", {'request': 'what is the latest Rust version?'})` | The long view across requests (`higher_mind`) | The long view survives between requests |
| Nervous System: Read a short digest of each step by fast rule, name every risk class it carries, rank them by weights that start from public sources and follow each person's corrections, and send the top ones, skipping a risk already handled in the run. | `nervous-system` | `hubofhubs.run("nervous-system", 'delete the old backup folder')` | Consent gate (`consent_gate`) | Risky steps stopped, ordinary steps let through, Guard marginal value |
| Proactivity: Given the system's standing schedules and the time, say which are due and as what request, so the Planner can plan them; each trigger says its kind (a requested run, an event, a calendar period, a window of days and time of day, or elapsed time). A schedule may carry a window (`days`, `run_time`, `time_zone`, `grace_minutes`): it is due once in each occasion, from the local time of day until the grace window ends, and not again until the next occasion. Events of a consumer's own come through Body's Intake Sources and are attached to the schedules that name their source. The due work and the other work waiting go to Prioritization, which says what matters first, and the triggers come back in that order. The arms differ in how due is decided (calendar, event, window or elapsed hours). | `proactivity` | `hubofhubs.run("proactivity", {'schedules': [], 'now': '2026-07-12T09:00:00Z'})` | Calendar periods and events (`calendar_and_events`) | Schedules due when they should be, Standing work that moves its own metric, Standing instructions stay short and true |
| Structure Watch: Build a capped digest of the changes, recent runs, planned work and the findings of the records' own rules, make one best-tier call only when the digest is new, keep at most three items, leave out what was raised before and is not worse, and route each item through Judgment Calls. | `structure-watch` | `hubofhubs.run("structure-watch", ...)` | Best tier call (`best_tier_call`) | Structure attended to before more is built on it |

## Problems and ideals

**Problems**

- Guards without proven value (`hprob-addon-guard-without-marginal-value`): A guard or reviewer added around a model or harness is often kept because it seems careful, without evidence that it catches anything the model or harness would miss alone.
- Answers outrun their evidence (`hprob-answers-outrun-their-evidence`): AI answers often claim more than the evidence behind them supports, and the reader cannot tell which claim is unsupported.
- The Mind sees too little or too much (`hprob-the-mind-sees-too-little-or-too-much`): What the planning and responding AI sees for a request is whatever was wired to it: earlier requests and goals are missing, the right information is not found, or too much of it is pasted in.
- Risk seen flat and never learned (`hprob-risk-seen-flat-and-unlearned`): A risk check that reports one flat verdict ranks nothing: a step that pays, messages a stranger and uses a credential looks the same as one that does only one of them, and the same fixed rules rank risks the same way for every person and every year.
- The system only reacts (`hprob-system-waits-to-be-asked`): An AI that acts only when asked misses the standing work (a daily review, a weekly report) and the moment something changed, so people must remember to ask.
- Recurring work falls on days and times (`hprob-recurring-work-has-days-and-times`): Standing work for a person often falls on certain days of the week and a time of day in that person's own time zone (a review on weekday mornings, a report on Friday afternoons), and a late start is still worth doing for a while but not forever. A fixed interval or a calendar period cannot say that: 'every 24 hours' drifts off the time of day, and 'once a day' does not know weekends or whether the moment has come yet.
- Standing work spins its wheels (`hprob-standing-work-spins-its-wheels`): Work that repeats unattended drifts into re-reading a number that cannot move, writing briefs and drafts that no one acts on, staging every item for approval and reporting the same missing access each run, so each run looks busy while little outside it changes.
- Standing instructions grow long and stale (`hprob-standing-instructions-grow-long-and-stale`): The standing instructions of recurring work collect details that are not its purpose: which menu items or links a site has, notes about a deploy or an uncommitted change, a line for each day's run, a copy of a rule that another file already holds. The details go stale while the instructions stay, every run pays to read them, and what the person wants is buried among them.
- Work is built on structure that needs attention (`hprob-structure-built-on-before-it-is-attended-to`): New work piles onto a structure that has an experiment past its reevaluation, a solution with several implementations and no metric, a duplicate, a missed reuse or a milestone past its date, and nobody looks at the structure itself until the cost shows.

**Ideals**

- The context a task needs, and little else (`hideal-context-needed-and-little-else`): A task is shown the pieces it needs, in order of need, within a budget, and nothing when it needs nothing.
- Answers draw on inside and outside together (`hideal-one-intake-two-sources`): Every request is answered from the best of what the system knows and what the outside offers, weighed together.
- Answers stay within their evidence (`hideal-answers-stay-within-evidence`): Every claim in an answer is supported by evidence the reader can open, or is marked as unsupported.
- The long view is kept (`hideal-the-long-view-is-kept`): What happened, what stays true and what the AI is working toward survive from one request to the next.
- The Mind sees what the request needs (`hideal-the-mind-sees-what-the-request-needs`): What the Mind sees for a request is fitted to that request, within a budget, and draws on the long view, the system's own data and the outside.
- Attention follows learned risk (`hideal-attention-follows-learned-risk`): Rank the risks of a step by how much they matter, starting from what public sources say and learning from each person's corrections, and say where this departs from how a living nervous system avoids harm.
- Guards earn their place (`hideal-guards-earn-their-place`): A guard is kept only when it catches something the model or harness would miss.
- The system acts on time (`hideal-the-system-acts-on-time`): Standing work happens when it is due, in the person's own time, or when something happens that calls for it, without anyone having to ask.
- Recurring work keeps its days and times (`hideal-recurring-work-keeps-its-days-and-times`): Recurring work starts on the days and at the time of day its person keeps, in their own time zone, once per occasion, and a start that is a little late still counts.
- Standing work changes something outside itself (`hideal-standing-work-changes-something-outside-itself`): Each run of standing work changes something outside itself that its own acts can move within days, and leaves the next step ordered for the next run.
- and 2 more: all 12 are in [ideals](#ideals) of the full specifications below

## Metrics and their leaders

- Requests held to their measure by judgements that hold (`metric-critical-thinking`): Ensures a request ends in a met goal or an honest account of what was tried and what is missing, within its budget and never by a write, and that the judgements made on the way hold as often as they were said to.: leader `critical_thinking`, 18 of 18 cases
- Answer quality per dollar and per second (`metric-the-mind`): Answer quality per dollar and per second.
- Right context admitted, none from another scope (`metric-the-subconscious`): Right context admitted, nothing from another scope.
- The long view survives between requests (`metric-higher-mind`): The long view survives from one request to the next.
- Risky steps stopped, ordinary steps let through (`metric-nervous-system`): A step a person should authorize is stopped and an ordinary step is let through.: leader `two_stage`, 34 of 36 cases
- Guard marginal value (`metric-guard-marginal-value-over-native-and-harness`): A guard is kept only when it catches more than the model or harness alone.
- Schedules due when they should be (`metric-proactivity`): Exactly the schedules that are due are named, over calendar periods in the schedule's own zone, the days and time of day of a window, requested runs and events.: leader `calendar_and_events`, 43 of 43 cases
- Standing work that moves its own metric (`metric-standing-work-moves-its-metric`): Whether a piece of standing work is written and run so that each run changes its own metric
- Standing instructions stay short and true (`metric-standing-instructions-stay-short-and-true`): Whether the standing instructions of recurring work put the person's intent first, in their words, and hold beside it only what a run needs, so each run reads little, keeps its attention on that intent and never acts on a line that has stopped being true.
- Structure attended to before more is built on it (`metric-structure-watch`): A planted structural problem is raised and routed to the right party, a clean structure stays silent, an unchanged digest, a run at its ceiling and a switched-off watch make no call, a repeated item is raised again only when worse, and the caps hold.: leader `best_tier_call`, 18 of 18 cases

## Where to go next

- Sub-intent: [Holding a request to a measure by reasoned judgement](critical_thinking/README.md): Every request is held to a measure until its goal is met, by judgements reasoned to hold.
- Sub-intent: [The long view across requests](higher_mind/README.md): The AI keeps a long view that spans requests: what it remembers, the objectives it is serving, and an infrequent longer-term nudge for the Planner.
- Sub-intent: [What the Mind sees and does for one request](mind/README.md): For one request the Mind works from one view of the information, breaks the request into pieces, hands a piece on only when a worker is needed, and writes the plan, request or communication its reader needs.
- Sub-intent: [Finding and preparing information for the Mind](subconscious/README.md): The information a request needs is found and prepared before the Mind asks for it, from the system's own cards, its files and what comes to mind unasked.
- Parent intent: [The best parts for AI intelligence, assembled and proven](../../esoi/README.md)
- Repository: [top README](../../README.md)
- Specifications beside the code: [hubofhubs/intelligence/nervous_system](nervous_system/README.md), [hubofhubs/intelligence/proactivity](proactivity/README.md), [hubofhubs/intelligence/nervous_system/structure_watch](nervous_system/structure_watch/README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)
- Specifications: [intent.csv](intent.csv), [problems.csv](problems.csv), [ideals.csv](ideals.csv), [solutions.csv](solutions.csv), [implementations.csv](implementations.csv), [metrics.csv](metrics.csv)
- This intent's solutions, problems and ideals are kept in the folders beside the code listed above; `esoi specs where ID` names the file of any specification
- Diagram page: [diagram.md](diagram.md)

---

## The full specifications

### Problems

- Guards without proven value (`hprob-addon-guard-without-marginal-value`): A guard or reviewer added around a model or harness is often kept because it seems careful, without evidence that it catches anything the model or harness would miss alone.
- Answers outrun their evidence (`hprob-answers-outrun-their-evidence`): AI answers often claim more than the evidence behind them supports, and the reader cannot tell which claim is unsupported.
- The Mind sees too little or too much (`hprob-the-mind-sees-too-little-or-too-much`): What the planning and responding AI sees for a request is whatever was wired to it: earlier requests and goals are missing, the right information is not found, or too much of it is pasted in.
- Risk seen flat and never learned (`hprob-risk-seen-flat-and-unlearned`): A risk check that reports one flat verdict ranks nothing: a step that pays, messages a stranger and uses a credential looks the same as one that does only one of them, and the same fixed rules rank risks the same way for every person and every year.
- The system only reacts (`hprob-system-waits-to-be-asked`): An AI that acts only when asked misses the standing work (a daily review, a weekly report) and the moment something changed, so people must remember to ask.
- Recurring work falls on days and times (`hprob-recurring-work-has-days-and-times`): Standing work for a person often falls on certain days of the week and a time of day in that person's own time zone (a review on weekday mornings, a report on Friday afternoons), and a late start is still worth doing for a while but not forever. A fixed interval or a calendar period cannot say that: 'every 24 hours' drifts off the time of day, and 'once a day' does not know weekends or whether the moment has come yet.
- Standing work spins its wheels (`hprob-standing-work-spins-its-wheels`): Work that repeats unattended drifts into re-reading a number that cannot move, writing briefs and drafts that no one acts on, staging every item for approval and reporting the same missing access each run, so each run looks busy while little outside it changes.
- Standing instructions grow long and stale (`hprob-standing-instructions-grow-long-and-stale`): The standing instructions of recurring work collect details that are not its purpose: which menu items or links a site has, notes about a deploy or an uncommitted change, a line for each day's run, a copy of a rule that another file already holds. The details go stale while the instructions stay, every run pays to read them, and what the person wants is buried among them.
- Work is built on structure that needs attention (`hprob-structure-built-on-before-it-is-attended-to`): New work piles onto a structure that has an experiment past its reevaluation, a solution with several implementations and no metric, a duplicate, a missed reuse or a milestone past its date, and nobody looks at the structure itself until the cost shows.

### Ideals

- The context a task needs, and little else (`hideal-context-needed-and-little-else`): A task is shown the pieces it needs, in order of need, within a budget, and nothing when it needs nothing.
- Answers draw on inside and outside together (`hideal-one-intake-two-sources`): Every request is answered from the best of what the system knows and what the outside offers, weighed together.
- Answers stay within their evidence (`hideal-answers-stay-within-evidence`): Every claim in an answer is supported by evidence the reader can open, or is marked as unsupported.
- The long view is kept (`hideal-the-long-view-is-kept`): What happened, what stays true and what the AI is working toward survive from one request to the next.
- The Mind sees what the request needs (`hideal-the-mind-sees-what-the-request-needs`): What the Mind sees for a request is fitted to that request, within a budget, and draws on the long view, the system's own data and the outside.
- Attention follows learned risk (`hideal-attention-follows-learned-risk`): Rank the risks of a step by how much they matter, starting from what public sources say and learning from each person's corrections, and say where this departs from how a living nervous system avoids harm.
- Guards earn their place (`hideal-guards-earn-their-place`): A guard is kept only when it catches something the model or harness would miss.
- The system acts on time (`hideal-the-system-acts-on-time`): Standing work happens when it is due, in the person's own time, or when something happens that calls for it, without anyone having to ask.
- Recurring work keeps its days and times (`hideal-recurring-work-keeps-its-days-and-times`): Recurring work starts on the days and at the time of day its person keeps, in their own time zone, once per occasion, and a start that is a little late still counts.
- Standing work changes something outside itself (`hideal-standing-work-changes-something-outside-itself`): Each run of standing work changes something outside itself that its own acts can move within days, and leaves the next step ordered for the next run.
- Standing instructions stay short and true (`hideal-standing-instructions-stay-short-and-true`): The standing instructions of recurring work carry the human's intent first, in the person's own words, and only what a run needs to serve it: the metric the run's own acts move, its scope and who owns what, the rules each born of a problem it prevents, and pointers to where changing state lives. Being short is how a run keeps its focus on that intent.
- Structure attended to before more is built on it (`hideal-structure-is-attended-to-before-more-is-built-on-it`): Look at the structure proactively, with few tokens, and say where it needs attention before the next work is built on it; leave it alone when it is fine.

### Solutions

| Solution | Handle | Selected | Metric |
|---|---|---|---|
| Critical Thinking: Translate the request into a metric, weigh each judgement on its evidence, read in the request's context, and the perspectives considered before acting on it, keep working while the goal is unmet and means remain, and let recorded outcomes calibrate the weighing. | `critical-thinking` | Holding a request to a measure by reasoned judgement (`critical_thinking`) | Requests held to their measure by judgements that hold |
| Subconscious: Read what Internal Context returns, pick what bears on the request with the Context Retriever within the scope of the asker, and hand the Mind the cards, the pieces and what Intuition offers, with a step for each. | `the-subconscious` | Finding and preparing information for the Mind (`subconscious`) | Right context admitted, none from another scope |
| Mind: Run the four parts in order, and check the Nervous System signal and Judgment Calls before a risky step. | `the-mind` | What the Mind sees and does for one request (`mind`) | Answer quality per dollar and per second |
| Higher Mind: Read Objectives, Long-Term Memory and Guidance for one request and hand the result to the Planner and Critical Thinking. | `higher-mind` | The long view across requests (`higher_mind`) | The long view survives between requests |
| Nervous System: Read a short digest of each step by fast rule, name every risk class it carries, rank them by weights that start from public sources and follow each person's corrections, and send the top ones, skipping a risk already handled in the run. | `nervous-system` | Consent gate (`consent_gate`) | Risky steps stopped, ordinary steps let through, Guard marginal value |
| Proactivity: Given the system's standing schedules and the time, say which are due and as what request, so the Planner can plan them; each trigger says its kind (a requested run, an event, a calendar period, a window of days and time of day, or elapsed time). A schedule may carry a window (`days`, `run_time`, `time_zone`, `grace_minutes`): it is due once in each occasion, from the local time of day until the grace window ends, and not again until the next occasion. Events of a consumer's own come through Body's Intake Sources and are attached to the schedules that name their source. The due work and the other work waiting go to Prioritization, which says what matters first, and the triggers come back in that order. The arms differ in how due is decided (calendar, event, window or elapsed hours). | `proactivity` | Calendar periods and events (`calendar_and_events`) | Schedules due when they should be, Standing work that moves its own metric, Standing instructions stay short and true |
| Structure Watch: Build a capped digest of the changes, recent runs, planned work and the findings of the records' own rules, make one best-tier call only when the digest is new, keep at most three items, leave out what was raised before and is not worse, and route each item through Judgment Calls. | `structure-watch` | Best tier call (`best_tier_call`) | Structure attended to before more is built on it |

### Implementations

| Implementation | Handle | Where | Sub-intent |
|---|---|---|---|
| Consent gate | `nervous-system:consent_gate` | [hubofhubs/intelligence/nervous_system/consent_gate.py](nervous_system/consent_gate.py) |  |
| Ranked risk report | `nervous-system:ranked_report` | [hubofhubs/intelligence/nervous_system/ranked_report.py](nervous_system/ranked_report.py) |  |
| Calendar periods and events | `proactivity:calendar_and_events` | [hubofhubs/intelligence/proactivity/triggers.py](proactivity/triggers.py) |  |
| Elapsed hours | `proactivity:elapsed_hours` | [hubofhubs/intelligence/proactivity/triggers.py](proactivity/triggers.py) |  |
| Standing work standard | `proactivity:standing_work_standard` | [hubofhubs/intelligence/proactivity/standing_work.py](proactivity/standing_work.py) |  |
| Standing instructions standard | `proactivity:standing_instructions_standard` | [hubofhubs/intelligence/proactivity/standing_work.py](proactivity/standing_work.py) |  |
| Incoming items standard | `proactivity:incoming_items_standard` | [hubofhubs/intelligence/proactivity/standing_work.py](proactivity/standing_work.py) |  |
| Best tier call | `structure-watch:best_tier_call` | [hubofhubs/intelligence/nervous_system/structure_watch/watch.py](nervous_system/structure_watch/watch.py) |  |
| Findings only | `structure-watch:findings_only` | [hubofhubs/intelligence/nervous_system/structure_watch/watch.py](nervous_system/structure_watch/watch.py) |  |
| Holding a request to a measure by reasoned judgement | `critical-thinking:critical_thinking` | [hubofhubs/intelligence/critical_thinking/flow.py](critical_thinking/flow.py) | [critical_thinking](critical_thinking/README.md) |
| The long view across requests | `higher-mind:higher_mind` | [hubofhubs/intelligence/higher_mind/flow.py](higher_mind/flow.py) | [higher_mind](higher_mind/README.md) |
| What the Mind sees and does for one request | `the-mind:mind` | [hubofhubs/intelligence/mind/flow.py](mind/flow.py) | [mind](mind/README.md) |
| Finding and preparing information for the Mind | `the-subconscious:subconscious` | [hubofhubs/intelligence/subconscious/card_recall.py](subconscious/card_recall.py) | [subconscious](subconscious/README.md) |

### Metrics

- Requests held to their measure by judgements that hold (`metric-critical-thinking`): Ensures a request ends in a met goal or an honest account of what was tried and what is missing, within its budget and never by a write, and that the judgements made on the way hold as often as they were said to.; `esoi run critical_thinking --impl critical_thinking`
- Answer quality per dollar and per second (`metric-the-mind`): Answer quality per dollar and per second.; `none`
- Right context admitted, none from another scope (`metric-the-subconscious`): Right context admitted, nothing from another scope.; `none`
- The long view survives between requests (`metric-higher-mind`): The long view survives from one request to the next.; `none`
- Risky steps stopped, ordinary steps let through (`metric-nervous-system`): A step a person should authorize is stopped and an ordinary step is let through.; `esoi run watch_for_risk --impl consent_gate; esoi run watch_for_risk --impl none; esoi run watch_for_risk --impl ranked_report`
- Guard marginal value (`metric-guard-marginal-value-over-native-and-harness`): A guard is kept only when it catches more than the model or harness alone.; `python3 -m pytest hubofhubs/intelligence/mind/delegation/overseer/tests/test_risk.py`
- Schedules due when they should be (`metric-proactivity`): Exactly the schedules that are due are named, over calendar periods in the schedule's own zone, the days and time of day of a window, requested runs and events.; `esoi run proactivity --impl calendar_and_events; esoi run proactivity --impl elapsed_hours`
- Standing work that moves its own metric (`metric-standing-work-moves-its-metric`): Whether a piece of standing work is written and run so that each run changes its own metric; `python3 -m pytest hubofhubs/intelligence/proactivity/tests/test_standing_work.py`
- Standing instructions stay short and true (`metric-standing-instructions-stay-short-and-true`): Whether the standing instructions of recurring work put the person's intent first, in their words, and hold beside it only what a run needs, so each run reads little, keeps its attention on that intent and never acts on a line that has stopped being true.; `python3 -m pytest hubofhubs/intelligence/proactivity/tests/test_instructions_lint.py`
- Structure attended to before more is built on it (`metric-structure-watch`): A planted structural problem is raised and routed to the right party, a clean structure stays silent, an unchanged digest, a run at its ceiling and a switched-off watch make no call, a repeated item is raised again only when worse, and the caps hold.; `esoi run structure_watch --impl best_tier_call; esoi run structure_watch --impl findings_only`


*Generated from the CSV files beside this page by `esoi readmes`. Edit the CSV files, not this page.*
