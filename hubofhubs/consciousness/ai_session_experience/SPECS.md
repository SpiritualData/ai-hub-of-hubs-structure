# Specifications of ai_session_experience

**Working with the AI While It Works**
*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Parent intent: [Adapting to the Humans the System Works with](../SPECS.md#consciousness)

## Intent

### ai_session_experience

<!-- esoi-base: name=ae949ab1 vision_statement=5767cd59 opportunities=f6d5109e solution_coherence=76751e33 implements=f4a29d44 artifacts=2f99cf46 disadvantages=ccf48a85 advantages=88bf3b0f description=0d8707d0 -->

**Name:** Working with the AI While It Works

**Vision statement:** A person works with the AI while it works: they see what it does and which structure it serves, and can stop, steer and approve, on any surface and with any harness.

**Opportunities:** The terminal, a separate frontend and the view of how ESOI is involved each improve on their own measure without changing the contract between a harness and a surface, so a new surface or a better way to show sub-agents on solutions never needs a new harness adapter.

**Solution coherence:** AI Session Experience keeps one contract: typed events going out of a run and typed controls going back, with the adapters that make any harness satisfy it. Structure In View reads the events and the ESOI records and shows which solutions the AI is working on, which sub-agent is on which, and, only when a person opens a solution, its fields and connections. Frontend Interface carries the events, the controls, the run facts and that structure as plain data for a separate web or mobile frontend. Terminal Experience is the reference surface: it draws the run and the structure as lines, reads keys and is the interactive entry.

**Implements:** [ai-session-experience](../SPECS.md#ai-session-experience) (Work with the AI during a session)

**Artifacts:**
- [hubofhubs/consciousness/ai_session_experience/flow.py](flow.py)

**Disadvantages:** A level between the caller and the parts; the structure is computed once per call, so a live surface calls it again on each event.

**Advantages:** Each surface improves on its own measure without changing the contract; a new surface is one more child.

**Description:** Takes the session's events once and gives Structure In View first, then Frontend Interface (the run and that structure as plain data) and Terminal Experience (the structure as lines), and hands the interactive terminal entry through.

> Not filled in (add a line such as `**Solution diagram:** text` to fill one): Solution diagram.
