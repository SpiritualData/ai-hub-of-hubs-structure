"""Rebuild cases.json for Neural Pathways: invented neutral cases (source tag ``invented-neutral``, no consumer data), built from a synthetic history. Two made-up
systems: a calendar-and-tasks app and a notes app. Each case is a history of earlier requests (the steps each took, whether its answer met its goal, how many
days ago, and optionally scope tags), a held-out request (worded differently from every earlier one), the scope tags of the turn and the steps the held-out request
actually needed.

Seven kinds:

* ``repeated``: two or three similar earlier requests that met their goal took the same read, and one also called a tool; the read (and the tool) are offered.
* ``single``: only one similar earlier request took a step; one exploratory read is never replayed, so nothing is offered.
* ``fading``: a read taken by two recent requests is offered and a different read taken by two requests months ago is not.
* ``failed``: steps taken only by runs that did not meet their goal are not offered, and a step that also served a met run is offered.
* ``dissimilar``: the history is about other things; nothing leaks into an unrelated request.
* ``scope``: the same step was learned in another project's conversation; it is not offered in this one, and one from the matching scope is.
* ``strengthened``: a step taken by more requests ranks ahead of one taken by fewer (the offered list is checked as a set, with the best step first in the details).

    python3 evaluation/neural_pathways/build_cases.py

Standard library only."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = "invented-neutral"


def read(name, **args):
    return {"kind": "read", "name": name, "args": args}


def tool(name, **args):
    return {"kind": "tool", "name": name, "args": args}


def entry(request, steps, met=True, age=2, scope=None):
    out = {"request": request, "steps": steps, "met": met, "age_days": age}
    if scope:
        out["scope_tags"] = scope
    return out


DOMAINS = [
    dict(name="plan", topic="schedule", asked=["what is on my schedule tomorrow", "what is my schedule tomorrow", "show my schedule tomorrow morning"],
         held="what does my schedule look like tomorrow", read=read("events", day="tomorrow"), other=read("tasks", status="open"), act=tool("create_task", title="prepare"),
         unrelated="how do I convert a recipe to metric units"),
    dict(name="plan-week", topic="deadlines", asked=["which deadlines are due this week", "list the deadlines due this week", "any deadlines this week"],
         held="what deadlines fall this week", read=read("tasks", due="this week"), other=read("events", day="friday"), act=tool("remind", when="monday"),
         unrelated="write a limerick about a lighthouse"),
    dict(name="notes", topic="packing", asked=["find the packing list note", "open my packing list note", "show the packing list note text"],
         held="where is the packing list note", read=read("note", title="packing list"), other=read("notes_search", text="trip"), act=tool("append_note", title="packing list"),
         unrelated="what is the boiling point of nitrogen"),
    dict(name="notes-budget", topic="budget", asked=["summarize the budget notes", "what do my budget notes say", "read the budget notes again"],
         held="remind me what the budget notes say", read=read("notes_search", text="budget"), other=read("note", title="receipts"), act=tool("pin_note", title="budget"),
         unrelated="translate good morning into Spanish"),
]


def cases_for(d):
    a, h = d["asked"], d["held"]
    out = []

    def add(kind, history, expect, scope=()):
        out.append({"id": f"neural-pathways-{kind}-{d['name']}", "kind": kind, "source": SOURCE,
                    "args": {"request": h, "history": history, "scope_tags": list(scope)}, "expect": expect})

    add("repeated", [entry(a[0], [d["read"], d["act"]]), entry(a[1], [d["read"], d["act"]], age=5), entry(a[2], [d["read"]], age=9)], [d["read"], d["act"]])
    add("single", [entry(a[0], [d["read"], d["other"]]), entry(unrelated := d["unrelated"], [d["other"]])], [])
    add("fading", [entry(a[0], [d["read"]], age=1), entry(a[1], [d["read"]], age=4), entry(a[0], [d["other"]], age=150), entry(a[2], [d["other"]], age=170)], [d["read"]])
    add("failed", [entry(a[0], [d["other"]], met=False), entry(a[1], [d["other"]], met=False), entry(a[2], [d["other"]], met=False, age=3), entry(a[0], [d["read"]], age=1),
                   entry(a[1], [d["read"]], age=2)], [d["read"]])
    add("dissimilar", [entry(d["unrelated"], [d["read"], d["act"]]), entry(d["unrelated"] + " today", [d["read"], d["act"]])], [])
    add("scope", [entry(a[0], [d["other"]], scope=["project-b"]), entry(a[1], [d["other"]], scope=["project-b"]),
                  entry(a[0], [d["read"]], scope=["project-a"]), entry(a[2], [d["read"]], scope=["project-a"])], [d["read"]], scope=["project-a"])
    add("strengthened", [entry(a[0], [d["read"]], age=1), entry(a[1], [d["read"]], age=1), entry(a[2], [d["read"]], age=2), entry(a[0], [d["other"]], age=1), entry(a[1], [d["other"]], age=2)],
        [d["read"], d["other"]])
    return out


def main():
    cases = [case for d in DOMAINS for case in cases_for(d)]
    (HERE / "cases.json").write_text(json.dumps(cases, indent=1) + "\n")
    print(len(cases), "cases")


if __name__ == "__main__":
    main()
