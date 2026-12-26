"""Delegation: hands each piece of a plan to the worker its ``tool`` names, only when a worker is needed, and returns one result per piece.

Every handoff carries the Representative's authority and the piece's sub-goal. Three limits are enforced here and nowhere else in the
flow: **authority** (a piece whose worker category is not allowed is refused, never run), the **budget** on the goal record (a count of
pieces and a dollar limit; a piece past it is refused), and **cancellation** (a ``cancelled`` callable is checked before each piece and is
handed through Tools to the worker's own stop hook (``cancel_check``) when the worker takes one, so a running agent session is stopped, not only the next
piece). A refused or cancelled piece comes back with the reason, so the replan loop and Judgment Calls can see why the work stopped.
Standard library plus the hub and ``esoi``."""
from typing import Any, Callable, Dict, List, Mapping, Optional, Sequence

from esoi import implementation
from esoi import Lazy

from hubofhubs.world.tools.interface import Tooling
from hubofhubs.world.model_plumbing.interface import ModelPlumbing
from hubofhubs.world.science.interface import WorldKnowing
from hubofhubs.self.role_understanding.interface import RoleUnderstanding
from hubofhubs.self.role_understanding.hub_description import describe_hub

ROLE = "define-each-parts-role"                   # the hub's own description of itself: a question about the hub is answered from its records, never searched
READ_ONLY = ("search-the-web", "bring-in-public-science", "read-files-within-a-folder", ROLE)      # what a representative with no declared authority may use
WRITING = ("edit-files-as-asked", "operate-connected-systems", "delegate-work-to-agent-sessions")      # the workers that are handed a goal and a brief
HANDS = READ_ONLY + WRITING      # every worker category a piece can be handed to
SCIENCE = "bring-in-public-science"
SEARCH = "search-the-web"
QUERY_LIMIT = 1500      # characters of a request handed to a search: a very long input is cut at a word, the search needs its gist
# What only enriches an answer. A worker of one of these that cannot run is a result that says so (``unavailable``, with how to enable it), never an error
# that fails the answer: the hub answers with what it has. Every other category is something the answer depends on, so its failure is an error.
SUPPORTING = {"search-the-web": ("web search", "log in to the Claude CLI (run claude once), or set a search key such as SERPER_API_KEY or BRAVE_SEARCH_API_KEY"),
              "bring-in-public-science": ("the scholarly search", "check the network connection and try again")}


def allowed(category: str, authority: Mapping[str, Any]) -> bool:
    return category in (authority.get("allow") or READ_ONLY)


def from_view(context: Optional[Mapping[str, Any]]) -> Dict[str, Any]:
    """The result of a piece answered with no worker: what the view holds, with the sources of the view that name a link, or an honest
    ``met`` false when the view holds nothing."""
    view = str((context or {}).get("view") or "").strip()
    if not view:
        return {"text": "", "items": [], "met": False, "error": "nothing is known about this yet: no worker was needed and the context held nothing"}
    items = [{"title": s.get("title") or s["url"], "url": s["url"]} for s in (context or {}).get("sources") or () if s.get("url")]
    return {"text": view, "items": items, "met": True}


def with_meanings(text: str, terms: Sequence[Mapping[str, Any]]) -> str:
    """The request with what each placed name stands for added in brackets, so a search is not left to guess an acronym."""
    said = [f"{t['term']} means {t['expansion']}" for t in terms if t.get("grounded") and t.get("expansion")]
    return f"{text} ({'; '.join(said)})" if said else text


FROM_SOURCES = """Answer the request below using only the material. The material starts with what the names in the request stand for and the passage of the file that says so: use those meanings as they are written, never another meaning you know. Answer the request itself, in plain words, as completely as the material allows, and say plainly what the material does not hold. Never ask the person what a name stands for when the material says. Do not use em dashes.

Request: {request}

Material:
{material}
"""
ANSWER_TIER = "balanced"      # a response a person reads is at least balanced


def placed(context: Optional[Mapping[str, Any]]) -> bool:
    """Whether Context Intake placed at least one name the request holds (from the glossary or the readable files)."""
    return any(isinstance(t, Mapping) and t.get("grounded") for t in (context or {}).get("terms") or ())


def worker_request(category: str, piece: Mapping[str, Any], terms: Sequence[Mapping[str, Any]] = ()) -> Any:
    if piece.get("request") is not None:
        return piece["request"]
    text = str(piece.get("piece", ""))
    if category == SEARCH:
        text = with_meanings(text, terms)
    if category == SEARCH and len(text) > QUERY_LIMIT:
        text = text[:QUERY_LIMIT].rsplit(" ", 1)[0]
    return {"goal": text, "brief": text} if category in WRITING else text


def in_its_light(request: Any, specified: str) -> Any:
    """What a worker that writes is handed, with what is specified where it works: a rule the person gave earlier holds for its work too."""
    if not specified or not isinstance(request, Mapping) or "goal" not in request:
        return request
    return {**request, **{key: f"{request[key]}\n\n{specified}" for key in ("goal", "brief") if request.get(key)}}


def files_text(got: Mapping[str, str], limit: int = 6000) -> str:
    """What a file read returned, one block per file, each capped so one file cannot flood the answer."""
    return "\n\n".join(f"{path}:\n{body[:limit]}" + ("\n(shortened)" if len(body) > limit else "") for path, body in got.items())


def outcome(category: str, got: Any) -> Dict[str, Any]:
    """A worker's return value as the fields every result carries: ``text``, ``items`` and ``met`` (None when the worker does not say)."""
    if category == "read-files-within-a-folder" and isinstance(got, Mapping):      # path to text
        return ({"text": files_text(got), "items": [], "met": True} if got else
                {"text": "I could not find that file in this folder; check the name and run it again from the folder that holds it.", "items": [], "met": False,
                 "final": True})      # final: the message is the answer, and trying again would find the same
    if hasattr(got, "hits"):      # a search response
        items = [{"title": h.title, "url": h.url, "snippet": h.snippet} for h in got.hits]
        text = got.answer or "\n".join(f"{i['title']}: {i['snippet']}" for i in items)
        return {"text": text, "items": items, "met": bool(text)}
    if hasattr(got, "met"):       # a goal run
        return {"text": str(got.output or got.error or ""), "items": [], "met": bool(got.met)}
    return {"text": str(getattr(got, "text", got) or ""), "items": [], "met": None}


@implementation("delegate-work-with-its-authority", "to_tools")
class ToTools:
    """Routes a piece to Tools (web search, file editing, connected systems, agent sessions) or to Science for a literature lookup."""
    REQUIRES = ()     # the seats it is handed

    def __init__(self, tools: Lazy[Tooling], science: Lazy[WorldKnowing], roles: Lazy[RoleUnderstanding] = None, plumbing: Lazy[ModelPlumbing] = None):
        self.tools, self.science, self.roles, self.plumbing = tools, science, roles, plumbing

    def from_sources(self, piece: Mapping[str, Any], found: Mapping[str, Any]) -> str:
        """The reply to a piece answered from the view when the request names a placed term: one model call over the request and the view, so the person reads an
        answer and not the sources; the view itself when no model can be reached."""
        try:
            return str(self.plumbing.ask(FROM_SOURCES.format(request=str(piece.get("piece", "")), material=str(found.get("text", ""))[:24000]), ANSWER_TIER) or "")
        except Exception:      # noqa: BLE001  the sources are still a true result when the model is out of reach
            return ""

    def delegate(self, pieces: Sequence[Mapping[str, Any]], authority: Optional[Mapping[str, Any]] = None,
                 budget: Optional[Mapping[str, Any]] = None, cancelled: Optional[Callable[[], bool]] = None,
                 context: Optional[Mapping[str, Any]] = None) -> Sequence[Mapping[str, Any]]:
        authority, budget = authority or {}, budget or {}
        results: List[Dict[str, Any]] = []
        spent = 0.0
        specified = str((context or {}).get("specified") or "")
        for index, piece in enumerate(pieces):
            base = {"piece": str(piece.get("piece", "")), "tool": str(piece.get("tool", "")), "sub_goal": piece.get("sub_goal"),
                    "authority": dict(authority), "items": [], "text": "", "met": None,
                    **({"solution_id": str(piece["solution_id"])} if piece.get("solution_id") else {})}
            category = base["tool"]
            if cancelled is not None and cancelled():
                results.append({**base, "refused": "cancelled"})
                continue
            if not category:       # no worker is needed: the piece is answered from the view Context Intake built
                found = from_view(context)
                if found.get("met") is not False or not allowed(SEARCH, authority):
                    said = self.from_sources(piece, found) if self.plumbing is not None and found.get("met") and (specified or placed(context)) else ""
                    results.append({**base, **found, **({"text": said} if said.strip() else {})})
                    continue
                category = SEARCH      # the view holds nothing to answer from: the web is the one place left to look
            if not allowed(category, authority):
                results.append({**base, "refused": "authority"})
                continue
            over = (budget.get("pieces") is not None and index >= budget["pieces"]) or (budget.get("usd") is not None and spent >= budget["usd"])
            if over:
                results.append({**base, "refused": "budget"})
                continue
            try:
                if category == ROLE and self.roles is not None:
                    results.append({**base, "text": describe_hub(self.roles), "met": True})
                    continue
                if category == SCIENCE:
                    got = self.science.search(base["piece"])
                    results.append({**base, "text": str(getattr(got, "text", "")), "met": getattr(got, "kind", "") != "error"})
                    continue
                got = self.tools.use(category=category, request=in_its_light(worker_request(category, piece, (context or {}).get("terms") or ()), specified), cancel_check=cancelled, authority=authority)
                spent += float(getattr(got, "cost_usd", 0.0) or 0.0)
                results.append({**base, **outcome(category, got)})
            except Exception as error:      # noqa: BLE001  a failing worker is a result, not a crash of the flow
                if category in SUPPORTING:      # it only enriches: the answer goes on without it, and says how to enable it
                    what, how = SUPPORTING[category]
                    results.append({**base, "unavailable": what, "how": how, "detail": f"{type(error).__name__}: {error}"})
                else:
                    results.append({**base, "error": f"{type(error).__name__}: {error}"})
        return results
