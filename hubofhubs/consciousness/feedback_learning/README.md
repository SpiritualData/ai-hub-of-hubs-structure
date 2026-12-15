# Feedback Learning

**Purpose:** Make what went wrong once change behaviour afterwards.

Breadcrumb: [Top](../../../esoi/README.md) > [Adapting to the humans the system works with](../README.md) > Feedback Learning

Part of [Adapting to the humans the system works with](../README.md)

## Feedback Learning (`feedback-learning`)

- Out of scope: Applying the edit (ESOI Application does that), deciding the profile the person prefers (Representatives own it) and the thresholds for asking (Judgment Calls owns them).
- Delegates to: esoi-application, representatives, judgment-calls
- Entry call: `hubofhubs.run("feedback-learning", {'person': '', 'feedback': {}})`
- Selected implementation: Scoped record edit (`scoped_record_edit`)
- Metric: A correction given once is followed afterwards
- Implemented by: [`docs/reference/work-trace-event.schema.json`](../../../docs/reference/work-trace-event.schema.json), [`hubofhubs/consciousness/__init__.py`](../__init__.py), [`hubofhubs/consciousness/ai_session_experience/__init__.py`](../ai_session_experience/__init__.py), [`hubofhubs/consciousness/ai_session_experience/acp_agent/__init__.py`](../ai_session_experience/acp_agent/__init__.py), [`hubofhubs/consciousness/ai_session_experience/acp_agent/__main__.py`](../ai_session_experience/acp_agent/__main__.py), [`hubofhubs/consciousness/ai_session_experience/acp_agent/mapping.py`](../ai_session_experience/acp_agent/mapping.py), [`hubofhubs/consciousness/ai_session_experience/acp_agent/server.py`](../ai_session_experience/acp_agent/server.py), [`hubofhubs/consciousness/ai_session_experience/acp_agent/tests/test_acp_agent.py`](../ai_session_experience/acp_agent/tests/test_acp_agent.py) and 191 more

### Top implementations of Feedback Learning

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Scoped record edit (`scoped_record_edit`) | 100% (19 of 19 cases) | free | selected |
| 2 | Kept note (`kept_note`) | 0% (0 of 19 cases) | n/a |  |

**How it is scored:** A correction given once is followed afterwards.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Kept note | `feedback-learning:kept_note` | Keeps the feedback text as a note for the next reply: the common way, which changes the next answer and proposes no edit, so the person gives the correction again once the note is gone. | [`propose.py`](propose.py) |  |
| Scoped record edit | `feedback-learning:scoped_record_edit` | A correction that names what it concerns (``about``: a record id; ``field``; ``to``: the new value) becomes one edit to that record, scoped to the person who gave it. Feedback that names no target or no new value is returned unresolved with what is missing, because guessing an edit would change behaviour for someone on a misreading. A turn reported as handled badly (structured signals: unmet goal, error, empty reply, work pushed back to the person, unhappy follow-up) becomes one proposed new case for a dataset of badly handled inputs, for a person to prioritise. | [`propose.py`](propose.py) | selected |
| Correction recognised and traced | `feedback-learning:recognised_correction` | A fast model decides whether a person's message or edit corrects the work it answers and states the correction in one sentence. Relevant Solutions names the specifications the work rested on, and the proposal names the one that allowed the mistake, the improvement to it and the knowledge item to keep. | [`recognised_correction.py`](recognised_correction.py) |  |

## Metrics

- A correction given once is followed afterwards (`metric-feedback-learning`): A correction given once is followed afterwards. (leader `scoped_record_edit`, 19 of 19 cases)

## Where to go next

- Up: [hubofhubs](../../README.md)
- Intent: [Adapting to the humans the system works with](../README.md)
- Repository: [top README](../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
