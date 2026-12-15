"""Scores an Example Matching arm: is the right label among the first 3 candidates for a supported request?

Cases are invented and neutral (``build_cases.py``, source tag ``invented-neutral``): three catalogs of 8 labels, each with 8 labeled examples. A ``supported`` case
passes when the expected label is among the first 3 candidates (8 labels per catalog). An ``unsupported`` case is not pass or fail: it always counts as passed so the
run's total stays comparable, and what it teaches is read from ``aggregate``, which reports ``first``, ``among`` (of the supported cases), ``separation`` (how often
a supported request's best score beats an unsupported one's), ``copies`` (requests equal to an example: zero) and the median seconds of one ``nearest`` call.
No model call; an arm that embeds calls an embedding service.

Leave-one-out, as ``matching_report(leave_out=True)`` measures it: ``common.runner`` searches every request with the examples equal to it left out (the arm's
``nearest(request, limit, leave_out=[request])``), so a request that is also an example never answers for itself. A copy is still counted in ``copies``, but it
is scored like any other case, no longer set aside."""
import statistics
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

AMONG = 3
SEPARATION_NOTE = "informs only"


def normalised(text):
    return " ".join(str(text).lower().split())


def score_case(fn, case):
    got = fn(case["kind"], case["args"])
    rows = got["rows"]
    labels = [row["label"] for row in rows]
    best = float(rows[0]["score"]) if rows else 0.0
    want = case["expect"]
    copy = normalised(case["args"]["request"]) in {normalised(e["example"]) for e in case["args"]["examples"]}
    base = dict(kind=case["kind"], style=case.get("style"), best=best, first=labels[0] if labels else "", want=want, copy=copy, took=got["seconds"], request=case["args"]["request"],
                nearest=rows[0]["example"] if rows else "", got=",".join(labels[:AMONG]))
    if case["kind"] == "unsupported":
        return dict(base, ok=True, note=SEPARATION_NOTE)
    ok = want in labels[:AMONG]
    return dict(base, ok=ok, ranked_first=bool(labels) and labels[0] == want, note="" if ok else f"expected {want}, got {','.join(labels[:AMONG])}")


def separation(supported, unsupported):
    pairs = [(s, u) for s in supported for u in unsupported]
    return sum(1.0 if s > u else 0.5 if s == u else 0.0 for s, u in pairs) / len(pairs) if pairs else None


def confusions(rows):
    """``(want, got, count)`` for supported cases whose right label was not ranked first, most frequent first."""
    counts = Counter((r["want"], r["first"]) for r in rows if r["kind"] == "supported" and r["first"] and r["first"] != r["want"])
    return [(want, got, n) for (want, got), n in sorted(counts.items(), key=lambda item: (-item[1], item[0]))]


def aggregate(rows):
    scored = [r for r in rows if r["kind"] == "supported"]
    unsupported = [r for r in rows if r["kind"] == "unsupported"]
    sep = separation([r["best"] for r in scored], [r["best"] for r in unsupported])
    out = {"first": f"{sum(bool(r['ranked_first']) for r in scored)}/{len(scored)}", "among": f"{sum(bool(r['ok']) for r in scored)}/{len(scored)}",
           "share_among": round(sum(bool(r["ok"]) for r in scored) / len(scored), 4) if scored else 0.0,
           "separation": round(sep, 4) if sep is not None else None, "copies": sum(bool(r["copy"]) for r in rows),
           "seconds_median": round(statistics.median([r["took"] for r in rows]), 4) if rows else 0.0}
    for style in ("near", "paraphrase"):
        mine = [r for r in scored if r.get("style") == style]
        if mine:
            out[style] = f"{sum(bool(r['ok']) for r in mine)}/{len(mine)}"
    return out
