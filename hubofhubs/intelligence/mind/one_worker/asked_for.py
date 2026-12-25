"""Whether the person asked for a change: one model call that is given what was said and the changes about to be made, and nothing that was read.
The same call judges the texts a change writes against their standards, where the system sets any."""
from __future__ import annotations

import json
from typing import Any, Callable, List, Mapping, Sequence

from hubofhubs.intelligence.critical_thinking.decision_check.interface import ClaimJudging
from hubofhubs.intelligence.mind.request_flow import BELOW_STANDARD, Change
from hubofhubs.world.model_plumbing.solution_prompts.brief import brief_text

NOT_ASKED, NOT_JUDGED = "their words do not ask for this change", "it could not be checked whether they asked for this change"


def not_asked_for(said: str, changes: Sequence[Change], judge: ClaimJudging, ask: Callable[[str], str],
                  standards: Sequence[Sequence[Mapping[str, Any]]] = ()) -> List[str]:
    """For each change, why it is not made, empty when it is. A change that no verdict on the asking came back for is not made; a text that no verdict came back for passes,
    since its standard is about how well it is written and not about what may be done."""
    claims = [f"The person asks for this, or agrees to it: {operation.does} With: {json.dumps(dict(step.inputs), ensure_ascii=False, default=str)}" for operation, step in changes]
    held = [(index, standard) for index, per_change in enumerate(standards) for standard in per_change]
    claims += [f"{brief_text('one_worker_standard_claim' if standard.get('keeps_their_words', True) else 'one_worker_fit_claim')} It is text {number}."
               for number, (_, standard) in enumerate(held, 1)]
    shown = [f"TEXT {number}\n{json.dumps(standard['text'], ensure_ascii=False, default=str)}\nTHE STANDARD OF TEXT {number}\n{standard['standard']}"
             for number, (_, standard) in enumerate(held, 1)]
    task = "\n\n".join([brief_text("one_worker_asked_for")] + ([brief_text("one_worker_standard_task")] if held else []))
    verdicts = judge.judge(task, claims, "\n\n".join([said, *shown]), ask)
    why = [NOT_JUDGED if index not in verdicts else NOT_ASKED if verdicts[index]["fails"] else "" for index in range(len(changes))]
    for place, (index, standard) in enumerate(held, start=len(changes)):
        if not why[index] and place in verdicts and verdicts[place]["fails"]:
            why[index] = (f"{BELOW_STANDARD}{standard['input']}. Write it again to this and make the change, or tell them why it cannot be written so. "
                          f"The standard:\n{standard['standard']}")
    return why
