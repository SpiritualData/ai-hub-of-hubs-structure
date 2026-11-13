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


# --- the two small judgments that fill the structure: what the request depends on, and whether the outcome addresses it -------------------------------------------------
# Each is ONE narrow question to the fast tier (``ask`` takes a prompt and returns text), answered as JSON the code parses: the model's words are never matched against anything.
# A failed call or an unusable reply is "not judged" (``None`` or no declaration), never a verdict, so an outage cannot make a goal met or unmet.

DECLARE_PROMPT = """A person asked: {request}

These sources are available. A source is DEPENDED ON only when the request cannot be answered correctly without reading it; a source that is merely related, or that the request does not need, is not.
{menu}

Reply with JSON only: {{"depends_on": [<ids of the sources the request depends on, from the list, possibly none>]}}. Never use em dashes."""

JUDGE_PROMPT = """A person asked for this (the request as understood): {request}

The reply written for them:
{answer}

Does the reply itself answer what was asked, rather than something nearby (general figures, a different question, or a deflection)? Judge only whether it addresses the request; do not judge whether its facts are true.
Reply with JSON only: {{"answers_request": true or false, "missing": "<when false: what the request asked for that the reply does not give, one short sentence; else empty>"}}. Never use em dashes."""


def parsed(reply: Any) -> Dict[str, Any]:
    """The JSON object in a model's reply, or an empty mapping."""
    import json
    text = str(reply or "")
    start, end = text.find("{"), text.rfind("}")
    if start < 0 or end <= start:
        return {}
    try:
        value = json.loads(text[start:end + 1])
    except ValueError:
        return {}
    return value if isinstance(value, dict) else {}


def declare(request: str, menu: Any, ask: Any) -> List[Dict[str, Any]]:
    """The items of ``menu`` (mappings with ``id`` and ``what``) the request depends on, as declared items (not yet consulted). No menu means nothing is asked and nothing is declared."""
    items = [m for m in (menu if isinstance(menu, (list, tuple)) else ()) if isinstance(m, Mapping) and str(m.get("id") or "").strip()]
    if not items or not str(request or "").strip():
        return []
    listing = "\n".join(f"- {m['id']}: {str(m.get('what') or '').strip()}" for m in items)
    try:
        said = parsed(ask(DECLARE_PROMPT.format(request=str(request).strip()[:1500], menu=listing)))
    except Exception:  # noqa: BLE001 -- an outage declares nothing; the answer check still runs
        return []
    chosen = said.get("depends_on")
    known = {str(m["id"]): m for m in items}
    out: List[Dict[str, Any]] = []
    for source in chosen if isinstance(chosen, list) else ():
        if str(source) in known and str(source) not in {o["source"] for o in out}:
            out.append({"source": str(source), "why": str(known[str(source)].get("what") or "").strip(), "consulted": False, "unreadable": False})
    return out


def judge_answer(request: str, answer: str, ask: Any) -> Dict[str, Any]:
    """``{"answers_request": True | False | None, "missing": str}``: whether the reply addresses the request. ``None`` when the call failed or the reply was unusable."""
    if not str(answer or "").strip() or not str(request or "").strip():
        return {"answers_request": None, "missing": ""}
    try:
        said = parsed(ask(JUDGE_PROMPT.format(request=str(request).strip()[:1500], answer=str(answer).strip()[:3000])))
    except Exception:  # noqa: BLE001
        return {"answers_request": None, "missing": ""}
    flag = said.get("answers_request")
    return {"answers_request": flag if isinstance(flag, bool) else None, "missing": str(said.get("missing") or "").strip()[:300] if flag is False else ""}
