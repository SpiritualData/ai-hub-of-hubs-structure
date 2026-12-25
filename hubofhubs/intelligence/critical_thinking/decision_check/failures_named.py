"""Judging many claims against one evidence in a single call that writes only what fails."""
from __future__ import annotations

from typing import Any, Callable, Dict, Mapping, Sequence

from hubofhubs.intelligence.critical_thinking.decision_check.checks import parse_json
from hubofhubs.world.model_plumbing.solution_prompts.brief import brief_text


class FailuresNamed:
    """A judge of many claims at once: the answer names only the claims that fail and says how many were read, so what is written grows with what is wrong and not with the claims.
    Fewer read than asked means none of them counts as checked."""

    def judge(self, task: str, claims: Sequence[str], evidence: str, ask: Callable[[str], str], standards: Any = None) -> Dict[int, Dict[str, Any]]:
        numbered = "\n".join(f"{place}. {claim}" for place, claim in enumerate(claims, 1))
        found = parse_json(ask(f"{task}\n\n<claims>\n{numbered}\n</claims>\n\n<evidence>\n{evidence}\n</evidence>\n\n{brief_text('one_worker_check_form')}"))
        failing, judged = (found.get("failing"), found.get("judged")) if isinstance(found, Mapping) else (None, None)
        if not isinstance(failing, list) or not isinstance(judged, int) or judged < len(claims):
            return {}
        named = {int(n) - 1 for n in failing if str(n).isdigit()}
        return {index: {"fails": index in named} for index in range(len(claims))}
