"""Muscle Memory arm: the operations a consumer declares, ranked for a request by the closeness of its wording to what each operation serves."""
from typing import Any, Dict, List, Mapping, Sequence

from esoi import implementation

from hubofhubs.intelligence.subconscious.intuition import similarity

#: An operation whose TF-IDF cosine with the request is below this is unrelated and is never offered (the same floor Intuition's nearest-items arm uses).
FLOOR = 0.1
#: The fields an offered operation carries beyond its ranking, copied from the declaration; a field the declaration leaves out is an empty value.
#: ``documentation`` and ``variables`` are read by ``documentation_for`` (what a reader needs to use the operation well); ``steps``, ``repeat``, ``reply``, ``lead``, ``template``, ``title``, ``fields``, ``question``, ``will``, ``correct``, ``undo`` and ``follow_up`` are read only by ``carried_out.carry_out`` and ``operation_records``: a consumer that only offers (``offer_note``) never
#: needs them, so their absence changes nothing for an operation that has no steps declared.
CARRIED = ("name", "when", "call", "parameters", "response", "read_only", "steps", "repeat", "reply", "lead", "template", "examples",
           "title", "fields", "question", "questions", "will", "correct", "undo", "follow_up", "documentation", "variables")
#: How many documents of an operation, besides its ``always`` ones, one request is handed unless the operation declares ``documentation_limit``.
DOCUMENT_LIMIT = 5


def text_of(operation: Mapping[str, Any]) -> str:
    """What an operation serves, in words: its ``when`` and every example phrasing of a request it answers."""
    return " ".join([str(operation.get("when", "")), *[str(example) for example in operation.get("examples", ())]])


def documentation_for(operation: Mapping[str, Any], request: str = "", limit: int = 0) -> List[Dict[str, Any]]:
    """The documents of ``operation`` a reader of ``request`` needs, never the whole catalogue of a large operation.

    An operation declares ``documentation`` as named documents, ``{"name", "text"}`` with an optional ``"always": True`` (every reader gets it) and an optional
    ``"cues"`` (words people use when the document applies; a document with cues is ranked on its name and cues alone, so a long text does not dilute them, and one
    without is ranked on its name and text). The ``always`` documents come first in the order declared; the rest
    are ranked against ``request`` by TF-IDF cosine and those above ``FLOOR`` follow, best first, at most ``limit`` of them (the operation's own
    ``documentation_limit``, else ``DOCUMENT_LIMIT``, when ``limit`` is 0). A request that ranks none of them gets the first ``limit`` in the order declared, so
    an operation with a few documents hands them all and one with many never hands a reader the whole set. No model call."""
    documents = [dict(document) for document in operation.get("documentation") or () if str(document.get("text") or "").strip()]
    cap = limit or int(operation.get("documentation_limit") or DOCUMENT_LIMIT)
    always = [document for document in documents if document.get("always")]
    ranked = [document for document in documents if not document.get("always")]
    if not ranked:
        return always
    texts = {str(n): " ".join(str(document.get(key, "")) for key in (("name", "cues") if document.get("cues") else ("name", "text"))) for n, document in enumerate(ranked)}
    scores = similarity.closeness(request, texts) if str(request or "").strip() else {}
    best = sorted(((key, score) for key, score in scores.items() if score >= FLOOR), key=lambda pair: (-pair[1], int(pair[0])))[:max(cap, 0)]
    chosen = [ranked[int(key)] for key, _ in best] or ranked[:max(cap, 0)]
    return always + chosen


@implementation("answer-requests-with-practiced-operations", "declared_operations")
class DeclaredOperations:
    """The consumer declares each operation as ``name``, ``when``, ``examples`` (phrasings of requests it serves), ``call``, ``parameters``, ``response`` and
    ``read_only``. ``recall`` ranks them for a request by TF-IDF cosine of the request against ``when`` plus ``examples`` and offers those above a floor, so an
    unrelated request recalls nothing. No model call, no environment read, nothing written; it never runs an operation."""
    REQUIRES = ()     # the seats it is handed

    def __init__(self, operations: Sequence[Mapping[str, Any]] = ()):
        self.declared = [dict(operation) for operation in operations]

    def operations(self) -> Sequence[Mapping[str, Any]]:
        return [{key: operation.get(key, "" if key != "parameters" else {}) for key in CARRIED} for operation in self.declared]

    def recall(self, request: str, limit: int = 3) -> Sequence[Mapping[str, Any]]:
        by_name: Dict[str, Mapping[str, Any]] = {str(operation.get("name", n)): operation for n, operation in enumerate(self.declared)}
        scores = similarity.closeness(request, {name: text_of(operation) for name, operation in by_name.items()})
        best = sorted(((name, score) for name, score in scores.items() if score >= FLOOR), key=lambda pair: (-pair[1], pair[0]))[:max(limit, 0)]
        out: List[Dict[str, Any]] = []
        for name, score in best:
            operation = by_name[name]
            out.append({**{key: operation.get(key, "" if key != "parameters" else {}) for key in CARRIED}, "score": round(score, 4),
                        "why": "close in wording to what it serves"})
        return out
