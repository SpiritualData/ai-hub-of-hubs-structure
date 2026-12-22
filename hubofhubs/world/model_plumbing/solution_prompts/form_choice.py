"""Choose the form of one solution's prompt by its metric, never by hand: standard (the default, with the context of why the solution exists) or compact.

``choose_form`` reads the paired results of both forms on the solution's own cases and picks compact only when its quality is at least the standard form's
(the floor) and it costs fewer tokens; ``form_rows`` writes the choice as the solution's ``parameter:form`` row (an evidence row whose source states the
numbers) and a lesson row saying why, so the choice is a record a later measurement can change. Standard library only."""
from typing import Any, Dict, List, Mapping

STANDARD, COMPACT = "standard", "compact"


def choose_form(standard: Mapping[str, float], compact: Mapping[str, float]) -> str:
    """``compact`` when its ``mean`` is at least the standard form's and its ``tokens`` are fewer, else ``standard``."""
    return COMPACT if compact["mean"] >= standard["mean"] and compact["tokens"] < standard["tokens"] else STANDARD


def form_rows(solution_id: str, standard: Mapping[str, float], compact: Mapping[str, float], cases: str, recorded: str, stem: str) -> List[Dict[str, Any]]:
    """The knowledge rows that record the chosen form of ``solution_id``: the ``parameter:form`` setting and the lesson on why."""
    form = choose_form(standard, compact)
    numbers = (f"standard {standard['mean']:.3f} at {standard['tokens']:.0f} tokens, compact {compact['mean']:.3f} at {compact['tokens']:.0f} tokens on {cases}")
    why = (f"The compact form holds this solution's quality with fewer tokens ({numbers}), so the connection one-liners and measures of success carry no value here."
           if form == COMPACT else f"The standard form keeps this solution's quality where the compact one does not ({numbers}), so its context earns its tokens.")
    base = {"solution_ids": solution_id, "status": "active", "status_by": "", "recorded": recorded, "expiration": ""}
    return [dict(base, knowledge_id=f"k-{stem}-form", claim=form, kind="evidence", source=f"form_choice.choose_form on {numbers}", context="parameter:form"),
            dict(base, knowledge_id=f"k-{stem}-form-why", claim=why, kind="lesson", source=f"the same measurement ({recorded})", context="parameter:form-why")]
