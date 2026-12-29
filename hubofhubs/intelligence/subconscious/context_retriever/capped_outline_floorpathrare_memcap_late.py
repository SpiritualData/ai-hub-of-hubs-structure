"""The selected keyword search with its candidates reordered by a small late-interaction model run locally: each word of the request is
matched to its closest word in a candidate, so a unit that answers the request can rise over one that only repeats its words."""
from __future__ import annotations

from typing import Any, Dict, List, Mapping, Optional

from esoi import implementation

from hubofhubs.self.assembler import arm_needs as needs
from hubofhubs.intelligence.subconscious.context_retriever.units import Corpus
from hubofhubs.intelligence.subconscious.context_retriever.dense import EMBED_CHARS, THREADS
from hubofhubs.intelligence.subconscious.context_retriever.capped_outline_floorpathrare_memcap import Bm25CappedOutlineFloorPathRareMemcap

MODEL = "answerdotai/answerai-colbert-small-v1"


def load_late_model(name: str) -> Any:
    from fastembed.late_interaction import LateInteractionTextEmbedding
    try:
        return LateInteractionTextEmbedding(model_name=name, threads=THREADS, local_files_only=True)
    except Exception:  # noqa: BLE001  not cached here: let fastembed fetch it (an online run) or fail with its own message
        return LateInteractionTextEmbedding(model_name=name, threads=THREADS)


@implementation("retrieve-context-within-a-token-budget", "bm25_capped_outline_floorpathrare_memcap_late")
class Bm25CappedOutlineFloorPathRareMemcapLate(Bm25CappedOutlineFloorPathRareMemcap):
    """``bm25_capped_outline_floorpathrare_memcap`` with the same units, keyword candidates, silence floor, rare named files, per-file cap and
    budget fill; only the order of the candidates changes, to the sum over the request's tokens of each one's best match in the candidate
    (``answerai-colbert-small-v1``, Apache-2.0). The model reads a candidate's first ``EMBED_CHARS`` characters and the request's first 32
    tokens. The hits keep their keyword scores. No new constant."""
    REQUIRES = (needs.FASTEMBED_LOCAL, needs.NUMPY)

    def __init__(self) -> None:
        super().__init__()
        self.late: Any = None
        self.vectors: Dict[str, Any] = {}
        self.floor_reading = False

    def unit_text(self, unit) -> str:
        return (f"{unit.file}: {unit.title}\n{unit.text}" if unit.title else f"{unit.file}\n{unit.text}")[:EMBED_CHARS]

    def fit(self, corpus: Corpus) -> None:
        self.floor_reading = True       # the floor and the cap are learned on the keyword order, as in the arm this one reorders
        try:
            super().fit(corpus)
        finally:
            self.floor_reading = False

    def ranking(self, query: str) -> List[tuple]:
        ranked = super().ranking(query)
        if self.floor_reading or len(ranked) < 2:
            return ranked
        self.late = self.late or load_late_model(MODEL)
        texts = [self.unit_text(self.corpus.units[index]) for index, _ in ranked]
        missing = [t for t in dict.fromkeys(texts) if t not in self.vectors]
        if missing:
            self.vectors.update(zip(missing, self.late.embed(missing, batch_size=16)))
        asked = next(iter(self.late.query_embed([query])))
        matches = {index: float((asked @ self.vectors[text].T).max(axis=1).sum()) for (index, _), text in zip(ranked, texts)}
        return sorted(ranked, key=lambda kv: (-matches[kv[0]], kv[0]))

    def best(self, ranked: List[tuple]) -> float:
        return max((score for _, score in ranked), default=0.0)
