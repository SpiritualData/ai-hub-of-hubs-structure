"""Muscle Memory arm: the operations a consumer declares, found for a request by the nearest labeled example in meaning, through a vector search the
consumer supplies, and confirmed by a model. Closeness in meaning finds candidates and cannot say whether a request is supported at all (an unrelated
request is about as close to some example as a loose paraphrase is), so nearness only proposes and a model decides: ``confirm`` is handed the request and
the candidates with what each is for, and names the one the request asks for, or none. With no ``confirm`` the candidates are returned as they rank, for a
caller whose own planner decides. This repo imports no vector library; the search is the consumer's own store.
"""
import json
from typing import Any, Callable, Dict, List, Mapping, Optional, Sequence

from esoi import implementation

from hubofhubs.body.example_matching.voted_examples import VotedExamples
from hubofhubs.body.muscle_memory.declared_operations import CARRIED

#: A hit whose closeness (0..1, higher is closer) is below this is unrelated and is never offered.
FLOOR = 0.3


#: How many of an operation's declared example requests the model is shown.
EXAMPLES_SHOWN = 4
#: Below this stated confidence a confirmation counts as none.
CONFIDENCE = 0.8
CONFIRM_PROMPT = """A person made a request. Below are operations a system supports, each with what it is for. Decide whether the request asks for
exactly one of them. Most requests ask for none: a general question, a chat, or anything the operations are not for is none.

Request: {request}

Operations:
{operations}

Reply with JSON only, no markdown, and use no em dashes: {{"operation": "<the name of the one operation the request asks for, or an empty string>", "confidence": <0 to 1>}}"""


def candidate_line(candidate: Mapping[str, Any]) -> str:
    """One candidate as the model reads it: its name, what it is for, and a few of the requests its declaration says it serves."""
    examples = "; ".join(f'"{example}"' for example in list(candidate.get("examples") or ())[:EXAMPLES_SHOWN])
    return f"- {candidate.get('name', '')}: {candidate.get('when', '')}" + (f" (requests it serves, for example: {examples})" if examples else "")


def confirm_by_model(ask: Callable[[str], str], confidence: float = CONFIDENCE) -> Callable[[str, Sequence[Mapping[str, Any]]], str]:
    """A ``confirm`` for ``LabeledExamples``: one model call (``ask``, a fast tier is enough) names the candidate the request asks for, or ``""``. A reply
    that cannot be read, a name that is not a candidate, or a confidence below ``confidence`` is none: it fails closed."""
    def confirm(request: str, candidates: Sequence[Mapping[str, Any]]) -> str:
        lines = "\n".join(candidate_line(candidate) for candidate in candidates)
        try:
            raw = str(ask(CONFIRM_PROMPT.format(request=request, operations=lines)) or "")
            data = json.loads(raw[raw.find("{"):raw.rfind("}") + 1])
            name, sure = str(data.get("operation") or ""), float(data.get("confidence") or 0)
        except Exception:  # noqa: BLE001 -- a supporting step never fails a turn, and an unread reply confirms nothing
            return ""
        return name if sure >= confidence and any(name == candidate.get("name") for candidate in candidates) else ""
    return confirm


def examples_of(operations: Sequence[Mapping[str, Any]]) -> List[Dict[str, str]]:
    """The labeled examples a consumer upserts into its own vector store: one per declared ``examples`` entry and one for ``when``, so the declaration stays
    the single source of the labels. Each entry is ``{"operation", "example"}``."""
    out: List[Dict[str, str]] = []
    for operation in operations:
        name = str(operation.get("name", ""))
        when = str(operation.get("when", ""))
        if when:
            out.append({"operation": name, "example": when})
        for example in operation.get("examples", ()):
            out.append({"operation": name, "example": str(example)})
    return out


def examples_as_labels(examples: Sequence[Mapping[str, str]]) -> List[Dict[str, str]]:
    """``examples_of`` rows (``operation``, ``example``) as the ``label``/``example`` rows Example Matching ranks."""
    return [{"label": str(item.get("operation", "")), "example": str(item.get("example", ""))} for item in examples]


def labelled_search(search: Callable[[str, int], Sequence[Mapping[str, Any]]]) -> Callable[[str, int], List[Dict[str, Any]]]:
    """The consumer's ``search`` (hits as ``operation``, ``example``, ``score``) as the ``label`` hits Example Matching reads."""
    def labelled(request: str, k: int) -> List[Dict[str, Any]]:
        return [{"label": str(hit.get("operation", "")), "example": str(hit.get("example", "")), "score": float(hit.get("score", 0.0))}
                for hit in search(request, k) or ()]
    return labelled


@implementation("answer-requests-with-practiced-operations", "labeled_examples")
class LabeledExamples:
    """``search(request, k)`` is supplied by the consumer (its own vector store) and returns hits as ``{"operation", "example", "score"}`` (``score`` in
    0..1, higher is closer). ``recall`` ranks through an Example Matching arm, ``ranking`` (default ``VotedExamples``, the selected arm: an operation ranks by the mean of its best
    three examples, so one lucky near-copy cannot lift an operation its other examples do not support; a consumer whose own measure favours another arm,
    such as ``NearestExample``, passes that class), which asks ``search`` for four times the limit in hits,
    drops operations not in the ``operations`` this arm was constructed with and operations ranking below ``floor``, and returns the same result shape as ``DeclaredOperations`` (``name``,
    ``when``, ``examples``, ``call``, ``parameters``, ``response``, ``read_only``, ``score``, ``why``), with ``why`` naming the matched example. No
    ``search`` given, or one that raises, recalls nothing: a supporting step never fails a turn. ``confirm(request, candidates)`` (see
    ``confirm_by_model``) names the one candidate the request asks for, or ``""``: with it, ``recall`` returns that one operation or nothing."""
    REQUIRES = ()     # the seats it is handed

    def __init__(self, operations: Sequence[Mapping[str, Any]] = (), search: Optional[Callable[[str, int], Sequence[Mapping[str, Any]]]] = None,
                 floor: float = FLOOR, confirm: Optional[Callable[[str, Sequence[Mapping[str, Any]]], str]] = None,
                 ranking: Callable[..., Any] = VotedExamples):
        self.declared = [dict(operation) for operation in operations]
        self.search = search
        self.floor = floor
        self.confirm = confirm
        self.ranking = ranking

    def operations(self) -> Sequence[Mapping[str, Any]]:
        return [{key: operation.get(key, "" if key != "parameters" else {}) for key in CARRIED} for operation in self.declared]

    def recall(self, request: str, limit: int = 3, leave_out: Sequence[str] = ()) -> Sequence[Mapping[str, Any]]:
        """The operations recalled for ``request``. ``leave_out`` (texts) leaves every labeled example equal to one of them out of the search, so an
        evaluation can score a request that is also an example (declared or learned from use) without the example answering for itself."""
        if self.search is None:
            return []
        voted = self.ranking(examples_as_labels(examples_of(self.declared)), search=labelled_search(self.search), floor=self.floor)
        by_name = {str(operation.get("name", "")): operation for operation in self.declared}
        out: List[Dict[str, Any]] = []
        for row in voted.nearest(request, max(limit, 0), leave_out=leave_out):
            operation = by_name[row["label"]]
            out.append({**{key: operation.get(key, "" if key != "parameters" else {}) for key in CARRIED},
                        "score": row["score"], "why": f'nearest in meaning to the labeled example "{row["example"]}"'})
        if self.confirm is None or not out:
            return out
        try:
            chosen = self.confirm(request, [dict(row, examples=list(by_name[row["name"]].get("examples") or ())) for row in out])
        except Exception:  # noqa: BLE001 -- a supporting step never fails a turn
            return []
        return [dict(row, why=row["why"] + ", confirmed by a model") for row in out if row["name"] == chosen][:1]
