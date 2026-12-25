# Specifications of proactivity

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Intelligence](../SPECS.md#intelligence)

## Problems

### hprob-system-waits-to-be-asked

<!-- esoi-base: name=ef883e77 description=3ae75a35 who_has_it=c3c8a133 significance=3a124c48 impediment=5edd5980 workarounds=161d6b7b solution_ids=062a2b79 ideal_ids=ad1e8f73 parent_problem_ids=65c534e6 -->

**Name:** The system only reacts

**Description:** An AI that acts only when asked misses the standing work (a daily review, a weekly report) and the moment something changed, so people must remember to ask.

**Who has it:** Anyone who wants the system to do standing work on time.

**Significance:** Standing work that depends on a person remembering is done late or not at all.

**Impediment:** Simple schedules go wrong in quiet ways: one late run shifts every later one, an evening run is read in the wrong time zone, and an unreadable time can stop a schedule.

**Workarounds:** Cron jobs, reminders, and the scheduled tasks some assistants offer, each set up by hand.

**Solution ids:**
- [start-standing-work-when-due](#start-standing-work-when-due) (Start standing work when due)

**Ideal ids:**
- [hideal-the-system-acts-on-time](#hideal-the-system-acts-on-time) (The system acts on time)

**Parent problem ids:**
- [HP5](../../SPECS.md#hp5) (Parts not judged by what they add to the whole)

> Not filled in (add a line such as `**Constraints:** text` to fill one): Constraints.

### hprob-recurring-work-has-days-and-times

<!-- esoi-base: name=f775adeb description=d8a4ebd8 who_has_it=b7520c27 significance=15a19e99 impediment=c7f8a156 workarounds=91a84229 solution_ids=062a2b79 ideal_ids=c3f2b88e parent_problem_ids=a19deea7 -->

**Name:** Recurring work falls on days and times

**Description:** Standing work for a person often falls on certain days of the week and a time of day in that person's own time zone (a review on weekday mornings, a report on Friday afternoons), and a late start is still worth doing for a while but not forever. A fixed interval or a calendar period cannot say that: 'every 24 hours' drifts off the time of day, and 'once a day' does not know weekends or whether the moment has come yet.

**Who has it:** Anyone whose recurring work follows a working week in their own time zone.

**Significance:** Work that starts at the wrong hour, on a rest day or a day late interrupts people or is missed, and a clock change shifts it by an hour without anyone noticing.

**Impediment:** The moment a time of day arrives depends on the time zone and its daylight-saving changes (a local time can happen twice or not at all), a window that opens near midnight reaches into the next day, and a run that is only slightly late should still count while one that is hours late should wait for the next occasion.

**Workarounds:** Cron expressions and calendar reminders, each written by hand per zone and unaware of whether the last run already covered the occasion.

**Solution ids:**
- [start-standing-work-when-due](#start-standing-work-when-due) (Start standing work when due)

**Ideal ids:**
- [hideal-recurring-work-keeps-its-days-and-times](#hideal-recurring-work-keeps-its-days-and-times) (Recurring work keeps its days and times)

**Parent problem ids:**
- [hprob-system-waits-to-be-asked](#hprob-system-waits-to-be-asked) (The system only reacts)

> Not filled in (add a line such as `**Constraints:** text` to fill one): Constraints.

### hprob-standing-work-spins-its-wheels

<!-- esoi-base: name=bd89d05c description=0f61cdc3 who_has_it=ef5ea3b5 significance=3e297869 impediment=a95e2da2 workarounds=cc6b3e65 solution_ids=062a2b79 ideal_ids=0e0d4ba7 parent_problem_ids=a19deea7 -->

**Name:** Standing work spins its wheels

**Description:** Work that repeats unattended drifts into re-reading a number that cannot move, writing briefs and drafts that no one acts on, staging every item for approval and reporting the same missing access each run, so each run looks busy while little outside it changes.

**Who has it:** Anyone who sets a system to do recurring work unattended and the people who write its standing instructions.

**Significance:** Standing work exists to change something outside itself each time it runs; a run that only reports leaves the person with the same work and a growing pile of text.

**Impediment:** Each report looks like progress, a blocker repeated is easy to mistake for a status, and the instructions of a recurring run are written once and rarely rated against what the runs did.

**Workarounds:** A schedule that starts the run on time (the triggers of this solution), approval of every item, and a summary at the end of each run.

**Solution ids:**
- [start-standing-work-when-due](#start-standing-work-when-due) (Start standing work when due)

**Ideal ids:**
- [hideal-standing-work-changes-something-outside-itself](#hideal-standing-work-changes-something-outside-itself) (Standing work changes something outside itself)

**Parent problem ids:**
- [hprob-system-waits-to-be-asked](#hprob-system-waits-to-be-asked) (The system only reacts)

> Not filled in (add a line such as `**Constraints:** text` to fill one): Constraints.

### hprob-standing-instructions-grow-long-and-stale

<!-- esoi-base: name=6379e8ec description=6cda071f who_has_it=c63d6e8d significance=06099620 impediment=c424bd5d workarounds=0dac3a9f solution_ids=062a2b79 ideal_ids=e461e810 parent_problem_ids=8b9e15ef -->

**Name:** Standing instructions grow long and stale

**Description:** The standing instructions of recurring work collect details that are not its purpose: which menu items or links a site has, notes about a deploy or an uncommitted change, a line for each day's run, a copy of a rule that another file already holds. The details go stale while the instructions stay, every run pays to read them, and what the person wants is buried among them.

**Who has it:** The person whose intent the recurring work serves and who pays for each run, and anyone, person or AI, who writes or edits its instructions.

**Significance:** The whole text is the prompt of every run, so each surplus line costs tokens on every run and draws the run's attention from what the person wants, and a line that is no longer true can send a run to act on something that has changed.

**Impediment:** Each added line was true when written and helped one run, so nothing marks the moment the text stopped being instructions and became a log; the person adding a line sees their own line and not the total; and much of a long text is rules the person stated, which must stay in their words, so a size limit alone pushes a writer to cut the wrong lines.

**Workarounds:** A status page rewritten each week, a size limit on the field that holds the text, and asking a later run to tidy up.

**Solution ids:**
- [start-standing-work-when-due](#start-standing-work-when-due) (Start standing work when due)

**Ideal ids:**
- [hideal-standing-instructions-stay-short-and-true](#hideal-standing-instructions-stay-short-and-true) (Standing instructions stay short and true)

**Parent problem ids:**
- [hprob-standing-work-spins-its-wheels](#hprob-standing-work-spins-its-wheels) (Standing work spins its wheels)

> Not filled in (add a line such as `**Constraints:** text` to fill one): Constraints.

## Ideals

### hideal-the-system-acts-on-time

<!-- esoi-base: name=b2aaa750 principle=a51c08c2 state_description=a958d6fd hints_of_measurement=7dde7a26 problem_ids=a19deea7 solution_ids=062a2b79 parent_ideal_ids=6faded02 -->

**Name:** The system acts on time

**Principle:** Standing work happens when it is due, in the person's own time, or when something happens that calls for it, without anyone having to ask.

**State description:** Each schedule runs once per period, a requested run runs, an event runs a reactive schedule, and a corrupt time never stops one.

**Hints of measurement:** Schedules due against schedules that should be due, over the cadence, zone, request and event cases.

**Problem ids:**
- [hprob-system-waits-to-be-asked](#hprob-system-waits-to-be-asked) (The system only reacts)

**Solution ids:**
- [start-standing-work-when-due](#start-standing-work-when-due) (Start standing work when due)

**Parent ideal ids:**
- [HI3](../../SPECS.md#hi3) (Always current)

### hideal-recurring-work-keeps-its-days-and-times

<!-- esoi-base: name=b31a362c principle=3a444f16 state_description=f103ec35 hints_of_measurement=12d5ca96 problem_ids=c286456c solution_ids=062a2b79 parent_ideal_ids=ad1e8f73 -->

**Name:** Recurring work keeps its days and times

**Principle:** Recurring work starts on the days and at the time of day its person keeps, in their own time zone, once per occasion, and a start that is a little late still counts.

**State description:** A schedule with days, a time of day, a time zone and a grace window is due once in each occasion, from the moment it arrives until the grace window ends, whatever the daylight-saving changes, and not on other days.

**Hints of measurement:** Schedules due against schedules that should be due, over the day, time, time zone, grace and daylight-saving cases.

**Problem ids:**
- [hprob-recurring-work-has-days-and-times](#hprob-recurring-work-has-days-and-times) (Recurring work falls on days and times)

**Solution ids:**
- [start-standing-work-when-due](#start-standing-work-when-due) (Start standing work when due)

**Parent ideal ids:**
- [hideal-the-system-acts-on-time](#hideal-the-system-acts-on-time) (The system acts on time)

### hideal-standing-work-changes-something-outside-itself

<!-- esoi-base: name=0be8c7ee principle=e266f158 state_description=07ea25fe hints_of_measurement=0245370d problem_ids=8b9e15ef solution_ids=062a2b79 parent_ideal_ids=ad1e8f73 -->

**Name:** Standing work changes something outside itself

**Principle:** Each run of standing work changes something outside itself that its own acts can move within days, and leaves the next step ordered for the next run.

**State description:** The standing instructions meet the nine points of the standing work standard, and the metric of the work moves in most of its recent real runs through the run's own acts.

**Hints of measurement:** The share of the nine points the standing instructions meet, then the share of recent real runs whose metric moved.

**Problem ids:**
- [hprob-standing-work-spins-its-wheels](#hprob-standing-work-spins-its-wheels) (Standing work spins its wheels)

**Solution ids:**
- [start-standing-work-when-due](#start-standing-work-when-due) (Start standing work when due)

**Parent ideal ids:**
- [hideal-the-system-acts-on-time](#hideal-the-system-acts-on-time) (The system acts on time)

### hideal-standing-instructions-stay-short-and-true

<!-- esoi-base: name=371be3a4 principle=df902a03 state_description=ca91a365 hints_of_measurement=e884b4b7 problem_ids=848b3cd0 solution_ids=062a2b79 parent_ideal_ids=0e0d4ba7 -->

**Name:** Standing instructions stay short and true

**Principle:** The standing instructions of recurring work carry the human's intent first, in the person's own words, and only what a run needs to serve it: the metric the run's own acts move, its scope and who owns what, the rules each born of a problem it prevents, and pointers to where changing state lives. Being short is how a run keeps its focus on that intent.

**State description:** The person's own stated purpose and direction come first, in their own words, marked with quotation marks (typos corrected). Not every human direction sits in the instructions: what an AI sees at a given moment is chosen by the index, the guidance selected for that moment and the specification, so a direction a run needs only sometimes lives there, quoted, and every one the person stated stays reachable. The instructions are as short as that intent allows. Nothing in them changes unless the purpose changes: no menu items, link lists, deploy notes or per-day lines. Every rule names the problem it prevents. State and findings live in the notes and files the run reads, and the instructions point to them. What the system runs is the text of the instructions' source file, so an edit to the source reaches the run.

**Hints of measurement:** For each instruction text: whether the person's intent comes first and every intent they stated is still reachable in their words (quoted in the text, or in the specification or index that brings it in), its size against a budget, the count of details that change without the purpose changing, the share of its rules that name a problem they prevent, the count of facts copied from a file the run reads, whether it meets the standing work standard, and whether the running copy matches the source. Read beside whether the runs' own metric moved.

**Problem ids:**
- [hprob-standing-instructions-grow-long-and-stale](#hprob-standing-instructions-grow-long-and-stale) (Standing instructions grow long and stale)

**Solution ids:**
- [start-standing-work-when-due](#start-standing-work-when-due) (Start standing work when due)

**Parent ideal ids:**
- [hideal-standing-work-changes-something-outside-itself](#hideal-standing-work-changes-something-outside-itself) (Standing work changes something outside itself)

## Solutions

### start-standing-work-when-due

<!-- esoi-base: name=cb3ebf22 approach=e52c06ce purpose=bfc7d296 description=b72aee90 out_of_scope=b27e3859 measures_of_success=bfc7d296 milestones=fbe3843d knowledge=2b62c76b parameters=d3e38c71 inputs=91592d4d outputs=3229628f effects=28497c56 usage_notes=d0e19b86 application_question=3cb0a550 operator=6ca025f8 problem_ids=1252ea5f ideal_ids=3333df14 metric_ids=72249bfa implementations=f0a2e771 interface_name=bc82f7f1 selected=c3c2249a authoritative_metric_id=546056f0 milestones_sentence=e36ec83a -->

> Chosen now: [Calendar Periods and Events](#start-standing-work-when-duecalendar_and_events) (it is the one selected and the metric determines it best, 43 of 43 cases).

**Name:** Start standing work when due

**Approach:** Given the system's standing schedules and the time, say which are due and as what request, so the Planner can plan them; each trigger says its kind (a requested run, an event, a calendar period, a window of days and time of day, or elapsed time). A schedule may carry a window (`days`, `run_time`, `time_zone`, `grace_minutes`): it is due once in each occasion, from the local time of day until the grace window ends, and not again until the next occasion. Events of a consumer's own come through Body's Intake Sources and are attached to the schedules that name their source. The due work and the other work waiting go to Prioritization, which says what matters first, and the triggers come back in that order. The arms differ in how due is decided (calendar, event, window or elapsed hours).

**Purpose:** Let the system start its standing work when it is due, without being asked.

**Description:** Says which of the system's standing schedules are due, by calendar period in their own zone, on the days of the week and at the time of day a schedule keeps (with a grace window), by a requested run or by an event since the last run, so the system acts without being asked.

**Out of scope:** Doing the work (the flow does that) and deciding whether it may be done unasked (Judgment Calls and the Nervous System do that).

**Measures of success:** Let the system start its standing work when it is due, without being asked.

**Milestones:**
- let-system-start [metric=metric-proactivity@tier-2]
  - **Sentence:** Let the system start its standing work when it is due, without being asked. (authoritative metric metric-proactivity).

**Knowledge:**
- Standing work that reacts to new insights is never triggered by an insight already marked as acted on. *(lesson; person:the author, 2026-12-01 (said once))* <!-- k-proactivity-1 -->

**Parameters:**
- trigger_limit (how many upcoming triggers are listed, 1 when none is given)
- time (the time, now when none is given)

**Inputs:**
- schedules (the schedules)
- events (the events pulled from Intake Sources)
- prioritization_answer (optionally, a Prioritization answer)

**Outputs:** due_triggers (the triggers that are due: schedule, kind, reason and the request to run, in priority order when Prioritization was asked, with rank, priority reason and metric)

**Effects:** read_only (reads the schedules it is given and the time; it starts nothing itself)

**Usage notes:** `hubofhubs.run("start-standing-work-when-due", {"schedules": [...], "now": "2026-07-12T09:00:00Z"})` returns the due triggers; docs/how-to/build-an-autopilot-on-the-hub.md builds a whole autopilot on it. In a person's words it is asked for as: do it without being asked, remind me when it is due, run it on a schedule, check back later, keep a long-running job going in the background.

**Application question:** What should your system start by itself, and when?

**Operator:** scheduler (automation)

**Problem ids:**
- [hprob-system-waits-to-be-asked](#hprob-system-waits-to-be-asked) (The system only reacts)
- [hprob-recurring-work-has-days-and-times](#hprob-recurring-work-has-days-and-times) (Recurring work falls on days and times)
- [hprob-standing-work-spins-its-wheels](#hprob-standing-work-spins-its-wheels) (Standing work spins its wheels)
- [hprob-standing-instructions-grow-long-and-stale](#hprob-standing-instructions-grow-long-and-stale) (Standing instructions grow long and stale)

**Ideal ids:**
- [hideal-the-system-acts-on-time](#hideal-the-system-acts-on-time) (The system acts on time)
- [hideal-recurring-work-keeps-its-days-and-times](#hideal-recurring-work-keeps-its-days-and-times) (Recurring work keeps its days and times)
- [hideal-standing-work-changes-something-outside-itself](#hideal-standing-work-changes-something-outside-itself) (Standing work changes something outside itself)
- [hideal-standing-instructions-stay-short-and-true](#hideal-standing-instructions-stay-short-and-true) (Standing instructions stay short and true)

**Metric ids:**
- [metric-proactivity](#metric-for-start-standing-work-when-due-proactivity)
- [metric-standing-work-moves-its-metric](#metric-for-start-standing-work-when-due-standing-work-moves-its-metric)
- [metric-standing-instructions-stay-short-and-true](#metric-for-start-standing-work-when-due-standing-instructions-stay-short-and-true)

**Implementations:**
- [calendar_and_events](#start-standing-work-when-duecalendar_and_events) (Calendar Periods and Events)
- [elapsed_hours](#start-standing-work-when-dueelapsed_hours) (Elapsed Hours)
- [standing_work_standard](#start-standing-work-when-duestanding_work_standard) (Standing Work Standard)
- [standing_instructions_standard](#start-standing-work-when-duestanding_instructions_standard) (Standing Instructions Standard)
- [incoming_items_standard](#start-standing-work-when-dueincoming_items_standard) (Incoming Items Standard)

**Interface name:** Proactive

**Selected:** [calendar_and_events](#start-standing-work-when-duecalendar_and_events) (Calendar Periods and Events)

**Authoritative metric id:** [metric-proactivity](#metric-for-start-standing-work-when-due-proactivity)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Tags:** text` to fill one): Tags.

## Implementations

### start-standing-work-when-due:calendar_and_events

<!-- esoi-base: name=18016453 description=217e1408 advantages=d2d817a1 disadvantages=93f5cc36 artifacts=230b796f solution_id=062a2b79 -->

**Name:** Calendar Periods and Events

**Description:** Due by calendar period in the schedule's own zone, on the days and at the time of day of its window (once per occasion, within its grace), by a run requested after the last run, or by an event after the last run for a reactive schedule; an unreadable time fails open to due.

**Advantages:** A late run never skips the next morning, an evening run is read in its own zone, a window keeps its wall-clock time across daylight-saving changes and a corrupt stamp never stalls a schedule.

**Disadvantages:** Daily, weekly and monthly periods and one time of day on chosen days; an arbitrary cron expression is not read, and an unreadable window is an error, not a guess.

**Artifacts:**
- [hubofhubs/intelligence/proactivity/triggers.py](triggers.py)

**Solution id:** [start-standing-work-when-due](#start-standing-work-when-due) (Start standing work when due)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### start-standing-work-when-due:elapsed_hours

<!-- esoi-base: name=cc8c69f9 description=53a61ebf advantages=d7cc9881 disadvantages=59357b8e artifacts=230b796f solution_id=062a2b79 -->

**Name:** Elapsed Hours

**Description:** Due when the cadence's hours have passed since the last run.

**Advantages:** Simple.

**Disadvantages:** One late run puts the next morning inside the window and the schedule quietly skips a day: the bound the calendar arm has to beat.

**Artifacts:**
- [hubofhubs/intelligence/proactivity/triggers.py](triggers.py)

**Solution id:** [start-standing-work-when-due](#start-standing-work-when-due) (Start standing work when due)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### start-standing-work-when-due:standing_work_standard

<!-- esoi-base: name=f63eb4dc description=14c179bd advantages=f83e9cb7 disadvantages=223db1a4 artifacts=74143ae9 solution_id=062a2b79 -->

**Name:** Standing Work Standard

**Description:** A prompt constant of nine points that every unattended recurring run is given and that whoever writes the standing instructions of such a run reads: count acts not reports, act with what the run has, plan around the people as they are, report a blocker once, treat every run as a trial, leave the next step ordered, scale on few tokens, and sample and schedule review. A consumer imports it through the public api.

**Advantages:** Written once and shared, so no consumer keeps its own copy; it changes what a run does outside itself, not when it starts.

**Disadvantages:** A prompt asks and does not enforce: a run can state the points and still not meet them, which the metric's later stages read from the run's own results.

**Artifacts:**
- [hubofhubs/intelligence/proactivity/standing_work.py](standing_work.py)

**Solution id:** [start-standing-work-when-due](#start-standing-work-when-due) (Start standing work when due)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### start-standing-work-when-due:standing_instructions_standard

<!-- esoi-base: name=a15942fe description=57f0ef0c advantages=67a74636 disadvantages=6b5f1feb artifacts=74143ae9 solution_id=062a2b79 -->

**Name:** Standing Instructions Standard

**Description:** A prompt constant of five points shown to whoever writes or edits the standing instructions of a recurring run and put in that run's brief: the person's intent first and in their words, marked with quotation marks, with human directions a run needs only sometimes kept in the index and specification and not in the text, only what every run needs to serve it, nothing that changes while the purpose stays the same, no copies of what another file holds, and the running copy is the source.

**Advantages:** Written once and shared, so every consumer and every AI that writes autopilot instructions reads the same standard; short, so it adds little to the brief it rides in.

**Disadvantages:** A prompt asks and does not enforce: a text can be read against the five points and still carry stale lines, which the metric's counted and read stages measure.

**Artifacts:**
- [hubofhubs/intelligence/proactivity/standing_work.py](standing_work.py)

**Solution id:** [start-standing-work-when-due](#start-standing-work-when-due) (Start standing work when due)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

### start-standing-work-when-due:incoming_items_standard

<!-- esoi-base: name=5576e746 description=e3ab5c80 advantages=ac7d423c disadvantages=14b83edf artifacts=74143ae9 solution_id=062a2b79 -->

**Name:** Incoming Items Standard

**Description:** A prompt constant of six points put in the brief of a run that is handed what arrived on its quest since it last looked, and the rule a consumer's intake code follows: every channel is a source registered once, seen is kept per reader and applied is recorded on the item where it lives, a run acts on what bears on its work and accounts for every item, done only when nothing more is owed to the person, nothing is dropped by a size cap, and a failed run moves nothing.

**Advantages:** One definition for every consumer (QAR's context updates, a chat, a session), so a new input channel needs no instruction text anywhere; short, and carried only by runs that were handed items.

**Disadvantages:** A prompt asks and does not enforce: whether a run marks only fully applied items done is seen in its receipts and in the items it closes, not by this text.

**Artifacts:**
- [hubofhubs/intelligence/proactivity/standing_work.py](standing_work.py)

**Solution id:** [start-standing-work-when-due](#start-standing-work-when-due) (Start standing work when due)

> Not filled in (add a line such as `**Uses solution ids:** text` to fill one): Uses solution ids, Sub intent.

## Metrics

### Metric for Start standing work when due (proactivity)

<!-- esoi-base: purpose=ea68bba8 limitations=13fd8892 cascading_conditionals=d0d53fab formula=1f00d1f7 cascading_conditionals_when=2b7ff49e solution_ids=062a2b79 measuring_solution_ids=3fbb6d3b ideal_ids=ad1e8f73 command=8f768651 parent_metric_ids=991da9df -->

**Metric id:** metric-proactivity · **Measures:** [start-standing-work-when-due](#start-standing-work-when-due)

**Formula:** [(measurement-harness, 0.3333), (scripted-check, 0.3333), (resource-metering, 0.3333)]

> **Measured by:**
>
> - **measurement-harness** ([measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness))
> - **scripted-check** ([scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check))
> - **resource-metering** ([resource-metering](../../self/integrity/measuring_methods/SPECS.md#resource-metering))

**Purpose:** Two source-tagged families of cases (evaluation/proactivity/build_cases.py): standing cadence, run-request and reactive-event rules (kind schedule, 18) and invented neutral window cases for weekday, time of day, time zone, grace and daylight-saving edges (kind window, 25), each with an origin; one number: the share of cases with exactly the right schedules, every case counting the same. Cannot see: Forty-three cases written by hand from the rules; cron-style expressions beyond days and one time of day, and calendars of holidays, are not covered.

**Limitations:** Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:**
- free [sample=full | real=no | gate=competitive | tier=2]
  - **When:** the arm and its rivals were recorded on the same cases

**Solution ids:**
- [start-standing-work-when-due](#start-standing-work-when-due) (Start standing work when due)

**Measuring solution ids:**
- [measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)
- [resource-metering](../../self/integrity/measuring_methods/SPECS.md#resource-metering)

**Ideal ids:**
- [hideal-the-system-acts-on-time](#hideal-the-system-acts-on-time) (The system acts on time)

**Command:** esoi run proactivity --impl calendar_and_events; esoi run proactivity --impl elapsed_hours

**Parent metric ids:**
- [metric-the-intelligence](../../SPECS.md#metric-for-turn-a-request-into-a-response)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters.

### Metric for Start standing work when due (standing-work-moves-its-metric)

<!-- esoi-base: purpose=293fd479 limitations=13fd8892 cascading_conditionals=c930080f formula=524c4ae3 cascading_conditionals_when=c43068b9 solution_ids=062a2b79 measuring_solution_ids=d4cd8f16 ideal_ids=0e0d4ba7 command=c415fa80 parent_metric_ids=991da9df -->

**Metric id:** metric-standing-work-moves-its-metric · **Measures:** [start-standing-work-when-due](#start-standing-work-when-due)

**Formula:** [(measurement-harness, 0.3333), (scripted-check, 0.3333), (outcome-observation, 0.3333)]

> **Measured by:**
>
> - **measurement-harness** ([measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness))
> - **scripted-check** ([scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check))
> - **outcome-observation** ([outcome-observation](../../self/integrity/measuring_methods/SPECS.md#outcome-observation))

**Purpose:** share of the nine points its standing instructions meet, then share of its recent runs whose metric moved. Cannot see: A run can move a count without moving the outcome, so the outcome is read beside it.

**Limitations:** Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:**
- instructions [sample=full | real=no | gate=all-pass | tier=1]
  - **When:** rate the standing instructions against the nine points of the standing work standard, one point each, 0 to 9, no run needed; proceed at 6 or more
- one [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **When:** one real run: its metric after differs from before through the run's own acts
- recent [sample=sample:7 | real=yes | gate=competitive | tier=4]
  - **When:** the share of the last 7 real runs whose metric moved, target five of seven

**Solution ids:**
- [start-standing-work-when-due](#start-standing-work-when-due) (Start standing work when due)

**Measuring solution ids:**
- [measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)
- [outcome-observation](../../self/integrity/measuring_methods/SPECS.md#outcome-observation)

**Ideal ids:**
- [hideal-standing-work-changes-something-outside-itself](#hideal-standing-work-changes-something-outside-itself) (Standing work changes something outside itself)

**Command:** python3 -m pytest hubofhubs/intelligence/proactivity/tests/test_standing_work.py

**Parent metric ids:**
- [metric-the-intelligence](../../SPECS.md#metric-for-turn-a-request-into-a-response)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters.

### Metric for Start standing work when due (standing-instructions-stay-short-and-true)

<!-- esoi-base: purpose=0d154643 limitations=13fd8892 cascading_conditionals=17d85733 formula=3c7f60d1 cascading_conditionals_when=28238738 solution_ids=062a2b79 measuring_solution_ids=d0b6e3a6 ideal_ids=e461e810 command=fcbc7ac1 parent_metric_ids=991da9df -->

**Metric id:** metric-standing-instructions-stay-short-and-true · **Measures:** [start-standing-work-when-due](#start-standing-work-when-due)

**Formula:** [(measurement-harness, 0.3333), (scripted-check, 0.3333), (second-reading, 0.3333)]

> **Measured by:**
>
> - **measurement-harness** ([measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness))
> - **scripted-check** ([scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check))
> - **second-reading** ([second-reading](../../self/integrity/measuring_methods/SPECS.md#second-reading))

**Purpose:** One score from 0 to 1 per instruction text, five factors with weights fixed before scoring. (1) Size against a budget, weight one quarter: 1 at or under 4,000 characters, 0 at or over 8,000, linear between, counted by instructions_lint.py. (2) Details that change without the purpose changing, weight one quarter: menu items, link lists, deploy or uncommitted-change notes, dated lines and per-day narration; 1 with none, less one fifth per detail, floor 0, counted by a reader who starts from the log-like lines and addresses the script lists. (3) Every rule names the problem it prevents, weight one fifth: a rule is a sentence that tells the run to do or not do something, the person's own included; the score is the share of rules that say, in the same or the next sentence, what goes wrong without it. (4) Pointers in place of copies, weight three twentieths: 1 when no fact here is also held by a file the text points to or the run reads, less one fifth per copied fact, floor 0. (5) The person's intent first, weight three twentieths: 1 when the text opens with the person's purpose and direction in their words, 0.5 when they are present but follow text an AI wrote, 0 when the text states no purpose of theirs. Three gates, not weighted, any one failing fails the text: it meets at least six of the nine points of the standing work standard; every purpose, direction and rule a person stated in the previous text is still reachable in their words, either quoted in the text or quoted in the specification or index that the guidance selected for the moment brings in; and the text the system runs equals its source file. The run's own metric moving is read beside the score and never inside it. Cannot see: Size is only a proxy for burden, and a short text can still be wrong, which is why the gates and the run metric are read beside it. Most of a text can be rules the person stated, which no edit may drop (quotation marks mark them, and instructions_lint.py reports their characters as quoted_characters). When quoted words are most of a text, its size score can stay low while every line the writer controls is needed, and the next step is to move the quoted rules a run needs only sometimes into the specification or index, where selection brings them in, not to trim more; arms of one text keep the same human words, so the factor still ranks them fairly, but its absolute value is not a grade of the writer. The reader factors depend on a reader, so two readers are used and the lower score kept. A rule's problem is judged from the text, not from the history that produced it.

**Limitations:** Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:**
- counted [sample=full | real=no | gate=all-pass | tier=1]
  - **When:** size, log-like lines, addresses and em dash counted by instructions_lint.py, and the running text compared with its source file; pass with no em dash and the running text equal to the source
- read [sample=full | real=no | gate=all-pass | tier=2]
  - **When:** two readers who did not write the text score factors 2 to 5 against the text and the files it points to and check the other two gates; the lower score is kept; proceed at 0.7 or more with every gate met
- run [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **When:** the next real run after the change moves its own metric no less than the run before it
- recent [sample=sample:7 | real=yes | gate=competitive | tier=4]
  - **When:** the share of the last 7 real runs whose metric moved does not fall below its level before the change

**Solution ids:**
- [start-standing-work-when-due](#start-standing-work-when-due) (Start standing work when due)

**Measuring solution ids:**
- [measurement-harness](../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [scripted-check](../../self/integrity/measuring_methods/SPECS.md#scripted-check)
- [second-reading](../../self/integrity/measuring_methods/SPECS.md#second-reading)

**Ideal ids:**
- [hideal-standing-instructions-stay-short-and-true](#hideal-standing-instructions-stay-short-and-true) (Standing instructions stay short and true)

**Command:** python3 -m pytest hubofhubs/intelligence/proactivity/tests/test_instructions_lint.py

**Parent metric ids:**
- [metric-the-intelligence](../../SPECS.md#metric-for-turn-a-request-into-a-response)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters.
