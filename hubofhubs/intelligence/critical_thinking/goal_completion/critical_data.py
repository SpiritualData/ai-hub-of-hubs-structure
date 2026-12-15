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

NEED_PROMPT = """A person asked: {request}

These sources are available:
{menu}

For each source: could the request be answered correctly WITHOUT reading it? List only the sources whose content the answer must state or rest on. A source that is merely related to the topic, or that could add background, is not needed: when in doubt, leave it out.
Reply with JSON only: {{"needed": [<ids, possibly none>]}}. Never use em dashes."""

ABOUT_PROMPT = """A person asked: {request}

These sources are available:
{menu}

For each source: is the SUBJECT of what the person asked the very thing the source holds (not a neighbouring topic, not something the answer might mention in passing)? List only those.
Reply with JSON only: {{"about": [<ids, possibly none>]}}. Never use em dashes."""

ANSWER_JUDGE_PROMPT = """A person asked for this (the request as understood): {request}

The reply written for them:
{answer}

First say, in a few words, WHAT THE REQUEST ASKS FOR: the exact thing to be given (a name, a person, a number, a date, a yes or no, a list, a reason). Then decide whether the reply GIVES that exact thing in its own words. A reply that gives related figures, a general status, or something nearby, and leaves the asked-for thing unnamed, does NOT give it. Judge only whether the asked-for thing is given, not whether the facts are true.
Reply with JSON only: {{"asked_for": "<a few words>", "answers_request": true or false, "missing": "<when false: the asked-for thing the reply does not give, one short sentence; else empty>"}}. Never use em dashes."""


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
    """The items of ``menu`` (mappings with ``id`` and ``what``) the request depends on, as declared items (not yet consulted). A source is declared only when two independent
    narrow questions both name it (does the answer NEED it, and is the request ABOUT what it holds), run side by side, the way Focus Context keeps a note: one view alone
    over-selects. No menu means nothing is asked and nothing is declared; an outage or an unusable reply declares nothing."""
    items = [m for m in (menu if isinstance(menu, (list, tuple)) else ()) if isinstance(m, Mapping) and str(m.get("id") or "").strip()]
    if not items or not str(request or "").strip():
        return []
    listing = "\n".join(f"- {m['id']}: {str(m.get('what') or '').strip()}" for m in items)
    known = {str(m["id"]): m for m in items}
    asked = str(request).strip()[:1500]

    def view(prompt: str, key: str) -> set:
        try:
            said = parsed(ask(prompt.format(request=asked, menu=listing)))
        except Exception:  # noqa: BLE001 -- an outage names nothing
            return set()
        names = said.get(key)
        return {str(x) for x in names if str(x) in known} if isinstance(names, list) else set()
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(max_workers=2) as pool:
        need, about = (f.result() for f in (pool.submit(view, NEED_PROMPT, "needed"), pool.submit(view, ABOUT_PROMPT, "about")))
    return [{"source": str(m["id"]), "why": str(m.get("what") or "").strip(), "consulted": False, "unreadable": False}
            for m in items if str(m["id"]) in need and str(m["id"]) in about]


def judge_answer(request: str, answer: str, ask: Any) -> Dict[str, Any]:
    """``{"answers_request": True | False | None, "missing": str}``: whether the reply addresses the request. ``None`` when the call failed or the reply was unusable."""
    if not str(answer or "").strip() or not str(request or "").strip():
        return {"answers_request": None, "missing": ""}
    try:
        said = parsed(ask(ANSWER_JUDGE_PROMPT.format(request=str(request).strip()[:1500], answer=str(answer).strip()[:3000])))
    except Exception:  # noqa: BLE001
        return {"answers_request": None, "missing": ""}
    flag = said.get("answers_request")
    return {"answers_request": flag if isinstance(flag, bool) else None, "missing": str(said.get("missing") or "").strip()[:300] if flag is False else ""}
