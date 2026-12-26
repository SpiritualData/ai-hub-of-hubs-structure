"""Brief a worker session: the words a worker session is handed (its rules of work, a message to continue, finish or wrap up, a standards text), formed from records.

A brief asks no question and reads no reply, so the question and the standard reply of the core's ``render`` do not apply to it; the rest of the core's contract does:
the brief is the application of the prompt solution ``brief-a-worker-session``, no wording of it is written in code, and a change to a rule is a change to a record.

The records are the ``override`` rows of ``knowledge.csv`` whose context starts with ``part:``. One row is one line of a brief:

    part:<name>[;if:<option>][;unless:<option>][;gap]

``<name>`` is the part (``frame_rules``, ``finish_message``), a row with ``if:<option>`` is used only when the caller gives that option, a row with ``unless:<option>``
only when it does not (several of each may be given), and ``gap`` puts a blank line before the row's line (the rows of a part are joined with one newline otherwise).
Rows of a part are taken in the order of their ids. A value goes into a line where it names itself in braces, and only a name the solution's row declares as an input
may be given or used: a missing, an undeclared and an unused value fail loudly, so a brief never goes out with a ``{name}`` left in it. Standard library and ``esoi`` (the
hub's own records of the brief live in this folder; a consumer adds its own folder with ``records``)."""
import csv
import re
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path
from typing import Any, Dict, List, Mapping, Optional, Sequence, Tuple

from esoi import implementation

BRIEF_SOLUTION = "brief-a-worker-session"
FOLDER = Path(__file__).resolve().parent
PART_PREFIX = "part:"
OVERRIDE = "override"
SLOT_LINE = re.compile(r"^\s*([A-Za-z_][A-Za-z0-9_]*)\s*\(")
PLACEHOLDER = re.compile(r"\{([A-Za-z_][A-Za-z0-9_]*)\}")


class BriefError(ValueError):
    """A part that is not recorded, an option no row of the part knows, or a value that is missing, undeclared or unused."""


@dataclass(frozen=True)
class Line:
    """One recorded line of a part: its row id, its text, the options it needs (``needs``) and the ones that rule it out (``barred``), and whether a blank line goes before it."""
    id: str
    part: str
    text: str
    needs: Tuple[str, ...] = ()
    barred: Tuple[str, ...] = ()
    gap: bool = False

    def applies(self, options: Sequence[str]) -> bool:
        return all(o in options for o in self.needs) and not any(o in options for o in self.barred)


@dataclass(frozen=True)
class RenderedBrief:
    """A formed brief: its ``text``, the ``part`` and ``options`` it was formed for, the ``values`` put in and the ids of the recorded ``lines`` it holds."""
    text: str
    part: str
    options: Tuple[str, ...]
    values: Tuple[Tuple[str, str], ...]
    lines: Tuple[str, ...]

    def __str__(self) -> str:
        return self.text


def parse_context(context: str) -> Optional[Tuple[str, Tuple[str, ...], Tuple[str, ...], bool]]:
    """``(part, needs, barred, gap)`` of a row context, or None when the context is not a part's."""
    pieces = [p.strip() for p in str(context or "").split(";") if p.strip()]
    if not pieces or not pieces[0].startswith(PART_PREFIX):
        return None
    needs, barred, gap = [], [], False
    for piece in pieces[1:]:
        if piece == "gap":
            gap = True
        elif piece.startswith("if:"):
            needs.append(piece[3:].strip())
        elif piece.startswith("unless:"):
            barred.append(piece[7:].strip())
        else:
            raise BriefError(f"context {context!r}: {piece!r} is not if:<option>, unless:<option> or gap")
    return pieces[0][len(PART_PREFIX):].strip(), tuple(needs), tuple(barred), gap


def read_rows(path: Path) -> List[Dict[str, str]]:
    if not path.is_file():
        return []
    csv.field_size_limit(2 ** 30)
    with open(path, newline="", encoding="utf-8") as handle:
        return [dict(r) for r in csv.DictReader(handle)]


def inputs_of(row: Mapping[str, Any]) -> Tuple[str, ...]:
    """The input names a solution row declares in its Inputs cell (one ``name (what it means)`` per line)."""
    found = (SLOT_LINE.match(line) for line in str(row.get("inputs") or "").splitlines())
    return tuple(m.group(1) for m in found if m)


def lines_in(rows: Any, solution_id: str) -> List[Line]:
    """The recorded lines of ``solution_id`` among knowledge ``rows``: the active override rows whose context starts with ``part:``. A solution that has one forms briefs."""
    lines: List[Line] = []
    for row in rows:
        ids = [i for i in str(row.get("solution_ids") or "").split(";") if i]
        parsed = parse_context(row.get("context", "")) if row.get("kind") == OVERRIDE else None
        if parsed is None or solution_id not in ids or str(row.get("status") or "active").strip() != "active":
            continue
        part, needs, barred, gap = parsed
        lines.append(Line(str(row["knowledge_id"]), part, str(row.get("claim") or ""), needs, barred, gap))
    return lines


@lru_cache(maxsize=None)
def folder_records(folder: str, solution_id: str) -> Tuple[Tuple[Line, ...], Tuple[str, ...]]:
    """The recorded lines of ``solution_id`` in one folder (rows of ``knowledge.csv``) and the inputs its row in ``solutions.csv`` there declares."""
    lines = lines_in(read_rows(Path(folder) / "knowledge.csv"), solution_id)
    declared: Tuple[str, ...] = ()
    for row in read_rows(Path(folder) / "solutions.csv"):
        if row.get("solution_id") == solution_id:
            declared = inputs_of(row)
    return tuple(lines), declared


def folders_of(records: Any) -> Tuple[str, ...]:
    """The folders read: the hub's own (this folder) and, when ``records`` is a folder or a list of folders, those too, so a consumer's lines add to the hub's."""
    if records is None:
        return (str(FOLDER),)
    given = [records] if isinstance(records, (str, Path)) else list(records)
    return (str(FOLDER), *[str(Path(g)) for g in given if str(Path(g)) != str(FOLDER)])


def lines_of(records: Any, solution_id: str) -> Tuple[Dict[str, List[Line]], Tuple[str, ...]]:
    """``({part: its lines in id order}, declared input names)`` of ``solution_id``, over the hub's folder and the consumer folders given."""
    parts: Dict[str, List[Line]] = {}
    declared: List[str] = []
    for folder in folders_of(records):
        lines, names = folder_records(folder, solution_id)
        for line in lines:
            parts.setdefault(line.part, []).append(line)
        declared += [n for n in names if n not in declared]
    return {p: sorted(ls, key=lambda x: x.id) for p, ls in parts.items()}, tuple(declared)


def render_brief(records: Any, solution_id: str, part: str, values: Optional[Mapping[str, Any]] = None, options: Sequence[str] = ()) -> RenderedBrief:
    """The brief of ``part`` for ``solution_id`` with the ``options`` that apply and the named ``values``, formed from the recorded lines. ``records`` is None for the
    hub's own lines or a folder (or folders) of a consumer whose lines are added."""
    parts, declared = lines_of(records, solution_id)
    if part not in parts:
        raise BriefError(f"{solution_id!r} records no part {part!r}; its parts are {sorted(parts)}")
    options = tuple(dict.fromkeys(options))
    known = {o for line in parts[part] for o in line.needs + line.barred}
    if set(options) - known:
        raise BriefError(f"part {part!r} knows no option {sorted(set(options) - known)}; its options are {sorted(known)}")
    given = {k: ("" if v is None else str(v)) for k, v in (values or {}).items()}
    if set(given) - set(declared):
        raise BriefError(f"{solution_id!r} declares no input {sorted(set(given) - set(declared))}; its inputs are {sorted(declared)}")
    used = [line for line in parts[part] if line.applies(options)]
    if not used:
        raise BriefError(f"part {part!r} has no line for the options {list(options)}")
    wanted = {name for line in used for name in PLACEHOLDER.findall(line.text) if name in declared}
    if wanted - set(given):
        raise BriefError(f"part {part!r} needs the values {sorted(wanted - set(given))}")
    if set(given) - wanted:
        raise BriefError(f"part {part!r} has no place for the values {sorted(set(given) - wanted)}")
    text = ""
    for n, line in enumerate(used):
        body = PLACEHOLDER.sub(lambda m: given[m.group(1)] if m.group(1) in given else m.group(0), line.text)
        text += body if n == 0 else ("\n\n" if line.gap else "\n") + body
    return RenderedBrief(text, part, options, tuple(sorted(given.items())), tuple(line.id for line in used))


def brief_text(part: str, values: Optional[Mapping[str, Any]] = None, options: Sequence[str] = (), records: Any = None) -> str:
    """The text of a part of the hub's own brief (``render_brief`` for ``brief-a-worker-session``, as plain text)."""
    return render_brief(records, BRIEF_SOLUTION, part, values, options).text


def brief_options(part: str, records: Any = None) -> Tuple[str, ...]:
    """The options the lines of a part of the brief know, in the order of its lines."""
    parts, _ = lines_of(records, BRIEF_SOLUTION)
    return tuple(dict.fromkeys(o for line in parts.get(part, ()) for o in line.needs + line.barred))


def check_records(records: Any = None, solution_id: str = BRIEF_SOLUTION) -> List[str]:
    """What is wrong with the recorded lines of a brief solution, without a model: a placeholder that is not a declared input, a declared input no line uses, a
    part with no line free of options, and two rows with one id. Empty means the records are sound."""
    return line_problems(*lines_of(records, solution_id))


def line_problems(parts: Mapping[str, Sequence[Line]], declared: Sequence[str]) -> List[str]:
    """What is wrong with lines already read (``check_records`` says what is looked for)."""
    problems: List[str] = []
    seen: Dict[str, int] = {}
    for part, lines in parts.items():
        for line in lines:
            seen[line.id] = seen.get(line.id, 0) + 1
    problems += [f"row id {i} is recorded {n} times" for i, n in sorted(seen.items()) if n > 1]
    used = {name for lines in parts.values() for line in lines for name in PLACEHOLDER.findall(line.text) if name in declared}
    problems += [f"input {n!r} is declared and no line uses it" for n in declared if n not in used]
    return problems


@implementation(BRIEF_SOLUTION, "recorded_lines")
class RecordedLines:
    """Forms a worker session's brief from the recorded lines of the part asked for, the options that apply and the named values; a consumer's own folder adds its lines."""
    REQUIRES = ()

    def __init__(self, records: Any = None):
        self.records = records

    def render(self, part: str, values: Optional[Mapping[str, Any]] = None, options: Sequence[str] = ()) -> RenderedBrief:
        return render_brief(self.records, BRIEF_SOLUTION, part, values, options)
