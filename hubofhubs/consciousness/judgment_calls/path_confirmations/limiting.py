"""Arms of Limit confirmations along a path. ``batched_and_learned``: one batch, at most a few questions, fewer as the person keeps the AI's answers. ``one_by_one``: each uncertain answer is its own
interruption. ``never_ask``: nothing is asked. Standard library only, no model call.

What is learned is per person and topic, and never removes the question before a step that cannot be undone: the judgement holds such a step whatever the chance of being wrong."""
from typing import Any, Dict, List, Mapping, Optional, Sequence

from esoi import implementation

from hubofhubs.consciousness.judgment_calls.confirm_answer.interface import AFTER, BEFORE, AnswerConfirming
from hubofhubs.consciousness.judgment_calls.confirm_answer.judging import NEVER, CertaintyLine, ExpectedLoss, harm_of

BATCH = 3                  # questions in one batch
INTERRUPTIONS = 2          # batches in one path; past them only a step in ALWAYS_WAITS still asks
ALWAYS_WAITS = (NEVER, "lasting")      # what no limit on questions lets through: a step that cannot be undone, or only with real work
STATED_COUNTS_FOR = 2.0    # how many of the person's own answers the AI's certainty is worth


def with_history(chance_wrong: float, seen: Mapping[str, Any]) -> float:
    """The chance of being wrong once this person's own answers on the topic are counted in."""
    kept, changed = max(int(seen.get("kept") or 0), 0), max(int(seen.get("changed") or 0), 0)
    return (changed + STATED_COUNTS_FOR * chance_wrong) / (kept + changed + STATED_COUNTS_FOR)


def counted(history: Mapping[str, Mapping[str, int]], topic: str, kept: bool) -> Dict[str, Dict[str, int]]:
    out = {name: dict(row) for name, row in (history or {}).items()}
    row = out.setdefault(str(topic), {"kept": 0, "changed": 0})
    name = "kept" if kept else "changed"
    row[name] = int(row.get(name) or 0) + 1
    return out


def entry(rows: Sequence[Mapping[str, Any]]) -> Dict[str, Any]:
    """One question for the answers that share it."""
    first = rows[0]
    return {"ids": [r["id"] for r in rows], "topic": first["topic"], "question": first["question"], "value": first["value"], "why": first["judged"]["reason"]}


def grouped(rows: Sequence[Mapping[str, Any]]) -> List[Dict[str, Any]]:
    """The same question with the same proposed answer is asked once."""
    groups: Dict[Any, List[Mapping[str, Any]]] = {}
    for row in rows:
        groups.setdefault((row["topic"], row["question"], repr(row["value"])), []).append(row)
    return [entry(g) for g in groups.values()]


def read(item: Mapping[str, Any]) -> Dict[str, Any]:
    answer = dict(item.get("answer") or {})
    return {"id": str(item.get("id") or ""), "topic": str(item.get("topic") or item.get("id") or ""), "question": str(item.get("question") or ""), "answer": answer, "value": answer.get("value"),
            "dependents": list(item.get("dependents") or [])}


class Learning:
    """Every arm keeps the person's answers the same way."""

    def learned(self, history: Mapping[str, Mapping[str, int]], topic: str, kept: bool) -> Mapping[str, Mapping[str, int]]:
        return counted(history, topic, kept)


@implementation("limit-confirmations-along-a-path", "batched_and_learned")
class BatchedAndLearned(Learning):
    """Judges every answer with this person's own record on its topic, asks the costliest few in one batch, moves what does not fit to the end when it is easily put right, and stops
    interrupting after ``most`` batches except before a step in ``ALWAYS_WAITS``, which waits for the next batch instead of going on."""
    REQUIRES = ()     # rules only

    def __init__(self, judge: Optional[AnswerConfirming] = None, batch: int = BATCH, most: int = INTERRUPTIONS):
        self.judge, self.batch, self.most = judge or ExpectedLoss(), batch, most

    def judged(self, row: Dict[str, Any], history: Mapping[str, Mapping[str, int]]) -> Dict[str, Any]:
        first = self.judge.judge(row["answer"], row["dependents"])
        seen = (history or {}).get(row["topic"])
        if seen and row["answer"].get("source") != "stated":
            first = self.judge.judge(dict(row["answer"], chance_wrong=with_history(float(first["chance_wrong"]), seen)), row["dependents"])
        grave = [str(d.get("id") or "") for d in row["dependents"] if harm_of(d) in ALWAYS_WAITS]
        return dict(row, judged=first, must=[i for i in first["holds"] if i in grave])

    def choose(self, pending: Sequence[Mapping[str, Any]], history: Mapping[str, Mapping[str, int]] = {}, interruptions: int = 0) -> Mapping[str, Any]:
        rows = [self.judged(read(item), history) for item in pending]
        before = sorted((r for r in rows if r["judged"]["decision"] == BEFORE), key=lambda r: (not r["must"], -r["judged"]["loss"]))
        spent = interruptions >= self.most
        questions = grouped([r for r in before if r["must"] or not spent])
        asked = questions[:self.batch]
        ids = {i for q in asked for i in q["ids"]}
        left = [r for r in before if r["id"] not in ids]
        later = [r for r in rows if r["judged"]["decision"] == AFTER] + [r for r in left if not r["must"]]
        waiting = [r for r in left if r["must"]]
        holds = {r["id"]: list(r["judged"]["holds"]) for r in before if r["id"] in ids}
        holds.update({r["id"]: list(r["must"]) for r in waiting})      # only the steps that always wait still do
        kept_out = {r["id"] for r in later + waiting} | ids
        return {"ask": asked, "later": grouped(sorted(later, key=lambda r: -r["judged"]["loss"])), "proceed": [r["id"] for r in rows if r["id"] not in kept_out], "holds": holds,
                "waiting": [r["id"] for r in waiting]}


@implementation("limit-confirmations-along-a-path", "one_by_one")
class OneByOne(Learning):
    """Asks each answer under the certainty line by itself, as it comes, whatever is at stake and whatever the person said before."""
    REQUIRES = ()     # nothing

    def choose(self, pending: Sequence[Mapping[str, Any]], history: Mapping[str, Mapping[str, int]] = {}, interruptions: int = 0) -> Mapping[str, Any]:
        rows = [dict(r, judged=CertaintyLine().judge(r["answer"], r["dependents"])) for r in map(read, pending)]
        before = [r for r in rows if r["judged"]["decision"] == BEFORE]
        return {"ask": [entry([r]) for r in before[:1]], "later": [], "proceed": [r["id"] for r in rows if r["judged"]["decision"] != BEFORE],
                "holds": {r["id"]: list(r["judged"]["holds"]) for r in before}, "waiting": [r["id"] for r in before[1:]]}


@implementation("limit-confirmations-along-a-path", "never_ask")
class NeverAsk(Learning):
    """Uses every answer and asks nothing."""
    REQUIRES = ()     # nothing

    def choose(self, pending: Sequence[Mapping[str, Any]], history: Mapping[str, Mapping[str, int]] = {}, interruptions: int = 0) -> Mapping[str, Any]:
        return {"ask": [], "later": [], "proceed": [str(p.get("id") or "") for p in pending], "holds": {}, "waiting": []}
