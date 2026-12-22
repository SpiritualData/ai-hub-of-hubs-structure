# Start standing work when due

**Purpose:** Let the system start its standing work when it is due, without being asked.

Breadcrumb: [Top](../../../esoi/README.md) > [Intelligence](../README.md) > Start standing work when due

Part of [Intelligence](../README.md)

## [Start standing work when due](README.md) ([`start-standing-work-when-due`](SPECS.md#start-standing-work-when-due))

**Approach:** Given the system's standing schedules and the time, say which are due and as what request, so the Planner can plan them; each trigger says its kind (a requested run, an event, a calendar period, a window of days and time of day, or elapsed time). A schedule may carry a window (`days`, `run_time`, `time_zone`, `grace_minutes`): it is due once in each occasion, from the local time of day until the grace window ends, and not again until the next occasion. Events of a consumer's own come through Body's Intake Sources and are attached to the schedules that name their source. The due work and the other work waiting go to Prioritization, which says what matters first, and the triggers come back in that order. The arms differ in how due is decided (calendar, event, window or elapsed hours).

**Application question:** What should your system start by itself, and when?

**Out of scope:** Doing the work (the flow does that) and deciding whether it may be done unasked (Judgment Calls and the Nervous System do that).

- **Problems:**
  - **[The system only reacts](SPECS.md#hprob-system-waits-to-be-asked):** An AI that acts only when asked misses the standing work (a daily review, a weekly report) and the moment something changed, so people must remember to ask.
  - **[Recurring work falls on days and times](SPECS.md#hprob-recurring-work-has-days-and-times):** Standing work for a person often falls on certain days of the week and a time of day in that person's own time zone (a review on weekday mornings, a report on Friday afternoons), and a late start is still worth doing for a while but not forever. A fixed interval or a calendar period cannot say that: 'every 24 hours' drifts off the time of day, and 'once a day' does not know weekends or whether the moment has come yet.
  - **[Standing work spins its wheels](SPECS.md#hprob-standing-work-spins-its-wheels):** Work that repeats unattended drifts into re-reading a number that cannot move, writing briefs and drafts that no one acts on, staging every item for approval and reporting the same missing access each run, so each run looks busy while little outside it changes.
  - **[Standing instructions grow long and stale](SPECS.md#hprob-standing-instructions-grow-long-and-stale):** The standing instructions of recurring work collect details that are not its purpose: which menu items or links a site has, notes about a deploy or an uncommitted change, a line for each day's run, a copy of a rule that another file already holds. The details go stale while the instructions stay, every run pays to read them, and what the person wants is buried among them.
- **Ideals:**
  - **[The system acts on time](SPECS.md#hideal-the-system-acts-on-time):** Standing work happens when it is due, in the person's own time, or when something happens that calls for it, without anyone having to ask.
  - **[Recurring work keeps its days and times](SPECS.md#hideal-recurring-work-keeps-its-days-and-times):** Recurring work starts on the days and at the time of day its person keeps, in their own time zone, once per occasion, and a start that is a little late still counts.
  - **[Standing work changes something outside itself](SPECS.md#hideal-standing-work-changes-something-outside-itself):** Each run of standing work changes something outside itself that its own acts can move within days, and leaves the next step ordered for the next run.
  - **[Standing instructions stay short and true](SPECS.md#hideal-standing-instructions-stay-short-and-true):** The standing instructions of recurring work carry the human's intent first, in the person's own words, and only what a run needs to serve it: the metric the run's own acts move, its scope and who owns what, the rules each born of a problem it prevents, and pointers to where changing state lives. Being short is how a run keeps its focus on that intent.
- **Used by:** [Turn a request into a response](../../README.md)
- **Entry call:** `hubofhubs.run("start-standing-work-when-due", {'schedules': [], 'now': '2026-07-12T09:00:00Z'})`
- **Selected implementation:** **[Calendar Periods and Events](SPECS.md#start-standing-work-when-duecalendar_and_events):** Due by calendar period in the schedule's own zone, on the days and at the time of day of its window (once per occasion, within its grace), by a run requested after the last run, or by an event after the last run for a reactive schedule; an unreadable time fails open to due.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-start-standing-work-when-due-proactivity):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.3333), (scripted-check, 0.3333), (resource-metering, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[resource-metering](../../self/integrity/measuring_methods/SPECS.md#resource-metering)**
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-start-standing-work-when-due-standing-work-moves-its-metric):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.3333), (scripted-check, 0.3333), (outcome-observation, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[outcome-observation](../../self/integrity/measuring_methods/SPECS.md#outcome-observation)**
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-start-standing-work-when-due-standing-instructions-stay-short-and-true):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 0.3333), (scripted-check, 0.3333), (second-reading, 0.3333)]
  - **Measured by:**
    - **[measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[second-reading](../../self/integrity/measuring_methods/SPECS.md#second-reading)**
- Implemented by: [`hubofhubs/intelligence/__init__.py`](../__init__.py), [`hubofhubs/intelligence/critical_thinking/__init__.py`](../critical_thinking/__init__.py), [`hubofhubs/intelligence/critical_thinking/approach_choice/__init__.py`](../critical_thinking/approach_choice/__init__.py), [`hubofhubs/intelligence/critical_thinking/approach_choice/design_choice_scale.csv`](../critical_thinking/approach_choice/design_choice_scale.csv), [`hubofhubs/intelligence/critical_thinking/approach_choice/forecast_choice.py`](../critical_thinking/approach_choice/forecast_choice.py), [`hubofhubs/intelligence/critical_thinking/approach_choice/interface.py`](../critical_thinking/approach_choice/interface.py), [`hubofhubs/intelligence/critical_thinking/approach_choice/tests/test_forecast_choice.py`](../critical_thinking/approach_choice/tests/test_forecast_choice.py), [`hubofhubs/intelligence/critical_thinking/context_sufficiency/__init__.py`](../critical_thinking/context_sufficiency/__init__.py) and 378 more

### Top implementations of Start standing work when due

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Calendar Periods and Events (`calendar_and_events`) | 100% (43 of 43 cases) | free | selected |
| 2 | Elapsed Hours (`elapsed_hours`) | 51% (22 of 43 cases) | free |  |

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-start-standing-work-when-due-proactivity)**. Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Calendar Periods and Events](SPECS.md#start-standing-work-when-duecalendar_and_events)** | `start-standing-work-when-due:calendar_and_events` | Due by calendar period in the schedule's own zone, on the days and at the time of day of its window (once per occasion, within its grace), by a run requested after the last run, or by an event after the last run for a reactive schedule; an unreadable time fails open to due. | [`triggers.py`](triggers.py) | selected | none |
| **[Elapsed Hours](SPECS.md#start-standing-work-when-dueelapsed_hours)** | `start-standing-work-when-due:elapsed_hours` | Due when the cadence's hours have passed since the last run. | [`triggers.py`](triggers.py) |  | none |
| **[Standing Work Standard](SPECS.md#start-standing-work-when-duestanding_work_standard)** | `start-standing-work-when-due:standing_work_standard` | A prompt constant of nine points that every unattended recurring run is given and that whoever writes the standing instructions of such a run reads: count acts not reports, act with what the run has, plan around the people as they are, report a blocker once, treat every run as a trial, leave the next step ordered, scale on few tokens, and sample and schedule review. A consumer imports it through the public api. | [`standing_work.py`](standing_work.py) |  | none |
| **[Standing Instructions Standard](SPECS.md#start-standing-work-when-duestanding_instructions_standard)** | `start-standing-work-when-due:standing_instructions_standard` | A prompt constant of five points shown to whoever writes or edits the standing instructions of a recurring run and put in that run's brief: the person's intent first and in their words, marked with quotation marks, with human directions a run needs only sometimes kept in the index and specification and not in the text, only what every run needs to serve it, nothing that changes while the purpose stays the same, no copies of what another file holds, and the running copy is the source. | [`standing_work.py`](standing_work.py) |  | none |
| **[Incoming Items Standard](SPECS.md#start-standing-work-when-dueincoming_items_standard)** | `start-standing-work-when-due:incoming_items_standard` | A prompt constant of six points put in the brief of a run that is handed what arrived on its quest since it last looked, and the rule a consumer's intake code follows: every channel is a source registered once, seen is kept per reader and applied is recorded on the item where it lives, a run acts on what bears on its work and accounts for every item, done only when nothing more is owed to the person, nothing is dropped by a size cap, and a failed run moves nothing. | [`standing_work.py`](standing_work.py) |  | none |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-start-standing-work-when-due-proactivity):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use. (leader `calendar_and_events`, 43 of 43 cases)
- **[Measure implementations on real cases](SPECS.md#metric-for-start-standing-work-when-due-standing-work-moves-its-metric):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
- **[Measure implementations on real cases](SPECS.md#metric-for-start-standing-work-when-due-standing-instructions-stay-short-and-true):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.

## Problems

- **[The system only reacts](SPECS.md#hprob-system-waits-to-be-asked):** An AI that acts only when asked misses the standing work (a daily review, a weekly report) and the moment something changed, so people must remember to ask.
- **[Recurring work falls on days and times](SPECS.md#hprob-recurring-work-has-days-and-times):** Standing work for a person often falls on certain days of the week and a time of day in that person's own time zone (a review on weekday mornings, a report on Friday afternoons), and a late start is still worth doing for a while but not forever. A fixed interval or a calendar period cannot say that: 'every 24 hours' drifts off the time of day, and 'once a day' does not know weekends or whether the moment has come yet.
- **[Standing work spins its wheels](SPECS.md#hprob-standing-work-spins-its-wheels):** Work that repeats unattended drifts into re-reading a number that cannot move, writing briefs and drafts that no one acts on, staging every item for approval and reporting the same missing access each run, so each run looks busy while little outside it changes.
- **[Standing instructions grow long and stale](SPECS.md#hprob-standing-instructions-grow-long-and-stale):** The standing instructions of recurring work collect details that are not its purpose: which menu items or links a site has, notes about a deploy or an uncommitted change, a line for each day's run, a copy of a rule that another file already holds. The details go stale while the instructions stay, every run pays to read them, and what the person wants is buried among them.

## Ideals

- **[The system acts on time](SPECS.md#hideal-the-system-acts-on-time):** Standing work happens when it is due, in the person's own time, or when something happens that calls for it, without anyone having to ask.
- **[Recurring work keeps its days and times](SPECS.md#hideal-recurring-work-keeps-its-days-and-times):** Recurring work starts on the days and at the time of day its person keeps, in their own time zone, once per occasion, and a start that is a little late still counts.
- **[Standing work changes something outside itself](SPECS.md#hideal-standing-work-changes-something-outside-itself):** Each run of standing work changes something outside itself that its own acts can move within days, and leaves the next step ordered for the next run.
- **[Standing instructions stay short and true](SPECS.md#hideal-standing-instructions-stay-short-and-true):** The standing instructions of recurring work carry the human's intent first, in the person's own words, and only what a run needs to serve it: the metric the run's own acts move, its scope and who owns what, the rules each born of a problem it prevents, and pointers to where changing state lives. Being short is how a run keeps its focus on that intent.

## Where to go next

- Up: [hubofhubs](../../README.md)
- Intent: [Intelligence](../README.md)
- Repository: [top README](../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
