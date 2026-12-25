"""Whether the person asked for a change: one model call that is given what was said and the changes about to be made, and nothing that was read."""
from __future__ import annotations

import json
from typing import Callable, List, Sequence

from hubofhubs.intelligence.critical_thinking.decision_check.interface import ClaimJudging
from hubofhubs.intelligence.mind.request_flow import Change
from hubofhubs.world.model_plumbing.solution_prompts.brief import brief_text

NOT_ASKED, NOT_JUDGED = "their words do not ask for this change", "it could not be checked whether they asked for this change"


def not_asked_for(said: str, changes: Sequence[Change], judge: ClaimJudging, ask: Callable[[str], str]) -> List[str]:
    """For each change, why nobody asked for it, empty when they did. A change that no verdict came back for is not made."""
    claims = [f"The person asks for this, or agrees to it: {operation.does} With: {json.dumps(dict(step.inputs), ensure_ascii=False, default=str)}" for operation, step in changes]
    verdicts = judge.judge(brief_text("one_worker_asked_for"), claims, said, ask)
    return [NOT_JUDGED if index not in verdicts else NOT_ASKED if verdicts[index]["fails"] else "" for index in range(len(claims))]
