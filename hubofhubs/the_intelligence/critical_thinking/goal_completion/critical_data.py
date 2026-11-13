"""Critical data: what a request's answer depends on, declared as structure and checked against what the run consulted.

A request is answerable only if the data that decides it was read. The Mind's planner declares that dependency as a list of items, each a source the answer depends on
(``source``: an id the consumer's context offers, ``query``: what to look for in it, ``why``: one line); the run's own record then marks each item ``consulted`` (true when the
source's content was in the context the answer was written from, or was read in the turn) or not. Goal Completion treats an item that was declared and not consulted as a route
that was never tried: the goal is not met, and the stop decision continues with that named source. An item that was tried and could not be read (``unreadable``) is not an excuse to
guess: the answer says it could not read it, and the person is told. A request that declares nothing is unchanged, and so is a request whose declared items were all consulted.

Nothing here reads the words of a request or of an answer. ``answers_request`` is a separate structured fact: whether the outcome addresses what the person asked, as judged by the
checking step (one verdict, never inferred here); ``False`` is not met, ``None`` or absent leaves the goal as it was. Standard library only."""
from __future__ import annotations

from typing import Any, Dict, List, Mapping


def declared(raw: Any) -> List[Dict[str, Any]]:
    """The usable items of a declaration: mappings with a ``source``, each once, in the order declared; anything else is dropped."""
    out: List[Dict[str, Any]] = []
    seen = set()
    for item in raw if isinstance(raw, (list, tuple)) else ():      # anything but a list is malformed and never blocks
        if isinstance(item, str):
            item = {"source": item}
        if not isinstance(item, Mapping):
            continue
        source = str(item.get("source") or "").strip()
        if not source or source in seen:
            continue
        seen.add(source)
        out.append({"source": source, "query": str(item.get("query") or "").strip(), "why": str(item.get("why") or "").strip(),
                    "consulted": item.get("consulted") is True, "unreadable": bool(item.get("unreadable"))})
    return out


def unread(raw: Any) -> List[Dict[str, Any]]:
    """The declared items that were not consulted."""
    return [item for item in declared(raw) if not item["consulted"]]


def unread_sources(raw: Any) -> List[str]:
    return [item["source"] for item in unread(raw)]


def reason_unread(raw: Any) -> str:
    """The plain reason a goal is not met while a declared dependency is unread."""
    items = unread(raw)
    return ("the answer depends on data that was not consulted: " + "; ".join(i["source"] + (f" ({i['why']})" if i["why"] else "") for i in items)
            + "; read it before calling the goal met")
