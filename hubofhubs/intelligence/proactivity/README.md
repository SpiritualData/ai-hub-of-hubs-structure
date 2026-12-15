# Proactivity

**Purpose:** Let the system start its standing work when it is due, without being asked.

Breadcrumb: [Top](../../../esoi/README.md) > [How the AI processes information](../README.md) > Proactivity

Part of [How the AI processes information](../README.md)

## Proactivity (`proactivity`)

- Out of scope: Doing the work (the flow does that) and deciding whether it may be done unasked (Judgment Calls and the Nervous System do that).
- Delegates to: planner, prioritization, intake-sources
- Entry call: `hubofhubs.run("proactivity", {'schedules': [], 'now': '2026-07-12T09:00:00Z'})`
- Selected implementation: Calendar periods and events (`calendar_and_events`)
- Metric: Schedules due when they should be, Standing work that moves its own metric, Standing instructions stay short and true
- Implemented by: [`hubofhubs/intelligence/__init__.py`](../__init__.py), [`hubofhubs/intelligence/critical_thinking/__init__.py`](../critical_thinking/__init__.py), [`hubofhubs/intelligence/critical_thinking/decision_check/__init__.py`](../critical_thinking/decision_check/__init__.py), [`hubofhubs/intelligence/critical_thinking/decision_check/agreement.py`](../critical_thinking/decision_check/agreement.py), [`hubofhubs/intelligence/critical_thinking/decision_check/checks.py`](../critical_thinking/decision_check/checks.py), [`hubofhubs/intelligence/critical_thinking/decision_check/interface.py`](../critical_thinking/decision_check/interface.py), [`hubofhubs/intelligence/critical_thinking/decision_check/mistakes.py`](../critical_thinking/decision_check/mistakes.py), [`hubofhubs/intelligence/critical_thinking/decision_check/remainder.py`](../critical_thinking/decision_check/remainder.py) and 321 more

### Top implementations of Proactivity

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Calendar periods and events (`calendar_and_events`) | 100% (43 of 43 cases) | free | selected |
| 2 | Elapsed hours (`elapsed_hours`) | 51% (22 of 43 cases) | free |  |

**How it is scored:** Schedules due when they should be. Exactly the schedules that are due are named, over calendar periods in the schedule's own zone, the days and time of day of a window, requested runs and events.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Calendar periods and events | `proactivity:calendar_and_events` | Due by calendar period in the schedule's own zone, on the days and at the time of day of its window (once per occasion, within its grace), by a run requested after the last run, or by an event after the last run for a reactive schedule; an unreadable time fails open to due. | [`triggers.py`](triggers.py) | selected |
| Elapsed hours | `proactivity:elapsed_hours` | Due when the cadence's hours have passed since the last run. | [`triggers.py`](triggers.py) |  |
| Standing work standard | `proactivity:standing_work_standard` | A prompt constant of nine points that every unattended recurring run is given and that whoever writes the standing instructions of such a run reads: count acts not reports, act with what the run has, plan around the people as they are, report a blocker once, treat every run as a trial, leave the next step ordered, scale on few tokens, and sample and schedule review. A consumer imports it through the public api. | [`standing_work.py`](standing_work.py) |  |
| Standing instructions standard | `proactivity:standing_instructions_standard` | A prompt constant of five points shown to whoever writes or edits the standing instructions of a recurring run and put in that run's brief: the person's intent first and in their words, marked with quotation marks, with human directions a run needs only sometimes kept in the index and specification and not in the text, only what every run needs to serve it, nothing that changes while the purpose stays the same, no copies of what another file holds, and the running copy is the source. | [`standing_work.py`](standing_work.py) |  |
| Incoming items standard | `proactivity:incoming_items_standard` | A prompt constant of six points put in the brief of a run that is handed what arrived on its quest since it last looked, and the rule a consumer's intake code follows: every channel is a source registered once, seen is kept per reader and applied is recorded on the item where it lives, a run acts on what bears on its work and accounts for every item, done only when nothing more is owed to the person, nothing is dropped by a size cap, and a failed run moves nothing. | [`standing_work.py`](standing_work.py) |  |

## Metrics

- Schedules due when they should be (`metric-proactivity`): Exactly the schedules that are due are named, over calendar periods in the schedule's own zone, the days and time of day of a window, requested runs and events. (leader `calendar_and_events`, 43 of 43 cases)
- Standing work that moves its own metric (`metric-standing-work-moves-its-metric`): Whether a piece of standing work is written and run so that each run changes its own metric
- Standing instructions stay short and true (`metric-standing-instructions-stay-short-and-true`): Whether the standing instructions of recurring work put the person's intent first, in their words, and hold beside it only what a run needs, so each run reads little, keeps its attention on that intent and never acts on a line that has stopped being true.

## Problems

- The system only reacts (`hprob-system-waits-to-be-asked`): An AI that acts only when asked misses the standing work (a daily review, a weekly report) and the moment something changed, so people must remember to ask.
- Recurring work falls on days and times (`hprob-recurring-work-has-days-and-times`): Standing work for a person often falls on certain days of the week and a time of day in that person's own time zone (a review on weekday mornings, a report on Friday afternoons), and a late start is still worth doing for a while but not forever. A fixed interval or a calendar period cannot say that: 'every 24 hours' drifts off the time of day, and 'once a day' does not know weekends or whether the moment has come yet.
- Standing work spins its wheels (`hprob-standing-work-spins-its-wheels`): Work that repeats unattended drifts into re-reading a number that cannot move, writing briefs and drafts that no one acts on, staging every item for approval and reporting the same missing access each run, so each run looks busy while little outside it changes.
- Standing instructions grow long and stale (`hprob-standing-instructions-grow-long-and-stale`): The standing instructions of recurring work collect details that are not its purpose: which menu items or links a site has, notes about a deploy or an uncommitted change, a line for each day's run, a copy of a rule that another file already holds. The details go stale while the instructions stay, every run pays to read them, and what the person wants is buried among them.

## Ideals

- The system acts on time (`hideal-the-system-acts-on-time`): Standing work happens when it is due, in the person's own time, or when something happens that calls for it, without anyone having to ask.
- Recurring work keeps its days and times (`hideal-recurring-work-keeps-its-days-and-times`): Recurring work starts on the days and at the time of day its person keeps, in their own time zone, once per occasion, and a start that is a little late still counts.
- Standing work changes something outside itself (`hideal-standing-work-changes-something-outside-itself`): Each run of standing work changes something outside itself that its own acts can move within days, and leaves the next step ordered for the next run.
- Standing instructions stay short and true (`hideal-standing-instructions-stay-short-and-true`): The standing instructions of recurring work carry the human's intent first, in the person's own words, and only what a run needs to serve it: the metric the run's own acts move, its scope and who owns what, the rules each born of a problem it prevents, and pointers to where changing state lives. Being short is how a run keeps its focus on that intent.

## Where to go next

- Up: [hubofhubs](../../README.md)
- Intent: [How the AI processes information](../README.md)
- Repository: [top README](../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
