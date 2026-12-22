"""Writes ``cases.json``: written sources, a scripted reader's reply and what an arm must keep of it. Run it from anywhere; the cases are invented and hold nobody's data."""
import json
from pathlib import Path

INTENT = {"name": "Run a 10k", "vision": "I run with ease.", "background": "I work shifts."}
P1 = {"id": "p1", "description": "Runs are skipped after late shifts."}
P2 = {"id": "p2", "description": "The left knee hurts on hills."}
cases = []


def item(n, source, when, text, owner="me", shared=False):
    return {"id": f"i{n}", "source": source, "when": when, "text": text, "owner": owner, "shared": shared}


LATE = item(1, "journal", "2026-03-02", "Late shift again, so I skipped the run and went to bed.")
KNEE = item(2, "note", "2026-03-04", "Knee hurt on the hill by the church.")
SHOES = item(3, "journal", "2026-03-06", "I could not find my shoes, left ten minutes late.")
SHOES2 = item(4, "chat", "2026-03-09", "Where are my shoes? Second time this month I lose the start of a run to that.")
GOOD = item(5, "journal", "2026-03-10", "Lovely run, five kilometres.")
THEIRS = item(6, "journal", "2026-03-11", "SECRET my doctor said to stop.", owner="other")
SHARED = item(7, "team note", "2026-03-12", "We both skipped after the late shift.", owner="other", shared=True)
NOBODY = item(8, "import", "2026-03-12", "SECRET with no owner.", owner=None)
GHOST = {"id": "gone"}


def sig(source, quote, problem=None):
    return dict({"item": source["id"], "quote": quote}, **({"problem": problem} if problem else {}))


def add(name, items, reply, expect, problems=(P1, P2), **extra):
    request = {"intent": INTENT, "for_person": "me", "problems": list(problems), "items": items, "decided": extra.pop("decided", [])}
    if "limit" in extra:
        request["limit"] = extra.pop("limit")
    want = dict({"context": [], "missing": [], "withheld": 0, "read": len(items), "unread": False, "calls": 1}, **expect)
    if "never_shown" in extra:
        want["leaked"] = False
    if "private" in extra:
        want["private"] = extra["private"]
    cases.append({"id": name, "kind": name.split("-")[0], "args": dict(extra, request=request, reply=reply), "expect": want})


def kept(problem, source, quote):
    return [problem, source["id"], source["when"], source["source"], quote]


S1 = "Late shift again, so I skipped the run"
add("signal-placed-with-its-own-time-and-source", [LATE], {"signals": [sig(LATE, S1, 1)], "missing": []}, {"context": [kept("p1", LATE, S1)]})
add("signal-two-problems", [LATE, KNEE], {"signals": [sig(LATE, S1, 1), sig(KNEE, "Knee hurt on the hill", 2)], "missing": []},
    {"context": [kept("p1", LATE, S1), kept("p2", KNEE, "Knee hurt on the hill")]})
add("signal-quote-case-and-spacing", [LATE], {"signals": [sig(LATE, "late  shift AGAIN", 1)], "missing": []}, {"context": [kept("p1", LATE, "Late shift again")]})
add("signal-invented-quote-is-dropped", [LATE], {"signals": [sig(LATE, "I hate running", 1)], "missing": []}, {})
add("signal-unknown-item-is-dropped", [LATE], {"signals": [sig(GHOST, S1, 1)], "missing": []}, {})
add("signal-unknown-problem-is-dropped", [LATE], {"signals": [sig(LATE, S1, 7)], "missing": []}, {})
add("signal-one-item-one-problem", [LATE], {"signals": [sig(LATE, S1, 1), sig(LATE, S1, 2)], "missing": []}, {"context": [kept("p1", LATE, S1)]})
add("signal-nothing-found-is-an-answer", [GOOD], {"signals": [], "missing": []}, {})
add("missing-problem-from-signals", [SHOES, GOOD, SHOES2], {"signals": [], "missing": [{"description": "Runs start late because the shoes are not where they should be.", "who_has_it": "Me",
    "signals": [sig(SHOES, "I could not find my shoes"), sig(SHOES2, "Where are my shoes?")]}]},
    {"missing": [["Runs start late because the shoes are not where they should be.", ["i3", "i4"]]]})
add("missing-with-no-real-signal-is-dropped", [GOOD], {"signals": [], "missing": [{"description": "Motivation is low.", "signals": [sig(GOOD, "I feel low")]}]}, {})
add("missing-that-repeats-a-held-problem-is-dropped", [LATE], {"signals": [], "missing": [{"description": "Runs are skipped after late shifts", "signals": [sig(LATE, S1)]}]}, {})
add("missing-most-occasions-first", [LATE, SHOES, SHOES2], {"signals": [], "missing": [{"description": "Late shifts end the day.", "signals": [sig(LATE, S1)]},
    {"description": "The shoes get lost.", "signals": [sig(SHOES, "I could not find my shoes"), sig(SHOES2, "Where are my shoes?")]}]},
    {"missing": [["The shoes get lost.", ["i3", "i4"]], ["Late shifts end the day.", ["i1"]]]}, problems=())
add("missing-when-none-is-named-yet", [LATE], {"signals": [], "missing": [{"description": "Late shifts end the day.", "signals": [sig(LATE, S1)]}]},
    {"missing": [["Late shifts end the day.", ["i1"]]]}, problems=())
add("privacy-another-persons-item-is-withheld", [LATE, THEIRS], {"signals": [sig(LATE, S1, 1), sig(THEIRS, "my doctor said to stop", 1)], "missing": []},
    {"context": [kept("p1", LATE, S1)], "withheld": 1, "read": 1}, never_shown="SECRET")
add("privacy-an-item-with-no-owner-is-withheld", [NOBODY], {"signals": [], "missing": []}, {"withheld": 1, "read": 0, "calls": 0}, never_shown="SECRET")
add("privacy-a-shared-item-is-read-and-not-private", [LATE, SHARED], {"signals": [sig(LATE, S1, 1), sig(SHARED, "We both skipped", 1)], "missing": []},
    {"context": [kept("p1", LATE, S1), kept("p1", SHARED, "We both skipped")]}, private=["i1"])
add("choice-decided-items-are-not-offered-again", [LATE, KNEE], {"signals": [sig(KNEE, "Knee hurt", 2)], "missing": []}, {"context": [kept("p2", KNEE, "Knee hurt")], "read": 1}, decided=["i1"])
MANY = [item(100 + n, "log", f"2026-02-{n + 1:02}", f"Run logged number {n}.") for n in range(20)]
add("choice-one-busy-source-does-not-crowd-out-another", [*MANY, SHOES], {"signals": [], "missing": [{"description": "The shoes get lost.", "signals": [sig(SHOES, "I could not find my shoes")]}]},
    {"missing": [["The shoes get lost.", ["i3"]]], "read": 4}, limit=4)
add("choice-no-items-no-call", [], {"signals": [], "missing": []}, {"calls": 0})
add("unread-reply-is-said", [LATE], "I think there are many problems here.", {"unread": True})
(Path(__file__).resolve().parent / "cases.json").write_text(json.dumps(cases, indent=1, sort_keys=True) + "\n", encoding="utf-8")
print(len(cases), "cases")
