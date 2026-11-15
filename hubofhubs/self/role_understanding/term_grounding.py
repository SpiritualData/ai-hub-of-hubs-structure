"""Terms the person names: each name in a request (an acronym such as one of the hub's own, or a name a consumer's glossary holds) is placed before anything
is answered, from the glossary first and then from the files the system can read (the working folder, the folders above it and the repositories beside it),
never from a guess. A name nothing placed is reported as not grounded, so the answer cannot treat it as understood and Goal Completion does not call
the goal met on a reply that guesses or asks what the name stands for while the files were never searched.

Reading the person's words for names is a shape test only (a run of capitals, or a word the glossary lists); what a name stands for is read from a
source, never decided from the shape. Standard library only; no environment reads, no consumer import, no model call."""
from __future__ import annotations

import csv
import os
import re
import time
from pathlib import Path
from typing import Any, Dict, Iterable, List, Mapping, Optional, Sequence

HERE = Path(__file__).resolve().parent
GLOSSARY_FILE = HERE / "glossary.csv"
WELL_KNOWN_FILE = HERE / "well_known_terms.csv"

NAME_SHAPE = re.compile(r"\b[A-Z][A-Z0-9]{1,9}\b")
WORD = re.compile(r"[A-Za-z][A-Za-z0-9]*")
TEXT_SUFFIXES = (".md", ".txt", ".rst")
SKIP_DIRS = frozenset({"node_modules", "venv", ".venv", "site-packages", "__pycache__", "backup", "archive", "archives", "recovered", "data", "logs", "scratch",
                       "build", "dist", "worktrees", "wiki", "jdk"})
SMALL_WORDS = frozenset({"of", "the", "and", "that", "to", "for", "a", "an", "in", "on", "with", "by"})
PRIORITY_NAMES = ("readme", "claude", "folder_map", "glossary", "index")
LEVELS_UP = 5            # folders above the working folder that are searched
DEPTH_DOWN = 3           # how far below each searched folder the search goes
MAX_FILES = 2500         # files read in one search
MAX_FILE_BYTES = 300_000
MAX_SECONDS = 4.0
PASSAGE_CHARS = 3200


def read_rows(path: Path) -> List[Dict[str, str]]:
    try:
        with open(path, encoding="utf-8", newline="") as handle:
            return [dict(row) for row in csv.DictReader(handle)]
    except OSError:
        return []


def hub_glossary() -> List[Dict[str, str]]:
    """The hub's own names (``glossary.csv`` beside this module): term, expansion, meaning and where the record comes from."""
    return read_rows(GLOSSARY_FILE)


def well_known() -> frozenset:
    """Names every reader and model already knows (``well_known_terms.csv``): a name of this list is not looked up, as nothing is learned by searching for it."""
    return frozenset(row["term"].strip().lower() for row in read_rows(WELL_KNOWN_FILE) if row.get("term"))


def glossary_index(extra: Iterable[Mapping[str, Any]] = ()) -> Dict[str, Dict[str, str]]:
    """Every glossary row by lowercase term; a consumer's rows (``extra``) win over the hub's."""
    rows: Dict[str, Dict[str, str]] = {}
    for row in [*hub_glossary(), *[{k: str(v) for k, v in dict(r).items()} for r in extra]]:
        term = str(row.get("term") or "").strip()
        if term:
            rows[term.lower()] = {key: str(row.get(key) or "") for key in ("term", "expansion", "meaning", "source")}
    return rows


def names_in(request: str, glossary: Mapping[str, Any]) -> List[str]:
    """The names a request holds: each run of capitals that is not well known, and each word the glossary lists (an acronym in any case, a plain word as written), once, in the order they appear."""
    known = well_known()
    found: List[str] = []
    seen = set()
    for match in re.finditer(r"[A-Za-z][A-Za-z0-9]*", request or ""):
        word = match.group(0)
        key = word.lower()
        row = glossary.get(key)
        listed = row is not None and (word == row.get("term") or str(row.get("term") or "").isupper())      # an acronym of the glossary matches in any case; a plain word only as written
        shaped = bool(NAME_SHAPE.fullmatch(word)) and key not in known
        if (listed or shaped) and key not in seen:
            seen.add(key)
            found.append(word)
    return found


def initials_spell(words: Sequence[str], letters: str) -> bool:
    """Whether the words' first letters spell ``letters`` in order, a small word (of, the, that, ...) being allowed to add no letter."""
    if not letters:
        return not words or all(w.lower() in SMALL_WORDS for w in words)
    if not words:
        return False
    head, tail = words[0], words[1:]
    if head[:1].lower() == letters[0].lower() and initials_spell(tail, letters[1:]):
        return True
    return head.lower() in SMALL_WORDS and initials_spell(tail, letters)


def expansion_before(text: str, term: str) -> str:
    """The words that spell ``term`` and stand just before ``(term)`` or ``term:`` in the text, or the empty string."""
    for match in re.finditer(r"\(\s*" + re.escape(term) + r"\s*\)|\b" + re.escape(term) + r"\s*:", text):
        before = re.findall(r"[A-Za-z][A-Za-z0-9'&-]*", text[max(0, match.start() - 120):match.start()])[-9:]
        for size in range(len(term), len(before) + 1):
            if initials_spell(before[-size:], term):
                return " ".join(before[-size:])
    return ""


def expansion_after(text: str, term: str) -> str:
    """The words that spell ``term`` after ``term:`` or ``term stands for``, or the empty string."""
    for match in re.finditer(r"\b" + re.escape(term) + r"\s*(?::|stands for|\(|is short for)\s*", text):
        after = re.findall(r"[A-Za-z][A-Za-z0-9'&-]*", text[match.end():match.end() + 120])[:9]
        for size in range(len(after), 0, -1):
            if initials_spell(after[:size], term):
                return " ".join(after[:size])
    return ""


def definition_in(text: str, term: str) -> Optional[Dict[str, str]]:
    """What a text says the term stands for, with the passage that says it, or None when the text does not define it."""
    if not re.search(r"\b" + re.escape(term) + r"\b", text):
        return None
    expansion = expansion_before(text, term) or expansion_after(text, term)
    if not expansion:
        return None
    mark = re.search(r"\(\s*" + re.escape(term) + r"\s*\)|\b" + re.escape(term) + r"\s*(?::|stands for|is short for)", text)
    at = mark.start() if mark else 0
    start = text.rfind("\n\n", 0, at) + 1 if at > 0 else 0
    passage = text[start:start + PASSAGE_CHARS].strip()
    return {"expansion": expansion, "passage": passage}


def walk(root: Path, depth: int, started: float, seen: set, left: Optional[List[str]] = None, seconds: float = MAX_SECONDS) -> Iterable[Path]:
    """Text files under ``root`` to ``depth`` folders down, shallow first, skipping hidden, vendored and archived folders. When the time budget cuts the walk, the folders
    not yet read are appended to ``left`` (the part that was not searched)."""
    level = [root]
    for _ in range(depth + 1):
        later: List[Path] = []
        for at, folder in enumerate(level):
            if time.monotonic() - started > seconds:
                if left is not None:
                    left.extend(str(f) for f in level[at:] + later)
                return
            try:
                entries = sorted(os.scandir(folder), key=lambda e: (not e.name.lower().startswith(PRIORITY_NAMES), e.name))
            except OSError:
                continue
            for entry in entries:
                try:
                    if entry.is_dir(follow_symlinks=False):
                        if not entry.name.startswith(".") and entry.name not in SKIP_DIRS and not entry.name.startswith("archive"):
                            later.append(Path(entry.path))
                    elif entry.name.lower().endswith(TEXT_SUFFIXES) and entry.path not in seen:
                        seen.add(entry.path)
                        yield Path(entry.path)
                except OSError:
                    continue
        level = later


def search_roots(folder: str, levels_up: int = LEVELS_UP) -> List[Path]:
    """The working folder, then the folders above it (a bounded number), so a name defined in a parent's guide or in a repository beside the work is found."""
    start = Path(folder).resolve()
    roots = [start]
    for parent in list(start.parents)[:levels_up]:
        if parent == Path(parent.anchor) or parent == Path.home():
            break
        roots.append(parent)
    return roots


def definition_score(text: str, term: str, path: Path) -> int:
    """How plainly a file defines the term: a sentence that says the term is something outranks a bare mention beside the expansion, and a README outranks other files."""
    says_is = bool(re.search(r"\(\s*" + re.escape(term) + r"\s*\)\s+(?:is|are)\b|\b" + re.escape(term) + r"\s+(?:is|are|stands for)\b", text))
    return (2 if says_is else 0) + (1 if path.name.lower().startswith("readme") else 0)


def search_files(term: str, folder: str, seconds: float = MAX_SECONDS, levels_up: int = LEVELS_UP, depth_down: int = DEPTH_DOWN) -> Dict[str, Any]:
    """The bounded search of the files for a definition of ``term``: ``{found, complete, unsearched}``. ``found`` is the best definition (``expansion``, ``passage``,
    ``source``) or None; shallow folders go first and a README that says what the term is ends the search. ``complete`` is False when the time or file budget cut the
    search, and ``unsearched`` then names the folders not read, because a search that was cut short is not evidence that nothing defines the term."""
    if not folder or not Path(folder).is_dir():
        return {"found": None, "complete": True, "unsearched": []}
    started, seen, read, left = time.monotonic(), set(), 0, []
    best: Optional[Dict[str, str]] = None
    best_score = -1
    for root in search_roots(folder, levels_up):
        for path in walk(root, depth_down, started, seen, left, seconds):
            if read >= MAX_FILES:
                left.append(str(path.parent))
                return {"found": best, "complete": False, "unsearched": list(dict.fromkeys(left))[:8]}
            try:
                if path.stat().st_size > MAX_FILE_BYTES:
                    continue
                text = path.read_text(encoding="utf-8", errors="replace")
            except OSError:
                continue
            read += 1
            found = definition_in(text, term)
            if found is None:
                continue
            found["source"] = str(path)
            score = definition_score(text, term, path)
            if score > best_score:
                best, best_score = found, score
            if best_score >= 3:
                return {"found": best, "complete": True, "unsearched": []}
        if left:
            return {"found": best, "complete": False, "unsearched": list(dict.fromkeys(left))[:8]}
    return {"found": best, "complete": True, "unsearched": []}


def ground_terms(request: str, folder: str = "", glossary: Iterable[Mapping[str, Any]] = (), search: bool = True, seconds: float = MAX_SECONDS,
                 levels_up: int = LEVELS_UP, depth_down: int = DEPTH_DOWN) -> List[Dict[str, Any]]:
    """One record per name in the request: ``term``, ``grounded``, ``expansion``, ``meaning``, ``passage``, ``source`` and ``basis`` (``glossary``, ``files`` or
    ``none``). A name the glossary lists is placed from it; any other name is searched for in the readable files (``search``), and a name nothing defined is
    ``grounded: False`` with ``basis: none``, which the answer and Goal Completion treat as not understood."""
    index = glossary_index(glossary)
    records: List[Dict[str, Any]] = []
    for name in names_in(request, index):
        row = index.get(name.lower())
        if row is not None:
            records.append({"term": name, "grounded": True, "expansion": row["expansion"], "meaning": row["meaning"], "passage": "", "source": row["source"],
                            "basis": "glossary"})
            continue
        searched = search_files(name, folder, seconds, levels_up, depth_down) if search else {"found": None, "complete": True, "unsearched": []}
        found = searched["found"]
        if found is not None:
            records.append({"term": name, "grounded": True, "expansion": found["expansion"], "meaning": "", "passage": found["passage"],
                            "source": found["source"], "basis": "files", "complete": True, "unsearched": []})
        else:
            records.append({"term": name, "grounded": False, "expansion": "", "meaning": "", "passage": "", "source": "", "basis": "none",
                            "complete": bool(searched["complete"]), "unsearched": list(searched["unsearched"])})
    return records


def ungrounded(terms: Iterable[Mapping[str, Any]]) -> List[str]:
    """The names no source placed."""
    return [str(t.get("term")) for t in terms or () if isinstance(t, Mapping) and t.get("grounded") is False]


def term_lines(terms: Iterable[Mapping[str, Any]]) -> List[str]:
    """One plain line per placed name (what it stands for, where that is written, and the passage) and one per name nothing placed, for the view the planner reads."""
    lines: List[str] = []
    for t in terms or ():
        name = str(t.get("term") or "")
        if t.get("grounded"):
            said = " ".join(x for x in (str(t.get("expansion") or ""), str(t.get("meaning") or "")) if x)
            passage = " ".join(str(t.get("passage") or "").split())
            where = str(t.get("source") or "")
            scope = f" Scope any search for more about it to {Path(where).parent}, never the whole tree." if t.get("basis") == "files" and where else ""
            lines.append(f"{name} stands for: {said}. Source: {where or 'the glossary'}.{scope}" + (f" {passage}" if passage else ""))
        elif t.get("complete") is False:
            left = ", ".join(str(x) for x in t.get("unsearched") or ()) or "part of the readable files"
            lines.append(f"{name} was not found, but the search was cut short before it reached: {left}. That is not evidence that nothing defines it: search those folders next.")
        else:
            lines.append(f"{name} is not defined in the glossary or in the files that could be read here. Do not guess what it stands for; say so and ask.")
    return lines
