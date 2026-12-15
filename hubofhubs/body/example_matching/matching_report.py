"""The measure of an example set: ``matching_report(cases, matching)`` says how often the right label is ranked first and among the first few, how well
supported requests are told from unsupported ones, which labels are confused, and which have too few examples. Cases that merely repeat an example are
set aside and counted, or with ``leave_out`` scored with themselves left out of the search, because a request that is a word-for-word copy of an example proves nothing about fresh wordings. No model call, no network."""
import re
import statistics
import time
from collections import Counter
from typing import Any, Dict, List, Mapping, Sequence

#: A label with fewer examples than this is thin: too few wordings to cover how people ask for it.
MINIMUM_EXAMPLES = 8


def normalised(text: Any) -> str:
    """Lower case with runs of whitespace made single, so a copy is found whatever its case or spacing."""
    return re.sub(r"\s+", " ", str(text or "")).strip().lower()


def copies_of(cases: Sequence[Mapping[str, Any]], examples: Sequence[Mapping[str, Any]]) -> List[Mapping[str, Any]]:
    """The cases whose ``request`` equals an example (case-insensitive, whitespace-normalised): they must be none in a test set."""
    known = {normalised(example.get("example", "")) for example in examples}
    return [case for case in cases if normalised(case.get("request", "")) in known]


def best_probability(supported: Sequence[float], unsupported: Sequence[float]) -> float:
    """The chance that a supported request's best score beats an unsupported one's, a tie counting half (the area under the ROC curve)."""
    pairs = [(s, u) for s in supported for u in unsupported]
    return sum(1.0 if s > u else 0.5 if s == u else 0.0 for s, u in pairs) / len(pairs)


def matching_report(cases: Sequence[Mapping[str, Any]], matching: Any, k: int = 5, leave_out: bool = False) -> Dict[str, Any]:
    """``cases`` are ``{"request", "expect"}``; ``expect`` is the label that serves the request, ``""`` when no label does. ``matching`` has ``nearest`` and
    ``examples`` (the ``Matching`` interface).

    ``leave_out=True`` is the leave-one-out measure: each request is searched with every example equal to it (normalised) left out at run time, so a
    labelled request that is also an example, declared or learned from use, never answers for itself. Copies are then still counted and listed in
    ``copies`` and ``copy_requests`` but are scored with themselves left out, not set aside. With the default ``False`` copies are excluded from everything else.

    Returns ``supported`` (supported cases scored), ``first`` (right label ranked first), ``among`` (right label among the first ``k``), ``share_among`` (the
    one number: ``among / supported``), ``unsupported`` (cases scored), ``separation`` (the probability a supported request's best score beats an
    unsupported one's, ``None`` with no unsupported case), ``copies`` (how many cases repeat an example; they are excluded from everything else unless ``leave_out``) with
    ``copy_requests``, ``seconds_median`` (one ``nearest`` call), ``misses`` (supported cases whose right label was not first: ``request``, ``want``,
    ``got``, ``rank`` of the right label among the first ``k`` or 0 when it is not there, ``example`` nearest, ``score``), ``confused`` (``(want, got, count)``, most frequent first) and ``thin`` (labels under ``MINIMUM_EXAMPLES``)."""
    examples = list(matching.examples())
    repeated = copies_of(cases, examples)
    skip = set() if leave_out else {id(case) for case in repeated}
    first = among = 0
    best_supported: List[float] = []
    best_unsupported: List[float] = []
    seconds: List[float] = []
    misses: List[Dict[str, Any]] = []
    for case in cases:
        if id(case) in skip:
            continue
        started = time.perf_counter()
        request = str(case.get("request", ""))
        rows = list((matching.nearest(request, k, leave_out=[request]) if leave_out else matching.nearest(request, k)) or ())
        seconds.append(time.perf_counter() - started)
        labels = [str(row.get("label", "")) for row in rows]
        best = float(rows[0].get("score", 0.0)) if rows else 0.0
        want = str(case.get("expect", "") or "")
        if not want:
            best_unsupported.append(best)
            continue
        best_supported.append(best)
        first += bool(labels) and labels[0] == want
        among += want in labels[:k]
        if not labels or labels[0] != want:
            misses.append({"request": str(case.get("request", "")), "want": want, "got": labels[0] if labels else "", "rank": labels.index(want) + 1 if want in labels else 0,
                           "example": str(rows[0].get("example", "")) if rows else "", "score": best})
    counts = Counter((miss["want"], miss["got"]) for miss in misses if miss["got"])
    sizes = Counter(str(example.get("label", "")) for example in examples)
    return {"supported": len(best_supported), "first": first, "among": among,
            "share_among": round(among / len(best_supported), 4) if best_supported else 0.0,
            "unsupported": len(best_unsupported),
            "separation": round(best_probability(best_supported, best_unsupported), 4) if best_supported and best_unsupported else None,
            "copies": len(repeated), "copy_requests": [str(case.get("request", "")) for case in repeated],
            "seconds_median": round(statistics.median(seconds), 6) if seconds else 0.0,
            "misses": misses, "confused": [(want, got, n) for (want, got), n in sorted(counts.items(), key=lambda item: (-item[1], item[0]))],
            "thin": sorted(label for label, n in sizes.items() if n < MINIMUM_EXAMPLES)}
