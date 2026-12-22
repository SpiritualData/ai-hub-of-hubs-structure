"""The standards a claim is held to, read from ESOI records: the supplier that fills the ``standards`` slot of Judge a claim against evidence (and of any prompt
solution that declares the slot) through Select knowledge for a slot.

The standards of an intent are its records, never a prompt's text: each ideal's principle, and each active knowledge item whose kind states how the intent
sees things (an assumption, a perspective, a theory, a lesson). ``standards_of(records)`` reads them as lines, which a caller hands on (``CheckBinding.standards``,
``FormedJudge.judge``); ``standards_supplier(lines)`` supplies the slot with them and the core's supply step ranks the list for the request and cuts it
(``knowledge.select``), so a large intent never reaches a prompt whole. Reading only: no model call, and ESOI itself is read, never asked. Standard library plus the hub."""
from typing import Any, Dict, List, Mapping, Sequence

from hubofhubs.world.model_plumbing.solution_prompts.records import table_of
from hubofhubs.world.model_plumbing.solution_prompts.supply import Supplier

STANDARD_KINDS = ("assumption", "perspective", "theory", "lesson")      # knowledge kinds that state how an intent sees things (ESOI's knowledge kinds)


def standards_of(records: Any, kinds: Sequence[str] = STANDARD_KINDS) -> List[str]:
    """Every standard the records hold, as one line each: ``Ideal <name>: <principle>`` and ``<Kind>: <claim>`` for the active items of ``kinds``."""
    lines = [f"Ideal {row.get('name') or key}: {' '.join(str(row.get('principle') or '').split())}"
             for key, row in table_of(records, "ideals").items() if str(row.get("principle") or "").strip()]
    for row in table_of(records, "knowledge").values():
        kind = str(row.get("kind") or "").strip()
        if kind in kinds and str(row.get("status") or "active").strip() == "active" and str(row.get("claim") or "").strip():
            lines.append(f"{kind.capitalize()}: {' '.join(str(row['claim']).split())}")
    return lines


def standards_supplier(lines: Sequence[str]) -> Supplier:
    """The supplier of the ``standards`` slot for ``lines`` (``standards_of(records)`` of the caller's intent): the core's supply step ranks and cuts them."""
    def supply(slots: Sequence[str], given: Mapping[str, Any]) -> Dict[str, Any]:      # noqa: ARG001  the standards do not depend on the given values
        return {"standards": list(lines)} if "standards" in slots else {}
    return supply
