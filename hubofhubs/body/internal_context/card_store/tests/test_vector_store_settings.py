"""The vector store takes its collection prefix, folder, seed scope and memory bounds as a settings value (offline, embedded Qdrant, a stand-in embedder)."""
import pytest

pytest.importorskip("qdrant_client")

from hubofhubs.body.internal_context.card_store.qdrant_store import QdrantVectorStore, VectorStoreSettings

VEC = 8


def embed(texts):
    return [[float(len(t) % 7 + i) for i in range(VEC)] for t in texts]


def test_the_settings_are_fixed_at_construction(tmp_path):
    settings = VectorStoreSettings(collection_prefix="mine", default_path=str(tmp_path / "q"), seed_scope={"kind": "seed"}, embed_batch_size=3, embed_max_chars=50)
    store = QdrantVectorStore(embedder=embed, vector_size=VEC, settings=settings)
    assert (store.collection_prefix, store.seed_scope, store.batch_limit(), store.text_limit()) == ("mine", {"kind": "seed"}, 3, 50)
    assert store.path.endswith("/q")


def test_an_argument_beats_the_settings_and_no_settings_keeps_the_hub_defaults(tmp_path):
    store = QdrantVectorStore(path=str(tmp_path / "a"), embedder=embed, vector_size=VEC, collection_prefix="given", settings=VectorStoreSettings(collection_prefix="mine"))
    assert store.collection_prefix == "given"
    plain = QdrantVectorStore(path=str(tmp_path / "b"), embedder=embed, vector_size=VEC)
    assert plain.collection_prefix == "vectors" and plain.batch_limit() == VectorStoreSettings().embed_batch_size
