# Specifications of file_editing

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [The Tools](../SPECS.md#tools)

## Problems

### hprob-small-edits-pay-for-an-agent

<!-- esoi-base: name=9be82268 description=aa330678 who_has_it=eb9f5ff7 significance=87b96765 impediment=f5367ab5 workarounds=dbeba2d8 solution_ids=ce8b3228 ideal_ids=38294d4e parent_problem_ids=64e5f6f4 -->

**Name:** Small edits pay for an agent

**Description:** A change to one file is routed to an agent session that costs and takes far more than the edit needs, or is hand-written for each product.

**Who has it:** Anyone whose AI changes files.

**Significance:** Cost and time per edit grow with the harness, not with the edit.

**Impediment:** A cheap one-call edit and an agent session can do different things, and telling which one a change needs is itself a judgment.

**Workarounds:** Sending every change to an agent harness, or writing edit code for each product.

**Solution ids:**
- [edit-files-as-asked](#edit-files-as-asked) (Edit files as asked)

**Ideal ids:**
- [HI1](../../../SPECS.md#hi1) (The best option for each case is in use)

**Parent problem ids:**
- [HP2](../../../SPECS.md#hp2) (Parts not compared on the job at hand)

> Not filled in (add a line such as `**Constraints:** text` to fill one): Constraints.

## Solutions

### edit-files-as-asked

<!-- esoi-base: name=23eec762 approach=1c6ffb42 purpose=785d3b6d description=67be3465 out_of_scope=e63804ca measures_of_success=f0f99f5b milestones=2a2878a0 parameters=6c7331ae inputs=4f018a73 outputs=643c52cb effects=cf3c398b usage_notes=bd5e6855 application_question=2732f07b problem_ids=f5717730 ideal_ids=38294d4e metric_ids=8f91156a implementations=ae878fec interface_name=fe02c53d selected=2e4da7b3 authoritative_metric_id=8f91156a milestones_sentence=0a51a4fc -->

> Chosen now: [Exact String Replacement (Claude Edit Tool Format)](#edit-files-as-askedstr_replace) (it is the one selected). [One-Call File Edit](#edit-files-as-askedfast_edit) is a challenger at staged.

**Name:** Edit files as asked

**Approach:** Land one bounded change to a file named by the goal in one model call, with the file read first and the change checked against it; nothing else is changed.

**Purpose:** Make the file change that was asked for, and no other.

**Description:** Changes a file by instruction and reports what changed. The alternatives do the same job at the same level: a one-call model edit and, as researched candidates with no arm yet, exact string replacement and patch formats.

**Out of scope:** Deciding what to change (the Planner does that), checking the goal (Goal Completion does that) and running open-ended agent work (Delegated Agent Sessions does that).

**Measures of success:** A coding goal counts as done only when its own written tests pass after the arm has run, with the tests restored by the harness.

**Milestones:**
- coding-goal-counts [metric=metric-file-editing@tier-5]
  - **Sentence:** A coding goal counts as done only when its own written tests pass after the arm has run, with the tests restored by the harness (authoritative metric metric-file-editing).

**Parameters:**
- model (optional model)
- max_turns (optional maximum turns)
- run_id (optional run id)
- context_preamble (optional context preamble)
- writer (the writer the arm may use, a constructor argument)

**Inputs:**
- file_instruction (a file instruction)
- writable_folder (a folder it may write in)

**Outputs:**
- change_report (a report of the file change)
- decline_reason (the reason it was declined)

**Effects:**
- writer_changes (changes files or calls a write operation inside the writer the consumer grants)
- decline_no_change (nothing changes when it declines)

**Usage notes:** Call hubofhubs.run('edit-files-as-asked', {'goal': ..., 'brief': ...}); the model or writer the arm needs is a constructor argument the consumer provides. No consumer in this ecosystem wires a file writer today; retiring this solution is proposed.

**Application question:** What change should be made to a file, and in what folder may it write?

**Problem ids:**
- [hprob-small-edits-pay-for-an-agent](#hprob-small-edits-pay-for-an-agent) (Small edits pay for an agent)
- [HP2](../../../SPECS.md#hp2) (Parts not compared on the job at hand)
- [HP5](../../../SPECS.md#hp5) (Parts not judged by what they add to the whole)
- [hprob-harness-dear-and-slow-on-the-subscription](../../SPECS.md#hprob-harness-dear-and-slow-on-the-subscription) (Agent harness costly and slow on a subscription)

**Ideal ids:**
- [HI1](../../../SPECS.md#hi1) (The best option for each case is in use)

**Metric ids:**
- [metric-file-editing](#metric-for-edit-files-as-asked)

**Implementations:**
- [fast_edit](#edit-files-as-askedfast_edit) (One-Call File Edit)
- [str_replace](#edit-files-as-askedstr_replace) (Exact String Replacement (Claude Edit Tool Format))
- [claude_code_edit](#edit-files-as-askedclaude_code_edit) (Claude Code Read and Edit Tools)
- [udiff](#edit-files-as-askedudiff) (Unified Diff (Aider Format))
- [apply_patch](#edit-files-as-askedapply_patch) (Codex apply_patch Format (not built))

**Interface name:** FileEditing

**Selected:** [str_replace](#edit-files-as-askedstr_replace) (Exact String Replacement (Claude Edit Tool Format))

**Authoritative metric id:** [metric-file-editing](#metric-for-edit-files-as-asked)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Knowledge:** text` to fill one): Knowledge, Tags.

## Implementations

### edit-files-as-asked:fast_edit

<!-- esoi-base: name=0b345f1e description=a91bab30 advantages=fbce45a5 disadvantages=bfbb9ec7 artifacts=ca41e1f2 solution_id=ce8b3228 uses_solution_ids=461ebb95 -->

**Name:** One-Call File Edit

**Description:** Lands a bounded file edit in one model call, using the context already gathered.

**Advantages:** Cheapest and fastest of the arms on well-specified edits.

**Disadvantages:** One attempt with no tool loop, so it cannot recover from a wrong first try.

**Artifacts:**
- [hubofhubs/world/tools/file_editing/fast_edit.py](fast_edit.py)

**Solution id:** [edit-files-as-asked](#edit-files-as-asked) (Edit files as asked)

**Uses solution ids:**
- [choose-a-model-for-each-tier](../../model_plumbing/model_tier_chooser/SPECS.md#choose-a-model-for-each-tier) (Choose a model for each tier)
- [call-a-vendors-model](../../model_plumbing/vendor_model_caller/SPECS.md#call-a-vendors-model) (Call a vendor's model)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

### edit-files-as-asked:str_replace

<!-- esoi-base: name=8afe6fad description=cb7f83e3 advantages=7a113811 disadvantages=e6f38743 artifacts=11e6107d solution_id=ce8b3228 uses_solution_ids=461ebb95 -->

**Name:** Exact String Replacement (Claude Edit Tool Format)

**Description:** Lands a file edit in one model call in the shape of Claude Code's Edit tool: a list of old_string and new_string pairs, each old_string required to occur exactly once in the file, applied in-process with one retry that shows the failure. The same tool shape OpenHands' str_replace_editor and Anthropic's text editor tool (str_replace) use.

**Advantages:** The format the Claude models are used with in Claude Code, so it needs no format teaching; output is only the changed lines, the cheapest in output tokens on large files; the unique-match rule refuses a wrong place instead of editing it. Selected 2026-12-21: the best balanced score on real past edits (file_edit_apply) and on HumanEval (file_edit_goals), with the one-call file edit and the Read and Edit session run in the same pass.

**Disadvantages:** One attempt plus one retry with no tool loop; an old_string that is not unique or not exact is refused, not guessed (Aider's flexible matching, which fast_edit vendors, would recover some of these); the model must copy old_string exactly, so an edit that rewrites most of a short file costs more output than a whole-file rewrite.

**Artifacts:**
- [hubofhubs/world/tools/file_editing/str_replace_edit.py](str_replace_edit.py)
- [hubofhubs/world/tools/file_editing/str_replace_format.py](str_replace_format.py)

**Solution id:** [edit-files-as-asked](#edit-files-as-asked) (Edit files as asked)

**Uses solution ids:**
- [choose-a-model-for-each-tier](../../model_plumbing/model_tier_chooser/SPECS.md#choose-a-model-for-each-tier) (Choose a model for each tier)
- [call-a-vendors-model](../../model_plumbing/vendor_model_caller/SPECS.md#call-a-vendors-model) (Call a vendor's model)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

### edit-files-as-asked:claude_code_edit

<!-- esoi-base: name=f26caf40 description=eccbb51a advantages=f552d828 disadvantages=a38a8f0d artifacts=a9c955b5 solution_id=ce8b3228 uses_solution_ids=258a2881 -->

**Name:** Claude Code Read and Edit Tools

**Description:** One headless Claude Code session in the file's folder, allowed only its own Read and Edit tools (the tool format the model is trained on), on the subscription login with no key.

**Advantages:** The model's own trained edit tool with its read-before-edit rule and its own recovery loop; passed every real past edit of file_edit_apply and every HumanEval case.

**Disadvantages:** An agent session for one edit: millions of input tokens (mostly cache reads) for a handful of edits, about fourteen times the cost of the one-call arms in the results log, and the slowest per edit of the passing arms; it is the harness cost this solution exists to avoid, kept as the upper reference. Kept as a comparison in the evaluation folder, not hub code.

**Artifacts:**
- [evaluation/file_edit_apply/impls/claude_code_edit.py](../../../../evaluation/file_edit_apply/impls/claude_code_edit.py)

**Solution id:** [edit-files-as-asked](#edit-files-as-asked) (Edit files as asked)

**Uses solution ids:**
- [choose-a-model-for-each-tier](../../model_plumbing/model_tier_chooser/SPECS.md#choose-a-model-for-each-tier) (Choose a model for each tier)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

### edit-files-as-asked:udiff

<!-- esoi-base: name=362c80cc description=60d018ba advantages=bf37db96 disadvantages=8d088fda artifacts=b18d5b53 solution_id=ce8b3228 uses_solution_ids=461ebb95 -->

**Name:** Unified Diff (Aider Format)

**Description:** One model call answered as a unified diff without line numbers (Aider's udiff format), each hunk found in the file by its context and removed lines and applied in-process, with one retry that shows the failure.

**Advantages:** Aider measured this format making GPT-4 Turbo about three times less lazy than SEARCH/REPLACE blocks (aider.chat/docs/unified-diffs.html); short output.

**Disadvantages:** On Claude's fast tier it did worst of the measured arms on real edits (file_edit_apply), because models copy the context lines inexactly and the hunk is then not found; Aider's own applier is more forgiving than this small one. Kept as a comparison in the evaluation folder, not hub code.

**Artifacts:**
- [evaluation/file_edit_apply/impls/udiff.py](../../../../evaluation/file_edit_apply/impls/udiff.py)
- [evaluation/file_edit_apply/one_call.py](../../../../evaluation/file_edit_apply/one_call.py)

**Solution id:** [edit-files-as-asked](#edit-files-as-asked) (Edit files as asked)

**Uses solution ids:**
- [choose-a-model-for-each-tier](../../model_plumbing/model_tier_chooser/SPECS.md#choose-a-model-for-each-tier) (Choose a model for each tier)
- [call-a-vendors-model](../../model_plumbing/vendor_model_caller/SPECS.md#call-a-vendors-model) (Call a vendor's model)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

### edit-files-as-asked:apply_patch

<!-- esoi-base: name=e352fbbe description=6824927b advantages=7ed1ad9d disadvantages=e5ab7fe4 solution_id=ce8b3228 -->

**Name:** Codex apply_patch Format (not built)

**Description:** Would answer in OpenAI Codex's apply_patch envelope (Begin Patch, Update File, context and +/- lines, End Patch; Apache-2.0 in the openai/codex repository) and apply it with Codex's own parser.

**Advantages:** The format the GPT models are trained on; the right arm for an OpenAI model, under the rule that a model keeps its trained tool format.

**Disadvantages:** Not built and not measured: the measuring machine drives Claude models, which are not trained on it, so it would need the model gateway and a GPT tier, and the parser is a Rust program in the Codex repository; it is the candidate to build when an OpenAI tier edits files.

**Solution id:** [edit-files-as-asked](#edit-files-as-asked) (Edit files as asked)

> Not filled in (add a line such as `**Artifacts:** text` to fill one): Artifacts, Uses solution ids, Sub intent.

## Metrics

### Metric for Edit files as asked

<!-- esoi-base: purpose=27f56ee4 limitations=13fd8892 cascading_conditionals=652c1745 formula=df28d84c cascading_conditionals_when=22ba423a solution_ids=ce8b3228 measuring_solution_ids=ef2fb41b ideal_ids=38294d4e command=44258b12 parent_metric_ids=dccdef10 -->

**Metric id:** metric-file-editing · **Measures:** [edit-files-as-asked](#edit-files-as-asked)

**Formula:** [(measurement-harness, 0.2), (scripted-check, 0.2), (resource-metering, 0.2), (public-evidence, 0.2), (when-metrics-are-run, 0.2)]

> **Measured by:**
>
> - **measurement-harness** ([measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness))
> - **scripted-check** ([scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check))
> - **resource-metering** ([resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering))
> - **public-evidence** ([public-evidence](../../../self/integrity/measuring_methods/SPECS.md#public-evidence))
> - **when-metrics-are-run** ([when-metrics-are-run](../../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run))

**Purpose:** Cases passed over single-file coding edits, with calls, tokens and cost. The authoritative score is the balanced score of [balance.file_edit_goals] in esoi.toml (pass rate with cost per case and seconds per case, stated weights and budgets). A second case set, file_edit_apply (17 real past single-file edits of this repository, each a written instruction and the file the commit produced, passed when the file equals it; balance fixed in [balance.file_edit_apply]), measures applying a stated edit correctly in each edit format, and its arms are also run on the first set. Cannot see: Does not see unrequested changes to other files, and public problems may be known to the model.

**Limitations:** Formula weights: equal shares among the measuring solutions this metric names (ESOI Weighing D2 and D3); its specification states no reason to favor one, so no D4 node.

**Cascading conditionals:**
- idea [kind=idea | scale=default | tier=1]
  - **When:** a new alternative is described: rate its description on the five questions of the scale before it is built
- offline [real=no | gate=competitive | tier=2]
  - **When:** changes made against a throwaway workspace by a fake model
- public [real=no]
  - **When:** graded public evidence for the arms exists at grade C or better
- one [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **When:** a single real case runs end to end and is hand-read
- staged [sample=sample | real=yes | gate=competitive | max-age-days=90 | tier=4]
  - **When:** a call budget is set and the spend is approved
- whole [sample=full | real=yes | max-age-days=90 | tier=5]
  - **When:** the staged sample did not decide

**Solution ids:**
- [edit-files-as-asked](#edit-files-as-asked) (Edit files as asked)

**Measuring solution ids:**
- [measurement-harness](../../../self/integrity/measuring_methods/SPECS.md#measurement-harness)
- [scripted-check](../../../self/integrity/measuring_methods/SPECS.md#scripted-check)
- [resource-metering](../../../self/integrity/measuring_methods/SPECS.md#resource-metering)
- [public-evidence](../../../self/integrity/measuring_methods/SPECS.md#public-evidence)
- [when-metrics-are-run](../../../self/integrity/measuring_methods/SPECS.md#when-metrics-are-run)

**Ideal ids:**
- [HI1](../../../SPECS.md#hi1) (The best option for each case is in use)

**Command:** esoi run file_edit_goals --impl fast_edit; esoi run file_edit_goals --impl str_replace; esoi run file_edit_goals --impl udiff; esoi run file_edit_goals --impl claude_code_edit; esoi run file_edit_goals --impl none; esoi run file_edit_apply --impl fast_edit; esoi run file_edit_apply --impl str_replace; esoi run file_edit_apply --impl udiff; esoi run file_edit_apply --impl claude_code_edit; esoi run file_edit_apply --impl none

**Parent metric ids:**
- [metric-the-tools](../../SPECS.md#metric-for-use-the-best-tool-of-each-category-the-tools)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Name:** text` to fill one): Name, Expiration, Parameters.
