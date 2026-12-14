"""Rebuild cases.json for Muscle Memory: invented neutral cases (source tag ``invented-neutral``, no consumer data). Two made-up systems, a calendar-and-tasks app
(``plan``) and a notes app (``notes``), each declare a catalog of operations (``name``, ``when``, ``examples``, ``call``, ``parameters``, ``response``, ``read_only``).

Two kinds of request:

* ``supported``: the request is a rewording of what one operation serves; the right answer is that operation recalled first.
* ``unsupported``: no declared operation serves the request; the right answer is that nothing is recalled.

    python3 evaluation/muscle_memory/build_cases.py

Standard library only."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = "invented-neutral"

PLAN = [
    dict(name="events_on_day", when="show the events on the calendar for a given day", examples=["what is on my schedule tomorrow", "list the meetings for Friday"],
         call={"read": "events", "day": "{day}"}, parameters={"day": "a date"}, response="events of that day with start time, end time and title", read_only=True),
    dict(name="create_task", when="add a new task to the to do list", examples=["remind me to renew the passport", "add a task to book the dentist"],
         call={"write": "tasks.create", "title": "{title}"}, parameters={"title": "text"}, response="the id of the created task", read_only=False),
    dict(name="open_tasks", when="list the open tasks that are still not done", examples=["what tasks are left", "show my unfinished to dos"],
         call={"read": "tasks", "status": "open"}, parameters={}, response="open tasks with due date and title", read_only=True),
    dict(name="complete_task", when="mark a task as finished", examples=["tick off the passport task", "I finished the dentist booking"],
         call={"write": "tasks.complete", "id": "{id}"}, parameters={"id": "a task id"}, response="the task with its finished time", read_only=False),
]
NOTES = [
    dict(name="search_notes", when="find notes that mention a word or phrase", examples=["which notes talk about the garden", "search my notes for sourdough"],
         call={"read": "notes.search", "text": "{text}"}, parameters={"text": "words"}, response="matching note titles with a snippet", read_only=True),
    dict(name="read_note", when="open one note by its title and show its text", examples=["show me the note called packing list", "open the budget note"],
         call={"read": "notes.get", "title": "{title}"}, parameters={"title": "text"}, response="the full text of the note", read_only=True),
    dict(name="append_note", when="add a line to the end of an existing note", examples=["append milk to the shopping note", "add a line to the packing list note"],
         call={"write": "notes.append", "title": "{title}", "line": "{line}"}, parameters={"title": "text", "line": "text"}, response="the note with the new line", read_only=False),
]
SUPPORTED = [
    ("plan", "what is on my calendar tomorrow", "events_on_day"), ("plan", "show the meetings on the calendar for next Monday", "events_on_day"),
    ("plan", "add a task to call the plumber", "create_task"), ("plan", "remind me to renew the library card", "create_task"),
    ("plan", "which tasks are still open", "open_tasks"), ("plan", "show my unfinished tasks", "open_tasks"),
    ("plan", "mark the plumber task as finished", "complete_task"), ("plan", "I finished the library card task", "complete_task"),
    ("notes", "find the notes that mention the garden", "search_notes"), ("notes", "search notes for sourdough starter", "search_notes"),
    ("notes", "open the note called shopping list", "read_note"), ("notes", "show me the budget note text", "read_note"),
    ("notes", "append eggs to the shopping list note", "append_note"), ("notes", "add a line to the end of the budget note", "append_note"),
]
UNSUPPORTED = [
    ("plan", "translate this invoice into French"), ("plan", "what is the capital of Peru"), ("plan", "compose a poem about autumn"),
    ("notes", "convert miles into kilometres"), ("notes", "explain how vaccines work"), ("notes", "recommend a movie for tonight"),
]

# Requests worded unlike the operation's own `when` text (no content word shared with it) but a paraphrase, in different words, of one of its labeled
# `examples`: a request the TF-IDF wording arm can miss, that a meaning-based (labeled-example) search is meant to still find.
PARAPHRASE = [
    ("plan", "could you tell me what's lined up for me tomorrow", "events_on_day"),
    ("plan", "what have I got going on this friday", "events_on_day"),
    ("plan", "please don't let me forget to get the passport renewed", "create_task"),
    ("plan", "jot down that I need to call the plumber", "create_task"),
    ("plan", "what's left on my plate that I haven't finished yet", "open_tasks"),
    ("plan", "the plumbing job is all wrapped up now", "complete_task"),
    ("notes", "do any of my jottings bring up the topic of gardening", "search_notes"),
    ("notes", "let me see everything written under packing list", "read_note"),
    ("notes", "tack eggs onto the bottom of the shopping list", "append_note"),
]
# Unsupported requests worded unlike anything in either catalog, kept separate from UNSUPPORTED so this new group can be read on its own.
UNSUPPORTED_PARAPHRASE = [
    ("plan", "what's the exchange rate between dollars and euros today"),
    ("notes", "give me a limerick about the ocean"),
]


def main():
    catalogs = {"plan": PLAN, "notes": NOTES}
    cases = []
    for n, (system, request, name) in enumerate(SUPPORTED):
        cases.append({"id": f"muscle-memory-supported-{system}-{n}", "kind": "supported", "source": SOURCE,
                      "args": {"request": request, "operations": catalogs[system], "limit": 3}, "expect": name})
    for n, (system, request) in enumerate(UNSUPPORTED):
        cases.append({"id": f"muscle-memory-unsupported-{system}-{n}", "kind": "unsupported", "source": SOURCE,
                      "args": {"request": request, "operations": catalogs[system], "limit": 3}, "expect": None})
    for n, (system, request, name) in enumerate(PARAPHRASE):
        cases.append({"id": f"muscle-memory-paraphrase-{system}-{n}", "kind": "paraphrase", "source": SOURCE,
                      "args": {"request": request, "operations": catalogs[system], "limit": 3}, "expect": name})
    for n, (system, request) in enumerate(UNSUPPORTED_PARAPHRASE):
        cases.append({"id": f"muscle-memory-unsupported-paraphrase-{system}-{n}", "kind": "unsupported", "source": SOURCE,
                      "args": {"request": request, "operations": catalogs[system], "limit": 3}, "expect": None})
    (HERE / "cases.json").write_text(json.dumps(cases, indent=1) + "\n")
    print(len(cases), "cases")


if __name__ == "__main__":
    main()
