# file_edit_apply

Can an arm apply a stated edit to a real file correctly, and at what cost in tokens? This is the second case set of File Editing (`edit-files-as-asked`); the first, `file_edit_goals`, asks an arm to write a function body that passes tests.

- **Cases** (`cases.json`, 17): real past single-file edits of this repository, from 17 commits made between 2026-09-15 and 2026-12-21 (`build_cases.py`): code, prose, CSV-free configuration, files of 27 to 1,136 lines, one to four changed blocks each. A case holds the file before the commit, the file after, and an instruction **generated from the diff** (for each block: the line above it quoted, the first words of any line to remove, the exact new lines). The generated instruction states the edit, so the metric sees whether it is applied correctly (the place found, every other line kept byte for byte), not whether the arm chose the right change.
- **Pass**: the file afterwards equals the commit's file (apart from the final newline) and no other file was written. The arm's only writable root is a fresh temporary folder holding the one file.
- **Arms**: `fast_edit` (the hub's selected arm: whole file up to 400 lines, Aider SEARCH/REPLACE blocks above, one retry), `str_replace` (the hub's `StrReplaceEditRunner`: the shape of Claude Code's Edit tool, exact unique match, one retry), `udiff` (Aider's unified diff, one retry), `claude_code_edit` (a headless Claude Code session allowed only Read and Edit). All use the model the tier chooser names for the fast tier on the day of the run, on the subscription login with no key. `none` fails every case; `oracle` writes the commit's file and passes 17 of 17, which checks the check.
- **Balance**: `[balance.file_edit_apply]` in `esoi.toml`, fixed before any arm was scored (accuracy 0.70, cost 0.15 at ten cents a case, time 0.15 at a minute a case).
- **Run**: `PYTHONPATH=.:../evolvable-structure/implementations/python python3 -m esoi run file_edit_apply --impl str_replace --keep-going --record`.

## Result, 2026-12-21 (Claude fast tier, all four arms run in one pass at one commit)

| Arm | Passed | Tokens in / out | Cost at list price | Seconds | Balanced |
|---|---|---|---|---|---|
| `str_replace` | 16 of 17 | 260,223 / 16,798 | $0.019 | 79 | 0.946 |
| `claude_code_edit` | 17 of 17 | 6,166,883 / 23,112 | $0.670 | 153 | 0.918 |
| `udiff` | 15 of 17 | 264,991 / 31,132 | $0.069 | 133 | 0.892 |
| `fast_edit` | 15 of 17 | 222,392 / 74,601 | $0.040 | 223 | 0.881 |

An earlier run the same day gave `str_replace` 17 of 17 and `udiff` 14 of 17: a model run varies by a case or two, which is why the pick rests on both case sets and on balanced score, not on one pass count. On the first case set (`file_edit_goals`, 30 HumanEval problems) `str_replace` passed 30 of 30 (0.992), `udiff` 30 (0.987), `claude_code_edit` 30 (0.919) and `fast_edit` 29 (0.971). The metric picks `str_replace`, which became the selected arm of Edit files as asked on 2026-12-21.

## Limits

17 cases from one repository and one author's edits; the difference between 17 and 15 of 17 is two cases and is not statistically separate. The instructions quote the new text, which favours exact-replacement formats less than a vague instruction would; a case set with vague instructions would also measure choosing the change. The check does not see whether the arm changed anything it was not asked to change when that change cancels out. Models other than Claude's fast tier (and formats trained for them, such as Codex's apply_patch for GPT models) are not measured.
