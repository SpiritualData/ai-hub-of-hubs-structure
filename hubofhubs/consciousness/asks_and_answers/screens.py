"""The screen of an act that is answered in words: ESOI's pieces as plain text in the approved layout, and as data (one entry for each thing shown, with its exact field).
The words, their order, the numbers and the letters are ESOI's; only the column the fields stand in is decided here. Standard library plus the hub and ``esoi``; no model call."""
import re
from dataclasses import replace
from typing import Any, Dict, List, Mapping, Sequence

WIDEST_ALIGNED = 100      # a longer line does not push the fields of its whole part further out: its own field follows it
GAP = 3
PARTS = ("answer", "before", "before_words", "words", "note")
ENTRY = ("heading", "group", "question", "answer", "before", "before_words", "words", "note", "origin", "certainty", "number", "letter", "field", "applied_id")
OF_ONE_LINE = ("answer-application-question", "carry-out", "look-back")      # acts about one line, named by the act


def screen_text(pieces: Sequence[Mapping[str, Any]]) -> str:
    """The pieces (``act.screen``) as text: one line for each, at most one empty line between them, and the fields of each part (from one heading to the next) in one column."""
    from esoi.structure.library_adoption.screen import columns, of_data, plain, spaced
    parts: List[List[Any]] = [[]]
    for empty, piece in spaced(of_data(pieces)):
        if piece.is_ == "heading" and parts[-1]:
            parts.append([])
        parts[-1].append((min(empty, 1), (plain([replace(piece, field="")]) or [""])[-1], piece.field))
    out: List[str] = []
    for part in parts:
        column = GAP + max((columns(line) for _, line, field in part if field and columns(line) <= WIDEST_ALIGNED), default=0)
        for empty, line, field in part:
            out += [""] * empty
            out.append(f"{line}{' ' * max(GAP, column - columns(line))}{field}" if field else line)
    return "\n".join(out)


def items_of(act: Mapping[str, Any]) -> List[Mapping[str, Any]]:
    """Every item the act carries that names its exact field."""
    found = [i for key in ("differs", "understood", "open", "items", "options") for i in act.get(key) or [] if isinstance(i, Mapping) and isinstance(i.get("field"), Mapping)]
    reasons = [{"field": o["reason_field"], "value": o[key], "applied_as": o.get("applied_as")} for o in act.get("options") or [] if isinstance(o, Mapping) and o.get("reason_field")
               for key in ("why", "first_if") if o.get(key)]      # why it comes first, or what would make it: a field of its own
    return [*found, *reasons]


def item_for(entry: Mapping[str, Any], shown_as: str, items: Sequence[Mapping[str, Any]]) -> Mapping[str, Any]:
    """The item an entry shows: the field printed behind it has to be the item's, and then its number, its answer and its line's letter pick among several."""
    from esoi.structure.library_adoption.exact_fields import capital, shown
    found = [i for i in items if shown_as in (shown(i["field"]), shown(i["field"], *i.get("also_fills", [])))]
    if str(entry.get("number") or "").isdigit():
        numbered = [i for i in items if str(i.get("number")) == entry["number"]]
        found = [i for i in found if i in numbered] or numbered or found
    for match in (lambda i: entry.get("answer") and capital(i.get("reads") or i.get("value") or "") == entry["answer"],
                  lambda i: entry.get("letter") and i.get("letter") == entry["letter"]):
        narrowed = [i for i in found if match(i)]
        found = narrowed or found
    lines = {i.get("applied_as") for i in items if entry.get("letter") and i.get("letter") == entry.get("letter")}
    narrowed = [i for i in found if i.get("applied_as") in lines]
    return (narrowed or found or [{}])[0]


def entries(act: Mapping[str, Any]) -> List[Dict[str, Any]]:
    """The screen as data, in its order: ``{heading, group, question, answer, before, before_words, words, note, origin, certainty, number, letter, field, applied_id}``,
    ``field`` being ``{type, id, field, part}`` of ESOI (None where a piece fills no field, such as the line that says how to reply)."""
    from esoi.structure.library_adoption.exact_fields import exact
    sure = exact("application", "certainty")["field"]      # ESOI's name of it, as its screen prints it
    items = items_of(act)
    heading = group = asked = ""
    out: List[Dict[str, Any]] = []
    printed: List[str] = []      # the field as it is printed behind each entry

    def add(shown_as: str = "", **given: Any) -> None:
        out.append({**dict.fromkeys(ENTRY, ""), "heading": heading, "group": group, "field": None, **given})
        printed.append(shown_as)

    for piece in act.get("screen") or []:
        kind, text, label = piece.get("is"), str(piece.get("text") or ""), str(piece.get("label") or "").rstrip(":")
        shown_as, number = str(piece.get("field") or ""), str(piece.get("number") or "").strip().rstrip(".")
        letter = re.match(r"About ([A-Z]+):", group)
        if kind == "heading":
            heading, group, asked = text, "", ""
        elif kind in ("group", "title"):
            group = text
        elif kind == "note":
            add(note=text)
        elif kind == "question":
            add(shown_as, question=text, number=number if number.isdigit() else "", letter=letter.group(1) if letter else "")
        elif kind == "suggestion" and text.startswith(f"{sure}:") and out:
            add(shown_as, question=sure, answer=text.partition(":")[2].strip(), letter=out[-1]["letter"])
        elif piece.get("column") == 8 and out and label in ("Answer", "Before", "Now", "From", "Needs", "Options"):      # beneath its question
            entry = out[-1]
            key = {"Answer": "answer", "Now": "answer", "Before": "before", "Needs": "note", "Options": "note"}.get(label)
            if label == "From":
                key = "before_words" if entry["before"] and not entry["answer"] else "words"
            entry[key] = text.strip('"') if label == "From" else text
        elif kind == "answer" and number.isdigit() and not label:      # one numbered option
            asked = ""
            add(shown_as, answer=text, number=number)
        else:
            asked = label or asked
            add(shown_as, question=asked, answer=text, letter=number if number.isalpha() else (letter.group(1) if letter else ""))
    for n, (entry, shown_as) in enumerate(zip(out, printed)):
        if not shown_as:
            continue
        if entry["question"] == sure and n and out[n - 1]["field"]:
            line = out[n - 1]["field"]
            entry["field"] = {"type": line["type"], "id": line["id"], "field": sure, "part": ""}
            continue
        item = item_for(entry, shown_as, items)
        if item:
            entry["field"] = dict(item["field"])
            entry["origin"], entry["certainty"] = item.get("origin") or "", item.get("certainty") or ""
            entry["letter"] = entry["letter"] or item.get("letter") or ""
    lines = {i["letter"]: i["applied_as"] for i in items if i.get("letter") and i.get("applied_as")}
    of_act = str(act.get("applied_id") or "") if act.get("kind") in OF_ONE_LINE else ""
    for entry, shown_as in zip(out, printed):
        item = item_for(entry, shown_as, items) if shown_as else {}
        entry["applied_id"] = str(item.get("applied_as") or "") or lines.get(entry["letter"]) or of_act
    return out
