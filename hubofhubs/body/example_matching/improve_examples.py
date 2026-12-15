"""The loop that grows an example set from its own mistakes: measure with ``leave_out`` on, ask for new wordings of the labels the misses should have
landed on, add them, build the matching again over the larger set (which re-embeds), measure again. See ``improve_examples``. Model calls only through the
``ask`` handed in; no network of its own."""
from typing import Any, Callable, Dict, List, Mapping, Sequence

from hubofhubs.body.example_matching.example_set import grow_examples
from hubofhubs.body.example_matching.matching_report import matching_report, normalised

#: The report keys kept for each round (the full report, with its misses, is also kept under ``report``).
ROUND_KEYS = ("supported", "first", "among", "share_among", "unsupported", "separation", "copies", "seconds_median")


def example_counts(examples: Sequence[Mapping[str, Any]], labels: Sequence[Mapping[str, Any]]) -> Dict[str, int]:
    """Examples per label (a label with none counts 0)."""
    counts = {str(entry.get("label", "")): 0 for entry in labels}
    for example in examples:
        label = str(example.get("label", ""))
        counts[label] = counts.get(label, 0) + 1
    return counts


def improve_examples(cases: Sequence[Mapping[str, Any]], labels: Sequence[Mapping[str, Any]], examples: Sequence[Mapping[str, Any]],
                     make_matching: Callable[[Sequence[Mapping[str, str]]], Any], ask: Callable[[str], str], rounds: int = 3, target: float = 0.98,
                     k: int = 5, count: int = 4) -> Dict[str, Any]:
    """Grows ``examples`` (``{"label", "example"}``) from the mistakes ``cases`` (``{"request", "expect"}``) show. Each round: ``matching_report`` with
    ``leave_out`` on over ``make_matching(examples)`` (a ``Matching``; building it is where examples are embedded or stored), then ``grow_examples`` over the
    report's misses (``labels`` are ``{"label", "what"}``), then the additions join the set. After the last round the set is measured once more, so ``rounds``
    rounds make ``rounds + 1`` reports at most. Stops when ``share_among`` reaches ``target``, after ``rounds`` rounds of growing, or when a round adds nothing.
    A test request is never added as an example: every case request is protected, and a wording equal to an existing example of any label is dropped.

    Returns ``rounds`` (one per measurement: ``round`` 0 is the set as given, then ``added`` (how many examples the growing step before it added), ``examples``
    (the set's size), ``per_label`` (minimum, median, maximum examples per label), the numbers in ``ROUND_KEYS`` and the full ``report``), ``examples`` (the
    final set), ``added`` (every addition as ``{"label", "example", "source": "from a miss", "round"}``) and ``stopped`` (``target``, ``rounds`` or ``nothing added``)."""
    protected = [str(case.get("request", "")) for case in cases]
    guard = {normalised(text) for text in protected}
    current = [{"label": str(e.get("label", "")), "example": str(e.get("example", ""))} for e in examples]
    history: List[Dict[str, Any]] = []
    added_all: List[Dict[str, Any]] = []
    stopped, added_now = "rounds", 0
    for number in range(max(rounds, 0) + 1):
        report = matching_report(cases, make_matching(current), k=k, leave_out=True)
        sizes = sorted(example_counts(current, labels).values())
        history.append({"round": number, "added": added_now, "examples": len(current),
                        "per_label": {"min": sizes[0], "median": sizes[len(sizes) // 2], "max": sizes[-1]} if sizes else {},
                        **{key: report[key] for key in ROUND_KEYS}, "report": report})
        if report["share_among"] >= target:
            stopped = "target"
            break
        if number == rounds:
            break
        additions = grow_examples(report, labels, current, ask, protected, count)
        fresh = [{"label": label, "example": text} for label, texts in additions.items() for text in texts if normalised(text) not in guard]
        added_now = len(fresh)
        if not fresh:
            stopped = "nothing added"
            break
        current += fresh
        added_all += [dict(row, source="from a miss", round=number + 1) for row in fresh]
    return {"rounds": history, "examples": current, "added": added_all, "stopped": stopped}
