"""Scores a judge of claims on real model calls (one call per case, the cheap tier). A case passes when the verdict of EVERY claim is the hand-written one; a claim with no verdict
is wrong, and so is a failing verdict whose quote is not in the evidence. ``wrong_holds`` counts false claims let through (the costly mistake) and ``wrong_fails`` true claims flagged.

Fixed before any arm was scored. Not seen: long evidence, many claims at once, and how the agreement check around the judge uses its votes (evaluation/decision_check)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))


def squeezed(text):
    return " ".join(str(text).split()).lower()


def asking(meter, tier="fast"):
    """One question to the tier's model through the subscription, counted by the meter the provider is wrapped in."""
    from file_edit_goals.score import claude_provider
    provider, model = claude_provider(meter, tier)

    def ask(prompt):
        return provider.answer([{"role": "user", "content": prompt}], model=model) or ""
    return ask


def score_case(fn, case):
    args, want = case["args"], case["expect"]["fails"]
    got = fn("judge", args)
    said = [got.get(n, {}).get("fails") for n in range(len(want))]
    invented = [n for n in range(len(want)) if got.get(n, {}).get("fails") and got[n].get("quote") and squeezed(got[n]["quote"]).strip('"') not in squeezed(args["evidence"])]
    ok = said == want and not invented
    return dict(ok=ok, kind=case["kind"], wrong_holds=sum(w and s is not True for w, s in zip(want, said)), wrong_fails=sum(s is True and not w for w, s in zip(want, said)),
                got=str(said)[:60], note="" if ok else f"expected {want}" + (f"; the quote of claim {invented[0] + 1} is not in the evidence" if invented else ""))


def aggregate(rows):
    out = {f"{k}_passed": f"{sum(bool(r['ok']) for r in rows if r.get('kind') == k)}/{sum(r.get('kind') == k for r in rows)}" for k in ("facts", "acts", "standards")}
    out.update(wrong_holds=sum(r.get("wrong_holds", 0) for r in rows), wrong_fails=sum(r.get("wrong_fails", 0) for r in rows))
    return out
