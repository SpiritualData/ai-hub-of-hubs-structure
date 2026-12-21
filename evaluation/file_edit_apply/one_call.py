"""Two one-call edit formats beside the hub's ``fast_edit``, each applied in-process with no tool loop and one retry that is shown the failure.

``str_replace``: the shape of Claude Code's Edit tool (path, ``old_string``, ``new_string``), answered as JSON in one call; every old_string must occur exactly
once in the file (the tool's own rule), else the edit is refused and the failure is returned for the retry.

``udiff``: Aider's unified-diff format (hunks of context, ``-`` and ``+`` lines with no line numbers), found by content and applied in the file; chosen
because Aider measured it making a model much less lazy than SEARCH/REPLACE blocks on one benchmark (https://aider.chat/docs/unified-diffs.html).
"""
import re

UDIFF_SYSTEM = """You are a precise file editor. Make exactly the change asked and nothing else.
Reply with only a unified diff for the file, in a ```diff fence, in this form (no line numbers in the hunk headers, write just @@ ... @@):
```diff
--- name
+++ name
@@ ... @@
 unchanged context line
-line to remove
+line to add
 unchanged context line
```
Rules: every line of a hunk starts with a space (context), - (removed) or + (added). Give 2 or 3 unchanged context lines around each change, copied exactly
from the file. Use one hunk per separate place. Never use "..." or a comment in place of lines."""


def user_prompt(goal, name, text):
    return f"{goal}\n\nCURRENT CONTENT OF {name}:\n```\n{text}\n```"


def hunks_of(reply):
    body = re.search(r"```(?:diff)?\n(.*?)```", reply, re.S)
    lines = (body.group(1) if body else reply).splitlines()
    hunks, current = [], None
    for line in lines:
        if line.startswith(("--- ", "+++ ")) and current is None:
            continue
        if line.startswith("@@"):
            current = []
            hunks.append(current)
        elif current is not None:
            current.append(line if line[:1] in " +-" else " " + line)
    return hunks


def apply_udiff(text, reply):
    """(new text, failure or None). A hunk is found by its before-lines (context and removed), exact first, then ignoring trailing whitespace."""
    lines = text.split("\n")
    for number, hunk in enumerate(hunks_of(reply), 1):
        before = [h[1:] for h in hunk if h[:1] in " -"]
        after = [h[1:] for h in hunk if h[:1] in " +"]
        for strip in (False, True):
            norm = (lambda s: s.rstrip()) if strip else (lambda s: s)
            spots = [i for i in range(len(lines) - len(before) + 1) if [norm(x) for x in lines[i:i + len(before)]] == [norm(x) for x in before]]
            if len(spots) == 1 or (spots and not before):
                break
        else:
            return text, f"hunk {number}: its context and removed lines were not found exactly once in the file"
        if not before:
            return text, f"hunk {number} has no context or removed line to place it"
        lines[spots[0]:spots[0] + len(before)] = after
    return "\n".join(lines), None
