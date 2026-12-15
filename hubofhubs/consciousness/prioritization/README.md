# Prioritization

**Purpose:** Put what competes for a person's attention in the order they would: their work, the asks to them and their goals.

Breadcrumb: [Top](../../../esoi/README.md) > [Adapting to the humans the system works with](../README.md) > Prioritization

Part of [Adapting to the humans the system works with](../README.md)

## Prioritization (`prioritization`)

- Out of scope: Whether an ask is made at all (Judgment Calls decides that), holding the goals and their progress (Objectives does that), carrying the person's preferences (Representatives do that), turning a request into a metric (Metric Translation does that), long-term nudges (Guidance does that), deciding what is due (Proactivity does that) and whether work may be done unasked (Judgment Calls does that).
- Delegates to: representatives, metric-translation, guidance, proactivity, judgment-calls, live-objectives
- Entry call: `hubofhubs.run("prioritization", ...)`
- Selected implementation: Stated and carried fields (`stated_fields`)
- Metric: Work, asks and milestones in the order the stated rules give
- Implemented by: [`docs/reference/work-trace-event.schema.json`](../../../docs/reference/work-trace-event.schema.json), [`hubofhubs/consciousness/__init__.py`](../__init__.py), [`hubofhubs/consciousness/ai_session_experience/__init__.py`](../ai_session_experience/__init__.py), [`hubofhubs/consciousness/ai_session_experience/acp_agent/__init__.py`](../ai_session_experience/acp_agent/__init__.py), [`hubofhubs/consciousness/ai_session_experience/acp_agent/__main__.py`](../ai_session_experience/acp_agent/__main__.py), [`hubofhubs/consciousness/ai_session_experience/acp_agent/mapping.py`](../ai_session_experience/acp_agent/mapping.py), [`hubofhubs/consciousness/ai_session_experience/acp_agent/server.py`](../ai_session_experience/acp_agent/server.py), [`hubofhubs/consciousness/ai_session_experience/acp_agent/tests/test_acp_agent.py`](../ai_session_experience/acp_agent/tests/test_acp_agent.py) and 191 more

### Top implementations of Prioritization

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Stated and carried fields (`stated_fields`) | score 1.00 (34 of 34 cases) | free | selected |
| 2 | As given (`as_given`) | score 0.32 (1 of 34 cases) | free |  |

**How it is scored:** Work, asks and milestones in the order the stated rules give. The three things that compete for a person's attention (the work the AI starts unasked, the asks it puts to the person and the person's solution milestones) come back in the order the rules a person states or the data carries give for each.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Stated and carried fields | `prioritization:stated_fields` | Orders the candidates by what the person stated and the fields the data carries: what the person pinned first and deferred last, what their feedback implies, the kind in the order the person gave, a blocked item after the unblocked, the person's own rank (ranked first, unranked after), the earlier deadline, the older ask, the more people waiting and the longer since a nudge. Each place has a reason in words and a weighted milestone. | [`ordering.py`](ordering.py) | selected |
| As given | `prioritization:as_given` | Keeps the order the candidates arrive in and reads nothing from them. | [`ordering.py`](ordering.py) |  |

## Metrics

- Work, asks and milestones in the order the stated rules give (`metric-human-prioritization`): The three things that compete for a person's attention (the work the AI starts unasked, the asks it puts to the person and the person's solution milestones) come back in the order the rules a person states or the data carries give for each. (leader `stated_fields`, 34 of 34 cases)

## Problems

- Priorities implied, not stated (`hprob-priorities-are-implied-not-stated`): People often imply their priorities instead of stating them, so an AI weighs everything the same or guesses.
- Asks reach a person in arrival order (`hprob-asks-arrive-in-arrival-order`): The questions, decisions and approvals an AI puts to a person reach them in the order they arrived, whatever each one unblocks, so the answer that would free five waiting tasks sits behind a question nothing waits on, and a person with many open asks is shown all of them at once.
- A person's milestones are a flat list (`hprob-goals-are-a-flat-list`): The milestones of the solutions of a person's intents (what each solution is to reach next, with its target time and what it depends on) are held as a flat list, so the AI cannot tell which matters most to the person: a milestone others depend on, one with a near target time and one the person said they care most about look alike, and the AI orders its own work and its questions without knowing.
- Unasked work starts in the order it became due (`hprob-unasked-work-starts-in-due-order`): The work the AI is about to start unasked is started in the order it became due, so a daily chore can run before the report the person is waiting for.

## Ideals

- Effort follows what the person cares about (`hideal-implied-priorities-reach-esoi`): The system's effort follows what the person cares about most, including what they only imply.
- A person's attention goes to what frees the most work (`hideal-scarce-attention-goes-to-what-unblocks-most`): A person's attention is scarce, so the AI puts first in front of them the question whose answer frees the most work, and no more at once than they welcome.
- The AI knows which goals matter most (`hideal-the-ai-knows-which-goals-matter-most`): The AI knows which of a person's goals matters most to them, and why, from what they stated, how they reacted, deadlines and what depends on what.

## Where to go next

- Up: [hubofhubs](../../README.md)
- Intent: [Adapting to the humans the system works with](../README.md)
- Repository: [top README](../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
