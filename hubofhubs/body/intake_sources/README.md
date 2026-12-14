# Intake Sources

**Purpose:** Let a system say where its requests come from and read them, without the hub being written for that system.

Breadcrumb: [Top](../../../esoi/README.md) > [The form and internal context of a system](../README.md) > Intake Sources

Part of [The form and internal context of a system](../README.md)

## Intake Sources (`intake-sources`)

- Out of scope: Deciding who a request is from and what to do with it (Request Intake and the flow do that) and reading or writing the system's other data (Internal Context does that).
- Delegates to: internal-context
- Entry call: `hubofhubs.run("intake-sources", {'source': '', 'limit': 10})`
- Selected implementation: Folder of queued requests (`folder_queue`)
- Metric: Requests read from a declared source, once
- Implemented by: [`hubofhubs/body/__init__.py`](../__init__.py), [`hubofhubs/body/filemodes.py`](../filemodes.py), [`hubofhubs/body/flow.py`](../flow.py), [`hubofhubs/body/hands/__init__.py`](../hands/__init__.py), [`hubofhubs/body/hands/connectors/__init__.py`](../hands/connectors/__init__.py), [`hubofhubs/body/hands/connectors/garmin_connect.py`](../hands/connectors/garmin_connect.py), [`hubofhubs/body/hands/connectors/tests/test_garmin_connect.py`](../hands/connectors/tests/test_garmin_connect.py), [`hubofhubs/body/hands/integrations.py`](../hands/integrations.py) and 76 more

### Top implementations of Intake Sources

No implementation has a recorded result yet, so the choice is not backed by a measurement.

**How it is scored:** Requests read from a declared source, once. An adapter hands over each waiting request once, skips what is not a request and leaves the rest of the source alone.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Folder of queued requests | `intake-sources:folder_queue` | Requests queued as JSON files in one folder, taken oldest first and removed once taken so each is handed over once. | [`queue.py`](queue.py) | selected |

## Metrics

- Requests read from a declared source, once (`metric-intake-sources`): An adapter hands over each waiting request once, skips what is not a request and leaves the rest of the source alone.

## Where to go next

- Up: [hubofhubs](../../README.md)
- Intent: [The form and internal context of a system](../README.md)
- Repository: [top README](../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
