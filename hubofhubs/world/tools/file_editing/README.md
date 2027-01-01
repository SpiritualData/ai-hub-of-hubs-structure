# Edit files as asked

**Purpose:** Make the file change that was asked for, and no other.

Breadcrumb: [Top](../../../../esoi/README.md) > [The World](../../README.md) > [The Tools](../README.md) > Edit files as asked

Part of [The Tools](../README.md)

## [Edit files as asked](README.md) ([`edit-files-as-asked`](SPECS.md#edit-files-as-asked))

**Approach:** Land one bounded change to a file named by the goal in one model call, with the file read first and the change checked against it; nothing else is changed.

**Out of scope:** Deciding what to change (the Planner does that), checking the goal (Goal Completion does that) and running open-ended agent work (Delegated Agent Sessions does that).

- **Problems:**
  - **[Small edits pay for an agent](SPECS.md#hprob-small-edits-pay-for-an-agent):** A change to one file is routed to an agent session that costs and takes far more than the edit needs, or is hand-written for each product.
  - **[Parts not compared on the job at hand](../../../SPECS.md#hp2):** Lists of hubs say what exists, not which works best for a given job or how well parts work together. Public benchmarks rank some parts, but rarely on the cases a team actually has, and rarely together.
  - **[Parts not judged by what they add to the whole](../../../SPECS.md#hp5):** Each part is usually tuned and chosen on its own, so a part can be kept for how well it does alone even when the whole gains little from it or pays more for it.
  - **[Agent harness costly and slow on a subscription](../../SPECS.md#hprob-harness-dear-and-slow-on-the-subscription):** An agent harness used on a flat subscription is slow and spends more tokens than the work needs, partly because the context it is given is poor and partly because it repeats work through sub-agents and recursion.
- **Ideals:**
  - **[The best option for each case is in use](../../../SPECS.md#hi1):** The implementations selected for solutions always reflect the best alternative available across all known resources and methods.
- **Uses:** [Choose a model for each tier](../../model_plumbing/model_tier_chooser/README.md), [Call a vendor's model](../../model_plumbing/vendor_model_caller/README.md)
- **Used by:** [Use the best tool of each category](../../SPECS.md#use-the-best-tool-of-each-category)
- **Entry call:** `hubofhubs.run("edit-files-as-asked", ...)`
- **Selected implementation:** **[Exact String Replacement (Claude Edit Tool Format)](SPECS.md#edit-files-as-askedstr_replace):** Lands a file edit in one model call in the shape of Claude Code's Edit tool: a list of old_string and new_string pairs, each old_string required to occur exactly once in the file, applied in-process with one retry that shows the failure. The same tool shape OpenHands' str_replace_editor and Anthropic's text editor tool (str_replace) use.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-edit-files-as-asked):** Cases passed over single-file coding edits, with calls, tokens and cost. The authoritative score is the balanced score of [balance.file_edit_goals] in esoi.toml (pass rate with cost per case and seconds per case, stated weights and budgets). A second case set, file_edit_apply (17 real past single-file edits of this repository, each a written instruction and the file the commit produced, passed when the file equals it; balance fixed in [balance.file_edit_apply]), measures applying a stated edit correctly in each edit format, and its arms are also run on the first set. Cannot see: Does not see unrequested changes to other files, and public problems may be known to the model.
  - **Formula:** [(measurement-harness, 0.2), (scripted-check, 0.2), (resource-metering, 0.2), (public-evidence, 0.2), (when-metrics-are-run, 0.2)]
  - **Measured by:**
    - **[measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)**
    - **[scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)**
    - **[resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)**
    - **[public-evidence](../../../self/integrity/measuring_methods/SPECS.md#public-evidence)**
    - **[when-metrics-are-run](../../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)**
- Implemented by: [`hubofhubs/world/tools/file_editing/__init__.py`](__init__.py), [`hubofhubs/world/tools/file_editing/editblock.py`](editblock.py), [`hubofhubs/world/tools/file_editing/fast_edit.py`](fast_edit.py), [`hubofhubs/world/tools/file_editing/folder_writer.py`](folder_writer.py), [`hubofhubs/world/tools/file_editing/interface.py`](interface.py), [`hubofhubs/world/tools/file_editing/str_replace_edit.py`](str_replace_edit.py), [`hubofhubs/world/tools/file_editing/str_replace_format.py`](str_replace_format.py), [`hubofhubs/world/tools/file_editing/tests/test_act_editblock.py`](tests/test_act_editblock.py) and 292 more

### Top implementations of Edit files as asked

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | One-Call File Edit (`fast_edit`) | score 0.99 (10 of 10 cases) | $0.0002 |  |
| 2 | Exact String Replacement (Claude Edit Tool Format) (`str_replace`) | score 0.99 (30 of 30 cases) | $0.0003 | selected |
| 3 | Unified Diff (Aider Format) (`udiff`) | score 0.99 (30 of 30 cases) | $0.0004 |  |

How sure: no verdict between claude_code_edit and fast_edit: of claude_code_edit, the score isn't known: an earlier version worked it out on the averages of the run, [balance.file_edit_goals] counts each case, and what is kept of its cases doesn't give that score. Next: `esoi run file_edit_goals --impl claude_code_edit --record`.

The one in use is chosen at the deciding stage of the cascade (see the leaderboard), which can differ from the latest run ranked here.

2 more compared; the full list is in the results log.

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-edit-files-as-asked)**. Cases passed over single-file coding edits, with calls, tokens and cost.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[One-Call File Edit](SPECS.md#edit-files-as-askedfast_edit)** | `edit-files-as-asked:fast_edit` | Lands a bounded file edit in one model call, using the context already gathered. | [`fast_edit.py`](fast_edit.py) |  | [Choose a model for each tier](../../model_plumbing/model_tier_chooser/README.md), [Call a vendor's model](../../model_plumbing/vendor_model_caller/README.md) |
| **[Exact String Replacement (Claude Edit Tool Format)](SPECS.md#edit-files-as-askedstr_replace)** | `edit-files-as-asked:str_replace` | Lands a file edit in one model call in the shape of Claude Code's Edit tool: a list of old_string and new_string pairs, each old_string required to occur exactly once in the file, applied in-process with one retry that shows the failure. The same tool shape OpenHands' str_replace_editor and Anthropic's text editor tool (str_replace) use. | [`str_replace_edit.py`](str_replace_edit.py) | selected | [Choose a model for each tier](../../model_plumbing/model_tier_chooser/README.md), [Call a vendor's model](../../model_plumbing/vendor_model_caller/README.md) |
| **[Claude Code Read and Edit Tools](SPECS.md#edit-files-as-askedclaude_code_edit)** | `edit-files-as-asked:claude_code_edit` | One headless Claude Code session in the file's folder, allowed only its own Read and Edit tools (the tool format the model is trained on), on the subscription login with no key. | [`claude_code_edit.py`](../../../../evaluation/file_edit_apply/impls/claude_code_edit.py) |  | [Choose a model for each tier](../../model_plumbing/model_tier_chooser/README.md) |
| **[Unified Diff (Aider Format)](SPECS.md#edit-files-as-askedudiff)** | `edit-files-as-asked:udiff` | One model call answered as a unified diff without line numbers (Aider's udiff format), each hunk found in the file by its context and removed lines and applied in-process, with one retry that shows the failure. | [`udiff.py`](../../../../evaluation/file_edit_apply/impls/udiff.py) |  | [Choose a model for each tier](../../model_plumbing/model_tier_chooser/README.md), [Call a vendor's model](../../model_plumbing/vendor_model_caller/README.md) |
| **[Codex apply_patch Format (not built)](SPECS.md#edit-files-as-askedapply_patch)** | `edit-files-as-asked:apply_patch` | Would answer in OpenAI Codex's apply_patch envelope (Begin Patch, Update File, context and +/- lines, End Patch; Apache-2.0 in the openai/codex repository) and apply it with Codex's own parser. | no code yet |  | none |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-edit-files-as-asked):** Cases passed over single-file coding edits, with calls, tokens and cost. The authoritative score is the balanced score of [balance.file_edit_goals] in esoi.toml (pass rate with cost per case and seconds per case, stated weights and budgets). A second case set, file_edit_apply (17 real past single-file edits of this repository, each a written instruction and the file the commit produced, passed when the file equals it; balance fixed in [balance.file_edit_apply]), measures applying a stated edit correctly in each edit format, and its arms are also run on the first set. Cannot see: Does not see unrequested changes to other files, and public problems may be known to the model. (leader `fast_edit`, 10 of 10 cases)

## Problems

- **[Small edits pay for an agent](SPECS.md#hprob-small-edits-pay-for-an-agent):** A change to one file is routed to an agent session that costs and takes far more than the edit needs, or is hand-written for each product.

## Where to go next

- Up: [hubofhubs](../../../README.md)
- Intent: [The Tools](../README.md)
- Repository: [top README](../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
