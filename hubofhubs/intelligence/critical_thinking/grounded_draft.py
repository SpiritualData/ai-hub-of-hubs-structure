"""A second reading of drafted sentences against the only material they may rest on: a sentence saying more than the person's words and records is rewritten.

``keep_to_material(ask, material, drafted)`` takes the drafted items (field name to words) and returns ``{item number: {field: new words}}`` for what changed. ``ask``
is the model call the caller supplies (prompt in, reply text out). An unreadable reply changes nothing."""
from __future__ import annotations

from typing import Any, Callable, Dict, Mapping, Sequence

from hubofhubs.intelligence.critical_thinking.decision_check.checks import parse_json

PROMPT = """You check drafted sentences against the only material they may rest on: the MATERIAL below (the person's words and records). Read each sentence as a claim.
A sentence is supported when every event, order of events, figure and request in it is in the material. It is not supported when it says something happened that the
material does not say, turns one person's remark or habit into a request or into what "customers" want, calls people interviewed beforehand customers, or gives as fact
a cause the material does not give. A wish or plan the sentence states as the person's own purpose is not a claim.
Return ONLY a valid JSON object holding the items that need a change: {{"fixes": [{{"index": <the item's number>, "<field name>": "..."}}]}}
Give only the fields that change, each rewritten to say only what the material holds, attributed to whoever said it; a likely cause is worded with "may". Change nothing
that is supported. Write no em dashes.

MATERIAL:
{material}

DRAFTED:
{drafted}
"""


def keep_to_material(ask: Callable[[str], str], material: str, drafted: Sequence[Mapping[str, str]]) -> Dict[int, Dict[str, str]]:
    if not drafted:
        return {}
    items = "\n".join(f"{n}. " + "\n   ".join(f"{field}: {words}" for field, words in item.items()) for n, item in enumerate(drafted))
    reply: Any = parse_json(ask(PROMPT.format(material=material, drafted=items)))
    out: Dict[int, Dict[str, str]] = {}
    for fix in reply.get("fixes") or ():
        if isinstance(fix, dict) and isinstance(fix.get("index"), int) and 0 <= fix["index"] < len(drafted):
            changed = {field: str(fix[field]).strip() for field in drafted[fix["index"]] if str(fix.get(field) or "").strip()}
            if changed:
                out[fix["index"]] = changed
    return out
