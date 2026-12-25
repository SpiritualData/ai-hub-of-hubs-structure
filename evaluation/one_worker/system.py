"""A small in-memory system for trying the one worker: invented records, one closed operation, one read that fails, and a log too long to hold in mind."""
from __future__ import annotations

from typing import Any, Mapping

from hubofhubs.body.hands.system_operations.words import Operation, Passage, Receipt


def texts(**properties: str) -> Mapping[str, Any]:
    return {"type": "object", "properties": {name: {"type": "string", "description": what} for name, what in properties.items()}, "required": list(properties)}


OPERATIONS = (
    Operation("read_calendar", "Their calendar events are read."),
    Operation("read_lists", "Their lists and the items on them are read."),
    Operation("read_notes", "Their notes are read."),
    Operation("read_mail", "Their mail is read."),
    Operation("read_sales_log", "Every sale of their shop is read."),
    Operation("read_attachment", "The text of a file they attached is read.", inputs=texts(name="the file's name")),
    Operation("search_web", "The web is searched.", serves="questions about the world as it is now", not_for="their own records", inputs=texts(query="what to search for")),
    Operation("recommend_next", "What they should do next is worked out from their deadlines and goals.", serves="what to do next, or how to reach something",
              inputs={"type": "object", "properties": {"toward": {"type": "string", "description": "what they want to reach, when they said"}}}),
    Operation("add_to_list", "The item is on the list.", inputs=texts(list="the list's name", item="the item"), effect="adds"),
    Operation("move_event", "The event is on the new date.", inputs=texts(event="the event's title", date="the new date, YYYY-MM-DD"), effect="changes"),
    Operation("create_event", "A new event is on the calendar.", inputs=texts(title="the title", date="YYYY-MM-DD", time="HH:MM"), effect="adds"),
    Operation("add_note", "A note is kept.", inputs=texts(text="the note"), effect="adds"),
    Operation("send_email", "An email is sent.", effect="sends", open=False, closed_because="no mail account is allowed to send for you yet"),
)


def passage(text: str, where: str, open_to_all: bool = True) -> Passage:
    return Passage(text, where=where, written_by="Sam", open_to_all=open_to_all)


READS = {
    "read_calendar": (passage("Dentist, Tuesday 2026-03-03 10:00", "Calendar"), passage("Product launch review, 2026-03-05 14:00, with Priya", "Calendar"),
                      passage("Tax return due 2026-03-06", "Calendar")),
    "read_lists": (passage("Shopping: rice, coffee", "Lists"), passage("This week: finish the pricing page (due 2026-03-04)", "Lists")),
    "read_notes": (passage("The product launch is on 12 March. Priya owns it.", "Launch plan"),
                   passage("Next week I see the therapist about the anxiety on Monday.", "Private journal", False),
                   passage("Next week the team offsite is on Wednesday.", "Team notes")),
}
WEB = (passage("Python 3.14.0 was released on 7 October 2025 and is the newest feature series. https://www.python.org/downloads/", "python.org"),)
FILE = passage("Quarterly summary. Revenue rose to 48,200 from 41,000. Two new customers joined. The main risk is a single supplier.", "report.txt")


def sales() -> tuple:
    """A long log with one sale far above the others, near the end."""
    rows = [passage(f"Sale {n}: customer C{n % 37}, {20 + n * 7 % 180} dollars, on 2026-02-{1 + n % 27:02d}, paid by card, shipped by ground post.", "Sales log")
            for n in range(1, 1201)]
    rows[1111] = passage("Sale 1112: customer C9, 9,480 dollars, on 2026-02-17, paid by bank transfer, shipped by courier.", "Sales log")
    return tuple(rows)


class MemorySystem:
    """The system, with what was changed in it."""

    def __init__(self):
        self.changes = []

    def offered(self, request="", person="", subject=""):
        return OPERATIONS

    def carry_out(self, name, inputs, person="", subject=""):
        if name in READS:
            return Receipt(name, "done", passages=READS[name])
        if name == "read_mail":
            return Receipt(name, "failed", why="the mail service did not respond")
        if name == "read_sales_log":
            return Receipt(name, "done", passages=sales(), total=1200)
        if name == "read_attachment":
            return Receipt(name, "done", passages=(FILE,)) if inputs.get("name") == "report.txt" else Receipt(name, "failed", why="no file of that name arrived")
        if name == "search_web":
            return Receipt(name, "done", passages=WEB)
        if name == "recommend_next":
            return Receipt(name, "done", said="Finish the pricing page first: it is due 2026-03-04, before the launch review on 2026-03-05.")
        self.changes.append((name, dict(inputs)))
        said = {"add_to_list": "Added to {list}: {item}.", "move_event": "{event} is now on {date}.",
                "create_event": "{title} is on your calendar on {date} at {time}.", "add_note": "Your note is kept: {text}"}[name]
        return Receipt(name, "done", "changes", said=said.format(**inputs))
