"""Choose the form of one solution's prompt by its metric, never by hand: standard (the default, with the context of why the solution exists) or compact.

``choose_form`` compares both forms on the solution's own cases, paired by case, and calls one better only when the difference is unlikely to be chance (an exact sign-flip test
over the cases). A difference that chance explains is no difference: then compact is taken where the caller says few tokens matter for this call and it saves at least
``WORTH_SAVING`` of them, and the standard form, whose context is the owner's default, everywhere else. ``form_rows`` writes the choice as the solution's ``parameter:form`` row and a lesson row that claims no more than the test
showed, so a later measurement can change it. Standard library only."""
import random
from itertools import product
from typing import Any, Dict, List, Mapping, Sequence, Tuple

STANDARD, COMPACT = "standard", "compact"
LEVEL = 0.05          # a difference is taken as real when chance gives one as large less often than this
EXACT_UP_TO = 14      # with more differing cases than this the test samples sign flips instead of listing them
SAMPLES = 20000
WORTH_SAVING = 0.25   # the share of the standard form's tokens compact must save before the default context is given up for it


def chance_of(differences: Sequence[float]) -> float:
    """How often random signs give a total at least as far from zero as these paired differences (two-sided); 1.0 when no case differs."""
    moved = [d for d in differences if d]
    if not moved:
        return 1.0
    seen = abs(sum(moved)) - 1e-9
    if len(moved) <= EXACT_UP_TO:
        flips = [abs(sum(s * d for s, d in zip(signs, moved))) >= seen for signs in product((1, -1), repeat=len(moved))]
        return sum(flips) / len(flips)
    draw = random.Random(0)
    return sum(abs(sum(draw.choice((1, -1)) * d for d in moved)) >= seen for _ in range(SAMPLES)) / SAMPLES


def compared(standard: Mapping[str, Any], compact: Mapping[str, Any]) -> Tuple[str, float]:
    """``(the better form or "", the chance of the difference)`` from the ``per_case`` scores (``{case: score}``) of both forms on the same cases."""
    a, b = standard["per_case"], compact["per_case"]
    if set(a) != set(b) or not a:
        raise ValueError("both forms are compared on the same cases, case by case")
    differences = [a[c] - b[c] for c in sorted(a)]
    chance = chance_of(differences)
    return ("" if chance >= LEVEL else STANDARD if sum(differences) > 0 else COMPACT), chance


def choose_form(standard: Mapping[str, Any], compact: Mapping[str, Any], tokens_matter: bool) -> str:
    """The better form when the paired scores show one; otherwise compact only where ``tokens_matter`` for the call and it saves ``WORTH_SAVING`` of them."""
    better, _ = compared(standard, compact)
    return better or (COMPACT if tokens_matter and compact["tokens"] <= (1 - WORTH_SAVING) * standard["tokens"] else STANDARD)


def form_rows(solution_id: str, standard: Mapping[str, Any], compact: Mapping[str, Any], tokens_matter: bool, cases: str, recorded: str, stem: str) -> List[Dict[str, Any]]:
    """The knowledge rows that record the chosen form of ``solution_id``: the ``parameter:form`` setting and the lesson on why."""
    better, chance = compared(standard, compact)
    form = choose_form(standard, compact, tokens_matter)
    mean = {name: sum(arm["per_case"].values()) / len(arm["per_case"]) for name, arm in ((STANDARD, standard), (COMPACT, compact))}
    numbers = (f"standard {mean[STANDARD]:.3f} at {standard['tokens']:.0f} tokens, compact {mean[COMPACT]:.3f} at {compact['tokens']:.0f} tokens on {cases}; "
               f"chance of a difference this large {chance:.2f}")
    why = (f"The {better} form scored better than chance explains ({numbers})." if better else
           f"No difference between the forms was found ({numbers}); " + ("few tokens matter for this call, so it takes the compact form." if form == COMPACT
                                                                          else "the standard form is kept because it is the default, not because its context was shown to help."))
    base = {"solution_ids": solution_id, "status": "active", "status_by": "", "recorded": recorded, "expiration": ""}
    return [dict(base, knowledge_id=f"k-{stem}-form", claim=form, kind="evidence", source=f"form_choice.choose_form on {numbers}", context="parameter:form"),
            dict(base, knowledge_id=f"k-{stem}-form-why", claim=why, kind="lesson", source=f"the same measurement ({recorded})", context="parameter:form-why")]
