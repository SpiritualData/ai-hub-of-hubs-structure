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
* ``paraphrase``: the earlier requests that met their goal took a read and a tool call, and the held-out request asks for the same thing in words that share almost none with them; a meaning-based arm offers both, a wording arm cannot.
* ``trap``: the held-out request shares words with the earlier ones but asks for something else; nothing is offered.
* ``cold_start``: no earlier request at all, but the system declares its reads with example requests; the declared read nearest in meaning to the held-out request is offered.
* ``cold_write``: no earlier request, and the nearest declared operation only writes; nothing is offered (a write is never gathered ahead).
* ``cold_unrelated``: no earlier request, and the held-out request is unrelated to every declared read; nothing is offered.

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


CALENDAR_DECLARED = [
    {"name": "events", "read_only": True, "steps": [{"kind": "read", "name": "events", "args": {}}],
     "examples": ["list the meetings I have on friday", "what appointments are booked for next week", "am I free on thursday afternoon", "show me the calendar for the weekend"]},
    {"name": "tasks", "read_only": True, "steps": [{"kind": "read", "name": "tasks", "args": {}}],
     "examples": ["which to-dos are still open", "what chores remain unfinished", "show everything I still need to do", "list pending tasks due soon"]},
    {"name": "create_task", "read_only": False, "steps": [{"kind": "tool", "name": "create_task", "args": {}}],
     "examples": ["add a to-do to call the plumber", "create a task to buy stamps", "put paying the water bill on my list", "make a new task for booking the car service"]},
    {"name": "remind", "read_only": False, "steps": [{"kind": "tool", "name": "remind", "args": {}}],
     "examples": ["remind me to stretch at noon", "set a reminder for the dentist call", "ping me tomorrow about the parcel", "alert me before the train leaves"]},
]
NOTES_DECLARED = [
    {"name": "note", "read_only": True, "steps": [{"kind": "read", "name": "note", "args": {}}],
     "examples": ["open the note called gift ideas", "show me the text of my recipe note", "read my reading list note", "what does the note titled garden plan say"]},
    {"name": "notes_search", "read_only": True, "steps": [{"kind": "read", "name": "notes_search", "args": {}}],
     "examples": ["search my notes for anything about the garden", "find notes that mention insurance", "which notes talk about the move", "look for notes with the word invoice"]},
    {"name": "append_note", "read_only": False, "steps": [{"kind": "tool", "name": "append_note", "args": {}}],
     "examples": ["add a line to my recipe note", "append a thought to the garden plan", "write one more item into my gift ideas note", "extend my reading list with a new title"]},
    {"name": "pin_note", "read_only": False, "steps": [{"kind": "tool", "name": "pin_note", "args": {}}],
     "examples": ["pin my recipe note to the top", "keep the garden plan pinned", "make the gift ideas note easy to find", "pin the reading list"]},
]


def entry(request, steps, met=True, age=2, scope=None):
    out = {"request": request, "steps": steps, "met": met, "age_days": age}
    if scope:
        out["scope_tags"] = scope
    return out


DOMAINS = [
    dict(name="plan", topic="schedule", asked=["what is on my schedule tomorrow", "what is my schedule tomorrow", "show my schedule tomorrow morning"],
         held="what does my schedule look like tomorrow", read=read("events", day="tomorrow"), other=read("tasks", status="open"), act=tool("create_task", title="prepare"),
         unrelated="how do I convert a recipe to metric units",
         para="is my calendar clear for the next day", trap="explain how a train schedule is built mathematically",
         declared=CALENDAR_DECLARED, cold="do I have any appointments coming up this weekend", cold_read=read("events"), cold_write="remind me to water the plants on monday"),
    dict(name="plan-week", topic="deadlines", asked=["which deadlines are due this week", "list the deadlines due this week", "any deadlines this week"],
         held="what deadlines fall this week", read=read("tasks", due="this week"), other=read("events", day="friday"), act=tool("remind", when="monday"),
         unrelated="write a limerick about a lighthouse",
         para="which assignments need finishing before saturday", trap="what does the word deadline mean in newspapers",
         declared=CALENDAR_DECLARED, cold="what chores are left to finish before sunday", cold_read=read("tasks"), cold_write="put paying the electricity bill on my list"),
    dict(name="notes", topic="packing", asked=["find the packing list note", "open my packing list note", "show the packing list note text"],
         held="where is the packing list note", read=read("note", title="packing list"), other=read("notes_search", text="trip"), act=tool("append_note", title="packing list"),
         unrelated="what is the boiling point of nitrogen",
         para="bring up what I wrote about things to take on the trip", trap="write a poem about a packing list for a dragon",
         declared=NOTES_DECLARED, cold="pull up the note with my reading list", cold_read=read("note"), cold_write="write another item into the garden plan"),
    dict(name="notes-budget", topic="budget", asked=["summarize the budget notes", "what do my budget notes say", "read the budget notes again"],
         held="remind me what the budget notes say", read=read("notes_search", text="budget"), other=read("note", title="receipts"), act=tool("pin_note", title="budget"),
         unrelated="translate good morning into Spanish",
         para="what did I jot down about money and spending", trap="explain why a national budget deficit grows",
         declared=NOTES_DECLARED, cold="look through my notes for mentions of the electricity bill", cold_read=read("notes_search"), cold_write="pin the budget summary where I can see it"),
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
    def add_para(kind, request, history, expect, declared=None):
        args = {"request": request, "history": history, "scope_tags": []}
        if declared is not None:
            args["declared"] = declared
        out.append({"id": f"neural-pathways-{kind}-{d['name']}", "kind": kind, "source": SOURCE, "args": args, "expect": expect})

    add_para("paraphrase", d["para"], [entry(a[0], [d["read"], d["act"]]), entry(a[1], [d["read"], d["act"]], age=5), entry(a[2], [d["read"]], age=9)], [d["read"], d["act"]])
    add_para("trap", d["trap"], [entry(a[0], [d["read"], d["act"]]), entry(a[1], [d["read"], d["act"]], age=5), entry(a[2], [d["read"]], age=9)], [])
    add_para("cold_start", d["cold"], [], [d["cold_read"]], d["declared"])
    add_para("cold_write", d["cold_write"], [], [], d["declared"])
    add_para("cold_unrelated", d["unrelated"], [], [], d["declared"])
    return out


def main():
    cases = [case for d in DOMAINS for case in cases_for(d)]
    (HERE / "cases.json").write_text(json.dumps(cases, indent=1) + "\n")
    print(len(cases), "cases")


if __name__ == "__main__":
    main()
