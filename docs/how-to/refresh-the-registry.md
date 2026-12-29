# The weekly refresh

Each area is researched again before its `last_researched` date is 90 days old, and a consumer's autopilot does one area a day,
oldest first. The refresh of an area is one application of Learning's review: a small systematic review at standard size
(the [knowledge search standard](https://github.com/JoshuaMathias/evolvable-structure/blob/main/docs/reference/knowledge-search-standard.md) of the ESOI library),
whose record is stored beside the registry and which the area's findings point back to. The instruction, with no paid model calls (a subscription model and web search only):

An investigation is one piece of information gathering done to answer a question (a review of sources, a trial, an observation or an interview); an experiment is
a research direction (its research question, owners, what is held fixed and when it is reevaluated) inside which investigations are carried out, or an
investigation stands on its own. Learning carries out investigations to the ESOI standard: a question, a method fixed before searching, dated queries, counted
screening, graded items, a synthesis, a decision per candidate, what was applied and a time to revisit. A registry refresh is such an investigation of kind review.
Every investigation is filed under at least one solution (`links` holds a `solution:<id>`: the one given, else `solution_id` from the request being served, else the top
solution, with the fallback written in its limitations), and before searching Learning looks for an earlier investigation of the same question linked to that solution
or one above it: a fresh one is returned as it is (`reused`), a stale or smaller one is extended by a new search (`extends` names it). Any solution can read what was
already looked into before it acts with `system["keep-recommendations-current"].investigations_for("<solution id>")` (ancestors included by default).

An unattended pass names its arms, because the search arm selected by the metric is a paid one and it is used whenever its key is set:
`system = hubofhubs.assemble(arms={"search-the-web": "claude_login", "call-a-vendors-model": "claude_cli"})` searches and writes through the Claude Code
login with no key and no paid call (one real quick review ran this way in 57 seconds on 2026-11-16 with every paid key removed). On that arm a quick
review still returns snippets found by the question as typed, so read its items before relying on them; the experiment `exp-review-search-quality` holds that gap.

0. **Run it as a review.** `system["keep-recommendations-current"].review(**investigation_store.area_request(area_row), today=...)` takes the area's question, its
   weight (a registry area selects what a consumer connects, so the size is standard), the area's candidates and its refresh interval of 90 days;
   it fixes the method, searches Web Search and The Science, screens with counts, grades each item, decides for each candidate (adopt, reject or defer, with a
   reason) and names what each item changed. Keep what it returns (`investigation_store.store(record)` writes `investigations.csv` and `investigation_items.csv` beside the registry,
   superseding the area's earlier investigation; files and columns with the older `research` names are still read). Then do steps 2 to 4 with its items as the source of each finding's `candidate`, `url`, `license`, `source_quality`,
   `adoption` and `adoption_reason`. Each finding names its investigation in the `investigation_id` column of `hub_findings.csv`: after step 3,
   `investigation_store.link_findings(record["investigation"]["investigation_id"], record["investigation"])` writes it on the area's rows of that day (`store` does the same for rows already there),
   and `investigation_store.finding_investigation(finding_row)` reads it, falling back to the area and the day it was researched for rows written before the column.
   At standard and full size the kept pages are opened through The Science seat (`verified` is `opened` or `cross-checked`); an item read only as a result snippet is
   `snippet` and is graded C at most, so only an opened item can support an `adoption` of `arm`.

1. Read the stale or oldest area from the scorer's output.
2. Search for open-source hubs for the area released or changed since `last_researched`. Prefer official repositories and
   documentation; cite the URL and date of each. Look for what a consumer could connect by configuration and for alternatives
   to compare as arms.
2b. **Sweep for what the area's name does not describe.** The refresh is area-by-area, so a tool whose category is not an area (a desktop "AI coworker" that
   bundles channels, approval gates and a sandbox, such as OpenWorker, MIT, created 2026-07-20 and about 19k stars by 2026-11-12) never enters any area's candidate list,
   and an area researched once in 90 days cannot catch it. Besides the area's own queries, run these and record the queries in the investigation: (a) repositories created
   since `last_researched` ordered by stars (`gh search repos "agent" --created=">DATE" --sort stars`, and the same for `mcp`, `coworker`, `harness`, `sandbox`); (b) the
   trending and release lists of the main agent ecosystems; (c) what Joshua or a person's note names. For each repository with over about 1,000 stars that fits no area, add a
   finding to the nearest area (role `watch`, `adoption` and its reason), or raise a new area. A candidate named by a person is added the same day, not at the next refresh. This sweep is also its own due item every day (`new-tools-sweep`), so it runs even when no area is stale.
3. Replace the area's rows in `hub_findings.csv` (ids `<prefix>-1`, `<prefix>-2` and so on, where the prefix is the area's
   `finding_id` in `hubs.csv`; at least 2 candidates unless the area names a single one, and at most 16, since a sub-solution
   area may weigh many; split an area that needs more; license, role, one line, evidence URL, today's date, and
   say when a license is unconfirmed), then set `last_researched`, `researched_by` and `recommendation` in `hubs.csv`, and the machine-readable `call` that the recommendation's first decision states (adopt, coexist, keep, watch or avoid; leave it blank only when you cannot tell, and a blank counts as coexist). Update the
   consumer's rows in `hub_capabilities.csv` (a hub connection, never a single service) and `hub_integrations.csv`. Never record
   adoption the consumer's code does not show.
   For an area that maps to a solution, every finding also carries `adoption` (`arm`: an implementation of that solution is built on it, named in `adopted_as`; `part`: a library, protocol or behaviour of it is used, named in `adopted_as` with where; `not_adopted`: neither) and `adoption_reason` (the licence checked at the source, the language, whether it can be separated from its own agent, how it fits the solution's contract); `tests/test_adoption_and_entry_guards.py` pins it for every area researched from 2026-11-11 and for the areas already decided.
4. Run the consumer's scorer and `python3 scripts/status.py` (it rewrites the README seat table and `docs/reference/registry.md`), then `esoi hygiene`. No names, ids, emails or machine paths; no
   em dashes.
5. Commit only those files. If a recommendation is worth building, raise a decision rather than building it unasked.

## What learning is due

An autopilot asks the assembled Learning solution: `system["keep-recommendations-current"].due_investigations("2026-11-10")` (the date is optional) returns a list, most overdue
first, of `{"kind", "id", "question", "links", "due_on", "days_overdue", "request"}`, where `kind` is `investigation` (an open investigation past its `refresh_on`),
`experiment` (a running experiment past its `reevaluate_time`, the older `reevaluate_on` is read too) or `registry-area` (an area older than ninety days or never recorded as an investigation) or `new-tools-sweep` (step 2b on its own, due daily until a review linked `sweep:new-tools` is stored that day, so a new kind of tool is not left waiting up to ninety days for its nearest area), and `request` is the
instruction to run for it. The weekly refresh is declared as standing work: `system["keep-recommendations-current"].standing_schedule(last_run)` returns a schedule
(`name` `learning-weekly-refresh`, `cadence` weekly, `request`) that Proactivity reads, so `proactive([schedule, ...], now)` says when to ask `due_investigations`.

The model tiers' public values are refreshed with no model call by `python3 scripts/refresh_public_scores.py` (it reads the Artificial Analysis model pages; `--dry` shows what would change), weekly with the model watch: past 45 days the tier metric ranks nothing and every tier falls back to its held default. After it, recompute the call role table (`role_tiers.write_table(<today>)`) and read which roles moved before committing.

Public evidence is refreshed in the same pass: for the area, re-open each `source_url` in `hubofhubs/registry/hub_evidence.csv`,
update `value` and `date_checked`, add rows for new independent sources, and keep conflicting sources side by side. Enter no
number you could not confirm on its page. How a row is judged is in [public evidence](../explanation/public-evidence.md).
