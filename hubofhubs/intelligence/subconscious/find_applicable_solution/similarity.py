"""One similarity in [0, 1] of every specification to a text: the lexical and dense (embedding) rankings of the specifications fused by reciprocal rank, with the Context
Retriever's fusion code. The shared base of the hub's finders of applicable solutions. Standard library, the hub and ``esoi``; numpy and fastembed are imported by the
dense arm only when it runs, and without them the similarity is the lexical one alone."""
from __future__ import annotations

import threading
from typing import Any, Dict, List, Mapping, Sequence

_fitted: Dict[str, Any] = {}
_lock = threading.RLock()


def text_of(entry: Mapping[str, Any]) -> str:
    """The words a specification is matched on: its title and its summary; a solution also its purpose and approach in full."""
    parts = [entry.get("title", ""), entry.get("purpose") or entry.get("summary", ""), entry.get("approach", "")]
    return "\n".join(p for p in parts if p).strip()


def local_model() -> Any:
    """The bge-small model from a folder on this machine, or ``None``: it never downloads and never waits, because a similarity that cannot embed is a lexical one,
    not a slow one. The folders tried are fastembed's own default and ``~/.cache/fastembed``."""
    try:
        from pathlib import Path
        from fastembed import TextEmbedding
        from hubofhubs.intelligence.subconscious.context_retriever.dense import MODEL, THREADS
    except Exception:   # noqa: BLE001  fastembed is not installed
        return None
    for folder in (None, str(Path.home() / ".cache" / "fastembed")):
        try:
            return TextEmbedding(model_name=MODEL, threads=THREADS, local_files_only=True, **({"cache_dir": folder} if folder else {}))
        except Exception:   # noqa: BLE001  this folder does not hold the model
            continue
    return None


class Similarity:
    """The fused similarity of every specification of an index to any text; ``dense`` says whether the embedding model ran."""

    def __init__(self, entries: Sequence[Mapping[str, Any]]) -> None:
        from hubofhubs.intelligence.subconscious.context_retriever.lexical import Bm25Fielded
        from hubofhubs.intelligence.subconscious.context_retriever.units import build_corpus
        self.entries: List[Mapping[str, Any]] = list(entries)
        files = {f"{i:05d}": text_of(e) or e["id"] for i, e in enumerate(self.entries)}
        self.corpus = build_corpus(files, unit="file")
        self.lexical = Bm25Fielded()
        self.lexical.adopt(self.corpus)
        self.dense: Any = None
        model = local_model()
        if model is not None:
            try:
                from hubofhubs.intelligence.subconscious.context_retriever.dense import DenseBgeSmall
                dense = DenseBgeSmall()
                dense.model = model
                dense.adopt(self.corpus)
                self.dense = dense
            except Exception:   # noqa: BLE001  numpy is missing here: the lexical similarity stands alone
                self.dense = None

    def of(self, text: str) -> Dict[str, float]:
        """``{entry id: similarity}`` of the entries either ranking returned, the best scaled to 1."""
        from hubofhubs.intelligence.subconscious.context_retriever.fusion import rrf, scale
        rankings = [self.lexical.ranking(text)]
        if self.dense is not None:
            rankings.append(self.dense.ranking(text))
        fused = scale(rrf(rankings)) if any(rankings) else {}
        return {self.entries[i]["id"]: v for i, v in fused.items()}


def similarity_for(entries: Sequence[Mapping[str, Any]]) -> Similarity:
    """The fitted similarity of an index, kept until the entries change (their ids and digests are the key); safe to call from several threads."""
    key = "|".join(f"{e['id']}:{e.get('digest', '')}:{len(text_of(e))}" for e in entries)
    with _lock:
        if _fitted.get("key") != key:
            _fitted.update(key=key, similarity=Similarity(entries))
        return _fitted["similarity"]
