"""Arms of Ask the question that matters most. ``worth_less_the_interruption``: what an answer would settle, less what asking costs this person; silence when nothing is worth it.
``most_important_always``: the question whose answer would settle most, whatever it costs. ``oldest_first``: the order they came in. Standard library only, no model call.

The numbers are written assumptions, fixed before any arm was scored, not values fitted to a score."""
from datetime import datetime, timedelta, timezone
from typing import Any, Dict, List, Mapping, Optional, Sequence, Tuple

from esoi import implementation

HALF_LIFE_DAYS = 90.0      # an answer nobody looked at again is worth half its certainty after a season
CHANGED_KEEPS = 0.5        # what is left of an answer's certainty once what it was based on has changed
MORE_REACH = 0.5           # each thing waiting on the answer adds half the question's own worth, up to four of them
MOST_REACH = 4
MILESTONE = 1.5            # an answer that moves a milestone is worth half as much again
RANK_STEP = 0.35           # how much less the next thing in the person's own order counts
INTERRUPTION = 0.5         # what a question nobody wanted costs, in the worth of one plain open question
MINUTE = 0.05              # what one minute of answering costs
LIKELY = (2.0, 1.0)        # before anything is known of a kind of question: two answered for one passed over
SKIP_DAYS = 3              # a question passed over rests three days, then six, then twelve
WEEK_OF_SKIPS = 2          # two questions passed over within seven days are enough: nothing is asked unasked for until the first of them is a week old
SKIPS_KEPT = 4             # past this many skips a question is asked again only when what it is about changes


def moment(raw: Any) -> Optional[datetime]:
    if isinstance(raw, datetime):
        found = raw
    else:
        try:
            found = datetime.fromisoformat(str(raw or "").replace("Z", "+00:00"))
        except ValueError:
            return None
    return found if found.tzinfo else found.replace(tzinfo=timezone.utc)


def number(raw: Any, default: float) -> float:
    try:
        return float(raw)
    except (TypeError, ValueError):
        return default


def settled(question: Mapping[str, Any]) -> Tuple[float, List[str]]:
    """How settled the value held now is, 0 to 1, and in words what unsettles it."""
    if question.get("certainty") is None:
        return 0.0, ["unanswered"]
    stated = min(max(number(question["certainty"], 0.0), 0.0), 1.0)
    age = max(number(question.get("age_days"), 0.0), 0.0)
    now, why = stated * 0.5 ** (age / HALF_LIFE_DAYS), []
    if question.get("changed_since"):
        now, why = now * CHANGED_KEEPS, ["changed"]
    if age >= HALF_LIFE_DAYS:
        why.append("old")
    if stated <= 0.5 and not why:
        why.append("unsure")
    return now, why


def gain(question: Mapping[str, Any]) -> Tuple[float, List[str]]:
    """What an answer would settle: the doubt it removes, for everything that waits on it, in what the person ranks high."""
    held, why = settled(question)
    waiting = min(len(question.get("unblocks") or ()), MOST_REACH)
    rank = question.get("rank")
    worth = (1.0 - held) * (1.0 + MORE_REACH * waiting) * (MILESTONE if question.get("moves_milestone") else 1.0) / (1.0 + RANK_STEP * max(number(rank, 0.0), 0.0))
    return worth, why + (["unblocks"] if waiting else []) + (["milestone"] if question.get("moves_milestone") else [])


def likely(history: Mapping[str, Any], kind: str) -> float:
    """How likely this person answers a question of this kind, from what they did with the ones before."""
    seen = (history.get("kinds") or {}).get(kind) or {}
    answered, skipped = LIKELY[0] + number(seen.get("answered"), 0), LIKELY[1] + number(seen.get("skipped"), 0)
    return answered / (answered + skipped)


def resting(question: Mapping[str, Any], seen: Mapping[str, Any], now: datetime) -> Optional[datetime]:
    """When a question passed over may come back, or None when it may be asked now. Each skip doubles its rest; past ``SKIPS_KEPT`` it returns only when what it is about changed."""
    skips, at = int(seen.get("skipped") or 0), moment(seen.get("at"))
    if not skips or at is None or seen.get("outcome") == "answered":
        return None
    back = datetime.max.replace(tzinfo=timezone.utc) if skips > SKIPS_KEPT and not question.get("changed_since") else at + timedelta(days=SKIP_DAYS * 2 ** (min(skips, SKIPS_KEPT) - 1))
    return back if back > now else None


def counted(history: Mapping[str, Any], id: str, kind: str, outcome: str, now: str) -> Dict[str, Any]:
    out = {"questions": {k: dict(v) for k, v in (history.get("questions") or {}).items()}, "kinds": {k: dict(v) for k, v in (history.get("kinds") or {}).items()},
           "last_answer": str(history.get("last_answer") or ""), "skips": [str(s) for s in history.get("skips") or []]}
    if outcome not in ("shown", "answered", "skipped"):
        raise ValueError(f"an outcome is shown, answered or skipped, not {outcome!r}")
    row = out["questions"].setdefault(str(id), {"shown": 0, "skipped": 0, "answered": 0})
    if outcome == "shown" and row.get("outcome") == "shown" and (moment(row.get("at")) or datetime.min.replace(tzinfo=timezone.utc)).date() == (moment(now) or datetime.max.replace(tzinfo=timezone.utc)).date():
        return out      # the same question still on screen the same day is one showing
    row[outcome] = int(row.get(outcome) or 0) + 1
    row.update(at=str(now), outcome=outcome)
    if outcome == "answered":
        row["skipped"] = 0
    if outcome != "shown":
        tally = out["kinds"].setdefault(str(kind), {"answered": 0, "skipped": 0})
        tally[outcome] = int(tally.get(outcome) or 0) + 1
        if outcome == "answered":
            out["last_answer"] = str(now)
        else:
            out["skips"] = (out["skips"] + [str(now)])[-WEEK_OF_SKIPS:]
    return out


def picked(rows: Sequence[Tuple[float, Mapping[str, Any], List[str]]]) -> Dict[str, Any]:
    first = rows[0]
    return {"question": str(first[1]["id"]), "why": first[2], "worth": round(first[0], 4), "others": [str(r[1]["id"]) for r in rows[1:]], "quiet": "", "next_at": ""}


def silent(reason: str, next_at: Optional[datetime] = None, others: Sequence[str] = ()) -> Dict[str, Any]:
    known = next_at is not None and next_at.year < 9999
    return {"question": "", "why": [], "worth": 0.0, "others": list(others), "quiet": reason, "next_at": next_at.isoformat() if known else ""}


class Learning:
    """Every arm keeps what the person did with a question the same way."""

    def learned(self, history: Mapping[str, Any], id: str, kind: str, outcome: str, now: str) -> Mapping[str, Any]:
        return counted(history or {}, id, kind, outcome, now)


@implementation("ask-the-question-that-matters-most", "worth_less_the_interruption")
class WorthLessTheInterruption(Learning):
    """Weighs what an answer would settle by how likely this person answers that kind of question, takes off the minutes and the chance of an unwanted interruption, and asks the best one only when
    something is left. One question a day unasked for, none for the rest of a week in which two were passed over, and a question passed over rests longer each time."""
    REQUIRES = ()     # rules only

    def choose(self, questions: Sequence[Mapping[str, Any]], history: Mapping[str, Any] = {}, now: str = "", invited: bool = False) -> Mapping[str, Any]:
        history, at = history or {}, moment(now) or datetime.now(timezone.utc)
        if not questions:
            return silent("nothing_open")
        seen = history.get("questions") or {}
        rows, back = [], []
        for order, question in enumerate(questions):
            rest = resting(question, seen.get(str(question.get("id"))) or {}, at)
            if rest is not None:
                back.append(rest)
                continue
            worth, why = gain(question)
            chance = likely(history, str(question.get("kind") or ""))
            left = worth - MINUTE * number(question.get("effort"), 1.0) if invited else chance * worth - MINUTE * number(question.get("effort"), 1.0) - INTERRUPTION * (1.0 - chance)
            rows.append((left, order, question, why))
        ranked = [(left, question, why) for left, _, question, why in sorted(rows, key=lambda r: (-r[0], r[1]))]
        if not ranked:
            return silent("resting", min(back))
        if invited:
            return picked(ranked)
        ids = [str(r[1]["id"]) for r in ranked]
        answered, skips = moment(history.get("last_answer")), [m for m in map(moment, history.get("skips") or []) if m is not None]
        if answered is not None and answered.date() == at.date():
            return silent("answered_today", datetime.combine(at.date() + timedelta(days=1), datetime.min.time(), at.tzinfo), ids)
        if skips and skips[-1].date() == at.date():
            return silent("resting", datetime.combine(at.date() + timedelta(days=1), datetime.min.time(), at.tzinfo), ids)
        if len(skips) >= WEEK_OF_SKIPS and at < skips[-WEEK_OF_SKIPS] + timedelta(days=7):
            return silent("resting", skips[-WEEK_OF_SKIPS] + timedelta(days=7), ids)
        worth_it = [r for r in ranked if r[0] > 0]
        if not worth_it:
            return silent("not_worth_it", min(back) if back else None, ids)
        return {**picked(worth_it), "others": [i for i in ids if i != str(worth_it[0][1]["id"])]}


@implementation("ask-the-question-that-matters-most", "most_important_always")
class MostImportantAlways(Learning):
    """Asks the question whose answer would settle most, every time, whatever the person did with it before."""
    REQUIRES = ()     # nothing

    def choose(self, questions: Sequence[Mapping[str, Any]], history: Mapping[str, Any] = {}, now: str = "", invited: bool = False) -> Mapping[str, Any]:
        if not questions:
            return silent("nothing_open")
        rows = sorted(((gain(q), n, q) for n, q in enumerate(questions)), key=lambda r: (-r[0][0], r[1]))
        return picked([(worth, q, why) for (worth, why), _, q in rows])


@implementation("ask-the-question-that-matters-most", "oldest_first")
class OldestFirst(Learning):
    """Asks the questions in the order they came, passing over what was skipped today."""
    REQUIRES = ()     # nothing

    def choose(self, questions: Sequence[Mapping[str, Any]], history: Mapping[str, Any] = {}, now: str = "", invited: bool = False) -> Mapping[str, Any]:
        seen, day = (history or {}).get("questions") or {}, str(now)[:10]
        rows = [q for q in questions if not (str((seen.get(str(q.get("id"))) or {}).get("at") or "")[:10] == day and (seen.get(str(q.get("id"))) or {}).get("outcome") == "skipped")]
        return picked([(gain(q)[0], q, gain(q)[1]) for q in rows]) if rows else silent("resting" if questions else "nothing_open")
