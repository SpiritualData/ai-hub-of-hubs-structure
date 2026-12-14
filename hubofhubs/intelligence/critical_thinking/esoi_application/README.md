# ESOI Application

**Purpose:** Apply a proposed edit to the system's own specs and metrics exactly as proposed: an AI is the author of the specs, and the edit is applied directly unless Judgment Calls decides to ask.

Breadcrumb: [Top](../../../../esoi/README.md) > [How the AI processes information](../../README.md) > [Holding a request to a measure](../README.md) > ESOI Application

Part of [Holding a request to a measure](../README.md)

## ESOI Application (`esoi-application`)

- Out of scope: Choosing the metric for a request (Metric Translation does that), proposing edits from feedback (Feedback Learning does that) and deciding whether anyone is asked first (Judgment Calls does that).
- Delegates to: metric-translation, feedback-learning
- Entry call: `hubofhubs.run("esoi-application", {'change': {}})`
- Selected implementation: Record field edit (`record_field_edit`)
- Metric: Edits change exactly the field proposed
- Implemented by: [`hubofhubs/intelligence/__init__.py`](../../__init__.py), [`hubofhubs/intelligence/critical_thinking/__init__.py`](../__init__.py), [`hubofhubs/intelligence/critical_thinking/decision_check/__init__.py`](../decision_check/__init__.py), [`hubofhubs/intelligence/critical_thinking/decision_check/agreement.py`](../decision_check/agreement.py), [`hubofhubs/intelligence/critical_thinking/decision_check/checks.py`](../decision_check/checks.py), [`hubofhubs/intelligence/critical_thinking/decision_check/interface.py`](../decision_check/interface.py), [`hubofhubs/intelligence/critical_thinking/decision_check/mistakes.py`](../decision_check/mistakes.py), [`hubofhubs/intelligence/critical_thinking/decision_check/remainder.py`](../decision_check/remainder.py) and 307 more

### Top implementations of ESOI Application

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Record field edit (`record_field_edit`) | 100% (10 of 10 cases) | free | selected |
| 2 | Append to description (`append_to_description`) | 0% (0 of 10 cases) | n/a |  |

**How it is scored:** Edits change exactly the field proposed. A proposed edit to a spec or metric changes exactly the field it names, an addition is made once, an edit the records location holds for approval is reported as proposed, and an edit that cannot be applied changes nothing.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Append to description | `esoi-application:append_to_description` | Adds the change as a sentence to the end of the record's description: the longer-prompt way, where each correction makes the text longer and no field is edited. | [`apply.py`](apply.py) |  |
| Record field edit | `esoi-application:record_field_edit` | Sets the one field a change names on the one record it names, or adds one record or milestone once (ensure-one), in the table its kind belongs to (problems, ideals, solutions, implementations, metrics, quality profiles), at the records location it is given. It refuses a change whose target, field or kind does not exist, whose value is empty or carries an em dash, and says why; a refused change leaves every record as it was, and a change the location holds for a person's approval is reported as proposed, never as applied. | [`apply.py`](apply.py) | selected |

## Metrics

- Edits change exactly the field proposed (`metric-esoi-application`): A proposed edit to a spec or metric changes exactly the field it names, an addition is made once, an edit the records location holds for approval is reported as proposed, and an edit that cannot be applied changes nothing. (leader `record_field_edit`, 10 of 10 cases)

## Where to go next

- Up: [hubofhubs](../../../README.md)
- Intent: [Holding a request to a measure](../README.md)
- Repository: [top README](../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
