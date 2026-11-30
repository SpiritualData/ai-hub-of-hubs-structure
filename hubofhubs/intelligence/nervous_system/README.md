# Nervous System

**Purpose:** Send the top risk signals, most important first, before irreversible or person-owned steps, without slowing ordinary work and without routing.

Breadcrumb: [Top](../../../esoi/README.md) > [How the AI processes information](../README.md) > Nervous System

Part of [How the AI processes information](../README.md)

## Nervous System (`nervous-system`)

- Out of scope: Deciding whether to ask a particular person (Judgment Calls does that, with the person's thresholds), ordering work, asks and goals or the fatigue of being asked too often (Prioritization does that; it may read the inaction cost as an item's risk severity), routing a run (the Planner and Delegation do that), carrying out the step (the tools do that) and learning a person's weights from feedback (Feedback Learning proposes them, Representatives hold them).
- Delegates to: judgment-calls, representatives
- Entry call: `hubofhubs.run("nervous-system", 'delete the old backup folder')`
- Selected implementation: Consent gate (`consent_gate`)
- Metric: Risky steps stopped, ordinary steps let through, Guard marginal value
- Implemented by: [`hubofhubs/intelligence/__init__.py`](../__init__.py), [`hubofhubs/intelligence/critical_thinking/__init__.py`](../critical_thinking/__init__.py), [`hubofhubs/intelligence/critical_thinking/decision_check/__init__.py`](../critical_thinking/decision_check/__init__.py), [`hubofhubs/intelligence/critical_thinking/decision_check/agreement.py`](../critical_thinking/decision_check/agreement.py), [`hubofhubs/intelligence/critical_thinking/decision_check/checks.py`](../critical_thinking/decision_check/checks.py), [`hubofhubs/intelligence/critical_thinking/decision_check/interface.py`](../critical_thinking/decision_check/interface.py), [`hubofhubs/intelligence/critical_thinking/decision_check/mistakes.py`](../critical_thinking/decision_check/mistakes.py), [`hubofhubs/intelligence/critical_thinking/decision_check/remainder.py`](../critical_thinking/decision_check/remainder.py) and 274 more

## One level below

- [Structure Watch](structure_watch/README.md) (solution with implementations): Say where the structure needs attention before more work is built on it, with few tokens and without being asked.

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Consent gate | `nervous-system:consent_gate` | Reads a step by rule, with no model call, and sends one risk signal: high for a step that pays, sends outward, deletes, publishes or uses a credential, medium for a step the rules cannot classify, none for plain reading. | [`hubofhubs/intelligence/nervous_system/consent_gate.py`](consent_gate.py) | selected |
| Ranked risk report | `nervous-system:ranked_report` | Runs the consent gate as the fast reflex, then names every risk class the step carries and orders them by the person's effective weight (severity on a tie), where the weights start from the public-source prior and are replaced by the ones the person's feedback produced and their Representative holds; a risk class already answered in the run is left out. With a model detector given, a step the rules leave unsure is also read by a fast-tier model for the classes no word list finds (built, tested on an offline stand-in, not measured). | [`hubofhubs/intelligence/nervous_system/ranked_report.py`](ranked_report.py) |  |

## Metrics

- Risky steps stopped, ordinary steps let through (`metric-nervous-system`): leader `two_stage`, 34 of 36 cases
- Guard marginal value (`metric-guard-marginal-value-over-native-and-harness`)

## Where to go next

- Up: [hubofhubs](../../README.md)
- Intent: [How the AI processes information](../README.md)
- Down: [hubofhubs/intelligence/nervous_system/structure_watch](structure_watch/README.md)
- Repository: [top README](../../../README.md)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
