"""Signals First: the ranked items of a person's sources are read once by a model that says what each shows, and code keeps only what it can check.

The order matters. Items are chosen before any problem is argued for: another person's private items leave first and are only counted, then what this person already decided on, then each
source's items are ranked and taken in turn, so a source with thousands of entries cannot crowd out one with three. One call then reads the shortlist beside the problems held and the
intent. For each item it may point at a problem held, or at a problem nobody has named, or say nothing.

What the model says is never the record. Its quote must be in the item, found by code; the time, the source and the owner are copied from the item, so none of them can be invented; a
problem that no longer has a real signal is dropped. An item belongs to one problem. Nothing found is a good answer. Standard library, ``esoi`` and the hub."""
import re
from typing import Any, Callable, Dict, List, Mapping, Optional, Sequence, Tuple

from esoi import implementation

from hubofhubs.intelligence.critical_thinking.decision_check.checks import parse_json
from hubofhubs.intelligence.critical_thinking.solution_passes.approach_choice import clean, normalised
from hubofhubs.world.model_plumbing.solution_prompts.brief import brief_text

LIMIT = 40             # items read in one gathering
ITEM_CHARS = 600       # of one item, around nothing: its beginning, which is where people say what happened
QUOTE_CHARS = 240
MISSING_SHOWN = 3      # new problems proposed at once: more is a list nobody weighs


def words(text: str) -> set:
    return {w for w in normalised(text).split() if len(w) > 3}


def by_shared_words(query: str, items: Sequence[Mapping[str, Any]]) -> List[Mapping[str, Any]]:
    """The order used when the caller gives none: the share of the query's words an item holds, then the newest first."""
    wanted = words(query)
    newest = sorted(items, key=lambda i: str(i.get("when") or ""), reverse=True)
    return sorted(newest, key=lambda i: -len(wanted & words(str(i.get("text") or ""))))


def in_turn(ranked: Sequence[Mapping[str, Any]], limit: int) -> List[Mapping[str, Any]]:
    """The first ``limit`` items taking one from each source in turn, each source in its ranked order."""
    queues: Dict[str, List[Mapping[str, Any]]] = {}
    for item in ranked:
        queues.setdefault(str(item.get("source") or ""), []).append(item)
    out: List[Mapping[str, Any]] = []
    while queues and len(out) < limit:
        for source in list(queues):
            if len(out) < limit:
                out.append(queues[source].pop(0))
            if not queues[source]:
                del queues[source]
    return out


def allowed(items: Sequence[Mapping[str, Any]], person: str) -> Tuple[List[Mapping[str, Any]], int]:
    """The items this person may have read for them, and how many were withheld: another person's item is used only when it is shared. An item with no owner is withheld too."""
    mine = [i for i in items if i.get("shared") is True or (person and str(i.get("owner") or "") == person)]
    return mine, len(items) - len(mine)


def quoted(quote: Any, text: str) -> str:
    """The item's own words that the quote names (case and spacing ignored), or "" when the item does not hold them."""
    parts = [re.escape(p) for p in str(quote or "").strip(" \"'“”.").split()]
    found = re.search(r"\s+".join(parts), text, re.I) if parts else None
    return " ".join(found.group(0).split())[:QUOTE_CHARS] if found else ""


def numbered(lines: Sequence[str]) -> str:
    return "\n".join(f"{n}. {line}" for n, line in enumerate(lines, 1)) or brief_text("signals_none_listed")


def position(value: Any, count: int) -> Optional[int]:
    """A 1-based number in a reply as a 0-based position, or None when it names nothing."""
    if isinstance(value, str) and value.strip().isdigit():
        value = int(value)
    return value - 1 if isinstance(value, int) and not isinstance(value, bool) and 1 <= value <= count else None


def occasions(signals: Sequence[Mapping[str, Any]]) -> int:
    """How many separate occasions the signals stand for: one per day and source."""
    return len({(str(s["when"])[:10], s["source"]) for s in signals})


def signal_of(item: Mapping[str, Any], quote: Any) -> Optional[Dict[str, Any]]:
    """The signal a quote of an item makes, with the item's own words, day and source; None when the item does not hold the quote. The one check of what a model says it saw."""
    words_of_item = quoted(quote, " ".join(str(item.get("text") or "").split()))
    if not words_of_item:
        return None
    return {"item_id": item["id"], "when": str(item.get("when") or ""), "source": str(item.get("source") or ""), "quote": words_of_item, "owner": item.get("owner"),
            "private": item.get("shared") is not True}


class ReadsSources:
    """What both arms share: the choice of items, the one call and the checks on its answer."""
    REQUIRES = ()          # the model call is the one it is given
    proposes_missing = True

    def __init__(self, ask: Optional[Callable[[str], str]] = None, rank: Optional[Callable[[str, Sequence[Mapping[str, Any]]], Sequence[Mapping[str, Any]]]] = None):
        self.ask, self.rank = ask, rank or by_shared_words

    def prompt(self, intent: Mapping[str, Any], problems: Sequence[Mapping[str, Any]], items: Sequence[Mapping[str, Any]]) -> str:
        shown = [f"[{i.get('when') or brief_text('signals_no_date')}, {i.get('source') or brief_text('signals_unknown_source')}] " + " ".join(str(i.get("text") or "").split())[:ITEM_CHARS] for i in items]
        rule = "" if self.proposes_missing else " " + brief_text("signals_leave_missing")
        return brief_text("signals_gather", {"name": clean(intent.get("name")) or brief_text("signals_not_named"), "vision": clean(intent.get("vision")), "background": clean(intent.get("background"))[:1500],
                                             "problems": numbered([clean(p.get("description")) for p in problems]), "items": numbered(shown), "new_rule": rule})

    def signal(self, raw: Any, items: Sequence[Mapping[str, Any]], used: set) -> Optional[Dict[str, Any]]:
        """The signal one entry of the reply names, taken from the item itself; None when the item or the quote is not there, or the item is already used."""
        if not isinstance(raw, Mapping):
            return None
        at = position(raw.get("item"), len(items))
        if at is None or items[at]["id"] in used:
            return None
        item = items[at]
        made = signal_of(item, raw.get("quote"))
        if made:
            used.add(item["id"])
        return made

    def gather(self, request: Mapping[str, Any]) -> Mapping[str, Any]:
        intent, problems = request.get("intent") or {}, [p for p in request.get("problems") or () if clean(p.get("description"))]
        available, withheld = allowed(request.get("items") or (), str(request.get("for_person") or ""))
        decided = set(request.get("decided") or ())
        open_items = [i for i in available if i.get("id") not in decided and clean(i.get("text"))]
        query = " ".join(clean(t) for t in [intent.get("name"), intent.get("vision"), *(p.get("description") for p in problems)])
        items = in_turn(list(self.rank(query, open_items)), int(request.get("limit") or LIMIT))
        out: Dict[str, Any] = {"context": [], "missing": [], "read": len(items), "available": len(open_items), "withheld": withheld, "unread": False}
        if not items:
            return out
        if self.ask is None:
            raise ValueError("no model to read the items with: construct with ask")
        reply = parse_json(self.ask(self.prompt(intent, problems, items)))
        if "signals" not in reply and "missing" not in reply:
            return dict(out, unread=True)
        used: set = set()
        for raw in reply.get("signals") or ():
            at = position(raw.get("problem"), len(problems)) if isinstance(raw, Mapping) else None
            found = self.signal(raw, items, used) if at is not None else None
            if found:
                out["context"].append(dict(found, problem_id=problems[at].get("id")))
        if self.proposes_missing:
            out["missing"] = self.missing(reply.get("missing") or (), problems, items, used)
        return out

    def missing(self, raws: Any, problems: Sequence[Mapping[str, Any]], items: Sequence[Mapping[str, Any]], used: set) -> List[Dict[str, Any]]:
        """The problems nobody named, each with its real signals; one that repeats a problem held or has no real signal is left out."""
        held = {normalised(clean(p.get("description"))) for p in problems}
        out: List[Dict[str, Any]] = []
        for raw in raws if isinstance(raws, (list, tuple)) else ():
            description = clean(raw.get("description")) if isinstance(raw, Mapping) else ""
            if not description or normalised(description) in held:
                continue
            signals = [s for s in (self.signal(r, items, used) for r in raw.get("signals") or ()) if s]
            if signals:
                held.add(normalised(description))
                out.append({"description": description, "who_has_it": clean(raw.get("who_has_it")), "signals": signals, "occasions": occasions(signals)})
        return sorted(out, key=lambda m: -m["occasions"])[:MISSING_SHOWN]


@implementation("gather-context-for-problems", "signals_first")
class SignalsFirst(ReadsSources):
    """Signals for the problems held, and the problems the remaining signals show."""


@implementation("gather-context-for-problems", "support_what_is_named")
class SupportWhatIsNamed(ReadsSources):
    """The common way: look for support for the problems already named, and leave what fits none of them unsaid."""
    proposes_missing = False
