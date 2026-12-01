"""The compact dedented capped silent search whose tail is shown as an outline: the first few units in full, every later code unit only by its
signature lines and the first line of its docstring, so the budget a long tail would fill names more files and costs fewer tokens a file."""
from __future__ import annotations

from typing import Any, Callable, List, Mapping, Optional, Sequence

from esoi import implementation

from hubofhubs.intelligence.subconscious.context_retriever.base import DEFAULT_BUDGET, Hit
from hubofhubs.intelligence.subconscious.context_retriever.capped import capped
from hubofhubs.intelligence.subconscious.context_retriever.compact_dedent import Bm25CompactDedent, dedented
from hubofhubs.intelligence.subconscious.context_retriever.units import Corpus, tokens_of

FULL_UNITS = 4   # units shown in full before the outline starts; fixed before the arm was scored
HEADS = ("def ", "async def ", "class ", "@")


def outlined(text: str) -> str:
    """The signature lines of a code unit (def, class, decorators) and the first line of each docstring that follows one; the first line
    when it has none."""
    lines = text.splitlines()
    out: List[str] = []
    for i, line in enumerate(lines):
        bare = line.lstrip()
        if bare.startswith(HEADS):
            out.append(line)
            follow = lines[i + 1].lstrip() if i + 1 < len(lines) else ""
            if follow.startswith(('"""', "'''")) and not bare.startswith("@"):
                out.append(lines[i + 1])
    return "\n".join(out) if out else (lines[0] if lines else "")


def within_budget_outline(corpus: Corpus, ranked: Sequence[tuple], budget_tokens: int, full_units: int = FULL_UNITS,
                          keep: Optional[Callable[[int], bool]] = None) -> List[Hit]:
    """As ``compact_dedent.within_budget_dedent`` for the first ``full_units`` units; later Python units are shown and charged as outlines,
    except a unit ``keep`` (given the unit's index) says to show in full."""
    hits: List[Hit] = []
    spent, misses = 0, 0
    for index, score in ranked:
        unit = corpus.units[index]
        code = unit.file.endswith(".py")
        text = dedented(unit.text, code) or unit.text
        if code and len(hits) >= full_units and not (keep and keep(index)):
            text = outlined(text) or text
        cost = tokens_of(text)
        if spent + cost > budget_tokens:
            misses += 1
            if misses >= 25:
                break
            continue
        hits.append(Hit(unit.id, unit.file, unit.start, float(score), cost, text))
        spent += cost
    return hits


@implementation("context-retriever", "bm25_outline_tail")
class Bm25OutlineTail(Bm25CompactDedent):
    """The compact dedented capped silent search (same ranking, floor and cap) whose units past the first ``FULL_UNITS`` are outlines."""
    REQUIRES = ()

    def retrieve(self, query: str, files: Optional[Mapping[str, str]] = None, budget_tokens: int = DEFAULT_BUDGET,
                 history: Sequence[Mapping[str, Any]] = (), meta: Optional[Mapping[str, Mapping[str, Any]]] = None,
                 request: Optional[Mapping[str, Any]] = None) -> List[Hit]:
        if files is not None:
            self.prepare(files, history, meta)
        self.begin(request)
        if self.corpus is None:
            raise ValueError("retrieve needs files the first time (or prepare(files) beforehand)")
        ranked = self.ranking(query)
        if self.best(ranked) < self.floor:
            return []
        return within_budget_outline(self.corpus, capped(self.corpus, ranked, self.cap), budget_tokens)
