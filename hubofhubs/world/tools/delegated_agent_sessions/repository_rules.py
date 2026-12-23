"""A repository's own rules around a session that writes in it: the ones its task is likely to meet, given before it writes, and the ratings it still owes, checked before it reports.

Role: a repository that applies ESOI keeps standards with paths, tags and checks (``docs/standards``). A commit hook reads them, and a session that never commits would report work the hook would refuse.
``rules_before`` puts the standards of the task in the frame. ``owed_after`` names the changed screens with no current passing rating, so the session is resumed with what to do. No model is called, and
a repository without standards, or an esoi without these checks, gives nothing."""
from __future__ import annotations

from pathlib import Path
from typing import List, Sequence


def rules_before(goal: str, root: str) -> str:
    """What applies to the task: the brief of Change a project's code (whose solution the files it names are, the rules and the measures), or the standards its words point to when it names no file."""
    try:
        from hubofhubs.intelligence.mind.delegation.coding import RulesThenRating
        return RulesThenRating().brief(root, goal=goal)
    except Exception:  # noqa: BLE001 -- a repository whose standards cannot be read runs as one without
        return ""


def owed_after(root: str, changed: Sequence[str]) -> List[str]:
    """What the files a session changed still owe before the work is done, each with how to pay it."""
    try:
        from esoi.understanding.spec_search import standards_check
        return standards_check.unrated_on_disk([Path(root) / name for name in changed])
    except Exception:  # noqa: BLE001 -- the check that cannot run never fails finished work
        return []
