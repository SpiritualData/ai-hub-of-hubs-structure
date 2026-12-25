"""Select knowledge for a slot: the solution that puts knowledge into a prompt by parameter or input, from a handful of items to thousands.

A knowledge item (a row of ``knowledge.csv``) names the solutions it informs in ``solution_ids`` and, optionally, one slot in its ``context`` as ``slot:<name>``
(a library field, read as where the item holds); an item with no slot informs the whole solution. Items of every solution a prompt solution specializes
count, as do those of the core that forms its prompt, so a lesson recorded once on the core reaches each prompt solution.

At or below ``threshold`` items for one place the items go in directly, in the records' own order: no retrieval step runs, no retriever is built or called, and
the cost does not depend on how large the catalogue could grow. Above it the items are ranked for the request by the hub's own machinery: the selected
Context Retriever (``retriever``; the BM25 arm when none is given), a person's own items first, and the items Neural Pathways and Muscle Memory offer for the request
(``offers_from``); the result is cut to ``limit`` items, so a catalogue is never put into a prompt whole. Standard library plus the hub."""
from dataclasses import dataclass
from typing import Any, Dict, List, Mapping, Optional, Sequence, Tuple

from esoi import implementation

from hubofhubs.body.internal_context.card_store.card import Card
from hubofhubs.intelligence.subconscious.context_retriever.knowledge_pick import PERSON, pick
from hubofhubs.world.model_plumbing.solution_prompts.records import KNOWLEDGE_SOLUTION, chain_of, table_of

DEFAULT_THRESHOLD = 3       # at or below this many items for a place, the items are included directly
DEFAULT_LIMIT = 8           # the most items one place ever contributes to a prompt
DEFAULT_BUDGET_TOKENS = 1500
SLOT_PREFIX = "slot:"
PARAMETER_PREFIX = "parameter:"
NOT_KNOWLEDGE = ("override", "away", "review", "reviewed", "archived")      # kinds of row that are not knowledge a prompt carries (an override replaces a prompt section instead)
WHOLE = ""                  # the place of an item that informs the whole solution


@dataclass(frozen=True)
class Item:
    """One active knowledge item: its id, its claim, its source and the slot it holds for (``WHOLE`` for none)."""
    id: str
    claim: str
    source: str
    slot: str = WHOLE
    kind: str = ""


@dataclass(frozen=True)
class Selection:
    """What one place contributes: ``picked`` items in the order they appear, ``total`` items there were, and how they were chosen (``direct`` or ``ranked``)."""
    slot: str
    picked: Tuple[Item, ...]
    total: int
    mode: str

    def report(self) -> Dict[str, Any]:
        return {"slot": self.slot, "mode": self.mode, "total": self.total, "picked": [i.id for i in self.picked]}


def slot_of(item: Mapping[str, Any]) -> str:
    context = " ".join(str(item.get("context") or "").split())
    return context[len(SLOT_PREFIX):].strip() if context.startswith(SLOT_PREFIX) else WHOLE


def items_for(records: Any, solution_id: str, kinds: Optional[Sequence[str]] = None, also: Sequence[str] = ()) -> Dict[str, List[Item]]:
    """The active knowledge items of ``solution_id``, of each solution on its chain (``chain_of``) and of the solutions in ``also`` (for example ESOI's solution for writing
    specifications), grouped by slot (``WHOLE`` for the whole solution). ``kinds`` keeps only items of those kinds (all kinds that are knowledge when None)."""
    wanted = set(chain_of(records, solution_id)) | set(also)
    grouped: Dict[str, List[Item]] = {}
    for key, row in table_of(records, "knowledge").items():
        ids = row.get("solution_ids") or ()
        ids = [s for s in str(ids).split(";") if s] if isinstance(ids, str) else list(ids)
        kind = str(row.get("kind") or "").strip()
        if not wanted.intersection(ids) or str(row.get("status") or "active").strip() != "active" or kind in NOT_KNOWLEDGE or (kinds and kind not in kinds) \
                or str(row.get("context") or "").startswith(PARAMETER_PREFIX):      # a recorded setting of the prompt, not knowledge it carries
            continue
        place = slot_of(row)
        grouped.setdefault(place, []).append(Item(str(row.get("knowledge_id") or row.get("id") or key), " ".join(str(row.get("claim") or "").split()),
                                                  str(row.get("source") or ""), place, kind))
    return grouped


def offers_from(request: str, ids: Sequence[str], pathing: Optional[Any] = None, practicing: Optional[Any] = None) -> List[str]:
    """The item ids that Neural Pathways and Muscle Memory offer for ``request``: a read step ``{"kind": "read", "name": "knowledge", "args": {"id": <item id>}}`` of
    the steps similar met requests took (``pathing.pathway``), and the ``knowledge`` ids a recalled practiced operation declares (``practicing.recall``).
    Only ids among ``ids`` are returned, in the order offered; a part that is missing or raises offers nothing."""
    known, found = set(ids), []
    try:
        for step in (pathing.pathway(request) if pathing is not None else ()):
            args = step.get("args") or {}
            if step.get("kind") == "read" and step.get("name") == "knowledge" and args.get("id") in known:
                found.append(str(args["id"]))
        for fit in (practicing.recall(request) if practicing is not None else ()):
            found += [str(k) for k in (fit.get("knowledge") or ()) if k in known]
    except Exception:      # noqa: BLE001  a failing helper never stops the prompt: the retriever still ranks
        pass
    return list(dict.fromkeys(found))


def default_retriever() -> Any:
    """The hub's BM25 retrieval arm, built only when a place has more items than the threshold."""
    from hubofhubs.intelligence.subconscious.context_retriever.lexical import Bm25Body
    return Bm25Body()


def select(items: Sequence[Item], query: str, slot: str = WHOLE, threshold: int = DEFAULT_THRESHOLD, limit: int = DEFAULT_LIMIT,
           retriever: Optional[Any] = None, offered: Sequence[str] = (), budget_tokens: int = DEFAULT_BUDGET_TOKENS) -> Selection:
    """The items of one place that go into the prompt. Direct (all of them, in order) when there are ``threshold`` or fewer; else ranked for ``query``
    and cut to ``limit``. ``retriever`` is only touched on the ranked path."""
    if len(items) <= threshold:
        return Selection(slot, tuple(items), len(items), "direct")
    cards = [Card(i.id, i.claim, i.source, (PERSON,) if i.source.startswith("person:") else ()) for i in items]
    ranked = pick(query, cards, retriever if retriever is not None else default_retriever(), tuple(offered), budget_tokens, solution_name=slot)
    by_id = {i.id: i for i in items}
    return Selection(slot, tuple(by_id[c.id] for c in ranked[:limit]), len(items), "ranked")


@implementation(KNOWLEDGE_SOLUTION, "direct_then_ranked")
class DirectThenRanked:
    """Includes a place's knowledge directly when it holds ``threshold`` items or fewer, else ranks it for the request through the Context Retriever (with the
    offers of Neural Pathways and Muscle Memory) and keeps the best ``limit``; a place with no items costs nothing."""
    REQUIRES = ()

    def __init__(self, threshold: int = DEFAULT_THRESHOLD, limit: int = DEFAULT_LIMIT, retriever: Optional[Any] = None, pathing: Optional[Any] = None,
                 practicing: Optional[Any] = None, budget_tokens: int = DEFAULT_BUDGET_TOKENS):
        self.threshold, self.limit, self.retriever, self.pathing, self.practicing, self.budget_tokens = threshold, limit, retriever, pathing, practicing, budget_tokens

    def select(self, records: Any, solution_id: str, request: str = "", slots: Sequence[str] = (), kinds: Optional[Sequence[str]] = None,
               also: Sequence[str] = (), lessons: Optional[Mapping[str, Sequence[str]]] = None) -> Mapping[str, Selection]:
        """``{place: Selection}`` for the whole solution (``WHOLE``) and each of ``slots``; a place with no items is left out. ``lessons`` adds claims a caller
        holds for a place (``{slot: [claim, ...]}``), which are selected with the records' items."""
        grouped = items_for(records, solution_id, kinds, also)
        for place, claims in (lessons or {}).items():
            grouped.setdefault(place, []).extend(Item(f"lesson:{place}:{n}", c, "lesson", place, "lesson") for n, c in enumerate(claims))
        out: Dict[str, Selection] = {}
        for place in (WHOLE, *slots):
            items = grouped.get(place, [])
            if not items:
                continue
            offered = offers_from(request, [i.id for i in items], self.pathing, self.practicing) if len(items) > self.threshold else ()
            out[place] = select(items, request, place, self.threshold, self.limit, self.retriever, offered, self.budget_tokens)
        return out
