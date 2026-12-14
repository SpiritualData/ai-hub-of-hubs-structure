# Adapting to the humans the system works with

**Vision statement:** The AI system works in alignment with the humans it serves.

Breadcrumb: [Top](../../esoi/README.md) > Adapting to the humans the system works with

This sub-intent is an implementation of the solution `the-consciousness` of its parent intent [`hub-of-hubs`](../../esoi/README.md). Opportunities: Learning when to ask, per person, ordering what reaches the person so their scarce attention goes to what unblocks the most work, and translating priorities that are only implied, are opportunities beyond any risk watch: the same step may need a question for one person and none for another. Feedback can then change specs and metrics without a person repeating a correction.

## How the solutions fit together

Consciousness is where the system adapts to the humans and policies it works for. Each AI rep is a consciousness of its own, real or imagined, and the rest of the system serves it the way it serves a person. Representatives hold who a rep is and the authority, data scope, preferences and quality profile it carries, with or without a person behind it, and delegate keeping and recalling its history to Long-Term Memory, which recalls through Context Retriever. Request Intake takes in what people ask through Intake Sources. The interactive entry is AI Session Experience: a person types in a plain terminal and each line goes through the front door, and a person can also work with the AI while it works, whatever harness does the work, watching each step and helper, stopping and resuming, sending a correction and seeing it taken up, and approving a risky step. It has three parts on one event and control contract: Terminal Experience draws the work and any question in a terminal, so the next line answers an open question; Frontend Interface carries the same session as plain data for a separate web or mobile frontend; and Structure In View shows which solutions the AI is working on and what each sub-agent does there, opened only on request. Prioritization is the one place that orders three things for a person: the work the system is about to start unasked, which Intelligence says is due; the asks that arrive from Judgment Calls once it has decided to ask; and the person's own goals, which Intelligence keeps live. It also turns priorities a person states or implies into ESOI. Judgment Calls decides whether to ask, proceed or decline when a step is risky, and how the ask is timed. Feedback Learning proposes edits to specs and metrics, never to prompts. Those edits are applied directly, with no approval step, unless Judgment Calls decides to ask. Simulated People stand in for the people a measurement needs when the real ones cannot be asked: each is cast from a stated population, acts as a Representative of its own, and its judgement is recorded as simulated so that a real person's overrides it.

## One level below

This intent is implemented by the sub-intents and solutions below it; each shows whether it goes deeper.

- [Working with the AI while it works](ai_session_experience/README.md) (sub-intent): A person works with the AI while it works: they see what it does and which structure it serves, and can stop, steer and approve, on any surface and with any harness.
- [Feedback Learning](feedback_learning/README.md) (solution with implementations): Make what went wrong once change behaviour afterwards.
- [Judgment Calls](judgment_calls/README.md) (solution with implementations): Ask a person only when that person would want to be asked, and decide how: whether the ask blocks or waits, whether it is batched, what may continue meanwhile, and whether a change to specs or a learning step needs an ask at all (by default it does not).
- [Prioritization](prioritization/README.md) (solution with implementations): Put what competes for a person's attention in the order they would: their work, the asks to them and their goals.
- [Representatives](representatives/README.md) (solution with implementations): Let each representative act as itself over time: as the person it stands for would want, within the authority that person gave, or as the character it is when no person stands behind it.
- [Request Intake](request_intake/README.md) (solution with implementations): Take in every request a person makes, once, from wherever the system listens.
- [Simulated People](simulated_people/README.md) (solution with implementations): Stand in for the people a measurement needs when the real ones cannot be asked.

## Solutions at a glance

| Solution | Handle | Entry call | Selected implementation | Metric |
|---|---|---|---|---|
| AI Session Experience: Draw typed events from the run and send typed controls back, so one contract serves every harness and every surface; show only what the run reports, mark what it does not, and keep detail one action away. | `ai-session-experience` | `hubofhubs.run("ai-session-experience", ...)` | Working with the AI while it works (`ai_session_experience`) | Scripted sessions right on every surface, with the structure in view |
| Feedback Learning: Recognise a correction in what a person says or changes, find the specification that allowed the mistake, and propose the change that would have prevented it, kept as knowledge where the next actor reads it. | `feedback-learning` | `hubofhubs.run("feedback-learning", {'person': '', 'feedback': {}})` | Scoped record edit (`scoped_record_edit`) | A correction given once is followed afterwards |
| Judgment Calls: Take a risk signal with its severity and reason, decide per person, and let feedback move the thresholds. For a finished piece of work, small independent structured checks (Decision Check, a pick between done and person) judge the output against its brief, the person's standing answers and the asks already made, each quoting evidence code finds in its slice; one call words the question. No keyword, marker line or placeholder decides it. | `judgment-calls` | `hubofhubs.run("judgment-calls", {'signal': {'signal': 'proceed'}, 'person': ''})` | Per-person severity policy (`severity_policy`) | Asked when a person should be asked |
| Prioritization: Read the items' own fields and what the person stated or implied, and order by the rules they state and the fields carry. Three subjects share one rule set with the subject's own signals added. Work (what is due unasked): the person's rank, deadline, who is waiting, what blocks it and the time since a nudge. Asks (what is waiting for the person): what each unblocks first, then deadline, the effort to answer and when the person was last asked, with a batch limit so only that many are put in front of them at once and the held remainder says why it waits. Goals (what the person cares about) are solution milestones as the ESOI specification defines them, each a priority of one solution of an intent with a target time, dependencies on other milestones and, when the person gave one, a metric value (a milestone with none is ordered by the same fields): a met milestone or one whose end condition passed is held back, what the person said about a milestone's solution or intent counts for it, and the order follows the person's own rank, what reaching the milestone unblocks and the earlier target time. Proactivity asks it to order due work, Judgment Calls to order and batch the asks it decided to make, and Objectives which goals matter most. | `prioritization` | `hubofhubs.run("prioritization", ...)` | Stated and carried fields (`stated_fields`) | Work, asks and milestones in the order the stated rules give |
| Representatives: Resolve who the representative is and what it may do before work starts, and pass that identity to every part that remembers, recalls, asks or learns for it. | `representatives` | `hubofhubs.run("representatives", '')` | Declared authority (`declared_authority`) | One identity and authority per representative |
| Request Intake: For each source Body declares, pull the waiting requests once, attach each to the person it is from, and hand them to the flow. | `request-intake` | `hubofhubs.run("request-intake", {'person': ''})` | Every declared source (`every_declared_source`) | Requests taken in once with their person |
| Simulated People: Cast each person from the stated population and the real examples given, spread the set across the ways such people differ, and have every person act as a Representative of its own. | `simulated-people` | `hubofhubs.run("simulated-people", ...)` | Cast spread over stated differences (`attribute_grid_cast`) | Simulated people varied, in character and in agreement with real ones |

## Problems and ideals

**Problems**

- Asking by one fixed rule (`hprob-ai-asks-on-one-fixed-rule`): Most AI assistants decide when to ask by one fixed rule, so one person is interrupted for steps they would have allowed and another is surprised by steps they would have wanted to approve.
- Feedback forgotten (`hprob-feedback-is-forgotten`): In many assistants a correction changes the next reply but is not kept, so the person has to give it again.
- Requests from unseen places (`hprob-requests-come-from-places-the-system-cannot-see`): People make requests where they already work (a chat, a task list, the action items of a meeting), and a system that only answers one input cannot take them in, so requests are lost, answered twice or answered to the wrong person.
- A person cannot work with the AI while it works (`hprob-a-person-cannot-work-with-the-ai-while-it-works`): While the AI works the person cannot see what it reads, changes and runs or which helper is acting, cannot stop it without losing the work, resume it, send a correction and see it taken up, or approve a risky step before it happens, and each surface and harness does this differently.
- A representative forgets its own past (`hprob-a-representative-forgets-its-own-past`): An AI representative that works for several people across many projects keeps no history of its own (what it was asked, what it produced, which sources it used, how it was corrected), so each request meets a stranger; and what it does keep can reach an asker who may not see the project it came from.
- Priorities implied, not stated (`hprob-priorities-are-implied-not-stated`): People often imply their priorities instead of stating them, so an AI weighs everything the same or guesses.
- Asks reach a person in arrival order (`hprob-asks-arrive-in-arrival-order`): The questions, decisions and approvals an AI puts to a person reach them in the order they arrived, whatever each one unblocks, so the answer that would free five waiting tasks sits behind a question nothing waits on, and a person with many open asks is shown all of them at once.
- A person's milestones are a flat list (`hprob-goals-are-a-flat-list`): The milestones of the solutions of a person's intents (what each solution is to reach next, with its target time and what it depends on) are held as a flat list, so the AI cannot tell which matters most to the person: a milestone others depend on, one with a near target time and one the person said they care most about look alike, and the AI orders its own work and its questions without knowing.
- Unasked work starts in the order it became due (`hprob-unasked-work-starts-in-due-order`): The work the AI is about to start unasked is started in the order it became due, so a daily chore can run before the report the person is waiting for.
- Measurements that need people are not run (`hprob-measurement-waits-for-people`): A measurement that needs people (owners who apply a method, delegates who act from a specification, newcomers who read a page) is left unrun because the people cannot be gathered, so whether the work serves people stays unknown.

**Ideals**

- Asked only when wanted (`hideal-asked-only-when-the-person-would-want-it`): An AI representative asks a person when that person would want to be asked, and otherwise proceeds or declines.
- Risk and asking never disagree (`hideal-one-signal-contract`): How risky a step is and whether a person is asked about it never disagree, and a person's correction changes both at once.
- Feedback changes behaviour (`hideal-feedback-changes-behaviour`): A correction given once is followed afterwards, for the person who gave it.
- Every request taken in once (`hideal-every-request-is-taken-in-once`): A request made anywhere the system listens is taken in once and attached to the person who made it.
- Work with the AI while it works (`hideal-a-person-can-work-with-the-ai-while-it-works`): A person can watch, stop, resume, steer and approve the AI while it works, and understand what it did, on any surface and with any harness.
- One continuous representative (`hideal-a-representative-is-one-continuous-self`): A representative remembers its own work, sources and corrections across requests and askers, and shows each asker only what that asker may see.
- Effort follows what the person cares about (`hideal-implied-priorities-reach-esoi`): The system's effort follows what the person cares about most, including what they only imply.
- A person's attention goes to what frees the most work (`hideal-scarce-attention-goes-to-what-unblocks-most`): A person's attention is scarce, so the AI puts first in front of them the question whose answer frees the most work, and no more at once than they welcome.
- The AI knows which goals matter most (`hideal-the-ai-knows-which-goals-matter-most`): The AI knows which of a person's goals matters most to them, and why, from what they stated, how they reacted, deadlines and what depends on what.
- Present people (`hideal-present-people`): A measurement that concerns people is only as true as the people present in it, and people simulated honestly are present enough to learn from before real ones are asked.

## Metrics and their leaders

- Scripted sessions right on every surface, with the structure in view (`metric-ai-session-experience`): A person working with the AI while it works can watch, stop, resume, steer, approve and read the result on a terminal and through a separate frontend, and can see which solutions the work serves.
- A correction given once is followed afterwards (`metric-feedback-learning`): A correction given once is followed afterwards.: leader `scoped_record_edit`, 19 of 19 cases
- Asked when a person should be asked (`metric-judgment-calls`): Consent is kept for each person: for a risk signal or a stopped flow the decision is to ask when a person should authorize and to proceed otherwise, and a step that needs the person never proceeds without that decision.: leader `severity_policy`, 72 of 72 cases
- Work, asks and milestones in the order the stated rules give (`metric-human-prioritization`): The three things that compete for a person's attention (the work the AI starts unasked, the asks it puts to the person and the person's solution milestones) come back in the order the rules a person states or the data carries give for each.: leader `stated_fields`, 34 of 34 cases
- One identity and authority per representative (`metric-representatives`): A representative carries its own declared identity and authority, whether it stands for a person or is a character with no person, and never another's authority or data scope; its data scope is never wider than what the asker may open; one that declared nothing gets the least authority.
- Requests taken in once with their person (`metric-request-intake`): A request from a declared source is taken in once, with its person, and a request with no text or from another person is not.
- Simulated people varied, in character and in agreement with real ones (`metric-simulated-people`): Ensures the people who stand in for real ones differ as the real ones do and judge as the real ones would, so a result that names them can be relied on until real people are asked.: leader `attribute_grid_cast`, 20 of 20 cases

## Where to go next

- Sub-intent: [Working with the AI while it works](ai_session_experience/README.md): A person works with the AI while it works: they see what it does and which structure it serves, and can stop, steer and approve, on any surface and with any harness.
- Parent intent: [The best parts for AI intelligence, assembled and proven](../../esoi/README.md)
- Repository: [top README](../../README.md)
- Specifications beside the code: [hubofhubs/consciousness/feedback_learning](feedback_learning/README.md), [hubofhubs/consciousness/judgment_calls](judgment_calls/README.md), [hubofhubs/consciousness/prioritization](prioritization/README.md), [hubofhubs/consciousness/representatives](representatives/README.md), [hubofhubs/consciousness/request_intake](request_intake/README.md), [hubofhubs/consciousness/simulated_people](simulated_people/README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)
- Specifications: [intent.csv](intent.csv), [problems.csv](problems.csv), [ideals.csv](ideals.csv), [solutions.csv](solutions.csv), [implementations.csv](implementations.csv), [metrics.csv](metrics.csv)
- This intent's solutions, problems and ideals are kept in the folders beside the code listed above; `esoi specs where ID` names the file of any specification

---

## The full specifications

### Problems

- Asking by one fixed rule (`hprob-ai-asks-on-one-fixed-rule`): Most AI assistants decide when to ask by one fixed rule, so one person is interrupted for steps they would have allowed and another is surprised by steps they would have wanted to approve.
- Feedback forgotten (`hprob-feedback-is-forgotten`): In many assistants a correction changes the next reply but is not kept, so the person has to give it again.
- Requests from unseen places (`hprob-requests-come-from-places-the-system-cannot-see`): People make requests where they already work (a chat, a task list, the action items of a meeting), and a system that only answers one input cannot take them in, so requests are lost, answered twice or answered to the wrong person.
- A person cannot work with the AI while it works (`hprob-a-person-cannot-work-with-the-ai-while-it-works`): While the AI works the person cannot see what it reads, changes and runs or which helper is acting, cannot stop it without losing the work, resume it, send a correction and see it taken up, or approve a risky step before it happens, and each surface and harness does this differently.
- A representative forgets its own past (`hprob-a-representative-forgets-its-own-past`): An AI representative that works for several people across many projects keeps no history of its own (what it was asked, what it produced, which sources it used, how it was corrected), so each request meets a stranger; and what it does keep can reach an asker who may not see the project it came from.
- Priorities implied, not stated (`hprob-priorities-are-implied-not-stated`): People often imply their priorities instead of stating them, so an AI weighs everything the same or guesses.
- Asks reach a person in arrival order (`hprob-asks-arrive-in-arrival-order`): The questions, decisions and approvals an AI puts to a person reach them in the order they arrived, whatever each one unblocks, so the answer that would free five waiting tasks sits behind a question nothing waits on, and a person with many open asks is shown all of them at once.
- A person's milestones are a flat list (`hprob-goals-are-a-flat-list`): The milestones of the solutions of a person's intents (what each solution is to reach next, with its target time and what it depends on) are held as a flat list, so the AI cannot tell which matters most to the person: a milestone others depend on, one with a near target time and one the person said they care most about look alike, and the AI orders its own work and its questions without knowing.
- Unasked work starts in the order it became due (`hprob-unasked-work-starts-in-due-order`): The work the AI is about to start unasked is started in the order it became due, so a daily chore can run before the report the person is waiting for.
- Measurements that need people are not run (`hprob-measurement-waits-for-people`): A measurement that needs people (owners who apply a method, delegates who act from a specification, newcomers who read a page) is left unrun because the people cannot be gathered, so whether the work serves people stays unknown.

### Ideals

- Asked only when wanted (`hideal-asked-only-when-the-person-would-want-it`): An AI representative asks a person when that person would want to be asked, and otherwise proceeds or declines.
- Risk and asking never disagree (`hideal-one-signal-contract`): How risky a step is and whether a person is asked about it never disagree, and a person's correction changes both at once.
- Feedback changes behaviour (`hideal-feedback-changes-behaviour`): A correction given once is followed afterwards, for the person who gave it.
- Every request taken in once (`hideal-every-request-is-taken-in-once`): A request made anywhere the system listens is taken in once and attached to the person who made it.
- Work with the AI while it works (`hideal-a-person-can-work-with-the-ai-while-it-works`): A person can watch, stop, resume, steer and approve the AI while it works, and understand what it did, on any surface and with any harness.
- One continuous representative (`hideal-a-representative-is-one-continuous-self`): A representative remembers its own work, sources and corrections across requests and askers, and shows each asker only what that asker may see.
- Effort follows what the person cares about (`hideal-implied-priorities-reach-esoi`): The system's effort follows what the person cares about most, including what they only imply.
- A person's attention goes to what frees the most work (`hideal-scarce-attention-goes-to-what-unblocks-most`): A person's attention is scarce, so the AI puts first in front of them the question whose answer frees the most work, and no more at once than they welcome.
- The AI knows which goals matter most (`hideal-the-ai-knows-which-goals-matter-most`): The AI knows which of a person's goals matters most to them, and why, from what they stated, how they reacted, deadlines and what depends on what.
- Present people (`hideal-present-people`): A measurement that concerns people is only as true as the people present in it, and people simulated honestly are present enough to learn from before real ones are asked.

### Solutions

| Solution | Handle | Selected | Metric |
|---|---|---|---|
| AI Session Experience: Draw typed events from the run and send typed controls back, so one contract serves every harness and every surface; show only what the run reports, mark what it does not, and keep detail one action away. | `ai-session-experience` | Working with the AI while it works (`ai_session_experience`) | Scripted sessions right on every surface, with the structure in view |
| Feedback Learning: Recognise a correction in what a person says or changes, find the specification that allowed the mistake, and propose the change that would have prevented it, kept as knowledge where the next actor reads it. | `feedback-learning` | Scoped record edit (`scoped_record_edit`) | A correction given once is followed afterwards |
| Judgment Calls: Take a risk signal with its severity and reason, decide per person, and let feedback move the thresholds. For a finished piece of work, small independent structured checks (Decision Check, a pick between done and person) judge the output against its brief, the person's standing answers and the asks already made, each quoting evidence code finds in its slice; one call words the question. No keyword, marker line or placeholder decides it. | `judgment-calls` | Per-person severity policy (`severity_policy`) | Asked when a person should be asked |
| Prioritization: Read the items' own fields and what the person stated or implied, and order by the rules they state and the fields carry. Three subjects share one rule set with the subject's own signals added. Work (what is due unasked): the person's rank, deadline, who is waiting, what blocks it and the time since a nudge. Asks (what is waiting for the person): what each unblocks first, then deadline, the effort to answer and when the person was last asked, with a batch limit so only that many are put in front of them at once and the held remainder says why it waits. Goals (what the person cares about) are solution milestones as the ESOI specification defines them, each a priority of one solution of an intent with a target time, dependencies on other milestones and, when the person gave one, a metric value (a milestone with none is ordered by the same fields): a met milestone or one whose end condition passed is held back, what the person said about a milestone's solution or intent counts for it, and the order follows the person's own rank, what reaching the milestone unblocks and the earlier target time. Proactivity asks it to order due work, Judgment Calls to order and batch the asks it decided to make, and Objectives which goals matter most. | `prioritization` | Stated and carried fields (`stated_fields`) | Work, asks and milestones in the order the stated rules give |
| Representatives: Resolve who the representative is and what it may do before work starts, and pass that identity to every part that remembers, recalls, asks or learns for it. | `representatives` | Declared authority (`declared_authority`) | One identity and authority per representative |
| Request Intake: For each source Body declares, pull the waiting requests once, attach each to the person it is from, and hand them to the flow. | `request-intake` | Every declared source (`every_declared_source`) | Requests taken in once with their person |
| Simulated People: Cast each person from the stated population and the real examples given, spread the set across the ways such people differ, and have every person act as a Representative of its own. | `simulated-people` | Cast spread over stated differences (`attribute_grid_cast`) | Simulated people varied, in character and in agreement with real ones |

### Implementations

| Implementation | Handle | Where | Sub-intent |
|---|---|---|---|
| Kept note | `feedback-learning:kept_note` | [hubofhubs/consciousness/feedback_learning/propose.py](feedback_learning/propose.py) |  |
| Scoped record edit | `feedback-learning:scoped_record_edit` | [hubofhubs/consciousness/feedback_learning/propose.py](feedback_learning/propose.py) |  |
| Correction recognised and traced | `feedback-learning:recognised_correction` | [hubofhubs/consciousness/feedback_learning/recognised_correction.py](feedback_learning/recognised_correction.py) |  |
| Ask about every risk | `judgment-calls:ask_every_time` | [hubofhubs/consciousness/judgment_calls/judgment.py](judgment_calls/judgment.py) |  |
| Per-person severity policy | `judgment-calls:severity_policy` | [hubofhubs/consciousness/judgment_calls/judgment.py](judgment_calls/judgment.py) |  |
| Stated and carried fields | `prioritization:stated_fields` | [hubofhubs/consciousness/prioritization/ordering.py](prioritization/ordering.py) |  |
| As given | `prioritization:as_given` | [hubofhubs/consciousness/prioritization/ordering.py](prioritization/ordering.py) |  |
| Declared authority | `representatives:declared_authority` | [hubofhubs/consciousness/representatives/representatives.py](representatives/representatives.py) |  |
| Every declared source | `request-intake:every_declared_source` | [hubofhubs/consciousness/request_intake/intake.py](request_intake/intake.py) |  |
| Cast spread over stated differences | `simulated-people:attribute_grid_cast` | [hubofhubs/consciousness/simulated_people/attribute_grid_cast.py](simulated_people/attribute_grid_cast.py) |  |
| Cast written in one pass | `simulated-people:free_cast` |  |  |
| Working with the AI while it works | `ai-session-experience:ai_session_experience` | [hubofhubs/consciousness/ai_session_experience/flow.py](ai_session_experience/flow.py) | [ai_session_experience](ai_session_experience/README.md) |

### Metrics

- Scripted sessions right on every surface, with the structure in view (`metric-ai-session-experience`): A person working with the AI while it works can watch, stop, resume, steer, approve and read the result on a terminal and through a separate frontend, and can see which solutions the work serves.; `none`
- A correction given once is followed afterwards (`metric-feedback-learning`): A correction given once is followed afterwards.; `esoi run feedback_learning --impl scoped_record_edit; esoi run feedback_learning --impl kept_note`
- Asked when a person should be asked (`metric-judgment-calls`): Consent is kept for each person: for a risk signal or a stopped flow the decision is to ask when a person should authorize and to proceed otherwise, and a step that needs the person never proceeds without that decision.; `esoi run judgment_calls --impl severity_policy; esoi run judgment_calls --impl ask_every_time`
- Work, asks and milestones in the order the stated rules give (`metric-human-prioritization`): The three things that compete for a person's attention (the work the AI starts unasked, the asks it puts to the person and the person's solution milestones) come back in the order the rules a person states or the data carries give for each.; `esoi run prioritization --impl stated_fields; esoi run prioritization --impl as_given`
- One identity and authority per representative (`metric-representatives`): A representative carries its own declared identity and authority, whether it stands for a person or is a character with no person, and never another's authority or data scope; its data scope is never wider than what the asker may open; one that declared nothing gets the least authority.; `python3 -m pytest hubofhubs/consciousness/tests/test_consciousness.py`
- Requests taken in once with their person (`metric-request-intake`): A request from a declared source is taken in once, with its person, and a request with no text or from another person is not.; `python3 -m pytest tests/test_intake.py`
- Simulated people varied, in character and in agreement with real ones (`metric-simulated-people`): Ensures the people who stand in for real ones differ as the real ones do and judge as the real ones would, so a result that names them can be relied on until real people are asked.; `esoi run simulated_people --impl attribute_grid_cast`


*Generated from the CSV files beside this page by `esoi readmes`. Edit the CSV files, not this page.*
