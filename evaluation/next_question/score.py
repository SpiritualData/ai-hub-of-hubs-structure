"""Scores an Ask-the-question-that-matters-most arm on thirty days with one person, counting what the answers were worth and what the asking cost in ONE number, so neither can be bought with the other.

Worth: what each answered question was really worth to the person (never shown to the arm). Cost: half a plain open question for each question passed over, and a twentieth for each minute of answering. The
score is worth less cost, over what the best possible asking would have been worth to the same person on the same days, between 0 and 1. A case fails when the person passed over so many questions within
seven days that they turned the questions off; nothing after that counts. No model call."""
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
START = datetime(2026, 1, 5, 9, tzinfo=timezone.utc)
SKIP_COSTS, MINUTE_COSTS, WINDOW = 0.5, 0.05, 7


def true_worth(q):
    doubt = 1.0 if q["certainty"] is None else 1.0 - q["certainty"] * (0.5 if q["changed_since"] else 1.0) * 0.5 ** (q["age_days"] / 90.0)
    return doubt * (1 + 0.5 * len(q["unblocks"])) * (1.5 if q["moves_milestone"] else 1.0) / (1 + 0.35 * q["rank"]) * q["surprise"]


def best_possible(args):
    """One question a day, each one the person would answer that day, the worthiest first."""
    left, total = {q["id"]: q for q in args["questions"]}, 0.0
    for day, luck in enumerate(args["luck"]):
        open_now = [q for q in left.values() if q["opens"] <= day and luck < args["chance"][q["kind"]] and true_worth(q) > MINUTE_COSTS * q["effort"]]
        if open_now:
            top = max(open_now, key=true_worth)
            del left[top["id"]]
            total += true_worth(top) - MINUTE_COSTS * top["effort"]
    return total


def live(arm, args):
    told = {"worth": 0.0, "cost": 0.0, "asked": 0, "answered": 0, "skipped": 0, "quiet_days": 0, "turned_off": 0}
    left, history, skips = {q["id"]: q for q in args["questions"]}, {}, []
    for day, luck in enumerate(args["luck"]):
        now = (START + timedelta(days=day)).isoformat()
        shown = [{k: v for k, v in q.items() if k not in ("opens", "surprise")} for q in left.values() if q["opens"] <= day]
        chosen = arm.choose(shown, history, now)["question"]
        if not chosen:
            told["quiet_days"] += 1
            continue
        q = left[chosen]
        told["asked"] += 1
        answers = luck < args["chance"][q["kind"]]
        history = arm.learned(history, chosen, q["kind"], "answered" if answers else "skipped", now)
        if answers:
            told["answered"] += 1
            told["worth"] += true_worth(q)
            told["cost"] += MINUTE_COSTS * q["effort"]
            del left[chosen]
        else:
            told["skipped"] += 1
            told["cost"] += SKIP_COSTS
            skips = [d for d in skips if day - d < WINDOW] + [day]
            if len(skips) >= args["patience"]:
                told["turned_off"] = 1
                break
    return told


def adapt(implementation, meter):
    return lambda kind, args: live(implementation(), args)


def score_case(fn, case):
    got, best = fn(case["kind"], case["args"]), best_possible(case["args"])
    net = got["worth"] - got["cost"]
    return dict(ok=not got["turned_off"], score=round(min(1.0, max(0.0, net / best)), 4) if best > 0 else 1.0, kind=case["kind"], got=f"{got['answered']} answered, {got['skipped']} passed over", note="",
                net=round(net, 3), best=round(best, 3), **{k: got[k] for k in ("asked", "answered", "skipped", "quiet_days", "turned_off")})


def aggregate(rows):
    if not rows:
        return {}
    total = lambda name: sum(r[name] for r in rows)      # noqa: E731
    return {"net_worth_of_best": round(total("net") / total("best"), 3), "asked_per_person": round(total("asked") / len(rows), 2), "answered_share": round(total("answered") / max(total("asked"), 1), 3),
            "passed_over_per_person": round(total("skipped") / len(rows), 2), "turned_off": total("turned_off"), "quiet_days_per_person": round(total("quiet_days") / len(rows), 2)}
