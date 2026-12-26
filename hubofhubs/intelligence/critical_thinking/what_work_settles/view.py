"""Specifications as text a model reads: all of them while they are few, and the ones a request concerns when they are many. Rules only; no model is called here."""
from __future__ import annotations

import re
from typing import Any, Dict, List, Mapping, Sequence, Set, Tuple

Rows = Mapping[str, Mapping[str, Any]]
Tables = Mapping[str, Rows]
ALL_OF_IT = 14_000                # characters up to which everything specified is shown
CONCERNED = 6                     # solutions shown in full when there is more
NAMED = 60                        # further solutions that are only named, so that one that exists is not written again
STEPS = 12                        # further solutions of which the next open milestone is told
OPEN = "(not met yet"             # how a place tells a milestone that is still ahead (FolderSpecifications writes it so)
RETIRED = ("superseded", "contradicted", "expired")
#: What is shown of each kind, in this order: the column and what it is called. The first is what the specification says in one line.
SHOWN: Dict[str, Tuple[Tuple[str, str], ...]] = {
    "intents": (("vision_statement", ""), ("background", "background"), ("opportunities", "opportunities")),
    "problems": (("description", ""), ("who_has_it", "who has it"), ("significance", "why it matters"), ("constraints", "a solution has to")),
    "ideals": (("principle", ""), ("hints_of_measurement", "seen by")),
    "solutions": (("approach", ""), ("purpose", "purpose"), ("description", "description"), ("out_of_scope", "out of scope"), ("measures_of_success", "success is"), ("milestones", "milestones in order")),
    "implementations": (("description", ""), ("advantages", "for it"), ("disadvantages", "against it")),
    "metrics": (("purpose", ""), ("record", "")),
}
HEADINGS = {"intents": "INTENT", "problems": "PROBLEMS", "ideals": "IDEALS", "solutions": "SOLUTIONS", "implementations": "ALTERNATIVES", "metrics": "METRICS", "knowledge": "KNOWN AND DECIDED"}
ORDER = ("intents", "knowledge", "solutions", "ideals", "problems", "implementations", "metrics")


def linked(row: Mapping[str, Any], *columns: str) -> Set[str]:
    """The ids a row names in its link columns, whether they are a list or a ``;`` text."""
    found: Set[str] = set()
    for column in columns:
        value = row.get(column) or ()
        found |= {str(part).strip() for part in (value.split(";") if isinstance(value, str) else value) if str(part).strip()}
    return found


def one_line(value: Any) -> str:
    return " ".join(str(value or "").split())


def plain_line(value: Any) -> str:
    return one_line(value).rstrip(".").lower()


def live(rows: Rows) -> Dict[str, Mapping[str, Any]]:
    """The specifications in use."""
    return {ident: row for ident, row in rows.items() if not row.get("archived")}


def told(table: str, ident: str, row: Mapping[str, Any]) -> str:
    """One specification as one line, its id first so that a change can name it."""
    if table == "knowledge":
        status = one_line(row.get("status"))
        about = ", ".join(sorted(linked(row, "solution_ids")))
        held = f"NO LONGER HOLDS, replaced by {one_line(row.get('status_by')) or 'a later one'}: " if status in RETIRED else ""
        source = one_line(row.get("source"))
        kind = "said by them" if source.startswith("person:") else one_line(row.get("kind")) or "knowledge"      # what a person laid down is a rule to whoever works on, whatever ESOI's word for it: "assumption" reads as a doubt
        return f"- [{ident}] {held}{one_line(row.get('claim'))} ({kind}, about {about or 'everything'}; from {source or 'no source'})"
    parts = [f"{label}: {one_line(row.get(column))}" if label else one_line(row.get(column)) for column, label in SHOWN[table] if one_line(row.get(column))]
    of = one_line(row.get("solution_id")) if table == "implementations" else ""
    name = one_line(row.get("name"))
    chosen = " (the one in use)" if row.get("in_use") else ""
    return f"- [{ident}] {name}{f' (of {of})' if of else ''}{chosen}{': ' if name and parts else ''}{'. '.join(part.rstrip('.') for part in parts)}"


def written(tables: Tables, only: Mapping[str, Set[str]] | None = None) -> str:
    """The specifications as text, those of ``only`` when it is given."""
    blocks: List[str] = []
    success = {plain_line(row.get("measures_of_success")) for row in live(tables.get("solutions") or {}).values()}
    for table in ORDER:
        rows = {ident: row for ident, row in live(tables.get(table) or {}).items() if table != "metrics" or plain_line(row.get("purpose")) not in success}      # a metric that only says what success is was read with its solution
        lines = [told(table, ident, row) for ident, row in rows.items() if only is None or ident in only.get(table, set())]
        if lines:
            blocks.append(HEADINGS[table] + "\n" + "\n".join(lines))
    return "\n\n".join(blocks)


def concerned(tables: Tables, request: str) -> List[str]:
    """The solutions a request concerns, best first, found by ESOI's own search over the specifications."""
    from hubofhubs.intelligence.subconscious.relevant_solutions.network import SolutionNetwork
    keys = {"intents": "intent_id", "problems": "problem_id", "ideals": "ideal_id", "solutions": "solution_id", "implementations": "implementation_id", "metrics": "metric_id", "knowledge": "knowledge_id"}
    rows = {table: [{**{column: ";".join(map(str, value)) if isinstance(value, (list, tuple)) else str(value or "") for column, value in row.items()}, key: ident}
                    for ident, row in live(tables.get(table) or {}).items()] for table, key in keys.items()}
    network = SolutionNetwork.from_rows(rows)
    return [str(hit["id"] if "id" in hit else hit["solution_id"]) for hit in network.classify(request, limit=CONCERNED)]


def view_of(tables: Tables, request: str, room: int = ALL_OF_IT) -> str:
    """What the specifications hold for a request: everything while it fits in ``room``. Else the solutions it concerns with what is linked to them, in at most half of the room, then what is known, that
    of these solutions and what shares the request's words first and the newest before the older, and of the other solutions what comes next in them, or the name."""
    whole = written(tables)
    if len(whole) <= room:
        return whole
    solutions, everything = live(tables.get("solutions") or {}), live(tables.get("knowledge") or {})
    chosen = [sid for sid in concerned(tables, request) if sid in solutions]
    while True:
        rows = [solutions[sid] for sid in chosen]
        only = {"intents": set(live(tables.get("intents") or {})), "solutions": set(chosen),
                "problems": set().union(*(linked(row, "problem_ids") for row in rows)), "ideals": set().union(*(linked(row, "ideal_ids") for row in rows)),
                "implementations": {ident for ident, row in (tables.get("implementations") or {}).items() if row.get("solution_id") in chosen}}
        text = written(tables, only)
        if len(text) <= room // 2 or len(chosen) <= 1:
            break
        chosen = chosen[:-1]
    text = cut(text, room // 2)
    holds = {ident: row for ident, row in everything.items() if one_line(row.get("status")) not in RETIRED}
    return "\n\n".join(part for part in (text, known(holds, set(chosen), request, room - len(text)), others(solutions, chosen)) if part)


def known(rows: Rows, chosen: Set[str], request: str, room: int) -> str:
    """What is known, as much as fits: first what is about the chosen solutions, then what shares most words with the request, then the newest. It is said how much is left out."""
    asked = telling(request)
    ranked = sorted(enumerate(rows.items()), key=lambda at: (bool(linked(at[1][1], "solution_ids") & chosen), len(asked & telling(one_line(at[1][1].get("claim")))), at[0]), reverse=True)
    lines, left = [], room
    for _, (ident, row) in ranked:
        line = told("knowledge", ident, row)
        if len(line) >= left:
            break
        lines.append(line)
        left -= len(line) + 1
    out = len(ranked) - len(lines)
    return (HEADINGS["knowledge"] + "\n" + "\n".join(lines) + (f"\n({out} more are not shown here)" if out else "")) if lines else ""


def telling(text: str) -> Set[str]:
    """The longer words of a text by how they begin, so that a plural or a tense still matches."""
    return {word[:5] for word in re.findall(r"\w{4,}", text.lower())}


def cut(text: str, room: int) -> str:
    """The text up to the last whole line that fits, saying what was left out."""
    if len(text) <= room:
        return text
    kept = text[:room].rsplit("\n", 1)[0]
    return f"{kept}\n({text[len(kept):].count(chr(10))} more lines are not shown here)"


def comes_next(row: Mapping[str, Any]) -> str:
    """The first milestone of a solution that is not reached, without its number, or nothing where none is open."""
    found = [part for part in re.split(r"(?:^|\s)\d+\. ", one_line(row.get("milestones"))) if OPEN in part]
    return found[0].strip() if found else ""


def others(solutions: Rows, chosen: Sequence[str]) -> str:
    """The solutions that are not shown in full: what comes next in each, since a request seldom says that itself, and the rest by name."""
    rest = [sid for sid in solutions if sid not in chosen]
    first = [(sid, step) for sid in rest if (step := comes_next(solutions[sid]))][:STEPS]
    named = [f"[{sid}] {one_line(solutions[sid].get('name'))}" for sid in rest if sid not in {ident for ident, _ in first}]
    more = f", and {len(named) - NAMED} more" if len(named) > NAMED else ""
    steps = "WHAT COMES NEXT IN THE OTHER SOLUTIONS\n" + "\n".join(f"- [{sid}] {one_line(solutions[sid].get('name'))}: {step}" for sid, step in first) if first else ""
    return "\n\n".join(part for part in (steps, f"ALSO SPECIFIED, by name only: {', '.join(named[:NAMED])}{more}" if named else "") if part)
