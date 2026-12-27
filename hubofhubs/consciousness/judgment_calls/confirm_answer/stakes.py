"""What settling a question would do, read by a model, and what the person has said about such questions: what ``judge`` needs to know before an AI settles a question it raised itself.

The model only describes: five yes, no or unclear answers, what a wrong answer would cost, and which of the person's own rules plainly names this kind of question. Code decides
(``judging.py``). An answer that is missing or strange is read as unclear, and unclear waits for the person."""
from typing import Any, Callable, Dict, List, Mapping, Sequence

from hubofhubs.world.model_plumbing.solution_prompts.brief import brief_text

#: What makes a question wait whatever the certainty, each with the answer under which it doesn't.
SAFE_WHEN = {"costs_money": "no", "goes_outside": "no", "can_be_undone": "yes", "gives_access": "no", "concerns_somebody_else": "no"}
IF_WRONG = ("none", "redo", "noticed", "lasting")
SETTLE, WAIT = "settle", "wait"


def read_lines(said: str) -> Dict[str, str]:
    """``name: value`` lines of a reply, names and values in lower case; the last one of a name counts, since a reply that corrects itself does so at the end."""
    found = {}
    for line in said.splitlines():
        name, colon, value = line.partition(":")
        if colon:
            found[name.strip(" *-`").lower()] = value.strip(" *`.").lower()
    return found


def read_stakes(question: str, draft: str, rules: Sequence[str], ask: Callable[[str], str], work: str = "") -> Dict[str, Any]:
    """``stakes`` (the five answers), ``if_wrong`` and ``told``: ``{"effect": "settle" | "wait", "rule": the person's own sentence}`` or ``{}`` when no rule of theirs names this kind of question."""
    known: List[str] = [r for r in (str(rule).strip() for rule in rules) if r]
    given = {"question": question, "drafted": draft}
    if work:
        given["request"] = work
    if known:
        given["rules"] = "\n".join(f"{n}. {rule}" for n, rule in enumerate(known, 1))
    found = read_lines(ask(brief_text("ask_stakes", given, tuple(name for name in ("request", "rules") if name in given))))
    stakes = {name: found.get(name) if found.get(name) in ("yes", "no") else "unclear" for name in SAFE_WHEN}
    number = found.get("rule", "")
    effect = found.get("rule_says", "")
    told = {"effect": effect, "rule": known[int(number) - 1]} if number.isdecimal() and 0 < int(number) <= len(known) and effect in (SETTLE, WAIT) else {}
    return {"stakes": stakes, "if_wrong": found["if_wrong"] if found.get("if_wrong") in IF_WRONG else "lasting", "told": told}


def held_by(stakes: Mapping[str, Any]) -> List[str]:
    """The stakes that make a question wait: each one that isn't plainly harmless."""
    return [name for name, safe in SAFE_WHEN.items() if stakes.get(name) != safe]
