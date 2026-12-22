"""The store fence over a vector store reads no environment: the consumer's choices arrive as arguments (offline)."""
from types import SimpleNamespace

from hubofhubs.body.internal_context.card_store.card_store_fence import StoreFencedVectorStore


def test_unattributed_points_are_the_consumers_say_not_the_environments(monkeypatch):
    monkeypatch.setenv("QAR_VECTOR_UNATTRIBUTED", "1")
    store = SimpleNamespace(own_store_id=lambda: "st_a", live_mounts=lambda: [])
    assert StoreFencedVectorStore(object(), store).include_unattributed is False
    assert StoreFencedVectorStore(object(), store, include_unattributed=True).include_unattributed is True


def test_the_consumers_prefix_and_remedy_are_kept():
    store = SimpleNamespace(own_store_id=lambda: "st_a", live_mounts=lambda: [])
    fenced = StoreFencedVectorStore(object(), store, default_prefix="mine", publish_hint="run the publish command")
    assert (fenced.default_prefix, fenced.publish_hint) == ("mine", "run the publish command")
    ids, by_id = fenced.visible_store_ids()
    assert ids == ["st_a"] and by_id == {}
