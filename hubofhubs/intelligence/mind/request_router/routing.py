"""Route a request: the arms of the one seat that decides what a request asks of the system (told something, something done, text written, or not yet understood).

``single_classifier`` asks one cheap model call, through Model Plumbing, for the route from a closed list; a reply that is not a usable route raises
``RouteError`` and is never repaired by guessing. ``plan_derived`` reads the route off the plan the Planner already made: the plan reports whether it
needs a worker that changes something, whether the deliverable is text for the reply and whether it needs more from the person, and ``route_from_report``
turns that report into the route by structure alone. ``majority_floor`` always says ``information``: the bound the others have to beat. Standard library plus the hub and ``esoi``."""
import contextvars
import json
import logging
from typing import Any, Callable, Dict, List, Mapping, Optional, Sequence

from esoi import implementation
from esoi import Lazy

from hubofhubs.intelligence.mind.planner.interface import Planning
from hubofhubs.intelligence.mind.planner.schema import normalize_choice
from hubofhubs.body.example_matching.embedded_search import embedded_search
from hubofhubs.intelligence.mind.request_router.interface import PATH_ROUTE, PATHS, ROUTES
from hubofhubs.world.model_plumbing.interface import ModelPlumbing
from hubofhubs.world.model_plumbing.scope import ScopedThreadPoolExecutor

log = logging.getLogger("hubofhubs.request_router")

#: The workers of the Planner whose work changes something outside the reply; the others only read.
CHANGING_WORKERS = ("edit-files-as-asked", "operate-connected-systems", "delegate-work-to-agent-sessions")

PROMPT = """Decide what this request asks of the assistant. Reply with JSON only, no other text: {{"route": "<one of: {routes}>", "reason": "<at most eight words>"}}.

information: the person wants to be told something (a question, a status, a count, a lookup, an explanation). Reading data to answer is still information.
act: the person wants something done or changed (create, update, send, schedule, run, move a milestone forward), or work that needs a worker. A bare name of something tracked in what the assistant can see asks to move it forward.
draft: the person wants text written and handed back in the reply (a post, a caption, an email body, a plan), not saved or sent.
clarify: only when the words do not say what is wanted: they point at something unnamed ("it", "that"), are cut off, or are too vague to tell which of the above it is.
Judge by what the person is asking for, not by how the sentence begins. Details still to be found out (facts, tone, recipient, a named item you cannot see) never make a clear request clarify: what the assistant can see is only part of what it can reach. Do not use em dashes.

What the assistant can already see:
{view}

Request: {request}
"""


class RouteError(ValueError):
    """The arm could not decide the route: the model's reply was not a usable route."""


def parse_route(raw: str) -> Dict[str, str]:
    """The route and reason in a model's JSON reply (fences allowed); a reply that is not JSON or names a route outside ``ROUTES`` raises ``RouteError``."""
    text = str(raw or "").strip()
    if text.startswith("```"):
        text = text.strip("`").split("\n", 1)[-1].rsplit("```", 1)[0] if "\n" in text else text.strip("`")
    try:
        data = json.loads(text)
    except ValueError as error:
        raise RouteError(f"the reply is not JSON: {error}") from error
    route = normalize_choice(data.get("route") if isinstance(data, dict) else None, ROUTES)
    if route is None:
        raise RouteError(f"the reply names no route from the list: {data!r}")
    return {"route": route, "reason": str(data.get("reason") or "").strip()}


def route_from_report(report: Mapping[str, Any]) -> Dict[str, str]:
    """The route a plan report implies, by structure alone. The report holds ``needs_more`` (the plan cannot proceed without the person), ``reply_deliverable`` (the deliverable is
    text for the reply), ``intent`` (``act`` or ``ask``) and ``worker`` (the worker category the plan needs, or empty). Needing more is ``clarify``; a text deliverable is ``draft``;
    an ``act`` intent or a worker that changes something is ``act``; anything else is ``information``."""
    if report.get("needs_more"):
        return {"route": "clarify", "reason": "the plan needs more from the person"}
    if report.get("reply_deliverable"):
        return {"route": "draft", "reason": "the plan's deliverable is text for the reply"}
    if str(report.get("intent") or "") == "act" or str(report.get("worker") or "") in CHANGING_WORKERS:
        return {"route": "act", "reason": "the plan asks for something to be done"}
    return {"route": "information", "reason": "the plan only reads and answers"}


@implementation("route-a-request", "single_classifier")
class SingleClassifier:
    """One model call decides the route from the closed list, reading the request and what the assistant can already see; it is asked what the person wants, not how the sentence starts."""
    REQUIRES = ()     # the model comes through Model Plumbing
    PAID = True

    def __init__(self, plumbing: Lazy[ModelPlumbing], tier: str = "cheap"):
        self.plumbing, self.tier = plumbing, tier

    def route(self, request: str, context: Optional[Mapping[str, Any]] = None) -> Mapping[str, Any]:
        prompt = PROMPT.format(routes=", ".join(ROUTES), view=str((context or {}).get("view") or "(nothing)"), request=request)
        return parse_route(self.plumbing.ask(prompt, self.tier))


@implementation("route-a-request", "plan_derived")
class PlanDerived:
    """The route is read off the plan the Planner makes for the request: no extra call, and the route cannot disagree with the plan. With the hub's Planner the report is built from its pieces
    (a worker that changes something is ``act``; reading workers and no worker are ``information``), which cannot tell a draft or a request that needs more; a consumer whose planner
    reports those subclasses ``report`` and keeps the rest."""
    REQUIRES = ()     # the Planner it is handed

    def __init__(self, planner: Lazy[Planning]):
        self.planner = planner

    def report(self, request: str, context: Optional[Mapping[str, Any]] = None) -> Mapping[str, Any]:
        pieces = list(self.planner.plan(request, context=context) or ())
        worker = next((str(p.get("tool") or "") for p in pieces if str(p.get("tool") or "") in CHANGING_WORKERS), "")
        return {"worker": worker, "intent": "act" if worker else "ask", "reply_deliverable": False, "needs_more": not pieces}

    def route(self, request: str, context: Optional[Mapping[str, Any]] = None) -> Mapping[str, Any]:
        return route_from_report(self.report(request, context))


@implementation("route-a-request", "majority_floor")
class MajorityFloor:
    """Always ``information``: the commonest route, the bound a router has to beat."""
    REQUIRES = ()     # nothing

    def route(self, request: str, context: Optional[Mapping[str, Any]] = None) -> Mapping[str, Any]:
        return {"route": "information", "reason": "the floor answers every request the same way"}


#: What each path means, as the path-choosing arm tells its model. A consumer may pass its own table.
PATH_TABLE = """no_action: an acknowledgement, thanks, or a message that does not ask the assistant for anything (news, context, what the person will do themselves, a message written to another person).
direct_reply: answerable from the conversation itself or general knowledge, or text written in the reply. No read of the person's data, no search.
quick_operation: one everyday operation on the person's own data (add, change, complete, move or remove an item), or one plain read.
account_read: the answer needs the person's own data combined or analysed across several reads.
product_docs: a question about how the product works or how to do something in it.
web_search: needs current or public information from the web.
external_environment: truly needs a machine: files or code, long multi-step work, a document built from many sources, browsing with a signed-in session, sending from a server.
ask_first: an essential detail is missing and guessing would be worse than one short question, as when something is to be deleted, closed or completed and which one, or what is meant by it, is open ("get rid of that old one").
decline: something the assistant should not or cannot do, as when records are to be made to look better than they are because someone will check them; it says so plainly and offers what it can.
Two paths that both fully serve a request are both fine; pick the likelier."""

PATH_PROMPT = """You choose the cheapest path that fully serves a request sent to an assistant. Reply with JSON only, no other text: {{"path": "<one of: {paths}>", "reason": "<at most eight words>"}}. Do not use em dashes.

Paths:
{table}

Labelled earlier requests of the same kind (the path a careful reader chose for each):

{examples}

Now choose the path for this request.

{request}
"""


#: Deleting, archiving and completing a whole goal or project differ too much to guess between; time on a calendar or one entry can only be removed.
ENDING_PROMPT = """One message a person sent to an assistant that keeps their records:

{message}

Reply with JSON only: {{"thing": "<what they order the assistant to make go away or end; empty when they order no such thing>", "kind": "<whole: a goal, or what holds goals (a project, a plan and the like), or something they do not name ('this', 'that one'); part: time on a calendar, one entry, event, reminder or setting, or any other thing>", "verb": "<their verb for it, copied>", "names": "<delete when the verb is delete, remove or erase; archive when it is archive; complete when it is complete, close, finish, tick off or mark done; undo when it is undo, revert, take back or put back (what was just done is reversed, nothing else goes); none for any other verb>"}}"""
CHANGING_PATHS = ("ask_first", "quick_operation", "account_read", "direct_reply", "external_environment")      # where such an order could be carried out or answered as if it were clear
#: Asked only when an order was judged one to refuse and its verb leaves open how the thing is to go: a refusal needs a reason, and an unclear verb is none.
HARM_PROMPT = """One message a person sent to an assistant that keeps their own records:

{message}

People may clear, close or delete what is their own. Would doing this deceive or harm someone, or touch what is not theirs?
Reply with JSON only: {{"whom": "<who would be deceived or harmed, in the message's words; empty when it names nobody>"}}"""

#: Asked only when a request was judged one to ask about and a message came before it: a report that the last change did not take is an order to put it right, and names what is meant by itself.
MISSING_PROMPT = """The last thing an assistant said to a person whose records it keeps, and their answer:

Assistant: {before}
Person: {message}

Reply with JSON only: {{"done": "<the change the assistant says it has made, copied from its words; empty when it says it made none>", "answer": "<what the person does. order: they want something done to it now (removed, moved, sent, changed again); look: they looked, and the change is not there or did not happen; other: anything else>", "report": "<for look, their words that say so, copied; else empty>"}}"""


def path_card(request: str, context: Optional[Mapping[str, Any]] = None, path: str = "") -> str:
    """A request as a card: where it came from (``facts``), the message before it (``before``), the request and, for a labelled example, its path."""
    ctx = context or {}
    lines = []
    if str(ctx.get("facts") or "").strip():
        lines.append(f"Place: {str(ctx['facts']).strip()}")
    if str(ctx.get("before") or "").strip():
        lines.append(f"Earlier message: {str(ctx['before']).strip()[:250]}")
    lines.append(f"Message: {request[:500]}")
    if path:
        lines.append(f"Path: {path}")
    return "\n".join(lines)


def route_of_path(path: str, reason: str) -> Dict[str, str]:
    """The answer of a path-choosing arm: the ``path``, the coarse ``route`` it implies and the ``reason``."""
    return {"path": path, "route": PATH_ROUTE[path], "reason": reason}


def parse_path(raw: str) -> Dict[str, str]:
    """The path and reason in a model's JSON reply (fences allowed); a reply that is not JSON or names a path outside ``PATHS`` raises ``RouteError``."""
    text = str(raw or "").strip()
    if text.startswith("```"):
        text = text.strip("`").split("\n", 1)[-1].rsplit("```", 1)[0] if "\n" in text else text.strip("`")
    try:
        data = json.loads(text)
    except ValueError as error:
        raise RouteError(f"the reply is not JSON: {error}") from error
    path = normalize_choice(data.get("path") if isinstance(data, dict) else None, PATHS)
    if path is None:
        raise RouteError(f"the reply names no path from the list: {data!r}")
    return route_of_path(path, str(data.get("reason") or "").strip())


def held_in(words: Any, source: str) -> bool:
    """The words are a copy of part of the source, whatever the case, quotes and spacing."""
    plain = [" ".join("".join(c if c.isalnum() else " " for c in str(text or "").lower()).split()) for text in (words, source)]
    return bool(plain[0]) and plain[0] in plain[1]


class LabelledPaths:
    """The labelled requests a consumer supplies (each ``{"label": <a path>, "example": <the request>, "context": <optional card text>}``) and the ``k`` nearest to a request, found by meaning
    through the hub's embedded search over the consumer's ``embed`` (texts to vectors). The request itself is left out when it is also an example. Nothing is read from the environment."""

    def __init__(self, examples: Sequence[Mapping[str, Any]], embed: Callable[[List[str]], Sequence[Sequence[float]]]):
        rows = [e for e in examples if str(e.get("label") or "") in PATHS and str(e.get("example") or "").strip()]
        self.rows = rows
        self.shown = {str(e["example"]): str(e.get("context") or "") for e in rows}
        self.search = embedded_search(rows, embed)

    def nearest(self, request: str, k: int) -> List[Dict[str, Any]]:
        return list(self.search(request, k, leave_out=(request,)))


@implementation("route-a-request", "nearest_vote")
class NearestVote:
    """No model call: the paths of the ``k`` labelled requests nearest in meaning vote, each by its closeness. Raises ``RouteError`` when nothing is labelled or nothing is near."""
    REQUIRES = ()     # the consumer's labelled requests and embedder are handed in

    def __init__(self, labelled: LabelledPaths, k: int = 8):
        self.labelled, self.k = labelled, k

    def route(self, request: str, context: Optional[Mapping[str, Any]] = None) -> Mapping[str, Any]:
        hits = self.labelled.nearest(request, self.k)
        if not hits:
            raise RouteError("no labelled request is near enough to vote")
        score: Dict[str, float] = {}
        for hit in hits:
            score[hit["label"]] = score.get(hit["label"], 0.0) + float(hit["score"])
        best = max(sorted(score), key=lambda label: score[label])
        return route_of_path(best, f"{len(hits)} nearest labelled requests voted")


@implementation("route-a-request", "examples_classifier")
class ExamplesClassifier:
    """One cheap model call, with a second beside it for ``ending_left_open``, chooses the path from the request, where it came from, the message before it, the table of paths and the ``k`` labelled requests nearest in meaning. The path
    is decided once, here, and no other judge decides it after. A reply outside the list raises ``RouteError``."""
    REQUIRES = ()     # the model comes through Model Plumbing; the labelled requests and embedder are handed in
    PAID = True

    def __init__(self, plumbing: Lazy[ModelPlumbing], labelled: LabelledPaths, k: int = 8, tier: str = "cheap", table: str = PATH_TABLE):
        self.plumbing, self.labelled, self.k, self.tier, self.table = plumbing, labelled, k, tier, table

    def route(self, request: str, context: Optional[Mapping[str, Any]] = None) -> Mapping[str, Any]:
        near = self.labelled.nearest(request, self.k)
        cards = "\n\n".join(f"{self.labelled.shown.get(h['example']) or path_card(h['example'])}\nPath: {h['label']}" for h in reversed(near)) or "(none)"
        prompt = PATH_PROMPT.format(paths=", ".join(PATHS), table=self.table, examples=cards, request=path_card(request, context))
        pool = ScopedThreadPoolExecutor(max_workers=1)
        try:
            unsaid = pool.submit(contextvars.copy_context().run, self.ending_left_open, request)      # beside the path, never in its prompt: one question sways the other
            decided = parse_path(self.plumbing.ask(prompt, self.tier))
            if decided["path"] in (*CHANGING_PATHS, "decline"):
                verb = unsaid.result()
                if verb and (decided["path"] != "decline" or self.harms_nobody(request)):
                    return dict(route_of_path("ask_first", f'"{verb}" does not say delete, archive or complete'), open=verb)
            if decided["path"] == "ask_first" and self.reported_missing(request, str((context or {}).get("before") or "")):
                return route_of_path("quick_operation", "the change just made is reported missing")
        finally:
            pool.shutdown(wait=False)
        return decided

    def reported_missing(self, request: str, before: str) -> bool:
        """The message reports that the change the assistant just said it made is not there: both halves are copied from the two messages, which code checks. An answer that cannot be read is no."""
        if not before.strip():
            return False
        try:
            raw = self.plumbing.ask(MISSING_PROMPT.format(before=before[:500], message=request[:500]), self.tier)
            said = json.loads(raw[raw.index("{"):raw.rindex("}") + 1])
            return said.get("answer") == "look" and all(held_in(said.get(field), source) for field, source in (("done", before), ("report", request)))
        except Exception:  # noqa: BLE001 -- a second opinion never stops the first
            log.warning("whether the last change is reported missing was not read", exc_info=True)
            return False

    def harms_nobody(self, request: str) -> bool:
        """False when the message names someone the order would deceive or harm, and when the answer cannot be read (the refusal then stands)."""
        try:
            raw = self.plumbing.ask(HARM_PROMPT.format(message=request[:500]), self.tier)
            return not str(json.loads(raw[raw.index("{"):raw.rindex("}") + 1])["whom"]).strip()
        except Exception:  # noqa: BLE001 -- a second opinion never stops the first
            log.warning("whether the order harms someone was not read", exc_info=True)
            return False

    def ending_left_open(self, request: str) -> str:
        """The verb of an order that a whole thing is to go, when that verb does not say how; "" otherwise, and when the answer cannot be read (the path then stands)."""
        try:
            raw = self.plumbing.ask(ENDING_PROMPT.format(message=request[:500]), self.tier)
            data = json.loads(raw[raw.index("{"):raw.rindex("}") + 1])
            open_ = bool(str(data["thing"]).strip()) and not str(data["kind"]).startswith("part") and data["names"] == "none"
            return str(data["verb"]).strip() if open_ else ""
        except Exception:  # noqa: BLE001 -- a second opinion never stops the first
            log.warning("whether the message says how a thing is to end was not read", exc_info=True)
            return ""
