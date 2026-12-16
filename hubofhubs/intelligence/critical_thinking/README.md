# Holding a request to a measure by reasoned judgement

**Vision statement:** Every request is held to a measure until its goal is met, by judgements reasoned to hold.

Breadcrumb: [Top](../../../esoi/README.md) > [How the AI processes information](../README.md) > Holding a request to a measure by reasoned judgement

This sub-intent is an implementation of the solution `critical-thinking` of its parent intent [`intelligence`](../README.md). Opportunities: Translating a request into a metric, creating and editing the specs and metrics, judging goal completion, replanning an unmet goal and judging response quality and checking a draft decision with independent views are six ML tasks, each improvable on its own accuracy. Judging a request separately for each solution it concerns is a seventh task, improvable on whether the record that decides a case reaches the right pass. Weighing a judgement before acting on it, and calibrating that weighing against recorded outcomes, is an eighth task, improvable on calibration.

## How the solutions fit together

Critical Thinking is ESOI applied to a request as the work runs: it holds the request to a measure, and it weighs each judgement made for it by how likely it is to hold, on the two parts of ESOI's critical-thinking scale: the evidence for judgements of its kind (the records Solution Passes reads), read in this request's context (the target Metric Translation sets), and the perspectives considered (the independent checks of Decision Check); the outcomes Goal Completion records later test that weighing, level by level. Approach Choice, adopted from ESOI, forecasts each approach a reply proposes or a task tries before it runs, from its effectiveness, the perspectives considered and the skill of what carries it, so alternatives are compared by a stated likelihood rather than by impression. Metric Translation turns the request into a metric with a target value or improvement and a budget, adjustable while the work runs. ESOI Application records that metric as a spec and applies the principles, creating and editing specs and metrics. Goal Completion says whether the goal's condition was met against its done-standard, and whether iteration the person did not ask for should go on (continue, stop when met, stop when good enough or not worth its cost, or ask the person), within what the person stated and the policy that bounds it. When it was not, the composition's pursue step uses the untried read-only means within a budget before the response is sent, says once that the rest is still being worked on when the work is long, and otherwise reports what was tried and what is missing. Response Quality judges the response against the quality profile resolved for the request. Decision Check tests a draft decision (a pick among options, or a reply) with small independent checks that each see only their own evidence and run in parallel: where they agree the draft stands, where they disagree one call decides from quoted evidence or the check abstains, and only a failing part of a reply is repaired; the mistakes it finds become known-mistake lines that the checks carry only while their metric says they pay. Metric Upkeep keeps a milestone's metrics able to show progress: it decides each metric's state from its fields and reads what it can. When the milestone's own metric moves only through a person, Metric Upkeep first has an intermediate metric the AI can move proposed, then relies on Decision Check to agree that this metric tracks the done test, and on ESOI Application to write it. The composition's progress step runs Metric Upkeep, picks the first rung of the increment ladder that applies, measures it before, does it, has pursue refuse a result that is bookkeeping alone, and measures it after with a check that is not the writer. Solution Passes gives each solution the request concerns its own cheap pass on the prompt its records form, then a narrower pass for each scope above until one finds no effect on how its children combine, and a narrow pass for each solution relying on it. The targets those passes read from each solution's own metric are what the goal is held to, piece by piece, and what the passes and the checks taught is recorded for the next request. Structure in Conversation decides what structure a reply to a person carries: from the move the turn calls for it shows the problem, ideal, solution, alternatives, metric and milestone the records already hold, proposes only what is missing, and makes at most one offer that ESOI Application later applies as ensure-one additions, so a plain turn stays plain and what a reply proposes is built on in the next conversation.

## Diagram

An arrow runs from the solution that provides to the solution that builds on it; its label is what the provider outputs.

```mermaid
flowchart LR
    s0["Decision Check<br/><i>decision-check</i>"]
    s1["ESOI Application<br/><i>esoi-application</i>"]
    s2["Metric Upkeep<br/><i>metric-upkeep</i>"]
    s3["Response Quality<br/><i>response-quality</i>"]
    s0 -->|"The outcome, the pick or the repaired text, the calls used against the cap, the agreement and the reason, with every view and finding"| s2
    s0 -->|"The outcome, the pick or the repaired text, the calls used against the cap, the agreement and the reason, with every view and finding"| s3
    s1 -->|"What changed (table, target, field, before and after, or the record created or already there), that it is proposed and waiting for approval, or why the change was refused"| s2
```

## One level below

This intent is implemented by the sub-intents and solutions below it; each shows whether it goes deeper.

- [Approach Choice](approach_choice/README.md) (solution with implementations)
- [Decision Check](decision_check/README.md) (solution with implementations): Give a draft decision to small independent checks that check each other's work, within a declared number of calls.
- [ESOI Application](esoi_application/README.md) (solution with implementations): Carry a proposed change into the system's own specifications exactly as proposed.
- [Goal Completion](goal_completion/README.md) (solution with implementations): Check that the goal was met, and that unasked iteration stops when it should.
- [Metric Translation](metric_translation/README.md) (solution with implementations): Make what success means explicit and measurable, for a request or for a milestone.
- [Metric Upkeep](metric_upkeep/README.md) (solution with implementations): Keep every milestone measurable by the AI's own work, so a turn asked to make progress never has the excuse of waiting on a person.
- [Response Quality](response_quality/README.md) (solution with implementations): Judge a piece of work against the criteria that apply to it.
- [Solution Passes](solution_passes/README.md) (solution with implementations): Make every relevant solution judge a request against its own records, at every level of the hierarchy, so durable memory and expertise are never skipped.
- [Structure in conversation](structure_in_conversation/README.md) (solution with implementations): Give a person grounded clarity in a conversation by building the reply on the structure of their intent, and stay out of the way when a turn needs none.

## Solutions at a glance

| Solution | Handle | Entry call | Selected implementation | Metric |
|---|---|---|---|---|
| Approach Choice | `approach-choice` | no entry declared | none selected | none yet |
| Decision Check: Run the checks in parallel, accept where they agree, decide a disagreement from quoted evidence or abstain, repair only the failing part, and learn the mistakes found. | `decision-check` | `hubofhubs.run("decision-check")` | Independent views, adjudicated on disagreement (`agreement_check`) | Decisions right within a call cap |
| ESOI Application: Find the specification and field a change names, write it through the structure's own writer as the author it came from, and say what changed or why it was refused. | `esoi-application` | `hubofhubs.run("esoi-application", {'change': {}})` | Record field edit (`record_field_edit`) | Edits change exactly the field proposed |
| Goal Completion: Compare the outcome of a goal with its done-standard, reading the outcome's own structured facts (its coverage, its errors, its refusals) before any prose, and say met or not with a reason; given the history of the iterations so far, say continue, stop (met), stop (good enough, with what is left), stop (not worth it) or ask, so that the hub iterates only while the expected gain toward the next milestone is worth its cost and always within what the person stated and the policy that bounds it. | `goal-completion` | `hubofhubs.run("goal-completion", ...)` | Independent review, then the stop rule (`independent_review`) | Goals judged met only when they are, and iteration stopped when it should be |
| Metric Translation: Turn a statement of success into what would show it: for a request, a goal record with a metric, a target and a budget under its parent's; for a milestone, the tier of the metric that would show it met and a target time its containing milestone allows. | `metric-translation` | `hubofhubs.run("metric-translation", {'request': 'what is the latest Rust version?'})` | Goal record with default budget (`goal_record`) | A goal record with a target and a budget |
| Metric Upkeep: Decide each metric's state from its record fields, read a stale or unmeasured metric through the reader its source names, and add one intermediate child metric, checked by independent views to track the parent's done test, when the parent moves only through a person. | `metric-upkeep` | `hubofhubs.run("metric-upkeep", ...)` | Record fields (`record_fields`) | Metric states and intermediates are right |
| Response Quality: Judge each criterion on its own stated scale with a reason, from the perspective asked for, and report one weighted score with who judged. | `response-quality` | `hubofhubs.run("response-quality", ...)` | Links held to their evidence (`evidence_check`) | Judgements that land where the asker's own would |
| Solution Passes: Run one pass per relevant solution in parallel on its generated prompt, climb the scopes above one level at a time until a scope finds no effect on how its children combine, ask each dependent whether what it relies on still holds, and cap depth and calls without ever cutting a relevant solution's own pass. | `solution-passes` | `hubofhubs.run("solution-passes", ...)` | Network passes (`network_passes`) | Record-held answers reached and followed, Work done right because each touched solution was considered, at a priced cost |
| Structure in conversation: Take the move the turn calls for and the records held, show each part from the records first and from the caller's draft for what is missing, never state a metric value the records do not hold, and offer at most one batch of ensure-one additions for the missing pieces. | `structure-in-conversation` | `hubofhubs.run("structure-in-conversation", {'turn': {'move': 'none'}})` | Structure move (`structure_move`) | Replies make the structure move their turn calls for |

## Solutions from a library

- [Approach choice](../../../../evolvable-structure/implementations/python/esoi/understanding/README.md) (`approach-choice`): Critical thinking at the step of applying ESOI where problems and ideals become solutions. Adopted from the library `esoi`.

## Problems and ideals

**Problems**

- Goal not turned into a metric (`hprob-goal-not-turned-into-a-metric`): Most requests are answered without a stated target, so it is hard to say whether the goal was met or whether a second try was better.
- Answer sent while the goal is unmet (`hprob-answer-sent-while-goal-unmet`): A draft that does not meet the goal condition is sent as final after one pass, or gives the work back to the person, although means that could meet it were never tried.
- Solution skipped or judged broadly (`hprob-solution-skipped-or-judged-broadly`): Work that touches several solutions is judged in one broad pass from general knowledge, or a relevant solution, a scope above it or a solution relying on it is never considered at all.
- Reply ignores the structure held (`hprob-reply-ignores-the-structure-held`): A reply to a person's question lists general options and ignores the structure the system already holds for what they are working toward: what stands in the way, what good looks like, which alternatives are being compared, how they would tell which works and the next milestone. The person gets no grounded clarity, the alternatives are never compared on a measure, and nothing said is kept for the next conversation.
- Judgements made by impression (`hprob-judgements-by-impression`): The AI takes an approach, proposes alternatives, keeps a decision or calls a goal met because it seems right, with no stated likelihood, so a confident mistake looks the same as a well-founded call and outcomes teach nothing about which reasoning holds.
- Cheap model decisions are unreliable (`hprob-cheap-model-decisions-unreliable`): A cheap model asked for a decision in one prompt that mixes every kind of evidence (rules, past examples, descriptions, tool records) often picks wrongly, and the pick is seldom checked against the evidence it should rest on.
- The same mistakes repeat (`hprob-same-mistakes-repeat`): A check makes the same kind of mistake again and again, though each one was found (an eval failure, a person's correction, a disagreement that was settled), because the lesson stays in a log and does not reach the prompt.
- Quality judged by one fixed standard (`hprob-one-quality-standard-for-everyone`): Response quality is usually judged by one fixed standard, though what counts as high quality depends on the person, the situation and the goals above the request.

**Ideals**

- Every request has a target (`hideal-every-request-has-a-target`): For every request and sub-goal, the AI and the person can tell whether the goal was met and how close it came, in terms that roll up to the objective it serves.
- A goal is pursued until met or honestly reported (`hideal-a-goal-is-pursued-until-met-or-honestly-reported`): A request is worked on until its goal is met, and when it cannot be, the person is told exactly what was tried and what is missing.
- Each solution considered on its own records (`hideal-each-solution-considered-on-its-own-records`): Every relevant solution, every scope above it that the change affects and every solution relying on it gets its own consideration, reading its own records first.
- A reply builds on the structure held (`hideal-a-reply-builds-on-the-structure-held`): A reply that serves a person's intent uses the problem, ideal, solution, alternatives, metric and milestone the system already holds, in sentences that stand on their own, proposes only what is missing, offers at most one way to keep it, and stays plain where structure would only get in the way.
- Reasoned, calibrated judgement (`hideal-reasoned-calibrated-judgement`): A judgement is worth what its reasoning is worth, and its reasoning is worth what its outcomes have shown.
- Decisions held by independent checks (`hideal-decisions-held-by-independent-checks`): A decision is accepted when small checks that each saw only their own evidence agree, and is settled from quoted evidence or not at all when they do not.
- Found mistakes not repeated (`hideal-found-mistakes-not-repeated`): A mistake found once becomes a short lesson in the check that made it, kept only while the metric says it pays.
- Quality is judged per profile (`hideal-quality-is-per-profile`): A response is high quality by the standard of the person and situation it serves, and good by default for someone who has said nothing yet.

## Metrics and their leaders

- Decisions right within a call cap (`metric-decision-check`): A draft decision is right more often after the check than before, within the declared number of model calls, and a decision the checks cannot settle is an abstain rather than a guess.: leader `agreement_check`, 20 of 21 cases
- Edits change exactly the field proposed (`metric-esoi-application`): A proposed edit to a spec or metric changes exactly the field it names, an addition is made once, an edit the records location holds for approval is reported as proposed, and an edit that cannot be applied changes nothing.: leader `record_field_edit`, 10 of 10 cases
- Goals judged met only when they are, and iteration stopped when it should be (`metric-goal-completion`): An outcome is met only when it is present, complete as declared and holds every requirement of the done-standard; and iteration the person did not ask for goes on only while the expected gain toward the next milestone is worth its cost, stopping when the goal or milestone is met, at a person's, policy's or ceiling's bound, on a plateau, an oscillation or a regress, and asking when only a person can supply what is missing.: leader `independent_review`, 92 of 92 cases
- A goal record with a target and a budget (`metric-metric-translation`): A request becomes a goal record: metric, target, done-standard and a budget no larger than its parent has left.
- Metric states and intermediates are right (`metric-metric-upkeep`): A metric's state matches what its fields say, a reading is recorded once, and an intermediate metric is added once, only when the check agrees it tracks the parent's done test.
- Judgements that land where the asker's own would (`metric-response-quality`): Ensures a judgement of a piece of work lands where the asker's own judgement would, on the asker's own criteria, so it can stand in for theirs.: leader `date_arithmetic`, 15 of 15 cases
- Record-held answers reached and followed (`metric-solution-passes`): Where the right answer to a request depends on a record the consumer's network holds, that record reaches the pass of the solution it belongs to and the pass's verdict follows it.: leader `network_passes`, 10 of 11 cases
- Work done right because each touched solution was considered, at a priced cost (`metric-solution-passes-work-outcome`): When a piece of work's right result depends on a record a solution's network holds, the work's output uses that record and reaches the right result; when the work concerns no solution, consideration adds nothing; and what that costs in time and model calls is priced in the same number.: leader `network_passes`, 10 of 11 cases
- Replies make the structure move their turn calls for (`metric-structure-in-conversation`): A reply carries the structure its turn calls for and no more: a plain turn stays plain, a turn that calls for structure shows the problem, ideal, solution, alternatives, metric and milestone from the records first and the draft for what is missing, no existing record is duplicated, a metric value is only one the records hold, and at most one offer keeps the missing pieces.: leader `structure_move`, 36 of 36 cases

## Where to go next

- Parent intent: [How the AI processes information](../README.md)
- Repository: [top README](../../../README.md)
- Specifications beside the code: [hubofhubs/intelligence/critical_thinking/approach_choice](approach_choice/README.md), [hubofhubs/intelligence/critical_thinking/decision_check](decision_check/README.md), [hubofhubs/intelligence/critical_thinking/esoi_application](esoi_application/README.md), [hubofhubs/intelligence/critical_thinking/goal_completion](goal_completion/README.md), [hubofhubs/intelligence/critical_thinking/metric_translation](metric_translation/README.md), [hubofhubs/intelligence/critical_thinking/metric_upkeep](metric_upkeep/README.md), [hubofhubs/intelligence/critical_thinking/response_quality](response_quality/README.md), [hubofhubs/intelligence/critical_thinking/solution_passes](solution_passes/README.md), [hubofhubs/intelligence/critical_thinking/structure_in_conversation](structure_in_conversation/README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)
- Specifications: [intent.csv](intent.csv), [problems.csv](problems.csv), [ideals.csv](ideals.csv)
- This intent's solutions, problems and ideals are kept in the folders beside the code listed above; `esoi specs where ID` names the file of any specification
- Diagram page: [diagram.md](diagram.md)

---

## The full specifications

### Problems

- Goal not turned into a metric (`hprob-goal-not-turned-into-a-metric`): Most requests are answered without a stated target, so it is hard to say whether the goal was met or whether a second try was better.
- Answer sent while the goal is unmet (`hprob-answer-sent-while-goal-unmet`): A draft that does not meet the goal condition is sent as final after one pass, or gives the work back to the person, although means that could meet it were never tried.
- Solution skipped or judged broadly (`hprob-solution-skipped-or-judged-broadly`): Work that touches several solutions is judged in one broad pass from general knowledge, or a relevant solution, a scope above it or a solution relying on it is never considered at all.
- Reply ignores the structure held (`hprob-reply-ignores-the-structure-held`): A reply to a person's question lists general options and ignores the structure the system already holds for what they are working toward: what stands in the way, what good looks like, which alternatives are being compared, how they would tell which works and the next milestone. The person gets no grounded clarity, the alternatives are never compared on a measure, and nothing said is kept for the next conversation.
- Judgements made by impression (`hprob-judgements-by-impression`): The AI takes an approach, proposes alternatives, keeps a decision or calls a goal met because it seems right, with no stated likelihood, so a confident mistake looks the same as a well-founded call and outcomes teach nothing about which reasoning holds.
- Cheap model decisions are unreliable (`hprob-cheap-model-decisions-unreliable`): A cheap model asked for a decision in one prompt that mixes every kind of evidence (rules, past examples, descriptions, tool records) often picks wrongly, and the pick is seldom checked against the evidence it should rest on.
- The same mistakes repeat (`hprob-same-mistakes-repeat`): A check makes the same kind of mistake again and again, though each one was found (an eval failure, a person's correction, a disagreement that was settled), because the lesson stays in a log and does not reach the prompt.
- Quality judged by one fixed standard (`hprob-one-quality-standard-for-everyone`): Response quality is usually judged by one fixed standard, though what counts as high quality depends on the person, the situation and the goals above the request.

### Ideals

- Every request has a target (`hideal-every-request-has-a-target`): For every request and sub-goal, the AI and the person can tell whether the goal was met and how close it came, in terms that roll up to the objective it serves.
- A goal is pursued until met or honestly reported (`hideal-a-goal-is-pursued-until-met-or-honestly-reported`): A request is worked on until its goal is met, and when it cannot be, the person is told exactly what was tried and what is missing.
- Each solution considered on its own records (`hideal-each-solution-considered-on-its-own-records`): Every relevant solution, every scope above it that the change affects and every solution relying on it gets its own consideration, reading its own records first.
- A reply builds on the structure held (`hideal-a-reply-builds-on-the-structure-held`): A reply that serves a person's intent uses the problem, ideal, solution, alternatives, metric and milestone the system already holds, in sentences that stand on their own, proposes only what is missing, offers at most one way to keep it, and stays plain where structure would only get in the way.
- Reasoned, calibrated judgement (`hideal-reasoned-calibrated-judgement`): A judgement is worth what its reasoning is worth, and its reasoning is worth what its outcomes have shown.
- Decisions held by independent checks (`hideal-decisions-held-by-independent-checks`): A decision is accepted when small checks that each saw only their own evidence agree, and is settled from quoted evidence or not at all when they do not.
- Found mistakes not repeated (`hideal-found-mistakes-not-repeated`): A mistake found once becomes a short lesson in the check that made it, kept only while the metric says it pays.
- Quality is judged per profile (`hideal-quality-is-per-profile`): A response is high quality by the standard of the person and situation it serves, and good by default for someone who has said nothing yet.

### Solutions

| Solution | Handle | Selected | Metric |
|---|---|---|---|
| Approach Choice | `approach-choice` | none selected | none yet |
| Decision Check: Run the checks in parallel, accept where they agree, decide a disagreement from quoted evidence or abstain, repair only the failing part, and learn the mistakes found. | `decision-check` | Independent views, adjudicated on disagreement (`agreement_check`) | Decisions right within a call cap |
| ESOI Application: Find the specification and field a change names, write it through the structure's own writer as the author it came from, and say what changed or why it was refused. | `esoi-application` | Record field edit (`record_field_edit`) | Edits change exactly the field proposed |
| Goal Completion: Compare the outcome of a goal with its done-standard, reading the outcome's own structured facts (its coverage, its errors, its refusals) before any prose, and say met or not with a reason; given the history of the iterations so far, say continue, stop (met), stop (good enough, with what is left), stop (not worth it) or ask, so that the hub iterates only while the expected gain toward the next milestone is worth its cost and always within what the person stated and the policy that bounds it. | `goal-completion` | Independent review, then the stop rule (`independent_review`) | Goals judged met only when they are, and iteration stopped when it should be |
| Metric Translation: Turn a statement of success into what would show it: for a request, a goal record with a metric, a target and a budget under its parent's; for a milestone, the tier of the metric that would show it met and a target time its containing milestone allows. | `metric-translation` | Goal record with default budget (`goal_record`) | A goal record with a target and a budget |
| Metric Upkeep: Decide each metric's state from its record fields, read a stale or unmeasured metric through the reader its source names, and add one intermediate child metric, checked by independent views to track the parent's done test, when the parent moves only through a person. | `metric-upkeep` | Record fields (`record_fields`) | Metric states and intermediates are right |
| Response Quality: Judge each criterion on its own stated scale with a reason, from the perspective asked for, and report one weighted score with who judged. | `response-quality` | Links held to their evidence (`evidence_check`) | Judgements that land where the asker's own would |
| Solution Passes: Run one pass per relevant solution in parallel on its generated prompt, climb the scopes above one level at a time until a scope finds no effect on how its children combine, ask each dependent whether what it relies on still holds, and cap depth and calls without ever cutting a relevant solution's own pass. | `solution-passes` | Network passes (`network_passes`) | Record-held answers reached and followed, Work done right because each touched solution was considered, at a priced cost |
| Structure in conversation: Take the move the turn calls for and the records held, show each part from the records first and from the caller's draft for what is missing, never state a metric value the records do not hold, and offer at most one batch of ensure-one additions for the missing pieces. | `structure-in-conversation` | Structure move (`structure_move`) | Replies make the structure move their turn calls for |

### Implementations

| Implementation | Handle | Where | Sub-intent |
|---|---|---|---|
| Independent views, adjudicated on disagreement | `decision-check:agreement_check` | [hubofhubs/intelligence/critical_thinking/decision_check/agreement.py](decision_check/agreement.py) |  |
| Independent views, decided by majority | `decision-check:majority_vote` | [hubofhubs/intelligence/critical_thinking/decision_check/agreement.py](decision_check/agreement.py) |  |
| Independent views with known mistakes | `decision-check:agreement_with_known_mistakes` | [hubofhubs/intelligence/critical_thinking/decision_check/agreement.py](decision_check/agreement.py) |  |
| One verify call over all the evidence | `decision-check:single_verify` | [hubofhubs/intelligence/critical_thinking/decision_check/agreement.py](decision_check/agreement.py) |  |
| Draft as given | `decision-check:draft_as_given` | [hubofhubs/intelligence/critical_thinking/decision_check/agreement.py](decision_check/agreement.py) |  |
| Append to description | `esoi-application:append_to_description` | [hubofhubs/intelligence/critical_thinking/esoi_application/apply.py](esoi_application/apply.py) |  |
| Record field edit | `esoi-application:record_field_edit` | [hubofhubs/intelligence/critical_thinking/esoi_application/apply.py](esoi_application/apply.py) |  |
| Evidence standard | `goal-completion:evidence_standard` | [hubofhubs/intelligence/critical_thinking/goal_completion/goal_completion.py](goal_completion/goal_completion.py) |  |
| Outcome is not empty | `goal-completion:nonempty` | [hubofhubs/intelligence/critical_thinking/goal_completion/goal_completion.py](goal_completion/goal_completion.py) |  |
| Pragmatic stop rule | `goal-completion:pragmatic_stop` | [hubofhubs/intelligence/critical_thinking/goal_completion/goal_completion.py](goal_completion/goal_completion.py) |  |
| Independent review, then the stop rule | `goal-completion:independent_review` | [hubofhubs/intelligence/critical_thinking/goal_completion/goal_completion.py](goal_completion/goal_completion.py) |  |
| Fast-tier model judgment of the stop | `goal-completion:fast_tier_stop` | [hubofhubs/intelligence/critical_thinking/goal_completion/goal_completion.py](goal_completion/goal_completion.py) |  |
| Goal record with default budget | `metric-translation:goal_record` | [hubofhubs/intelligence/critical_thinking/metric_translation/translation.py](metric_translation/translation.py) |  |
| Milestone sentence to metric and tier | `metric-translation:milestone_tier` | [hubofhubs/intelligence/critical_thinking/metric_translation/milestone_tier.py](metric_translation/milestone_tier.py) |  |
| Record fields | `metric-upkeep:record_fields` | [hubofhubs/intelligence/critical_thinking/metric_upkeep/upkeep.py](metric_upkeep/upkeep.py) |  |
| Links held to their evidence | `response-quality:evidence_check` | [hubofhubs/intelligence/critical_thinking/response_quality/evidence_check.py](response_quality/evidence_check.py) |  |
| Day counts that match the calendar | `response-quality:date_arithmetic` | [hubofhubs/intelligence/critical_thinking/response_quality/date_arithmetic.py](response_quality/date_arithmetic.py) |  |
| No em dash | `response-quality:em_dash_free` | [hubofhubs/intelligence/critical_thinking/response_quality/em_dash_free.py](response_quality/em_dash_free.py) |  |
| Figures held to their evidence | `response-quality:grounded_figures` | [hubofhubs/intelligence/critical_thinking/response_quality/figure_grounding.py](response_quality/figure_grounding.py) |  |
| Rating on a stated scale | `response-quality:levelled_rating` | [hubofhubs/intelligence/critical_thinking/response_quality/levelled_rating.py](response_quality/levelled_rating.py) |  |
| Claim-support check | `response-quality:claim_support` |  |  |
| Network passes | `solution-passes:network_passes` | [hubofhubs/intelligence/critical_thinking/solution_passes/passes.py](solution_passes/passes.py) |  |
| No structure | `structure-in-conversation:none` | [hubofhubs/intelligence/critical_thinking/structure_in_conversation/moves.py](structure_in_conversation/moves.py) |  |
| Structure move | `structure-in-conversation:structure_move` | [hubofhubs/intelligence/critical_thinking/structure_in_conversation/moves.py](structure_in_conversation/moves.py) |  |

### Metrics

- Decisions right within a call cap (`metric-decision-check`): A draft decision is right more often after the check than before, within the declared number of model calls, and a decision the checks cannot settle is an abstain rather than a guess.; `esoi run decision_check --impl draft_as_given; esoi run decision_check --impl agreement_check --max-calls 100; esoi run decision_check --impl single_verify --max-calls 50`
- Edits change exactly the field proposed (`metric-esoi-application`): A proposed edit to a spec or metric changes exactly the field it names, an addition is made once, an edit the records location holds for approval is reported as proposed, and an edit that cannot be applied changes nothing.; `esoi run esoi_application --impl record_field_edit; esoi run esoi_application --impl append_to_description`
- Goals judged met only when they are, and iteration stopped when it should be (`metric-goal-completion`): An outcome is met only when it is present, complete as declared and holds every requirement of the done-standard; and iteration the person did not ask for goes on only while the expected gain toward the next milestone is worth its cost, stopping when the goal or milestone is met, at a person's, policy's or ceiling's bound, on a plateau, an oscillation or a regress, and asking when only a person can supply what is missing.; `esoi run goal_completion --impl evidence_standard; esoi run goal_completion --impl nonempty; esoi run goal_completion --impl pragmatic_stop; esoi run goal_completion --impl independent_review`
- A goal record with a target and a budget (`metric-metric-translation`): A request becomes a goal record: metric, target, done-standard and a budget no larger than its parent has left.; `python3 -m pytest tests/test_orchestrate_parts.py`
- Metric states and intermediates are right (`metric-metric-upkeep`): A metric's state matches what its fields say, a reading is recorded once, and an intermediate metric is added once, only when the check agrees it tracks the parent's done test.; `none`
- Judgements that land where the asker's own would (`metric-response-quality`): Ensures a judgement of a piece of work lands where the asker's own judgement would, on the asker's own criteria, so it can stand in for theirs.; `esoi run response_quality --impl evidence_check; esoi run response_quality --impl grounded_figures; esoi run response_quality --impl em_dash_free; esoi run response_quality --impl date_arithmetic`
- Record-held answers reached and followed (`metric-solution-passes`): Where the right answer to a request depends on a record the consumer's network holds, that record reaches the pass of the solution it belongs to and the pass's verdict follows it.; `esoi run solution_passes --impl network_passes`
- Work done right because each touched solution was considered, at a priced cost (`metric-solution-passes-work-outcome`): When a piece of work's right result depends on a record a solution's network holds, the work's output uses that record and reaches the right result; when the work concerns no solution, consideration adds nothing; and what that costs in time and model calls is priced in the same number.; `esoi run solution_passes --impl network_passes`
- Replies make the structure move their turn calls for (`metric-structure-in-conversation`): A reply carries the structure its turn calls for and no more: a plain turn stays plain, a turn that calls for structure shows the problem, ideal, solution, alternatives, metric and milestone from the records first and the draft for what is missing, no existing record is duplicated, a metric value is only one the records hold, and at most one offer keeps the missing pieces.; `esoi run structure_in_conversation --impl none; esoi run structure_in_conversation --impl structure_move`


*Generated from the CSV files beside this page by `esoi readmes`. Edit the CSV files, not this page.*
