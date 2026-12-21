"""Levelled Rating: the Response Quality arm that asks a model for a rating on a stated scale.

Given the work, a list of questions (each with its own area and weight) and a scale (named levels, each with what it means, and the value a
response must reach to pass), one model call asks for a level and a one-sentence reason for every question, told whose perspective to take
(a Representative's name, background and earlier feedback) and whether the rating is blind. Code reads the reply only as structured JSON: a
level that is not one the scale defines, a missing area, a reason with no quote where the brief for this call requires one, or a reply that is
not readable JSON at all fails closed, never guessed. Standard library plus the hub and ``esoi``."""
from __future__ import annotations

import json
import re
from typing import Any, Callable, Dict, List, Mapping, Optional, Sequence

from esoi import Lazy, implementation

from hubofhubs.world.model_plumbing.interface import ModelPlumbing

FENCE = re.compile(r"^```(?:json)?\s*|\s*```$")
RULES = "Write plainly. Use no em dashes. Reply with JSON only, no markdown."
WHITESPACE = re.compile(r"\s+")
#: How many times the model is asked before the rating is given up as unreadable.
ATTEMPTS = 2

PROMPT = """You rate a piece of work against a stated scale, one question at a time.
{blind_line}
{perspective_block}
Work:
{work}

Context (the connected material you may read):
{context}

Scale: every level below is a value you may use, its name, and what it means.
{levels}

Questions: answer every one listed here, using the area exactly as given.
{questions}

{rules} For each question give the level value from the scale above, or the text n/a when the question does not apply to this work, and one
reason sentence. When the level you give is below the top of the scale, the reason must quote the exact words from the work that justify it;
never give a level with no reason. The area is only the short label in quotes after "area:", never the question. Shape:
{{"ratings": [{{"area": "<the short area label>", "level": <a value from the scale, or "n/a">, "reason": "<one sentence>"}}]}}"""


def parse_json(text: Any) -> Dict[str, Any]:
    """The JSON object in a model's reply, or an empty mapping when there is none."""
    raw = FENCE.sub("", str(text or "").strip())
    start, end = raw.find("{"), raw.rfind("}")
    if start < 0 or end <= start:
        return {}
    try:
        data = json.loads(raw[start:end + 1])
    except ValueError:
        return {}
    return data if isinstance(data, dict) else {}


def squash(text: Any) -> str:
    return WHITESPACE.sub(" ", str(text or "")).strip().lower()


QUOTE_SPAN = re.compile(r'"([^"]{2,200})"|“([^”]{2,200})”')


def quoted(reason: str, work: str) -> bool:
    """Whether the reason carries words of the work's own (case and spacing aside): a span inside quote marks that the work holds, or,
    failing that, a run of three or more of the work's consecutive words paraphrased straight into the reason."""
    hay = squash(work)
    for match in QUOTE_SPAN.finditer(str(reason or "")):
        span = squash(match.group(1) or match.group(2) or "")
        if len(span) >= 2 and span in hay:
            return True
    words = [w for w in hay.split(" ") if w]
    low = squash(reason)
    for size in range(min(6, len(words)), 2, -1):
        for start in range(0, len(words) - size + 1):
            if " ".join(words[start:start + size]) in low:
                return True
    return False


def levels_of(scale: Mapping) -> List[Dict[str, Any]]:
    return [lv for lv in (scale.get("levels") or ()) if isinstance(lv, Mapping) and "value" in lv]


def area_meaning(scale: Mapping, area: str, value: float, default: str) -> str:
    areas = scale.get("areas") if isinstance(scale.get("areas"), Mapping) else {}
    own = areas.get(area) if isinstance(areas.get(area), Mapping) else {}
    return str(own.get(value, own.get(str(value), default)))


def levels_block(scale: Mapping) -> str:
    rows = sorted(levels_of(scale), key=lambda lv: -float(lv["value"]))
    return "\n".join(f"{lv['value']} ({lv.get('name', '')}): {lv.get('meaning', '')}" for lv in rows)


def questions_block(questions: Sequence[Mapping], scale: Mapping) -> str:
    rows = sorted(levels_of(scale), key=lambda lv: -float(lv["value"]))
    lines = []
    for n, q in enumerate(questions, 1):
        area, question, weight = str(q.get("area") or ""), str(q.get("question") or ""), q.get("weight")
        lines.append(f'{n}. area: "{area}"')
        lines.append(f"   question: {question}")
        lines.append(f"   weight: {weight}")
        own = [f"   {lv['value']} for this area: {area_meaning(scale, area, lv['value'], lv.get('meaning', ''))}" for lv in rows
               if area_meaning(scale, area, lv["value"], lv.get("meaning", "")) != lv.get("meaning", "")]
        lines.extend(own)
    return "\n".join(lines)


def perspective_block(perspective: Optional[Mapping]) -> str:
    if not isinstance(perspective, Mapping) or not perspective:
        return ""
    name, background = str(perspective.get("name") or "").strip(), str(perspective.get("background") or "").strip()
    feedback = [str(f).strip() for f in (perspective.get("feedback") or ()) if str(f or "").strip()]
    lines = [f"Rate this as {name} would." if name else ""]
    if background:
        lines.append(f"Their background: {background}")
    if feedback:
        lines.append("Their earlier feedback:\n" + "\n".join(f"- {f}" for f in feedback))
    return "\n".join(line for line in lines if line)


def blind_line(blind: bool) -> str:
    return ("This is a blind rating: judge only the work and context given here, never any outside knowledge of who made it or how."
            if blind else "This rating is not blind: you may use what you already know of this work.")


def build_prompt(work: str, questions: Sequence[Mapping], scale: Mapping, context: str, perspective: Optional[Mapping], blind: bool) -> str:
    return PROMPT.format(blind_line=blind_line(blind), perspective_block=perspective_block(perspective), work=str(work or ""),
                         context=str(context or ""), levels=levels_block(scale), questions=questions_block(questions, scale), rules=RULES)


def unreadable(reason: str) -> Dict[str, Any]:
    return {"ratings": [], "passes": False, "unreadable": reason}


def read_ratings(data: Mapping, questions: Sequence[Mapping], scale: Mapping, work: str) -> Dict[str, Any]:
    """The checked ratings from a parsed reply, or an ``unreadable`` result: a level the scale does not define, an area the reply skips, a
    missing reason, or a level below the top with no quote from the work in its reason."""
    rows = data.get("ratings")
    if not isinstance(rows, list):
        return unreadable("the reply held no ratings list")
    by_area = {squash(r["area"]): r for r in rows if isinstance(r, Mapping) and r.get("area")}   # the label as the model echoed it, case and spacing aside
    by_value = {float(lv["value"]): lv for lv in levels_of(scale)}
    top = max(by_value) if by_value else None
    ratings: List[Dict[str, Any]] = []
    for q in questions:
        area = str(q.get("area") or "")
        row = by_area.get(squash(area))
        if row is None:
            return unreadable(f"the reply named no rating for the area {area!r}")
        reason = str(row.get("reason") or "").strip()
        if not reason:
            return unreadable(f"{area}: no reason was given")
        raw_level = row.get("level")
        if isinstance(raw_level, str) and raw_level.strip().lower() == "n/a":
            ratings.append({"area": area, "level": "n/a", "name": "n/a", "reason": reason})
            continue
        try:
            value = float(raw_level)
        except (TypeError, ValueError):
            return unreadable(f"{area}: {raw_level!r} is not a level the scale defines")
        level_def = next((lv for v, lv in by_value.items() if abs(v - value) < 1e-9), None)
        if level_def is None:
            return unreadable(f"{area}: {raw_level!r} is not a level the scale defines")
        if top is not None and value < top and not quoted(reason, work):
            return unreadable(f"{area}: the reason gives no quote from the work for a level below the top")
        ratings.append({"area": area, "level": value, "name": str(level_def.get("name", "")), "reason": reason})
    return {"ratings": ratings}


def scored(ratings: Sequence[Mapping], questions: Sequence[Mapping], scale: Mapping) -> Dict[str, Any]:
    weights = [float(q.get("weight") or 0) for q in questions]
    any_na = any(r["level"] == "n/a" for r in ratings)
    total = sum(weights)
    score = None if any_na or total <= 0 else sum(r["level"] * w for r, w in zip(ratings, weights)) / total
    pass_level = scale.get("pass")
    passes = pass_level is not None and not any_na and all(r["level"] >= pass_level for r in ratings)
    return {"score": score, "passes": bool(passes)}


@implementation("judge-response-quality", "levelled_rating")
class LevelledRating:
    """A model rates the work against named questions on a stated scale, one level and one quoted reason per area. See the module text."""
    REQUIRES = ()     # the model comes through Model Plumbing
    PAID = True

    def __init__(self, plumbing: Lazy[ModelPlumbing], tier: str = "balanced"):
        self.plumbing, self.tier = plumbing, tier

    def rate(self, work: str, questions: Sequence[Mapping], scale: Mapping, context: str = "", perspective: Optional[Mapping] = None,
             blind: bool = True, ask: Optional[Callable[[str], str]] = None) -> Mapping[str, Any]:
        named = [q for q in questions if isinstance(q, Mapping) and q.get("area")]
        if not named:
            return unreadable("no questions were given")
        caller = ask if ask is not None else (lambda prompt: self.plumbing.ask(prompt, self.tier))
        prompt = build_prompt(work, named, scale, context, perspective, blind)
        read: Dict[str, Any] = {}
        raw = ""
        for attempt in range(ATTEMPTS):   # a reply that cannot be used is asked for once more, told what was wrong; never guessed
            try:
                raw = caller(prompt if not attempt else f"{prompt}\n\nYour last reply could not be used: {read.get('unreadable')}. Reply again in the shape asked.")
            except Exception as error:  # noqa: BLE001 -- a failed call is no rating, never a guess
                return unreadable(f"the call failed: {type(error).__name__}")
            data = parse_json(raw)
            read = read_ratings(data, named, scale, work) if data else unreadable("the reply held no readable JSON")
            if "unreadable" not in read:
                break
        if "unreadable" in read:
            return dict(read, raw=str(raw or ""))   # what was said is kept, so a reply that could not be used can be read by a person
        name = str(perspective.get("name") or "") if isinstance(perspective, Mapping) else ""
        return dict(read, **scored(read["ratings"], named, scale), judge="ai", blind=bool(blind), perspective=name, raw=str(raw or ""))

    # ResponseJudging also declares judge/critique/repair; this arm rates on a stated scale and takes no part in the findings-against-a-
    # profile judgement the other arms give, so each is a no-op rather than a guess.
    def judge(self, response: str, evidence: str = "", profile: Optional[Any] = None) -> Sequence[str]:
        return []

    def critique(self, answer: str, evidence: str = "") -> Sequence[str]:
        return []

    def repair(self, response: str, evidence: str = "") -> str:
        return response
