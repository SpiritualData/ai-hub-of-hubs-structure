"""Mistakes seen in production, turned into improvements for every user of a product: a plain ``mistake`` record, one fast-tier call that names the
solution that allowed it, a rewrite that keeps the request's form and drops everything private (checked by code, never by the model), a count of the
most frequent failing solution, and where each recurring group should land. The real words never leave the deployment that holds them: only the
neutral case does, and a case that still carries a private term is dropped, never retried. Standard library plus this solution's own tracing helpers."""
import re
from collections import Counter
from functools import partial
from typing import Any, Callable, Dict, Iterable, List, Mapping, Optional, Sequence

from hubofhubs.consciousness.feedback_learning.propose import KeptNote, ScopedRecordEdit
from hubofhubs.consciousness.feedback_learning.recognised_correction import CONFIDENCE_FLOOR, RULES, confidence_of, parse_json

#: What a mistake can be, by how it was noticed.
MISTAKE_KINDS = ("stated_feedback", "next_message", "corrected", "undone", "cancelled", "declined_then_done", "repeated_request", "regenerated", "self_noticed")
#: Solutions shown to the attribution call: the ones on the trace first, then the product's top-level ones, never a whole collection.
SOLUTIONS_SHOWN = 12
#: The kinds an example (a wording for the practiced operation) can fix: the quick path missed or was undone for the wording the person used.
EXAMPLE_KINDS = ("declined_then_done", "corrected")
EXAMPLE_SOLUTIONS = ("match-requests-to-labeled-examples", "answer-requests-with-practiced-operations")
#: A lesson that recurs this many times in one group becomes a proposed knowledge line.
RECURRENCE = 2
MAX_TEXT = 600
EM_DASH = chr(0x2014)

EMAIL = re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+")
URL = re.compile(r"https?://|www\.", re.I)
LONG_DIGITS = re.compile(r"\d{5,}")
DATE = re.compile(r"\b\d{4}-\d{2}-\d{2}\b|\b\d{1,2}[/.]\d{1,2}[/.]\d{2,4}\b")
HEX_RUN = re.compile(r"\b[0-9a-f]{12,}\b", re.I)
IDENTIFIER = re.compile(r"\b[A-Za-z]+[_-][0-9a-f]{6,}\b|\b(?=[A-Za-z0-9]*\d)(?=[A-Za-z0-9]*[A-Za-z])[A-Za-z0-9]{10,}\b", re.I)

ATTRIBUTE_ASK = """A turn of an AI product that went wrong, and the solutions (each an approach the product uses) that could have allowed it.

Kind of mistake: {kind}
Request: {request}
Reply: {reply}
What the person said about it: {said}
What the turn did: {trace}

{scope}Solutions:
{listed}

{rules} Which ONE listed solution most likely allowed the mistake? Name only an id from the list. Reason from the request, the reply, what the person said and
what the turn did: a listed approach that plausibly explains the mistake is an answer. Use "" only when no listed approach could be responsible (the reply was
fine, or the cause lies outside every listed approach). "sure" is how likely you think your answer is right: 0.6 or more when an approach plausibly explains
it, under 0.4 only when you are guessing. Shape:
{{"solution_id": "<id or empty>", "why": "<one sentence, no names or private details>", "sure": <0 to 1>}}"""

PART_ASK = """A turn of an AI product that went wrong, and the parts of the product that can be at fault (each described by what the person experiences when it is).

Kind of mistake: {kind}
Request: {request}
Reply: {reply}
What the person said about it: {said}
What the turn did: {trace}

Parts:
{listed}

{rules} Which ONE part is most likely at fault? Name only an id from the list. Use "" when the mistake is not one of these (the reply was fine, the person
only changed their mind or voiced a taste, or the cause lies outside every part). "sure" is how likely you think your answer is right: 0.6 or more when a part
plausibly explains it, under 0.4 only when you are guessing. Shape:
{{"part_id": "<id or empty>", "why": "<one sentence, no names or private details>", "sure": <0 to 1>}}"""

CHILD_SCOPE = """The mistake is already placed in {parent}: {approach}
Choose the part that most likely allowed it. Answer "" (stay with {parent}) only when none of the parts below could be responsible.

"""

NEUTRAL_ASK = """A request an AI product handled badly, and the solution that allowed it.

Request: {request}
Solution: {solution}
{rules} Rewrite the request so it keeps its form, length, tone and intent but holds NO names, titles, places, dates, numbers, ids, email addresses or other
private content (use invented, neutral words in their place). Then say in one sentence what a good reply or action would have been, also with no private
content. Shape:
{{"request": "<the rewritten request>", "expected": "<what a good handling does>"}}"""


def clip(value: Any) -> str:
    return " ".join(str(value or "").split())[:MAX_TEXT]


def build_mistake(kind: str, request: str = "", reply: str = "", said: str = "", trace: Sequence[Any] = (), at: str = "") -> Optional[Dict[str, Any]]:
    """One ``mistake``. ``None`` when ``kind`` is unknown, when nothing says what was asked, or when a kind that is only known through the person's words
    (``stated_feedback``, ``next_message``) has none: a turn nobody complained about is not a mistake."""
    if kind not in MISTAKE_KINDS or not clip(request):
        return None
    if kind in ("stated_feedback", "next_message") and not clip(said):
        return None
    steps = [clip(step) for step in (trace or ()) if clip(step)][:12]
    return {"kind": kind, "request": clip(request), "reply": clip(reply), "said": clip(said), "trace": steps, "at": str(at or "")}


stated_feedback, next_message, corrected, undone, cancelled, declined_then_done, repeated_request, regenerated, self_noticed = (partial(build_mistake, kind) for kind in MISTAKE_KINDS)


def listed(solutions: Sequence[Mapping[str, Any]]) -> str:
    return "\n".join(f"- {s['id']}: {s['approach']}" for s in solutions)


def normalised(solutions: Iterable[Mapping[str, Any]]) -> List[Dict[str, Any]]:
    """Every solution that has an id, once, as ``{"id", "approach", "parent", "on_trace"}`` (the approach may come as ``approach``, ``text`` or ``name``;
    ``parent`` is the id of the solution it belongs to, ``""`` at the top)."""
    out: List[Dict[str, Any]] = []
    for solution in solutions or ():
        sid = str(solution.get("id") or solution.get("solution_id") or "").strip() if isinstance(solution, Mapping) else ""
        if sid and all(sid != seen["id"] for seen in out):
            out.append({"id": sid, "approach": clip(solution.get("approach") or solution.get("text") or solution.get("name") or sid),
                        "parent": str(solution.get("parent") or "").strip(), "on_trace": bool(solution.get("on_trace"))})
    return out


def shown(solutions: Iterable[Mapping[str, Any]], cap: int = SOLUTIONS_SHOWN) -> List[Dict[str, Any]]:
    """The first ``cap`` solutions that have an id (see ``normalised``)."""
    return normalised(solutions)[:max(cap, 0)]


def ask_once(mistake: Mapping[str, Any], offered: Sequence[Mapping[str, Any]], ask: Callable[[str], str], scope: str = "") -> Dict[str, Any]:
    """One model call over ``offered`` (at most ``SOLUTIONS_SHOWN``). ``solution_id`` is ``""`` for an unreadable reply, an id that was not offered, a model that
    cannot tell or one that is not sure enough."""
    none = {"solution_id": "", "why": "", "sure": 0.0}
    offered = list(offered)[:SOLUTIONS_SHOWN]
    prompt = ATTRIBUTE_ASK.format(kind=mistake.get("kind", ""), request=mistake.get("request", ""), reply=mistake.get("reply", "") or "(none)",
                                  said=mistake.get("said", "") or "(nothing)", trace="; ".join(mistake.get("trace") or ()) or "(not recorded)",
                                  scope=scope, listed=listed(offered), rules=RULES)
    try:
        data = parse_json(ask(prompt))
    except Exception:  # noqa: BLE001 -- a failed call attributes nothing, never a crash
        return none
    sid, sure = str(data.get("solution_id") or "").strip(), confidence_of({"confidence": data.get("sure")})
    if sid not in {s["id"] for s in offered} or sure < CONFIDENCE_FLOOR:
        return none
    return {"solution_id": sid, "why": clip(data.get("why")).replace(EM_DASH, ","), "sure": min(sure, 1.0)}


def part_list(parts: Iterable[Mapping[str, Any]]) -> List[Dict[str, Any]]:
    """The parts that have an id and a ``fails_when`` sentence, once each, as ``{"id", "fails_when", "solution_ids"}``."""
    out: List[Dict[str, Any]] = []
    for part in parts or ():
        pid = str(part.get("id") or "").strip() if isinstance(part, Mapping) else ""
        sentence = clip(part.get("fails_when")) if pid else ""
        if pid and sentence and all(pid != seen["id"] for seen in out):
            out.append({"id": pid, "fails_when": sentence, "solution_ids": [str(i) for i in (part.get("solution_ids") or ()) if str(i).strip()]})
    return out


def attribute_to_part(mistake: Mapping[str, Any], parts: Sequence[Mapping[str, Any]], ask: Callable[[str], str]) -> Dict[str, Any]:
    """ONE model call choosing one of ``parts`` (at most ``SOLUTIONS_SHOWN`` are shown). Returns ``{"part_id", "solution_ids", "solution_id", "why", "sure"}``;
    ``part_id`` is ``""`` for "cannot tell", an unreadable reply, an id that was not offered or a low ``sure``. ``solution_id`` is the first of ``solution_ids``."""
    none = {"part_id": "", "solution_ids": [], "solution_id": "", "why": "", "sure": 0.0}
    offered = part_list(parts)[:SOLUTIONS_SHOWN]
    if not offered:
        return none
    prompt = PART_ASK.format(kind=mistake.get("kind", ""), request=mistake.get("request", ""), reply=mistake.get("reply", "") or "(none)",
                             said=mistake.get("said", "") or "(nothing)", trace="; ".join(mistake.get("trace") or ()) or "(not recorded)",
                             listed="\n".join(f"- {p['id']}: {p['fails_when']}" for p in offered), rules=RULES)
    try:
        data = parse_json(ask(prompt))
    except Exception:  # noqa: BLE001 -- a failed call attributes nothing, never a crash
        return none
    pid, sure = str(data.get("part_id") or "").strip(), confidence_of({"confidence": data.get("sure")})
    chosen = next((p for p in offered if p["id"] == pid), None)
    if chosen is None or sure < CONFIDENCE_FLOOR:
        return none
    ids = list(chosen["solution_ids"])
    return {"part_id": pid, "solution_ids": ids, "solution_id": ids[0] if ids else pid, "why": clip(data.get("why")).replace(EM_DASH, ","), "sure": min(sure, 1.0)}


def attribute(mistake: Optional[Mapping[str, Any]], solutions: Sequence[Mapping[str, Any]], ask: Callable[[str], str],
              parts: Optional[Sequence[Mapping[str, Any]]] = None) -> Dict[str, Any]:
    """Which part, or solution, most likely allowed the mistake. RECOMMENDED: hand it ``parts`` (``{"id", "fails_when", "solution_ids"}``, about ten, each
    ``fails_when`` one plain sentence a non-engineer would recognise: what the person experiences when the part is at fault). One call picks one part or
    "cannot tell"; the result is ``{"part_id", "solution_ids", "solution_id", "why", "sure"}`` where ``solution_id`` is the first of ``solution_ids`` (so a
    caller that reads only ``solution_id`` keeps working). A model is far better at choosing among experiences than among specification prose.

    With no ``parts`` it chooses among the given ``solutions`` (``{"id", "approach"}``, optionally ``"parent"`` and ``"on_trace"``) as before. Returns
    ``{"solution_id", "why", "sure"}``; ``solution_id`` is ``""`` when the mistake is empty, no solution is given, the model cannot tell, names one that was not
    offered, is not sure enough or its reply is unreadable ("cannot tell" is a real answer).

    Without ``parent`` this is ONE model call over the first ``SOLUTIONS_SHOWN`` solutions. When solutions carry ``parent`` it works down the hierarchy in at most
    two calls, each showing at most ``SOLUTIONS_SHOWN``: the first picks among the top-level solutions and any named on the trace (``on_trace``, or its id
    appearing in the trace); the second picks among the parts of the one chosen, or stays with it, and is skipped when it has fewer than two parts."""
    if parts:
        return attribute_to_part(mistake, parts, ask) if mistake else {"part_id": "", "solution_ids": [], "solution_id": "", "why": "", "sure": 0.0}
    none = {"solution_id": "", "why": "", "sure": 0.0}
    everything = normalised(solutions)
    if not mistake or not everything:
        return none
    if not any(s["parent"] for s in everything):
        return ask_once(mistake, everything, ask)
    ids = {s["id"] for s in everything}
    text = " ".join(str(step) for step in mistake.get("trace") or ()).lower()
    named = [s for s in everything if s["on_trace"] or s["id"].lower() in text]
    top = [s for s in everything if not s["parent"] or s["parent"] not in ids]
    first_offer = named + [s for s in top if s not in named]
    first = ask_once(mistake, first_offer, ask)
    if not first["solution_id"]:
        return none
    parts = [s for s in everything if s["parent"] == first["solution_id"]]
    if len(parts) < 2:
        return first
    chosen = next(s for s in everything if s["id"] == first["solution_id"])
    second = ask_once(mistake, parts, ask, CHILD_SCOPE.format(parent=chosen["id"], approach=chosen["approach"]))
    return second if second["solution_id"] else first


def carries_private(text: Any, private_terms: Iterable[str] = ()) -> bool:
    """True when ``text`` holds a private term (whole word, any case), an email, a link, a date, a run of five or more digits or an id-shaped token. Code,
    never a model: this is the check that decides what may leave the deployment."""
    body = str(text or "")
    if EMAIL.search(body) or URL.search(body) or LONG_DIGITS.search(body) or DATE.search(body) or HEX_RUN.search(body) or IDENTIFIER.search(body):
        return True
    for term in private_terms or ():
        word = " ".join(str(term or "").split())
        if len(word) >= 2 and re.search(r"(?<![\w])" + re.escape(word) + r"(?![\w])", body, re.I):
            return True
    return False


def neutral_case(mistake: Optional[Mapping[str, Any]], solution_id: str, ask: Callable[[str], str], private_terms: Iterable[str] = ()) -> Optional[Dict[str, str]]:
    """A model rewrites the request so it keeps its form and intent with nothing private, and says what a good handling would have been; then
    ``carries_private`` checks BOTH texts (and a rewrite equal to the real request is refused). ``None`` for anything rejected, never a retry that weakens the
    check. Returns ``{"request", "expected", "kind"}``."""
    if not mistake or not solution_id:
        return None
    terms = list(private_terms or ())
    try:
        data = parse_json(ask(NEUTRAL_ASK.format(request=mistake.get("request", ""), solution=solution_id, rules=RULES)))
    except Exception:  # noqa: BLE001 -- an unread reply gives no case
        return None
    request, expected = clip(data.get("request")).replace(EM_DASH, ","), clip(data.get("expected")).replace(EM_DASH, ",")
    if not request or not expected or request.lower() == str(mistake.get("request", "")).lower():
        return None
    if carries_private(request, terms) or carries_private(expected, terms):
        return None
    return {"request": request, "expected": expected, "kind": str(mistake.get("kind", ""))}


def grouped(attributed: Iterable[Mapping[str, Any]]) -> List[Dict[str, Any]]:
    """Groups attributed mistakes (each a ``mistake`` plus ``solution_id``) by solution and kind, the most frequent first (ties by solution, then kind): the
    solution that fails the most is first, which is the aggregate across every user. A mistake with no solution is not grouped. Each group is
    ``{"solution_id", "kind", "count", "first_seen", "last_seen", "mistakes"}``."""
    buckets: Dict[tuple, List[Mapping[str, Any]]] = {}
    for item in attributed or ():
        sid = str(item.get("part_id") or item.get("solution_id") or "")
        if sid and item.get("kind") in MISTAKE_KINDS:
            buckets.setdefault((sid, item["kind"]), []).append(item)
    out = []
    for (sid, kind), items in buckets.items():
        seen = sorted(str(i.get("at") or "") for i in items if i.get("at"))
        owners = next((list(i.get("solution_ids") or ()) for i in items if i.get("solution_ids")), [])
        out.append({"solution_id": owners[0] if owners else sid, "part_id": sid if owners or items[0].get("part_id") else "", "solution_ids": owners or [sid], "kind": kind, "count": len(items), "first_seen": seen[0] if seen else "", "last_seen": seen[-1] if seen else "", "mistakes": list(items)})
    return sorted(out, key=lambda g: (-g["count"], g["solution_id"], g["kind"]))


def outlets(group: Mapping[str, Any]) -> List[Dict[str, Any]]:
    """What a group should become, in order: ``example`` (the solution is Example Matching or Muscle Memory and the kind is ``declined_then_done`` or
    ``corrected``: add the wording as an example), ``metric_case`` (a neutral case for that solution's metric, always), and ``knowledge`` (when the same
    lesson recurs: a proposed knowledge line for the solution, as a ``ScopedRecordEdit`` edit, with the ``KeptNote`` as the baseline it beats). The private,
    immediate fix for the one person is the product's job and comes back only as ``suggestion``."""
    sid, kind = str(group.get("part_id") or group.get("solution_id") or ""), str(group.get("kind") or "")
    if not sid or kind not in MISTAKE_KINDS:
        return []
    owners = [str(i) for i in (group.get("solution_ids") or ()) if str(i)] or [str(group.get("solution_id") or sid)]
    found: List[Dict[str, Any]] = []
    if any(o in EXAMPLE_SOLUTIONS for o in owners) and kind in EXAMPLE_KINDS:
        found.append({"outlet": "example", "solution_id": sid, "solution_ids": owners, "suggestion": "add the person's wording as a private example for the operation that did the work"})
    found.append({"outlet": "metric_case", "solution_id": sid, "solution_ids": owners})
    lessons = Counter(str(l) for l in (group.get("lessons") or ()) if str(l).strip())
    if lessons and lessons.most_common(1)[0][1] >= RECURRENCE:
        line = lessons.most_common(1)[0][0]
        proposed = ScopedRecordEdit().learn("", {"text": line, "about": sid, "field": "knowledge", "to": line})
        found.append({"outlet": "knowledge", "solution_id": sid, "line": line, "edit": proposed.get("edit"), "baseline": KeptNote().learn("", {"text": line}).get("note")})
    return found
