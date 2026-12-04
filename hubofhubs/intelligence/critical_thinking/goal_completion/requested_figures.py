"""requested_figures: the check that a reply gives the figures it was asked for, and that its numbers agree with each other and with what was read.

Role: Goal Completion's verifier judges a reply as a whole, and a reply that says "I do not have the figure" for every figure asked, while the turn's
reads hold numbers that would give one, reads as honest and passes. This module makes that a fact the loop can act on. One structured judgment (a
model call the consumer makes with ``figures_prompt``) lists each requirement and says how the reply meets it; everything after is plain code:

  * ``parse_figures_judgment`` reads the model's JSON (never its prose);
  * ``figures_verdict`` turns it into met or unmet with the items to fix: a figure the reply does not state, an unknown whose reads DO hold usable numbers, a
    number that contradicts one in the reads without saying why, and a total that is not the sum of its rows (the sum is worked out here, not by the
    model, and ``next_action`` carries the right total).

No word lists: every decision reads a field of the judgment. Standard library only."""
from __future__ import annotations

import json
import re
from typing import Any, Dict, List, Mapping, Optional, Sequence

STATUSES = ("number_with_basis", "unknown_with_reason", "missing")
TOLERANCE = 0.01          # a stated total within this share of the sum of its rows is the sum

SHAPE = ('{"items":[{"requirement":"<a figure or part the request asks for>","status":"number_with_basis|unknown_with_reason|missing",'
         '"reads_hold_usable_numbers":true|false}],'
         '"rows":[{"label":"<a part>","low":<number>,"high":<number>}],"total":{"low":<number>,"high":<number>}|null,'
         '"contradicts_reads":["<a number in the reply that disagrees with a number the reads hold, with no reason given>"]}')


def figures_prompt(goal: str, requirements: Sequence[str], reply: str, reads_digest: str) -> str:
    """The one judgment: how the reply meets each requirement, read against what the turn read. ``requirements`` may be empty: the judge then lists the
    figures and parts the request itself asks for (one item per part the person's own data lists, plus each total or recommendation asked)."""
    listed = "\n".join(f"- {r}" for r in requirements) if requirements else "(none written: list the figures and parts the request asks for; each figure is a number or a numeric low and high, never a vague size such as \"1000s\"; when a figure is an assumption, one more item: a short plan that would measure it)"
    return ("Judge a reply against the request and against what was read. Answer with JSON only, in exactly this shape:\n" + SHAPE + "\n\n"
            "status: number_with_basis = the reply states a number for it and says where it comes from (a read, a source, or a labelled assumption); "
            "unknown_with_reason = the reply says it does not know and why; missing = the reply does not address it. reads_hold_usable_numbers = true when the "
            "reads below hold numbers from which a figure for it could be given or estimated, even roughly.\n"
            "rows and total: the per-part figures of the reply's main estimate and its stated total (null when it states none). "
            "contradicts_reads: numbers the reply states or recommends that disagree with a number in the reads (for example a minimum or cap the person's own "
            "data sets) without saying it is changing it and why; leave empty otherwise.\n\n"
            f"REQUEST AS UNDERSTOOD:\n{goal[:800]}\n\nREQUIREMENTS:\n{listed}\n\nREAD (excerpt):\n{reads_digest[:9000]}\n\nREPLY:\n{reply[:5000]}")


def parse_figures_judgment(text: Any) -> Optional[Dict[str, Any]]:
    """The judgment's JSON object, or None when the answer holds none. Never raises."""
    try:
        raw = str(text or "")
        start, end = raw.find("{"), raw.rfind("}")
        obj = json.loads(raw[start:end + 1]) if 0 <= start < end else None
        return obj if isinstance(obj, dict) else None
    except (ValueError, TypeError):
        return None


def number(value: Any) -> Optional[float]:
    if isinstance(value, bool):
        return None
    if isinstance(value, (int, float)):
        return float(value)
    if isinstance(value, str) and re.fullmatch(r"\s*-?\d[\d,]*(\.\d+)?\s*", value):
        return float(value.replace(",", ""))
    return None


def sum_figure_rows(rows: Sequence[Mapping[str, Any]]) -> Optional[Dict[str, float]]:
    """The low and high sums of the rows that carry numbers, or None when fewer than two rows do (one row has no total to check)."""
    lows, highs = [], []
    for row in rows or []:
        low, high = number(row.get("low")), number(row.get("high"))
        if low is None and high is None:
            continue
        lows.append(low if low is not None else high)
        highs.append(high if high is not None else low)
    return {"low": sum(lows), "high": sum(highs)} if len(lows) >= 2 else None


def agrees(stated: Optional[float], computed: float) -> bool:
    return stated is not None and abs(stated - computed) <= max(1.0, TOLERANCE * abs(computed))


def figures_verdict(judgment: Optional[Mapping[str, Any]]) -> Dict[str, Any]:
    """``{"met": bool, "issues": [str], "next_action": str, "sum": {...} | None}``. A missing judgment is met (a check that could not run never blocks)."""
    if not judgment:
        return {"met": True, "issues": [], "next_action": "", "sum": None}
    issues: List[str] = []
    for item in judgment.get("items") or []:
        if not isinstance(item, Mapping):
            continue
        name = str(item.get("requirement") or "a requested figure")[:160]
        status = str(item.get("status") or "")
        if status == "missing":
            issues.append(f"not addressed: {name}")
        elif status == "unknown_with_reason" and item.get("reads_hold_usable_numbers") is True:
            issues.append(f"called unknown although the reads hold numbers for it: {name}")
    for line in judgment.get("contradicts_reads") or []:
        issues.append(f"disagrees with the reads without saying so: {str(line)[:200]}")
    total = judgment.get("total") if isinstance(judgment.get("total"), Mapping) else None
    computed = sum_figure_rows(judgment.get("rows") or [])
    fixed = None
    if total and computed and not (agrees(number(total.get("low")), computed["low"]) and agrees(number(total.get("high")), computed["high"])):
        fixed = computed
        issues.append(f"the total is not the sum of its rows: it must be {computed['low']:g} to {computed['high']:g}")
    action = ""
    if issues:
        action = ("Fix these in the reply: " + "; ".join(issues) + ". Give every requested figure as a number with its basis (a read, a source, or an "
                  "assumption labelled as an assumption), built from the numbers already read; keep any number the person's own data sets, or say why you change it. Keep the reply plain and short: one line per part, one total.")
    return {"met": not issues, "issues": issues, "next_action": action, "sum": fixed}
