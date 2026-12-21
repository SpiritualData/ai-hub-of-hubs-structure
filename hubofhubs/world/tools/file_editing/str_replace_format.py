"""The exact string replacement edit format: the shape of Claude Code's Edit tool (and of Anthropic's text editor tool and OpenHands' file editor).

The model answers with a JSON list of edits, each ``{"path": "...", "old_string": "...", "new_string": "..."}`` (``path`` may be left out when one file was given). An edit
applies only when its ``old_string`` occurs exactly once in the file, the tool's own rule, so a wrong or ambiguous place is refused with a count the retry can use,
never guessed. Standard library only; nothing here touches a file.
"""
from __future__ import annotations

import json
import re
from typing import Dict, List, Optional, Tuple

FORMAT = "str_replace"

SYSTEM = """You are a precise file editor. You make the smallest change that fully satisfies the request, and you change nothing else.

You will be given a goal, the context already gathered about it, and the current content of one or more files.

Reply with only a JSON list of edits, in order, each {"path": "<one of the paths you were given>", "old_string": "...", "new_string": "..."}, and nothing else:
no commentary and no code fence around the JSON.

Rules:
- old_string must match the file exactly, every character, including whitespace and indentation, and must occur exactly once in the file: include enough surrounding lines to make it unique.
- new_string replaces old_string. To insert, put the line you insert after inside old_string and repeat it in new_string. To delete, leave the deleted lines out of new_string.
- Check FIRST whether the content already satisfies the goal. If so, reply with the single word NO_EDIT and nothing else.
- Several separate changes are several edits, in the order of the file."""


def parse_edits(reply: str) -> List[Dict[str, str]]:
    """The edits of a reply; raises ValueError when it is not a JSON list of objects."""
    body = re.sub(r"^```[a-z]*\n|\n```$", "", (reply or "").strip())
    start, end = body.find("["), body.rfind("]")
    if start < 0 or end < start:
        raise ValueError("no JSON list was found")
    edits = json.loads(body[start:end + 1])
    if not isinstance(edits, list) or not all(isinstance(e, dict) for e in edits):
        raise ValueError("the JSON is not a list of edits")
    return edits


def apply_edits(reply: str, files: Dict[str, str]) -> Tuple[Dict[str, str], List[str]]:
    """``(new content by path for each file that changed, failures)``. A failed edit abandons its whole file (a half-applied chain is worse than none)."""
    try:
        edits = parse_edits(reply)
    except ValueError as error:
        return {}, [f"The reply is not a JSON list of edits ({error}). Reply with only the list."]
    sole: Optional[str] = next(iter(files)) if len(files) == 1 else None
    pending: Dict[str, str] = {}
    broken: set = set()
    failures: List[str] = []
    for number, edit in enumerate(edits, 1):
        path = str(edit.get("path") or sole or "")
        if path not in files:
            failures.append(f"Edit {number}: refused: {path!r} is not one of the files provided for this edit.")
            continue
        if path in broken:
            continue
        old, new = str(edit.get("old_string", "")), str(edit.get("new_string", ""))
        text = pending.get(path, files[path])
        count = text.count(old) if old else 0
        if count != 1:
            broken.add(path)
            pending.pop(path, None)
            failures.append(f"Edit {number} on {path}: old_string occurs {count} times in the file; it must occur exactly once, so copy it exactly and include more surrounding lines if it occurs more than once.")
            continue
        pending[path] = text.replace(old, new, 1)
    return {p: c for p, c in pending.items() if c != files[p]}, failures
