"""How a new request relates to the requests already running, and the arm of Coordinate requests that run at the same time. One rule for every chat:

  1. A request that is already running (the same id or message delivered again) is the ``same``.
  2. A reply to a running request's message, to the same AI, from someone who may change it, ``joins`` it.
  3. Two requests to different AIs that say they change different things run ``apart``.
  4. What these facts leave open is one judgement over all of it, asked of the caller as a ``RelationNeeded``. No judge, a failing judge or an odd answer means ``apart``.

Only who asked, or the intent owner where ``may_change_running`` allows it, may join or replace a running request; such a verdict about anybody else's request becomes ``waits``.
A request for one AI never joins the run of another and is never a repeat of it. Nothing here calls a model or reads anything. Standard library and ``esoi`` only."""
import inspect
import logging
from dataclasses import dataclass
from typing import Any, Awaitable, Callable, Generator, Iterable, Mapping, Optional, Sequence, Tuple, Union

from esoi import implementation

from hubofhubs.consciousness.conversation_parts.participants import made, words

logger = logging.getLogger("hubofhubs.consciousness.conversation_parts")

APART, JOINS, REPLACES, WAITS, SAME = "apart", "joins", "replaces", "waits", "same"
RELATIONS = (APART, JOINS, REPLACES, WAITS, SAME)
CHANGING = (JOINS, REPLACES)      # what only the asker, or the intent owner, may do to a running request
PRECEDENCE = (SAME, REPLACES, JOINS, WAITS)
INTENT_OWNER, NOBODY = "intent-owner", "nobody"
HOW_IT_RELATES = "how-it-relates"
REASON_CHARS = 300
REASONS = {APART: "It does not touch the work under way, so it runs alongside.",
           JOINS: "The work under way takes it in and answers once.",
           REPLACES: "The work under way is ended and this is answered instead.",
           WAITS: "It changes what the work under way is changing, so it runs afterwards and sees the result.",
           SAME: "This is already being worked on, so the answer is coming."}


def stripped(one: Any, names: Iterable[str]) -> None:
    for name in names:
        object.__setattr__(one, name, str(getattr(one, name) or "").strip())


@dataclass(frozen=True)
class RunningRequest:
    """A request still being worked on. ``ai``: which AI works on it. ``changing``: what it is changing, as ids or names. ``message_ids``: the messages of this request and of
    its run, so a reply to any of them is known. ``asker_name`` and ``ai_name`` help a judgement read what a text says."""
    id: str
    asker: str = ""
    ai: str = ""
    text: str = ""
    changing: Tuple[str, ...] = ()
    message_ids: Tuple[str, ...] = ()
    asker_name: str = ""
    ai_name: str = ""

    def __post_init__(self):
        stripped(self, ("id", "asker", "ai", "text", "asker_name", "ai_name"))
        for name in ("changing", "message_ids"):
            object.__setattr__(self, name, words(getattr(self, name)))


@dataclass(frozen=True)
class NewRequest:
    """The request that has just arrived. ``replied_to_message``: the id of the message it answers; ``replied_to``: who wrote that message. ``changing``: what it is known to
    change, when that is known before it runs."""
    asker: str
    text: str = ""
    ai: str = ""
    id: str = ""
    replied_to: str = ""
    replied_to_message: str = ""
    changing: Tuple[str, ...] = ()
    asker_name: str = ""
    ai_name: str = ""

    def __post_init__(self):
        stripped(self, ("asker", "text", "ai", "id", "replied_to", "replied_to_message", "asker_name", "ai_name"))
        object.__setattr__(self, "changing", words(self.changing))


@dataclass(frozen=True)
class RelationNeeded:
    """The one judgement the caller is asked for: how ``request`` relates to each of ``running``. ``allowed`` holds, by running id, the relations the answer may give.
    The answer is ``{running id: relation}`` or ``{running id: {"relation": ..., "why": ...}}``."""
    kind: str
    request: NewRequest
    running: Tuple[RunningRequest, ...]
    allowed: Mapping[str, Tuple[str, ...]]
    intent_owner: str = ""


@dataclass(frozen=True)
class Relation:
    """``with_requests``: the running requests the relation is with (several only for ``replaces`` and ``waits``); ``with_request`` is the latest of them. ``after``: the running
    requests whose work this one must see finished before it changes anything."""
    relation: str = APART
    with_request: str = ""
    with_requests: Tuple[str, ...] = ()
    after: Tuple[str, ...] = ()
    reason: str = REASONS[APART]

    def as_data(self) -> dict:
        return {"relation": self.relation, "with_request": self.with_request, "with_requests": list(self.with_requests), "after": list(self.after), "reason": self.reason}


Judge = Callable[[RelationNeeded], Any]
AsyncJudge = Callable[[RelationNeeded], Union[Any, Awaitable[Any]]]


def may_change(running: RunningRequest, request: NewRequest, intent_owner: str, setting: str) -> bool:
    """Whether whoever wrote ``request`` may join or replace ``running``."""
    if not request.asker:
        return False
    return request.asker == running.asker or (setting == INTENT_OWNER and request.asker == intent_owner)


def another_ai(running: RunningRequest, request: NewRequest) -> bool:
    return bool(running.ai and request.ai and running.ai != request.ai)


def shown(why: Any, relation: str) -> str:
    """The judge's reason as words that can be shown, or the plain one of the relation."""
    text = " ".join(str(why or "").split()).replace("\u2014", ", ").replace(" , ", ", ")
    return text[:REASON_CHARS] or REASONS[relation]


def verdict_of(said: Any, allowed: Tuple[str, ...]) -> Tuple[str, str]:
    """One answer of the judge as ``(relation, why)``: what is no relation is ``apart``; joining or replacing that is not allowed is ``waits``."""
    given = said.get("relation") if isinstance(said, Mapping) else said
    why = said.get("why") if isinstance(said, Mapping) else ""
    relation = str(given or "").strip().lower()
    if relation in allowed:
        return relation, shown(why, relation)
    if relation in CHANGING:
        return WAITS, REASONS[WAITS]
    return APART, REASONS[APART]


def combined(verdicts: Sequence[Tuple[str, str, str]]) -> Relation:
    """One relation from ``(running id, relation, why)`` for each running request, in the order they run."""
    for relation in PRECEDENCE:
        found = [(ident, why) for ident, given, why in verdicts if given == relation]
        if found:
            if relation in (SAME, JOINS):      # one answer only: the latest run it belongs to
                found = found[-1:]
            ids = tuple(ident for ident, _ in found)
            after = () if relation == SAME else tuple(ident for ident, given, _ in verdicts if given == WAITS)
            return Relation(relation, ids[-1], ids, after, found[-1][1])
    return Relation()


def settle(running: Sequence[RunningRequest], request: NewRequest, intent_owner: str = "",
           may_change_running: str = INTENT_OWNER) -> Generator[RelationNeeded, Any, Relation]:
    """The rule of the module's text. Yields the judgement it needs, if any, and is sent the answer (None when there is none), so a caller that waits and one that does not run
    the same rule."""
    delivered = {i for i in (request.id,) if i}
    for one in reversed(running):
        if delivered & {one.id, *one.message_ids}:
            return Relation(SAME, one.id, (one.id,), (), REASONS[SAME])
    for one in reversed(running):
        if request.replied_to_message in (one.id, *one.message_ids) and not another_ai(one, request) and may_change(one, request, intent_owner, may_change_running):
            return Relation(JOINS, one.id, (one.id,), (), "It replies to work under way, which takes it in and answers once.")
    allowed, open_ones = {}, []
    for one in running:
        if another_ai(one, request) and one.changing and request.changing and not set(one.changing) & set(request.changing):
            continue
        changeable = may_change(one, request, intent_owner, may_change_running)
        # Asking a second AI what was asked of the first is its own ask: it is that AI's answer they want.
        allowed[one.id] = tuple(r for r in RELATIONS if (r not in CHANGING or (changeable and not (r == JOINS and another_ai(one, request))))
                                and not (r == SAME and another_ai(one, request)))
        open_ones.append(one)
    if not open_ones:
        return Relation()
    said = yield RelationNeeded(HOW_IT_RELATES, request, tuple(open_ones), allowed, intent_owner)
    said = said if isinstance(said, Mapping) else {}
    return combined([(one.id, *verdict_of(said.get(one.id), allowed[one.id])) for one in open_ones])


def facts_of(running: Any, request: Any, intent_owner: str, may_change_running: str) -> Generator[RelationNeeded, Any, Relation]:
    setting = str(may_change_running or INTENT_OWNER).strip().lower()
    return settle(tuple(made(RunningRequest, one) for one in running or ()), made(NewRequest, request), str(intent_owner or "").strip(),
                  INTENT_OWNER if setting == INTENT_OWNER else NOBODY)


def how_it_relates(running: Any, request: Any, intent_owner: str = "", may_change_running: str = INTENT_OWNER, judge: Optional[Judge] = None) -> Relation:
    """``settle`` with a judge that answers at once. A judge that raises has given no answer."""
    rule, said = facts_of(running, request, intent_owner, may_change_running), None
    while True:
        try:
            question = rule.send(said)
        except StopIteration as done:
            return done.value
        try:
            said = judge(question) if judge else None
        except Exception:  # noqa: BLE001 (no judgement is a stated case of the rule)
            logger.warning("no judgement for %s", question.kind, exc_info=True)
            said = None


async def how_it_relates_awaited(running: Any, request: Any, intent_owner: str = "", may_change_running: str = INTENT_OWNER, judge: Optional[AsyncJudge] = None) -> Relation:
    """``settle`` with a judge whose answer may have to be awaited."""
    rule, said = facts_of(running, request, intent_owner, may_change_running), None
    while True:
        try:
            question = rule.send(said)
        except StopIteration as done:
            return done.value
        try:
            said = judge(question) if judge else None
            said = await said if inspect.isawaitable(said) else said
        except Exception:  # noqa: BLE001 (no judgement is a stated case of the rule)
            logger.warning("no judgement for %s", question.kind, exc_info=True)
            said = None


@implementation("coordinate-requests-that-run-at-the-same-time", "one_relation_per_request")
class OneRelationPerRequest:
    """Rules settle what facts settle and one judgement of the caller's judge settles the rest, as plain data."""
    REQUIRES = ()     # rules only; the judgement comes from the caller

    def coordinate(self, running: Any, request: Any, intent_owner: str = "", may_change_running: str = INTENT_OWNER, judge: Optional[Judge] = None) -> Mapping[str, Any]:
        return how_it_relates(running, request, intent_owner, may_change_running, judge).as_data()
